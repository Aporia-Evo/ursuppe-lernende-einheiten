import sys, os, json, time, numpy as np, numba as nb
from numba import njit, prange
B = sys.argv[1]; sys.path.insert(0, B)
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; STEPS = 4096; SK = 4242
O = os.path.join(B, "distanz_out"); os.makedirs(O, exist_ok=True); nb.set_num_threads(int(sys.argv[2])); t0 = time.time()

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

soup = np.load(os.path.join(B, "ck_AF_768.npy")); ns = 128 * 128
geno = np.ascontiguousarray(soup[2 * ns:3 * ns])
kg = np.zeros(ns, np.int64)
@njit(parallel=True, cache=True)
def kop(arr, out):
    for i in prange(arr.shape[0]): out[i] = selfrep1(arr[i], SK, 0)
kop(geno, kg); idx = np.where(kg >= 5)[0]
sel = np.sort(np.random.default_rng(11).choice(idx, 512, replace=False)); G = np.ascontiguousarray(geno[sel])
forms = json.load(open(os.path.join(B, "formen.json"))); FL = np.array([len(f) for f in forms], np.int64)
F = np.zeros((len(forms), FL.max()), np.uint8)
for a, f in enumerate(forms): F[a, :len(f)] = np.frombuffer(f.encode(), np.uint8)
dsub = np.zeros(512, np.int64); ddup = np.zeros(512, np.int64); nval = np.zeros(512, np.int64); best = np.zeros_like(G)
suche(G, F, FL, dsub, ddup, nval, best)
t1 = time.time() - t0
gang = np.full(512, -1, np.int64)
for i in range(512):
    if dsub[i] > 6: continue
    pos = np.where(G[i] != best[i])[0].astype(np.int64); d = len(pos)
    ok = np.zeros(1 << d, np.bool_); bits = np.zeros(1 << d, np.int64); teilmengen(G[i], best[i], pos, ok, bits)
    r = np.zeros(1 << d, np.bool_); r[0] = ok[0]
    for msk in range(1, 1 << d):
        if not ok[msk]: continue
        for b in range(d):
            if (msk >> b) & 1:
                p_ = msk ^ (1 << b)
                if r[p_] and bits[msk] >= bits[p_]: r[msk] = True; break
    gang[i] = int(r[(1 << d) - 1])
np.savez_compressed(os.path.join(O, "distanz.npz"), sel=sel, dsub=dsub, ddup=ddup, nval=nval, best=best, gang=gang, G=G)
json.dump(dict(sek_suche=round(t1, 1), sek=round(time.time() - t0, 1), n=512), open(os.path.join(O, "status.json"), "w"))
open(os.path.join(O, "ALLES_FERTIG"), "w").write("ok")
