import sys, os, json, glob, numpy as np
from math import comb
from numba import njit, prange
# stufe3_spiegel: Ausschaltversuche und Häufigkeit der umgedrehten Bausteinkopie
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


@njit(cache=True)
def ausgaben(p, out):
    buf = np.zeros(N2, np.uint8)
    for x in range(16):
        o, m, c = S.out_row(p, x, STEPS, K, buf, False); out[x] = o

def funktion(o):
    for lev, nm in ((0, "x"), (1, "x+1"), (2, "2x"), (8, "3x"), (9, "2x+1")):
        if all(o[x] == (S.target(lev, x) & 255) for x in range(16)): return nm
    return "andere"

N3 = json.load(open(os.path.join(L3, "stufe3_nische3_nach3.json"), encoding="utf-8"))
E = {"A": {}, "B": {}}
for n, v in N3.items():
    if v.get("kopierend", 0) == 0: continue
    p0 = np.frombuffer(v["haeufigstes"].encode("latin1"), np.uint8).copy()
    def mess(p):
        o = np.zeros(16, np.int64); ausgaben(p, o); return dict(ausgabe=o.tolist(), funktion=funktion(o), selfrep1=int(selfrep1(p, SK, 0)))
    res = {"original": mess(p0)}
    q = p0.copy(); q[6:14] = ord('a'); res["ohne_vorne_6_13"] = mess(q)
    q = p0.copy(); q[50:58] = ord('a'); res["ohne_hinten_50_57"] = mess(q)
    for pos in range(14, 50):
        if K[p0[pos]] <= 9:
            q = p0.copy(); q[pos] = ord('a'); res[f"ohne_{pos}_{chr(p0[pos])}"] = mess(q)
    E["A"][n] = dict(programm=v["haeufigstes"], varianten=res)
KL = K.astype(np.int64); patc = KL[np.frombuffer(b"]<++>-[<", np.uint8)]; pat = np.frombuffer(b"<++>-[<]", np.uint8)
for f in sorted(glob.glob(os.path.join(L3, "arme", "*.npz"))):
    n = os.path.basename(f)[:-4]; z = np.load(f); r = {}
    for nis in ("n3", "n4"):
        for ep in (256, 512, 768, 1024):
            A = z[f"{nis}_{ep}"]; w = np.lib.stride_tricks.sliding_window_view(A, 8, axis=1)
            r[f"{nis}_{ep}"] = [int((KL[A[:, 50:58]] == patc).all(1).sum()), int((w == pat).all(-1).any(-1).sum())]
    E["B"][n] = r
json.dump(E, open(os.path.join(B, "stufe3_spiegel_lauf", "stufe3_spiegel_ergebnis.json"), "w"), indent=1, ensure_ascii=False)
