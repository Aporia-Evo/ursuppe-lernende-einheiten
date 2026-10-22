import sys, os, json, time, numpy as np, numba as nb
from numba import njit, prange
B = sys.argv[1]; sys.path.insert(0, B)
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; STEPS = 4096; SK = 4242
O = os.path.join(B, "tritt_out"); os.makedirs(O, exist_ok=True); nb.set_num_threads(int(sys.argv[2])); t0 = time.time()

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


LV = np.array([0, 1, 2, 8, 9, 11], np.int64)

@njit(parallel=True, cache=True)
def zensus(G, Tg, P, PD, okc, tm):
    m = G.shape[0]
    for i in prange(m):
        buf = np.zeros(N2, np.uint8); q = np.empty(T, np.uint8); d = PD[i]
        for msk in range(1 << d):
            for j in range(T): q[j] = G[i, j]
            for b in range(d):
                if (msk >> b) & 1: q[P[i, b]] = Tg[i, P[i, b]]
            okc[i, msk] = selfrep1(q, SK, 0) >= 5
            v = 0
            for a in range(LV.shape[0]):
                if full16(q, LV[a], buf): v |= (1 << a)
            tm[i, msk] = v

@njit(parallel=True, cache=True)
def kop(arr, out):
    for i in prange(arr.shape[0]): out[i] = selfrep1(arr[i], SK, 0)

@njit(parallel=True, cache=True)
def loest(arr, level, out):
    for i in prange(arr.shape[0]):
        buf = np.zeros(N2, np.uint8); out[i] = full16(arr[i], level, buf)

z = np.load(os.path.join(B, "distanz.npz")); ds = z["dsub"]; val = ds < 999
G = np.ascontiguousarray(z["G"][val]); Tg = np.ascontiguousarray(z["best"][val]); m = len(G)
P = np.zeros((m, 12), np.int64); PD = np.zeros(m, np.int64)
for i in range(m):
    p = np.where(G[i] != Tg[i])[0]; PD[i] = len(p); P[i, :len(p)] = p
assert PD.max() <= 9
okc = np.zeros((m, 512), np.bool_); tm = np.zeros((m, 512), np.int64)
zensus(G, Tg, P, PD, okc, tm); ta = time.time() - t0
# Teil B
soup = np.load(os.path.join(B, "ck_AF_768.npy")); ns = 128 * 128
X = np.ascontiguousarray(soup[0:ns]); lx = np.zeros(ns, np.bool_); loest(X, 0, lx)
kx = np.zeros(ns, np.int64); kop(X, kx); idx = np.where(lx & (kx >= 5))[0]
nB = int(min(512, len(idx))); sel = np.sort(np.random.default_rng(12).choice(idx, nB, replace=False)) if nB else np.zeros(0, np.int64)
GB = np.ascontiguousarray(X[sel])
forms = json.load(open(os.path.join(B, "formen.json"))); FL = np.array([len(f) for f in forms], np.int64)
F = np.zeros((len(forms), FL.max()), np.uint8)
for a, f in enumerate(forms): F[a, :len(f)] = np.frombuffer(f.encode(), np.uint8)
dsB = np.zeros(nB, np.int64); ddB = np.zeros(nB, np.int64); nvB = np.zeros(nB, np.int64); bestB = np.zeros_like(GB)
if nB: suche(GB, F, FL, dsB, ddB, nvB, bestB)
np.savez_compressed(os.path.join(O, "tritt.npz"), PD=PD, okc=okc, tm=tm, nx_loeser=int(lx.sum()), nx_loeser_kopier=int(len(idx)), selB=sel, dsB=dsB, ddB=ddB, nvB=nvB, GB=GB, bestB=bestB)
json.dump(dict(sek_A=round(ta, 1), sek=round(time.time() - t0, 1), mA=m, nB=nB, x_loeser=int(lx.sum()), x_loeser_kopier=int(len(idx))), open(os.path.join(O, "status.json"), "w"))
open(os.path.join(O, "ALLES_FERTIG"), "w").write("ok")
