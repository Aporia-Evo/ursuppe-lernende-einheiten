import sys, os, json, glob, numpy as np
from math import comb
from numba import njit, prange
# Nachauswertung stufe3_nische3, post hoc (siehe stufe3_nische3_NACHTRAG.md)
B = sys.argv[1]; L3 = sys.argv[2]; sys.path.insert(0, B)
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; SK = 4242; STEPS = 4096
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

@njit(cache=True)
def full16(prog, level, buf):
    for x in range(16):
        o, m, c = S.out_row(prog, x, STEPS, K, buf, False)
        if o != (S.target(level, x) & 255): return False
    return True



@njit(parallel=True, cache=True)
def richtig(A, level, out):
    for i in prange(A.shape[0]):
        buf = np.zeros(N2, np.uint8); k = 0
        for x in range(16):
            o, m, c = S.out_row(A[i], x, STEPS, K, buf, False)
            if o == (S.target(level, x) & 255): k += 1
        out[i] = k


E = {}
for f in sorted(glob.glob(os.path.join(L3, "arme", "K*.json"))):
    n = os.path.basename(f)[:-5]; r = json.load(open(f))["reihe"]; z = np.load(os.path.join(L3, "arme", n + ".npz"))
    res = {}
    for ep in (256, 512, 768, 1024):
        A = np.ascontiguousarray(z[f"n4_{ep}"]); k9 = np.zeros(len(A), np.int64); richtig(A, 9, k9); idx = np.where(k9 == 16)[0]
        sr = [int(selfrep1(A[i], SK, 0)) for i in idx]
        u, cnt = np.unique(A[idx][:, :25], axis=0, return_counts=True) if len(idx) else (np.zeros((0, 25), np.uint8), np.zeros(0, int))
        o = np.argsort(-cnt)[:3]
        res[ep] = dict(n=int(len(idx)), kopiert=int(sum(s >= 5 for s in sr)), verschieden=int(len(np.unique(A[idx], axis=0))) if len(idx) else 0,
                       haeufigste_anfaenge=[[bytes(u[i]).decode("latin1"), int(cnt[i])] for i in o])
    reihe = [[x["epochen"], x["g_eigen"][4]] for x in r]
    E[n] = dict(schnapp=res, g2x1_512=next(v for e_, v in reihe if e_ == 512), g2x1_1024=reihe[-1][1], g2x1_mittel_768_1024=round(float(np.mean([v for e_, v in reihe if e_ >= 768])), 1),
                g2x1_mittel_512_640=round(float(np.mean([v for e_, v in reihe if 512 <= e_ < 640])), 1))
json.dump(E, open(os.path.join(L3, "stufe3_nische3_nach2.json"), "w"), indent=1, ensure_ascii=False)
