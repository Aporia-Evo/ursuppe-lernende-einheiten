
import sys, os, json, numpy as np, numba as nb
from numba import njit, prange
from math import comb
D = sys.argv[1]; L = os.path.join(D, "stufe3_beinahe_lauf"); sys.path.insert(0, D)
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; STEPS = 4096; LEVEL = 9
@njit(cache=True)
def selfrep1(prog, seed, i):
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
@njit(parallel=True, cache=True)
def richtig(U, out):
    for q in prange(U.shape[0]):
        buf = np.zeros(N2, np.uint8)
        for x in range(16):
            o, m, c = S.out_row(U[q], x, STEPS, K, buf, False)
            out[q, x] = 1 if o == (S.target(LEVEL, x) & 255) else 0
@njit(parallel=True, cache=True)
def kop(U, seeds, out):
    for q in prange(U.shape[0]):
        for s in range(seeds.shape[0]): out[q, s] = selfrep1(U[q], seeds[s], 0)

aus = json.load(open(os.path.join(L, "beinahe_auswahl.json")))
pV = np.frombuffer(bytes.fromhex(aus["voll_hex"]), np.uint8).copy(); pB = np.frombuffer(bytes.fromhex(aus["beinahe_hex"]), np.uint8).copy()
pN = pV.copy(); pN[14] = 0xbc
res = {}
for name, p0 in [("V", pV), ("N", pN), ("B", pB)]:
    X = []; meta = []
    for s in range(64):
        for v in range(256):
            if v == p0[s]: continue
            q = p0.copy(); q[s] = v; X.append(q); meta.append((s, v))
    X = np.ascontiguousarray(np.array(X)); meta = np.array(meta)
    R = np.zeros((len(X), 16), np.uint8); richtig(X, R); k = R.sum(1)
    KO = np.zeros((len(X), 1), np.int64); kop(X, np.array([4242], np.int64), KO); sr = KO[:, 0]
    voll = (k == 16) & (sr >= 5); null = (k == 15) & (R[:, 0] == 0) & (sr >= 5); sonst = ~(voll | null)
    st14 = meta[:, 0] == 14
    rate = lambda m: float(m.sum()) / (4096 * 256)
    res[name] = dict(n=int(len(X)), kop_voll=int(voll.sum()), kop_null=int(null.sum()), sonst=int(sonst.sum()),
        voll_nicht_kop=int(((k == 16) & (sr < 5)).sum()), null_nicht_kop=int(((k == 15) & (R[:, 0] == 0) & (sr < 5)).sum()),
        s14_kop_voll=int((voll & st14).sum()), s14_kop_null=int((null & st14).sum()), s14_sonst=int((sonst & st14).sum()),
        rate_zu_kop_voll=rate(voll), rate_zu_kop_null=rate(null), rate_zu_sonst=rate(sonst),
        stellen_zu_voll=sorted(set(int(x) for x in meta[voll, 0])), stellen_zu_null_anzahl={int(s): int(((meta[:, 0] == s) & null).sum()) for s in range(64) if ((meta[:, 0] == s) & null).any()},
        voll_varianten=[[int(a), int(b)] for a, b in meta[voll]][:50] if name != "V" else None)
    print(name, {k_: v_ for k_, v_ in res[name].items() if k_ not in ("stellen_zu_null_anzahl", "voll_varianten")}, flush=True)
json.dump(res, open(os.path.join(L, "wettstreit_c.json"), "w"), indent=1)
