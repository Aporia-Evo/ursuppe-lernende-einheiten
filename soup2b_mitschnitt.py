# Stufe 2b: Lernlauf mit Mitschnitt einer Nische (Herkunft, Lernerfolg, Interaktionen, Ende).
# Nutzt die unveraenderten Funktionen aus soup2b_lern.py. Die Hauptschleife ist dieselbe,
# es kommen nur Kopien des Suppenzustands und Protokollschritte hinzu.
# Aufruf: python soup2b_mitschnitt.py --out DIR --epochs E --learn L [--log_niche 2] [--nolog]
import os, re, sys, json, time, argparse
import numpy as np
import numba as nb
from numba import njit
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import soup2b_lern as S

@njit(cache=True)
def exec_flags(pairs, m, passed, seed, epoch, p_succ, p_base):
    # dieselbe Entscheidung wie in S.interact (exakte Selektion)
    out = np.zeros(m, np.uint8)
    for q in range(m):
        a = pairs[q, 0]
        r = S.h3(seed, epoch * 7 + 5, a)
        u = (r >> np.uint64(11)) * (1.0 / 9007199254740992.0)
        p = p_succ if passed[a] else p_base
        if u < p: out[q] = 1
    return out

def sims(x, y):
    # gleiche Bytes vorwaerts und rueckwaerts, zeilenweise
    return (x == y).sum(1).astype(np.uint8), (x == y[:, ::-1]).sum(1).astype(np.uint8)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True); ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--epochs', type=int, required=True); ap.add_argument('--threads', type=int, default=12)
    ap.add_argument('--niches', type=int, default=3); ap.add_argument('--side', type=int, default=128)
    ap.add_argument('--cnp', type=float, default=0.05); ap.add_argument('--steps', type=int, default=4096)
    ap.add_argument('--p_succ', type=float, default=1.0); ap.add_argument('--p_base', type=float, default=0.3)
    ap.add_argument('--log_every', type=int, default=128); ap.add_argument('--ck_every', type=int, default=1024)
    ap.add_argument('--learn', type=int, default=256)
    ap.add_argument('--log_niche', type=int, default=2); ap.add_argument('--parent_thr', type=int, default=56)
    ap.add_argument('--flush_every', type=int, default=64); ap.add_argument('--nolog', action='store_true')
    a = ap.parse_args()
    if a.side < 2: raise SystemExit('--side muss mindestens 2 sein')  # Korrektur 22.10.2026
    nb.set_num_threads(a.threads)
    ns = a.side * a.side; n = a.niches * ns; T = S.T; KIND = S.KIND
    json.dump(vars(a), open(os.path.join(a.out, 'params_mitschnitt.json'), 'w'), indent=1)
    cks = sorted(f for f in os.listdir(a.out) if re.fullmatch(r'ck_\d{9}\.npy', f))  # Korrektur 22.10.2026: Teildateien ausschliessen
    soup = np.load(os.path.join(a.out, cks[-1])); start = int(cks[-1][3:-4])
    prev = soup.copy(); prev[:, 0] ^= 1
    passed = np.zeros(n, np.bool_); births = np.zeros(n, np.int64)
    order = np.zeros(n, np.int64); used = np.zeros(n, np.bool_); pairs = np.zeros((n // 2, 2), np.int64)
    fullc = np.zeros(n, np.uint8); fullg = np.zeros(n, np.uint8)
    pheno = soup.copy(); pscore = np.zeros(n, np.int32); pmask = np.zeros(n, np.uint64)
    acc = np.zeros(n, np.int64); skp = np.zeros(n, np.int64); sbits = np.zeros(n, np.int32)
    thr = int(round((1 / 4096) * 2 ** 30)); cnp_thr = int(round(a.cnp * 2 ** 24))
    logp = os.path.join(a.out, 'task_log.csv')
    if not os.path.exists(logp):
        open(logp, 'w').write('epoch,niche,level,pass_frac,full_pheno_frac,full_geno_frac,births_per_tape,accepted,skipped,selfrep_frac,cross_frac,pair_frac,sec_per_epoch\n')
    lo, hi = a.log_niche * ns, (a.log_niche + 1) * ns
    ld = os.path.join(a.out, 'mitschnitt'); os.makedirs(ld, exist_ok=True)
    # Kennungen fuer alle Plaetze; Geburten gelten ab dem ersten Durchlauf
    ids = np.arange(n, dtype=np.int64); next_id = n
    birth_ep = np.full(n, start, np.int64)
    succ_done = np.zeros(n, np.bool_)
    # Startbestand der Nische protokollieren
    B = dict(id=[ids[lo:hi].copy()], slot=[np.arange(lo, hi)], ep=[np.full(ns, start)], parent=[np.full(ns, -1)],
             pslot=[np.full(ns, -1)], cause=[np.full(ns, 9, np.uint8)], role=[np.full(ns, 9, np.uint8)],
             sp_f=[np.zeros(ns, np.uint8)], sp_r=[np.zeros(ns, np.uint8)], so=[np.zeros(ns, np.uint8)],
             geno=[soup[lo:hi].copy()], pgeno=[np.zeros((ns, T), np.uint8)])
    E = dict(id=[], ep=[], cause=[]); L = dict(id=[], ep=[], age=[], pheno=[])
    P = dict(ep=[], a=[], b=[], ida=[], idb=[], ex=[], pa=[], capa=[], capb=[], cha=[], chb=[], bfa=[], bra=[], afb=[], arb=[])
    def flush(tag):
        if a.nolog: return
        for name, D in (('geburten', B), ('enden', E), ('lernerfolge', L), ('paare', P)):
            if D[next(iter(D))]:
                np.savez_compressed(os.path.join(ld, f'{name}_{tag:09d}.npz'), **{k: np.concatenate(v) if v[0].ndim else np.array(v) for k, v in D.items()})
            for v in D.values(): v.clear()
    t0 = time.time(); last = start
    for ep in range(start, a.epochs + 1):
        S.task_step_learn(soup, prev, pheno, pscore, pmask, passed, ns, a.seed, ep, a.steps, KIND, a.learn, True, births, acc, skp)
        if not a.nolog:
            cap = pscore[lo:hi] >= 128
            new = cap & ~succ_done[lo:hi]
            if new.any():
                sl = np.nonzero(new)[0] + lo
                L['id'].append(ids[sl].copy()); L['ep'].append(np.full(sl.size, ep)); L['age'].append(ep - birth_ep[sl])
                L['pheno'].append(pheno[sl].copy())
                succ_done[sl] = True
        if ep % a.log_every == 0:
            S.full_correct_arr(soup, ns, a.steps, KIND, fullg)
            S.full_correct_arr(pheno, ns, a.steps, KIND, fullc)
        m, cross = S.make_pairs(n, ns, a.side, cnp_thr, a.seed, ep, order, used, pairs)
        if not a.nolog: S0 = soup.copy()
        S.mutate(soup, a.seed, ep, thr)
        if not a.nolog: S1 = soup.copy()
        S.interact(soup, pairs, m, passed, sbits, a.seed, ep, KIND, a.p_succ, a.p_base, False)
        if not a.nolog:
            S2 = soup
            pr = pairs[:m]; pa_, pb_ = pr[:, 0], pr[:, 1]
            inv = ((pa_ >= lo) & (pa_ < hi)) | ((pb_ >= lo) & (pb_ < hi))
            ex = exec_flags(pairs, m, passed, a.seed, ep, a.p_succ, a.p_base)
            A_, B_ = pa_[inv], pb_[inv]
            ch_a = (S2[A_] != S1[A_]).any(1); ch_b = (S2[B_] != S1[B_]).any(1)
            bfa, bra = sims(S2[B_], S1[A_]); afb, arb = sims(S2[A_], S1[B_])
            for k_, v_ in (('ep', np.full(A_.size, ep, np.int32)), ('a', A_.astype(np.int32)), ('b', B_.astype(np.int32)),
                           ('ida', ids[A_].copy()), ('idb', ids[B_].copy()), ('ex', ex[inv]), ('pa', passed[A_].astype(np.uint8)),
                           ('capa', (pscore[A_] >= 128).astype(np.uint8)), ('capb', (pscore[B_] >= 128).astype(np.uint8)),
                           ('cha', ch_a.astype(np.uint8)), ('chb', ch_b.astype(np.uint8)), ('bfa', bfa), ('bra', bra), ('afb', afb), ('arb', arb)):
                P[k_].append(v_)
            # Geburten in allen Nischen fuer die Kennungen, Einzelheiten nur in der protokollierten Nische
            chg = np.nonzero((S2 != S0).any(1))[0]
            if chg.size:
                partner = np.full(n, -1, np.int64); role = np.full(n, 9, np.uint8)
                exm = ex.astype(bool)
                partner[pa_[exm]] = pb_[exm]; role[pa_[exm]] = 0
                partner[pb_[exm]] = pa_[exm]; role[pb_[exm]] = 1
                mut = (S1[chg] != S0[chg]).any(1); inter = (S2[chg] != S1[chg]).any(1)
                cause = np.where(inter & mut, 2, np.where(inter, 1, 0)).astype(np.uint8)
                pt = partner[chg]
                has = inter & (pt >= 0)
                sp_f = np.zeros(chg.size, np.uint8); sp_r = np.zeros(chg.size, np.uint8)
                if has.any():
                    f_, r_ = sims(S2[chg[has]], S1[pt[has]]); sp_f[has] = f_; sp_r[has] = r_
                so = (S2[chg] == S0[chg]).sum(1).astype(np.uint8)
                spm = np.maximum(sp_f, sp_r)
                par = np.where(has & (spm >= a.parent_thr) & (spm >= so), ids[np.maximum(pt, 0)],
                               np.where(so >= a.parent_thr, ids[chg], -1))
                pslot = np.where(has & (spm >= a.parent_thr) & (spm >= so), pt, np.where(so >= a.parent_thr, chg, -1))
                inn = (chg >= lo) & (chg < hi)
                if inn.any():
                    old_ids = ids[chg[inn]]
                    E['id'].append(old_ids.copy()); E['ep'].append(np.full(old_ids.size, ep)); E['cause'].append(cause[inn])
                newids = np.arange(next_id, next_id + chg.size, dtype=np.int64); next_id += chg.size
                if inn.any():
                    c2 = chg[inn]
                    pg = np.zeros((c2.size, T), np.uint8); hp = has[inn]
                    pg[hp] = S1[pt[inn][hp]]
                    for k_, v_ in (('id', newids[inn]), ('slot', c2), ('ep', np.full(c2.size, ep)), ('parent', par[inn]), ('pslot', pslot[inn]),
                                   ('cause', cause[inn]), ('role', role[chg][inn]), ('sp_f', sp_f[inn]), ('sp_r', sp_r[inn]), ('so', so[inn]),
                                   ('geno', S2[c2].copy()), ('pgeno', pg)):
                        B[k_].append(v_)
                ids[chg] = newids; birth_ep[chg] = ep + 1; succ_done[chg] = False
            if (ep - start + 1) % a.flush_every == 0: flush(ep)
        if ep % a.log_every == 0:
            dt = (time.time() - t0) / max(ep - last, 1); t0 = time.time(); last = ep
            pf = passed.reshape(a.niches, ns).mean(1); ff = fullc.reshape(a.niches, ns).mean(1)
            bt = births.reshape(a.niches, ns).sum(1) / (ns * a.log_every); births[:] = 0
            gf = fullg.reshape(a.niches, ns).mean(1)
            ac = acc.reshape(a.niches, ns).sum(1); sk = skp.reshape(a.niches, ns).sum(1); acc[:] = 0; skp[:] = 0
            sr = np.full(a.niches, -1.0)
            with open(logp, 'a') as f:
                for nn in range(a.niches):
                    f.write(f'{ep},{nn},{nn % 8},{pf[nn]:.5f},{ff[nn]:.5f},{gf[nn]:.5f},{bt[nn]:.4f},{ac[nn]},{sk[nn]},{sr[nn]:.4f},{cross / max(m, 1):.4f},{2 * m / n:.4f},{dt:.4f}\n')
        if ep > start and ep % a.ck_every == 0:
            np.save(os.path.join(a.out, f'ck_{ep:09d}.npy.tmp.npy'), soup)
            os.replace(os.path.join(a.out, f'ck_{ep:09d}.npy.tmp.npy'), os.path.join(a.out, f'ck_{ep:09d}.npy'))
    if not a.nolog:
        flush(a.epochs)
        alive = np.arange(lo, hi)
        # Korrektur 22.10.2026 nach externer Pruefung: Baender, die nach dem letzten Pruefschritt geboren wurden, tragen sonst cap und pheno des Vorgaengers
        akt = ~(soup[alive] != prev[alive]).any(1)
        capv = np.where(akt, (pscore[alive] >= 128).astype(np.uint8), np.uint8(255))
        phv = np.where(akt[:, None], pheno[alive], soup[alive])
        np.savez_compressed(os.path.join(ld, 'lebend_am_ende.npz'), id=ids[alive], slot=alive, birth_ep=birth_ep[alive],
                            cap=capv, geno=soup[alive], pheno=phv, zustand_aktuell=akt)
    np.save(os.path.join(a.out, 'pheno_ende.npy'), pheno)
    open(os.path.join(a.out, 'DONE'), 'w').write(str(a.epochs))

if __name__ == '__main__':
    main()
