"""Stufe 3: soup2b_lern.py plus Zeitplan der Aufgaben je Nische (--levels, --rotate, --rot_tasks, --period), Neuberechnung von Bitzahl und Maske beim Aufgabenwechsel, neue Stufen 8 (3x), 9 (2x+1), 10 (4x+1), 11 (4x, ergänzt 21.10.2026 für stufe3_ursache2) und Schrittzähler.
Ohne Zeitplan identisch zu soup2b_lern.py (Gleichheitstest stufe3_vor).
Ursprünglicher Text: Stufe 2b mit Lerner (Bit-Regel, nicht schlechter, exakte Abkürzung wie cubff-Patch Fassung 4) als numba-Nachbau von cubff (bff_noheads) mit Nischen, Aufgabenleiter und Initiator-Wahrscheinlichkeit.
Semantik wie stufe2b_cubff.patch, Zufallszahlen anders als cubff (Ergebnisse statistisch, nicht bitgleich vergleichbar).
Aufruf: python soup2b_lern.py --out DIR --seed S --epochs E [--threads T] [--select exact|bits] [--resume]
"""
import argparse, json, os, re, time
import numpy as np, numba as nb
from numba import njit, prange

T = 64; N2 = 128
KIND = np.full(256, 11, np.int8)
for ch, k in zip("[]+-.,<>{}", range(10)): KIND[ord(ch)] = k
KIND[0] = 10
M64 = np.uint64(0xFFFFFFFFFFFFFFFF)

@njit(cache=True, inline='always')
def smix(z):
    z = z + np.uint64(0x9E3779B97F4A7C15)
    z = (z ^ (z >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
    z = (z ^ (z >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
    return z ^ (z >> np.uint64(31))

@njit(cache=True, inline='always')
def h3(a, b, c):
    return smix(smix(smix(np.uint64(a)) ^ np.uint64(b)) ^ np.uint64(c))

@njit(cache=True)
def evaluate(tape, steps, kind):
    pc = 0; h0 = 0; h1 = 0; cnt = 0
    for i in range(steps):
        cnt += 1
        h0 &= N2 - 1; h1 &= N2 - 1
        k = kind[tape[pc]]
        if k == 6: h0 -= 1
        elif k == 7: h0 += 1
        elif k == 8: h1 -= 1
        elif k == 9: h1 += 1
        elif k == 2: tape[h0] = (tape[h0] + 1) & 255
        elif k == 3: tape[h0] = (tape[h0] - 1) & 255
        elif k == 4: tape[h1] = tape[h0]
        elif k == 5: tape[h0] = tape[h1]
        elif k == 0:
            if kind[tape[h0]] == 10:
                sc = 1; pc += 1
                while pc < N2 and sc > 0:
                    kk = kind[tape[pc]]
                    if kk == 1: sc -= 1
                    if kk == 0: sc += 1
                    pc += 1
                pc -= 1
                if sc != 0: pc = N2
        elif k == 1:
            if kind[tape[h0]] != 10:
                so = 1; pc -= 1
                while pc >= 0 and so > 0:
                    kk = kind[tape[pc]]
                    if kk == 1: so += 1
                    if kk == 0: so -= 1
                    pc -= 1
                pc += 1
                if so != 0: pc = -1
        if pc < 0: break
        pc += 1
        if pc >= N2: break
    return cnt

@njit(cache=True, inline='always')
def target(level, x):
    if level == 0: return x
    if level == 1: return x + 1
    if level == 2: return 2 * x
    if level == 3: return 3 * x + 1
    if level == 4: return 5 * x + 3
    if level == 5: return x * x
    if level == 6: return x * x + x
    if level == 8: return 3 * x
    if level == 9: return 2 * x + 1
    if level == 10: return 4 * x + 1
    if level == 11: return 4 * x
    return 2 * x * x + 1

@njit(cache=True)
def run_io(soup, idx, x, steps, kind, buf):
    for i in range(T): buf[i] = 0
    buf[0] = x
    for i in range(T): buf[T + i] = soup[idx, i]
    c = evaluate(buf, steps, kind)
    return buf[1], c

@njit(cache=True)
def popc8(v):
    c = 0
    while v:
        c += v & 1; v >>= 1
    return c

@njit(parallel=True, cache=True)
def task_step(soup, prev, passed, score_bits, niche_size, seed, epoch, steps, kind, select_bits, births, nlev, tst):
    n = soup.shape[0]
    for i in prange(n):
        buf = np.zeros(N2, np.uint8)
        born = False
        for j in range(T):
            if soup[i, j] != prev[i, j]:
                born = True; break
        if born:
            births[i] += 1
            for j in range(T): prev[i, j] = soup[i, j]
        level = nlev[i // niche_size]
        r = h3(seed, epoch * 7 + 1, i)
        xs = np.arange(16)
        for k in range(3):
            r = smix(r)
            jj = k + np.int64(r % np.uint64(16 - k))
            t = xs[k]; xs[k] = xs[jj]; xs[jj] = t
        ok = True; bits = 0
        for k in range(3):
            o, c = run_io(soup, i, xs[k], steps, kind, buf); tst[i] += c
            tg = target(level, xs[k]) & 255
            if o != tg:
                ok = False
                if not select_bits: break
            bits += 8 - popc8(o ^ tg)
        passed[i] = ok
        score_bits[i] = bits

@njit(cache=True)
def make_pairs(n, niche_size, side, cnp_thr, seed, epoch, order, used, pairs):
    for i in range(n):
        order[i] = i; used[i] = False
    for i in range(n - 1, 0, -1):
        j = np.int64(h3(seed, epoch * 7 + 2, i) % np.uint64(i + 1))
        t = order[i]; order[i] = order[j]; order[j] = t
    m = 0; cross = 0
    for q in range(n):
        i = order[q]
        if used[i]: continue
        r = h3(seed, epoch * 7 + 3, i)
        if (r & np.uint64(0xFFFFFF)) < np.uint64(cnp_thr):
            nb_ = np.int64(smix(r) % np.uint64(n))
            if nb_ == i: continue
        else:
            nn = i // niche_size; k = i % niche_size; row = k // side; col = k % side
            d = np.int64((r >> np.uint64(24)) & np.uint64(3))
            if d == 0: row = (row + side - 1) % side
            elif d == 1: row = (row + 1) % side
            elif d == 2: col = (col + side - 1) % side
            else: col = (col + 1) % side
            nb_ = np.int64(nn * niche_size + row * side + col)
        if used[nb_]: continue
        used[i] = True; used[nb_] = True
        pairs[m, 0] = i; pairs[m, 1] = nb_; m += 1
        if nb_ // niche_size != i // niche_size: cross += 1
    return m, cross

@njit(parallel=True, cache=True)
def mutate(soup, seed, epoch, thr):
    n = soup.shape[0]
    for i in prange(n):
        for j in range(T):
            r = h3(seed, epoch * 7 + 4, i * T + j)
            if (r >> np.uint64(34)) < np.uint64(thr):
                soup[i, j] = np.uint8(r & np.uint64(255))

@njit(parallel=True, cache=True)
def interact(soup, pairs, m, passed, score_bits, seed, epoch, kind, p_succ, p_base, select_bits, ist):
    for q in prange(m):
        a = pairs[q, 0]; b = pairs[q, 1]
        r = h3(seed, epoch * 7 + 5, a)
        u = (r >> np.uint64(11)) * (1.0 / 9007199254740992.0)
        if select_bits:
            p = p_base + (p_succ - p_base) * (score_bits[a] / 24.0)
        else:
            p = p_succ if passed[a] else p_base
        if u >= p: continue
        tape = np.empty(N2, np.uint8)
        for j in range(T):
            tape[j] = soup[a, j]; tape[T + j] = soup[b, j]
        ist[a] += evaluate(tape, 8192, kind)
        for j in range(T):
            soup[a, j] = tape[j]; soup[b, j] = tape[T + j]

@njit(parallel=True, cache=True)
def full_correct(soup, niche_size, steps, kind, out, nlev):
    n = soup.shape[0]
    for i in prange(n):
        buf = np.zeros(N2, np.uint8); level = nlev[i // niche_size]; ok = 1
        for x in range(16):
            if run_io(soup, i, x, steps, kind, buf)[0] != (target(level, x) & 255):
                ok = 0; break
        out[i] = ok

@njit(parallel=True, cache=True)
def selfrep(soup, idxs, seed, kind, out):
    # Nachbau von cubff CheckSelfRep: 13 Durchgänge mit Rauschpartner, je 4 weitere Generationen
    for q in prange(idxs.shape[0]):
        i = idxs[q]
        tapes = np.zeros((13, N2), np.uint8)
        ls = smix(np.uint64(seed) * np.uint64(1000003) + np.uint64(i))
        for it in range(13):
            noise = np.empty(T, np.uint8)
            for j in range(T): noise[j] = np.uint8(smix(ls ^ smix(np.uint64((it + 1) * T + j))) & np.uint64(255))
            for j in range(T):
                tapes[it, j] = soup[i, j]; tapes[it, T + j] = noise[j]
            evaluate(tapes[it], 8192, kind)
            for g in range(4):
                for j in range(T):
                    tapes[it, j] = tapes[it, T + j]; tapes[it, T + j] = noise[j]
                evaluate(tapes[it], 8192, kind)
        res0 = 0; res1 = 0
        for j in range(N2):
            for a in range(13):
                if j < T and tapes[a, j] != soup[i, j]: continue
                c = 1
                for b in range(a + 1, 13):
                    if tapes[a, j] == tapes[b, j]: c += 1
                if c > 3:
                    if j < T: res0 += 1
                    else: res1 += 1
                    break
        out[q] = min(res0, res1)


@njit(cache=True)
def evaluate_mask(tape, steps, kind):
    # wie evaluate, liefert Bitmaske der Programmstellen (64..127), die ein Kopf liest oder schreibt
    pc = 0; h0 = 0; h1 = 0; mask = np.uint64(0); cnt = 0
    for i in range(steps):
        cnt += 1
        h0 &= N2 - 1; h1 &= N2 - 1
        k = kind[tape[pc]]
        if (k <= 5) and h0 >= T: mask |= np.uint64(1) << np.uint64(h0 - T)
        if (k == 4 or k == 5) and h1 >= T: mask |= np.uint64(1) << np.uint64(h1 - T)
        if k == 6: h0 -= 1
        elif k == 7: h0 += 1
        elif k == 8: h1 -= 1
        elif k == 9: h1 += 1
        elif k == 2: tape[h0] = (tape[h0] + 1) & 255
        elif k == 3: tape[h0] = (tape[h0] - 1) & 255
        elif k == 4: tape[h1] = tape[h0]
        elif k == 5: tape[h0] = tape[h1]
        elif k == 0:
            if kind[tape[h0]] == 10:
                sc = 1; pc += 1
                while pc < N2 and sc > 0:
                    kk = kind[tape[pc]]
                    if kk == 1: sc -= 1
                    if kk == 0: sc += 1
                    pc += 1
                pc -= 1
                if sc != 0: pc = N2
        elif k == 1:
            if kind[tape[h0]] != 10:
                so = 1; pc -= 1
                while pc >= 0 and so > 0:
                    kk = kind[tape[pc]]
                    if kk == 1: so += 1
                    if kk == 0: so -= 1
                    pc -= 1
                pc += 1
                if so != 0: pc = -1
        if pc < 0: break
        pc += 1
        if pc >= N2: break
    return mask, cnt

@njit(cache=True)
def out_row(prog, x, steps, kind, buf, masked):
    for i in range(T): buf[i] = 0
    buf[0] = x
    for i in range(T): buf[T + i] = prog[i]
    m = np.uint64(0); c = 0
    if masked: m, c = evaluate_mask(buf, steps, kind)
    else: c = evaluate(buf, steps, kind)
    return buf[1], m, c

@njit(cache=True)
def score_bits16(prog, level, steps, kind, buf, need, masked):
    bits = 0; mask = np.uint64(0); cnt = 0
    for x in range(16):
        o, m, c = out_row(prog, x, steps, kind, buf, masked)
        mask |= m; cnt += c
        bits += 8 - popc8(o ^ (target(level, x) & 255))
        if bits + 8 * (15 - x) < need: return bits, mask, cnt
    return bits, mask, cnt

@njit(parallel=True, cache=True)
def task_step_learn(soup, prev, pheno, pscore, pmask, passed, niche_size, seed, epoch, steps, kind, L, skip, births, acc, skp, nlev, resc, tst):
    n = soup.shape[0]
    for i in prange(n):
        buf = np.zeros(N2, np.uint8); cand = np.empty(T, np.uint8)
        born = False
        for j in range(T):
            if soup[i, j] != prev[i, j]:
                born = True; break
        level = nlev[i // niche_size]
        if born:
            births[i] += 1
            for j in range(T):
                prev[i, j] = soup[i, j]; pheno[i, j] = soup[i, j]
            b, m, c = score_bits16(pheno[i], level, steps, kind, buf, 0, skip); tst[i] += c
            pscore[i] = b; pmask[i] = m
        elif resc[i // niche_size]:
            # Aufgabenwechsel: Arbeitskopie bleibt, Bitzahl und Maske fuer die neue Stufe, vor Abbruchpruefung und Annahme
            b, m, c = score_bits16(pheno[i], level, steps, kind, buf, 0, skip); tst[i] += c
            pscore[i] = b; pmask[i] = m
        r = h3(seed, epoch * 7 + 6, i)
        for t in range(L):
            if pscore[i] >= 128: break
            r = smix(r)
            p = np.int64(r % np.uint64(T)); v = np.uint8((r >> np.uint64(8)) & np.uint64(255))
            if skip and ((pmask[i] >> np.uint64(p)) & np.uint64(1)) == 0 and kind[pheno[i, p]] >= 10 and kind[v] >= 10:
                pheno[i, p] = v; acc[i] += 1; skp[i] += 1
                continue
            for j in range(T): cand[j] = pheno[i, j]
            cand[p] = v
            b, m, c = score_bits16(cand, level, steps, kind, buf, pscore[i], skip); tst[i] += c
            if b >= pscore[i]:
                for j in range(T): pheno[i, j] = cand[j]
                pscore[i] = b; pmask[i] = m; acc[i] += 1
        r2 = h3(seed, epoch * 7 + 1, i)
        xs = np.arange(16)
        for k in range(3):
            r2 = smix(r2)
            jj = k + np.int64(r2 % np.uint64(16 - k))
            tt = xs[k]; xs[k] = xs[jj]; xs[jj] = tt
        ok = True
        for k in range(3):
            o, m, c = out_row(pheno[i], xs[k], steps, kind, buf, False); tst[i] += c
            if o != (target(level, xs[k]) & 255):
                ok = False; break
        passed[i] = ok

@njit(parallel=True, cache=True)
def full_correct_arr(arr, niche_size, steps, kind, out, nlev):
    n = arr.shape[0]
    for i in prange(n):
        buf = np.zeros(N2, np.uint8); level = nlev[i // niche_size]; ok = 1
        for x in range(16):
            o, m, c = out_row(arr[i], x, steps, kind, buf, False)
            if o != (target(level, x) & 255):
                ok = 0; break
        out[i] = ok

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True); ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--epochs', type=int, default=4096); ap.add_argument('--threads', type=int, default=12)
    ap.add_argument('--niches', type=int, default=8); ap.add_argument('--side', type=int, default=128)
    ap.add_argument('--cnp', type=float, default=0.05); ap.add_argument('--steps', type=int, default=4096)
    ap.add_argument('--p_succ', type=float, default=1.0); ap.add_argument('--p_base', type=float, default=0.3)
    ap.add_argument('--select', default='exact', choices=['exact', 'bits'])
    ap.add_argument('--log_every', type=int, default=256); ap.add_argument('--ck_every', type=int, default=4096)
    ap.add_argument('--selfrep_every', type=int, default=4096); ap.add_argument('--selfrep_sample', type=int, default=256)
    ap.add_argument('--resume', action='store_true')
    ap.add_argument('--learn', type=int, default=0); ap.add_argument('--noskip', action='store_true')
    ap.add_argument('--levels', default=''); ap.add_argument('--rotate', default=''); ap.add_argument('--rot_tasks', default='')
    ap.add_argument('--period', type=int, default=0)
    a = ap.parse_args()
    # Korrektur 22.10.2026 nach externer Pruefung: sbits wird im Lernpfad nicht berechnet, daher Kombination ablehnen; side 1 erzeugt Selbstpaare
    if a.learn > 0 and a.select == 'bits': raise SystemExit('--learn > 0 mit --select bits wird nicht unterstuetzt (sbits bliebe null)')
    if a.side < 2: raise SystemExit('--side muss mindestens 2 sein')
    nb.set_num_threads(a.threads)
    os.makedirs(a.out, exist_ok=True)
    ns = a.side * a.side; n = a.niches * ns
    base = [int(v) for v in a.levels.split(',')] if a.levels else list(range(a.niches))
    rot = [int(v) for v in a.rotate.split(',')] if a.rotate else []
    rtk = [int(v) for v in a.rot_tasks.split(',')] if a.rot_tasks else []
    assert len(base) == a.niches and (not rot or (a.period > 0 and len(rtk) > 0))
    def levels_at(ep):
        lv = np.array(base, np.int64)
        if rot:
            p = ep // a.period
            for k, nn in enumerate(rot): lv[nn] = rtk[(k + p) % len(rtk)]
        return lv
    json.dump(vars(a), open(os.path.join(a.out, 'params.json'), 'w'), indent=1)
    start = 0
    cks = sorted(f for f in os.listdir(a.out) if re.fullmatch(r'ck_\d{9}\.npy', f))  # Korrektur 22.10.2026: Teildateien ck_*.npy.tmp.npy ausschliessen
    if a.resume and cks:
        soup = np.load(os.path.join(a.out, cks[-1])); start = int(cks[-1][3:-4])
    else:
        rng = np.random.default_rng(a.seed)
        soup = rng.integers(0, 256, (n, T), dtype=np.uint8)
        cop = np.full(T, ord('a'), np.uint8); cop[:6] = np.frombuffer(b'{[.>{]', np.uint8); cop[-6:] = np.frombuffer(b']{>.[{', np.uint8)
        soup[0::2] = cop
    prev = soup.copy(); prev[:, 0] ^= 1  # alle gelten beim Start als geboren
    passed = np.zeros(n, np.bool_); sbits = np.zeros(n, np.int32); births = np.zeros(n, np.int64)
    order = np.zeros(n, np.int64); used = np.zeros(n, np.bool_); pairs = np.zeros((n // 2, 2), np.int64)
    fullc = np.zeros(n, np.uint8); fullg = np.zeros(n, np.uint8)
    pheno = soup.copy(); pscore = np.zeros(n, np.int32); pmask = np.zeros(n, np.uint64)
    acc = np.zeros(n, np.int64); skp = np.zeros(n, np.int64)
    tst = np.zeros(n, np.int64); ist = np.zeros(n, np.int64); prevlev = levels_at(start)
    thr = int(round((1 / 4096) * 2 ** 30)); cnp_thr = int(round(a.cnp * 2 ** 24))
    sel_bits = a.select == 'bits'
    logp = os.path.join(a.out, 'task_log.csv')
    if not (a.resume and os.path.exists(logp)):
        open(logp, 'w').write('epoch,niche,level,pass_frac,full_pheno_frac,full_geno_frac,births_per_tape,accepted,skipped,selfrep_frac,cross_frac,pair_frac,sec_per_epoch,level_now,steps_task,steps_interact,cpu_sec\n')
    t0 = time.time(); last = start
    for ep in range(start, a.epochs + 1):
        nlev = levels_at(ep); resc = (nlev != prevlev).astype(np.uint8); prevlev = nlev
        if a.learn > 0:
            task_step_learn(soup, prev, pheno, pscore, pmask, passed, ns, a.seed, ep, a.steps, KIND, a.learn, not a.noskip, births, acc, skp, nlev, resc, tst)
        else:
            task_step(soup, prev, passed, sbits, ns, a.seed, ep, a.steps, KIND, sel_bits, births, nlev, tst)
        if ep % a.log_every == 0:
            full_correct_arr(soup, ns, a.steps, KIND, fullg, nlev)
            if a.learn > 0: full_correct_arr(pheno, ns, a.steps, KIND, fullc, nlev)
            else: fullc[:] = fullg
            sr = np.full(a.niches, -1.0)
            if ep % a.selfrep_every == 0:
                idxs = np.array([nn * ns + (j * 40503) % ns for nn in range(a.niches) for j in range(a.selfrep_sample)], np.int64)
                out = np.zeros(idxs.shape[0], np.int64)
                selfrep(soup, idxs, a.seed * 7919 + ep, KIND, out)
                sr = (out.reshape(a.niches, a.selfrep_sample) >= 5).mean(1)
        m, cross = make_pairs(n, ns, a.side, cnp_thr, a.seed, ep, order, used, pairs)
        mutate(soup, a.seed, ep, thr)
        interact(soup, pairs, m, passed, sbits, a.seed, ep, KIND, a.p_succ, a.p_base, sel_bits, ist)
        if ep % a.log_every == 0:
            dt = (time.time() - t0) / max(ep - last, 1); t0 = time.time(); last = ep
            pf = passed.reshape(a.niches, ns).mean(1); ff = fullc.reshape(a.niches, ns).mean(1)
            bt = births.reshape(a.niches, ns).sum(1) / (ns * a.log_every); births[:] = 0
            gf = fullg.reshape(a.niches, ns).mean(1)
            ac = acc.reshape(a.niches, ns).sum(1); sk = skp.reshape(a.niches, ns).sum(1); acc[:] = 0; skp[:] = 0
            stt = tst.reshape(a.niches, ns).sum(1); sti = ist.reshape(a.niches, ns).sum(1); tst[:] = 0; ist[:] = 0; cpu = time.process_time()
            with open(logp, 'a') as f:
                for nn in range(a.niches):
                    f.write(f'{ep},{nn},{nlev[nn]},{pf[nn]:.5f},{ff[nn]:.5f},{gf[nn]:.5f},{bt[nn]:.4f},{ac[nn]},{sk[nn]},{sr[nn]:.4f},{cross / max(m, 1):.4f},{2 * m / n:.4f},{dt:.4f},{nlev[nn]},{stt[nn]},{sti[nn]},{cpu:.1f}\n')
        if ep > 0 and ep % a.ck_every == 0:
            np.save(os.path.join(a.out, f'ck_{ep:09d}.npy.tmp.npy'), soup)
            os.replace(os.path.join(a.out, f'ck_{ep:09d}.npy.tmp.npy'), os.path.join(a.out, f'ck_{ep:09d}.npy'))
            for old in sorted(f for f in os.listdir(a.out) if f.startswith('ck_') and f.endswith('.npy'))[:-3]:
                pass  # alte Checkpoints bleiben erhalten (Originalstände), Platz: 8 MB je Stück
    open(os.path.join(a.out, 'DONE'), 'w').write(str(a.epochs))

if __name__ == '__main__':
    main()
