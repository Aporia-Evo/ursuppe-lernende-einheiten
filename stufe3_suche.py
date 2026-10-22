import sys, os, json, time, numpy as np, numba as nb
from numba import njit, prange
B = sys.argv[1]; sys.path.insert(0, B)
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; STEPS = 4096; SK = 4242
O = os.path.join(B, "suche_out"); os.makedirs(O, exist_ok=True); nb.set_num_threads(int(sys.argv[2])); t0 = time.time()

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
def leben(progs, Bud, seed, strikt, tsucc, endp, endb, startb, nacc, nveto):
    m = progs.shape[0]
    for i in prange(m):
        buf = np.zeros(N2, np.uint8); cand = np.empty(T, np.uint8); ph = np.empty(T, np.uint8)
        for j in range(T): ph[j] = progs[i, j]
        ps, mk, c = S.score_bits16(ph, 2, STEPS, K, buf, 0, False); startb[i] = ps
        tsucc[i] = -1; r = S.h3(seed, 1, i); na = 0; nv = 0
        for t in range(Bud):
            if ps >= 128: break
            r = S.smix(r)
            p = np.int64(r % np.uint64(T)); v = np.uint8((r >> np.uint64(8)) & np.uint64(255))
            for j in range(T): cand[j] = ph[j]
            cand[p] = v
            need = ps + 1 if strikt else ps
            b, mk, c = S.score_bits16(cand, 2, STEPS, K, buf, need, False)
            if b >= need:
                if selfrep1(cand, SK, 0) < 5:
                    nv += 1; continue
                for j in range(T): ph[j] = cand[j]
                ps = b; na += 1
                if ps >= 128: tsucc[i] = t + 1
        nacc[i] = na; nveto[i] = nv; endb[i] = ps
        for j in range(T): endp[i, j] = ph[j]

@njit(parallel=True, cache=True)
def kop(arr, out):
    for i in prange(arr.shape[0]): out[i] = selfrep1(arr[i], SK, 0)

z = np.load(os.path.join(B, "distanz.npz")); val = z["dsub"] < 999
G = np.ascontiguousarray(np.repeat(z["G"][val], 4, axis=0)); m = len(G)
st = {}
for nm, sk in [("A", False), ("B", True)]:
    ts = np.zeros(m, np.int64); ep = np.zeros_like(G); eb = np.zeros(m, np.int64); sb = np.zeros(m, np.int64); na = np.zeros(m, np.int64); nv = np.zeros(m, np.int64)
    a = time.time(); leben(G, 16384, 9201, sk, ts, ep, eb, sb, na, nv)
    ok = ts >= 0; fin = np.ascontiguousarray(ep[ok]); kv = np.zeros(len(fin), np.int64); kr = np.zeros(len(fin), np.int64)
    if len(fin): kop(fin, kv); kop(np.ascontiguousarray(fin[:, ::-1]), kr)
    buf = np.zeros(N2, np.uint8); chk = np.array([full16(f, 2, buf) for f in fin], bool)
    np.savez_compressed(os.path.join(O, f"suche_{nm}.npz"), tsucc=ts, endb=eb, startb=sb, nacc=na, nveto=nv, endp_ok=fin, kopie_vor=kv, kopie_rueck=kr, check2x=chk)
    st[nm] = dict(sek=round(time.time() - a, 1), erfolge_16384=int(ok.sum()))
    json.dump(st, open(os.path.join(O, "status.json"), "w"))
open(os.path.join(O, "ALLES_FERTIG"), "w").write("ok")
