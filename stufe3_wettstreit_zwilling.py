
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
pV = np.frombuffer(bytes.fromhex(aus["voll_hex"]), np.uint8).copy(); pN = pV.copy(); pN[14] = 0xbc
def zw(p): q = p.copy(); q[10:54] = p[10:54][::-1]; return q
X = np.ascontiguousarray(np.array([pV, pN, zw(pV), zw(pN)]))
R = np.zeros((4, 16), np.uint8); richtig(X, R)
KO = np.zeros((4, 9), np.int64); kop(X, np.array([4242, 1, 2, 3, 4, 5, 6, 7, 8], np.int64), KO)
for nm, r, ko in zip(["V", "N", "ZV", "ZN"], R, KO): print(nm, "k", int(r.sum()), "falsch", [int(i) for i in np.where(r == 0)[0]], "selfrep", ko.tolist())
