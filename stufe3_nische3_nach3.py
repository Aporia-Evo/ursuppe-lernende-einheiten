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


kand = np.load(os.path.join(L3, "..", "stufe3_einpflanzen_lauf", "kandidaten.npz"))["kand"][0]
E = {}
for f in sorted(glob.glob(os.path.join(L3, "arme", "K*.json"))):
    n = os.path.basename(f)[:-5]; z = np.load(os.path.join(L3, "arme", n + ".npz"))
    A = np.ascontiguousarray(z["n4_1024"]); k9 = np.zeros(len(A), np.int64); richtig(A, 9, k9); idx = np.where(k9 == 16)[0]
    ok = np.array([i for i in idx if selfrep1(A[i], SK, 0) >= 5], np.int64)
    if len(ok) == 0: E[n] = dict(kopierend=0); continue
    C = A[ok]; u, cnt = np.unique(C, axis=0, return_counts=True); top = u[np.argmax(cnt)]
    sk = np.unique(K.astype(np.int64)[C], axis=0, return_counts=True)
    E[n] = dict(kopierend=int(len(ok)), verschiedene_genome=int(len(u)), verschiedene_skelette=int(len(sk[0])), skelett_haeufigkeiten=sorted(sk[1].tolist(), reverse=True),
                haeufigstes=bytes(top).decode("latin1"), haeufigstes_anzahl=int(cnt.max()),
                abweichung_von_k0=[[int(p), chr(kand[p]), chr(top[p])] for p in np.where(top != kand)[0] if K[kand[p]] != K[top[p]]])
json.dump(E, open(os.path.join(L3, "stufe3_nische3_nach3.json"), "w"), indent=1, ensure_ascii=False)
