import sys, os, json, time, itertools, numpy as np, numba as nb
from numba import njit, prange
B = sys.argv[1]; sys.path.insert(0, B)
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; STEPS = 4096; SEED_K = 4242
O = os.path.join(B, "vertraeglich_out" if len(sys.argv) <= 3 else "vertraeglich_rauch"); os.makedirs(O, exist_ok=True)
nb.set_num_threads(int(sys.argv[2])); st = {}; t0 = time.time()
def stat(k, v):
    st[k] = v; st["sek"] = round(time.time() - t0, 1); json.dump(st, open(os.path.join(O, "status.json"), "w"), indent=1)

@njit(cache=True)
def selfrep1(prog, seed, i):
    # serielle Kopie von soup3.selfrep fuer ein Programm
    tapes = np.zeros((13, N2), np.uint8); noise = np.empty(T, np.uint8)
    ls = S.smix(np.uint64(seed) * np.uint64(1000003) + np.uint64(i))
    for it in range(13):
        for j in range(T): noise[j] = np.uint8(S.smix(ls ^ S.smix(np.uint64((it + 1) * T + j))) & np.uint64(255))
        for j in range(T):
            tapes[it, j] = prog[j]; tapes[it, T + j] = noise[j]
        S.evaluate(tapes[it], 8192, K)
        for g in range(4):
            for j in range(T):
                tapes[it, j] = tapes[it, T + j]; tapes[it, T + j] = noise[j]
            S.evaluate(tapes[it], 8192, K)
    res0 = 0; res1 = 0
    for j in range(N2):
        for a in range(13):
            if j < T and tapes[a, j] != prog[j]: continue
            c = 1
            for b in range(a + 1, 13):
                if tapes[a, j] == tapes[b, j]: c += 1
            if c > 3:
                if j < T: res0 += 1
                else: res1 += 1
                break
    return min(res0, res1)

@njit(cache=True)
def full16(prog, level, buf):
    for x in range(16):
        o, m, c = S.out_row(prog, x, STEPS, K, buf, False)
        if o != (S.target(level, x) & 255): return False
    return True

@njit(parallel=True, cache=True)
def teil1(progs, ok2x, kop):
    for i in prange(progs.shape[0]):
        buf = np.zeros(N2, np.uint8)
        ok2x[i] = full16(progs[i], 2, buf)
        kop[i] = selfrep1(progs[i], SEED_K, 0) if ok2x[i] else -1

@njit(parallel=True, cache=True)
def kopiere_alle(progs, out):
    for i in prange(progs.shape[0]): out[i] = selfrep1(progs[i], SEED_K, 0)

@njit(parallel=True, cache=True)
def leben(progs, Bud, seed, schutz, tsucc, endp, nacc, nveto):
    m = progs.shape[0]
    for i in prange(m):
        buf = np.zeros(N2, np.uint8); cand = np.empty(T, np.uint8); ph = np.empty(T, np.uint8)
        for j in range(T): ph[j] = progs[i, j]
        ps, mk, c = S.score_bits16(ph, 2, STEPS, K, buf, 0, False)
        tsucc[i] = -1; r = S.h3(seed, 1, i); na = 0; nv = 0
        for t in range(Bud):
            if ps >= 128: break
            r = S.smix(r)
            p = np.int64(r % np.uint64(T)); v = np.uint8((r >> np.uint64(8)) & np.uint64(255))
            for j in range(T): cand[j] = ph[j]
            cand[p] = v
            b, mk, c = S.score_bits16(cand, 2, STEPS, K, buf, ps, False)
            if b >= ps:
                if schutz and selfrep1(cand, SEED_K, 0) < 5:
                    nv += 1; continue
                for j in range(T): ph[j] = cand[j]
                ps = b; na += 1
                if ps >= 128: tsucc[i] = t + 1
        nacc[i] = na; nveto[i] = nv
        for j in range(T): endp[i, j] = ph[j]

# Pruefung selfrep1 gegen soup3.selfrep
soup = np.load(os.path.join(B, "ck_AF_768.npy")); ns = 128 * 128
geno = np.ascontiguousarray(soup[2 * ns:3 * ns])
probe = np.ascontiguousarray(geno[:64]); o1 = np.zeros(64, np.int64)
S.selfrep(np.ascontiguousarray(np.repeat(probe[:1], 1, 0)), np.zeros(1, np.int64), SEED_K, K, o1[:1])
ref = np.zeros(64, np.int64)
for q in range(64):
    tmp = np.zeros(1, np.int64); S.selfrep(np.ascontiguousarray(probe[q:q + 1]), np.zeros(1, np.int64), SEED_K, K, tmp); ref[q] = tmp[0]
mine = np.zeros(64, np.int64); kopiere_alle(probe, mine)
stat("selfrep1_gleich", bool((ref == mine).all()))
# Teil 1
S0 = np.full(T, ord('a'), np.uint8); S0[:6] = np.frombuffer(b'{[.>{]', np.uint8); S0[-6:] = np.frombuffer(b']{>.[{', np.uint8)
stat("S0_kopiert", int(selfrep1(S0, SEED_K, 0)))
Ps = [""] + list("<>{}") + ["".join(x) for x in itertools.product("<>{}", repeat=2)]
Cs = ["[->++<]", "[>++<-]"]; Qs = [""] + list("<>{}")
progs = []; meta = []
for P in Ps:
    for C in Cs:
        for Q in Qs:
            mod = (P + C + Q).encode()
            for k in range(6, 58 - len(mod) + 1):
                x = S0.copy(); x[k:k + len(mod)] = np.frombuffer(mod, np.uint8); progs.append(x); meta.append((P, C, Q, k))
progs = np.ascontiguousarray(np.array(progs)); ok2x = np.zeros(len(progs), np.bool_); kop = np.zeros(len(progs), np.int64)
teil1(progs, ok2x, kop)
both = ok2x & (kop >= 5)
stat("teil1", dict(programme=int(len(progs)), loesen_2x=int(ok2x.sum()), loesen_und_kopieren=int(both.sum()),
     beispiele_2x=[meta[i] for i in np.where(ok2x)[0][:10]], beispiele_beides=[meta[i] for i in np.where(both)[0][:10]],
     kopierwerte_2x=np.bincount(np.clip(kop[ok2x], 0, 64), minlength=65).tolist() if ok2x.any() else []))
np.savez_compressed(os.path.join(O, "teil1.npz"), ok2x=ok2x, kop=kop, progs=progs[ok2x])
# Teil 2
kg = np.zeros(ns, np.int64); kopiere_alle(geno, kg); start = np.ascontiguousarray(geno[kg >= 5])
stat("teil2_start", dict(kopierer=int(len(start)), von=ns))
SEED2 = 9101
if len(sys.argv) > 3:
    start = np.ascontiguousarray(start[:int(sys.argv[3])]); SEED2 = 1  # Rauchtest mit anderem Seed, nicht Teil der Daten
for nm, sch in [("A", False), ("AK", True)]:
    ts = np.zeros(len(start), np.int64); ep = np.zeros_like(start); na = np.zeros(len(start), np.int64); nv = np.zeros(len(start), np.int64)
    a = time.time(); leben(start, 4096, SEED2, sch, ts, ep, na, nv)
    ok = ts >= 0; buf = np.zeros(N2, np.uint8)
    fin = ep[ok]; kv = np.zeros(len(fin), np.int64); kopiere_alle(np.ascontiguousarray(fin), kv)
    kr = np.zeros(len(fin), np.int64); kopiere_alle(np.ascontiguousarray(fin[:, ::-1]), kr)
    chk = [bool(full16(f, 2, buf)) for f in fin]
    stat(nm, dict(erfolge_4096=int(ok.sum()), erfolge_1024=int(((ts >= 0) & (ts <= 1024)).sum()), sek=round(time.time() - a, 1),
         kopieren_vor=int((kv >= 5).sum()), kopieren_rueck=int((kr >= 5).sum()), nachpruefung_2x=int(sum(chk)),
         annahmen_mittel=float(na.mean()), veto_mittel=float(nv.mean()),
         gerueste=["".join(chr(b) for b in f if chr(b) in "[]+-.,<>{}") for f in fin[:20]], kopierwerte=kv.tolist()[:50]))
    np.savez_compressed(os.path.join(O, f"teil2_{nm}.npz"), tsucc=ts, endp_ok=fin, kopie_vor=kv, kopie_rueck=kr, nacc=na, nveto=nv)
open(os.path.join(O, "ALLES_FERTIG"), "w").write(str(round(time.time() - t0)))
