import sys, os, json, time, numpy as np, numba as nb
from numba import njit, prange
B = sys.argv[1]; sys.path.insert(0, B)
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; STEPS = 4096; SK = 4242
O = os.path.join(B, "nachmessung_out"); os.makedirs(O, exist_ok=True); nb.set_num_threads(int(sys.argv[2])); t0 = time.time()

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
def suche(geno, F, FL, dsub, ddup, nval, best):
    m = geno.shape[0]; nf = F.shape[0]
    for i in prange(m):
        buf = np.zeros(N2, np.uint8); t = np.empty(T, np.uint8)
        bs = 999; bd = 999; nv = 0
        for f in range(nf):
            L = FL[f]
            for k in range(T - L + 1):
                for j in range(T): t[j] = geno[i, j]
                for j in range(L): t[k + j] = F[f, j]
                h = 0
                for j in range(L):
                    if geno[i, k + j] != F[f, j]: h += 1
                if h == 0: continue
                if not full16(t, 2, buf): continue
                if selfrep1(t, SK, 0) < 5: continue
                nv += 1
                if h < bs:
                    bs = h
                    for j in range(T): best[i, j] = t[j]
                for s in range(T - L + 1):
                    if s == k: continue
                    hd = 1
                    for j in range(L):
                        if geno[i, s + j] != F[f, j]: hd += 1
                    if hd < bd: bd = hd
        dsub[i] = bs; ddup[i] = bd; nval[i] = nv

@njit(cache=True)
def teilmengen(g, t, pos, ok, bits):
    d = pos.shape[0]; buf = np.zeros(N2, np.uint8); q = np.empty(T, np.uint8)
    for msk in range(1 << d):
        for j in range(T): q[j] = g[j]
        for b in range(d):
            if (msk >> b) & 1: q[pos[b]] = t[pos[b]]
        ok[msk] = selfrep1(q, SK, 0) >= 5
        b_, mk, c = S.score_bits16(q, 2, STEPS, K, buf, 0, False); bits[msk] = b_


@njit(parallel=True, cache=True)
def messen(G, Tg, P, PD, outs, bits):
    m = G.shape[0]
    for i in prange(m):
        buf = np.zeros(N2, np.uint8); q = np.empty(T, np.uint8); d = PD[i]
        for msk in range(1 << d):
            for j in range(T): q[j] = G[i, j]
            for b in range(d):
                if (msk >> b) & 1: q[P[i, b]] = Tg[i, P[i, b]]
            for x in range(16):
                o, mm, c = S.out_row(q, x, STEPS, K, buf, False); outs[i, msk, x] = o
            b_, mk, c = S.score_bits16(q, 2, STEPS, K, buf, 0, False); bits[i, msk] = b_

z = np.load(os.path.join(B, "distanz.npz")); ds = z["dsub"]; val = ds < 999
G = np.ascontiguousarray(z["G"][val]); Tg = np.ascontiguousarray(z["best"][val]); m = len(G)
P = np.zeros((m, 12), np.int64); PD = np.zeros(m, np.int64)
for i in range(m):
    p = np.where(G[i] != Tg[i])[0]; PD[i] = len(p); P[i, :len(p)] = p
outs = np.zeros((m, 512, 16), np.uint8); bits = np.zeros((m, 512), np.int64)
messen(G, Tg, P, PD, outs, bits)
np.savez_compressed(os.path.join(O, "nachmessung.npz"), PD=PD, outs=outs, bits=bits)
json.dump(dict(sek=round(time.time() - t0, 1), m=m), open(os.path.join(O, "status.json"), "w"))
open(os.path.join(O, "ALLES_FERTIG"), "w").write("ok")
