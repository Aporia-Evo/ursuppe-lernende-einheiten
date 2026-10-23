import sys, os, json, time, numpy as np, numba as nb
from numba import njit, prange
B = sys.argv[1]; sys.path.insert(0, B)
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; STEPS = 4096; SK = 4242
O = os.path.join(B, "zweig_out"); os.makedirs(O, exist_ok=True); nb.set_num_threads(int(sys.argv[2])); t0 = time.time()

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
def ziele(P, F, FL, of, ok_, dmin, nval, ndist, nmin, bf, bk, horig, gorig, outs, cop):
    m = P.shape[0]; nf = F.shape[0]
    for i in prange(m):
        buf = np.zeros(N2, np.uint8); t = np.empty(T, np.uint8); hs = np.empty(nf * T, np.uint64); hh = np.empty(nf * T, np.int64)
        bs = 999; nv = 0; xf = -1; xk = -1; ho = -1; go = 0
        for f in range(nf):
            L = FL[f]
            for k in range(T - L + 1):
                for j in range(T): t[j] = P[i, j]
                for j in range(L): t[k + j] = F[f, j]
                h = 0
                for j in range(L):
                    if P[i, k + j] != F[f, j]: h += 1
                if f == of[i] and k == ok_[i]: ho = h
                if h == 0: continue
                if not full16(t, 2, buf): continue
                if selfrep1(t, SK, 0) < 5: continue
                if f == of[i] and k == ok_[i]: go = 1
                z = np.uint64(1469598103934665603)
                for j in range(T): z = (z ^ np.uint64(t[j])) * np.uint64(1099511628211)
                hs[nv] = z; hh[nv] = h; nv += 1
                if h < bs: bs = h; xf = f; xk = k
        dmin[i] = bs; nval[i] = nv; bf[i] = xf; bk[i] = xk; horig[i] = ho; gorig[i] = go
        nd = 0; nm = 0
        if nv > 0:
            u = np.sort(hs[:nv]); nd = 1
            for a in range(1, nv):
                if u[a] != u[a - 1]: nd += 1
            for a in range(nv):
                if hh[a] == bs: nm += 1
        ndist[i] = nd; nmin[i] = nm
        for x in range(16):
            oo, mm, cc = S.out_row(P[i], x, STEPS, K, buf, False); outs[i, x] = oo
        cop[i] = selfrep1(P[i], SK, 0)


@njit(cache=True)
def weiter(ph, ps, r, n, buf, cand):
    for t in range(n):
        if ps >= 128: break
        r = S.smix(r)
        p = np.int64(r % np.uint64(T)); v = np.uint8((r >> np.uint64(8)) & np.uint64(255))
        for j in range(T): cand[j] = ph[j]
        cand[p] = v
        b_, mk, c = S.score_bits16(cand, 2, STEPS, K, buf, ps, False)
        if b_ >= ps:
            if selfrep1(cand, SK, 0) < 5: continue
            for j in range(T): ph[j] = cand[j]
            ps = b_
    return ps, r

@njit(parallel=True, cache=True)
def zweig(progs, gi, PP, PD, Bud, seed, KD, Z, ZB, ex, ev, snapZ, nsnap):
    m = progs.shape[0]
    for i in prange(m):
        g = gi[i]; d = PD[g]
        buf = np.zeros(N2, np.uint8); cand = np.empty(T, np.uint8); ph = np.empty(T, np.uint8)
        x = np.empty(T, np.uint8); c2 = np.empty(T, np.uint8)
        onp = np.zeros(T, np.bool_)
        for b in range(d): onp[PP[g, b]] = True
        for j in range(T): ph[j] = progs[i, j]
        ps, mk, c = S.score_bits16(ph, 2, STEPS, K, buf, 0, False)
        r = S.h3(seed, 1, i); ns = 0
        for t in range(Bud):
            if t % 1024 == 0:
                for j in range(T): snapZ[i, t // 1024, j] = ph[j]
                ns = t // 1024 + 1
            if ex[i, 0] and ex[i, 1]: break
            if ps >= 128: break
            r = S.smix(r)
            p = np.int64(r % np.uint64(T)); v = np.uint8((r >> np.uint64(8)) & np.uint64(255))
            for j in range(T): cand[j] = ph[j]
            cand[p] = v
            b_, mk, c = S.score_bits16(cand, 2, STEPS, K, buf, ps, False)
            if b_ >= ps:
                if selfrep1(cand, SK, 0) < 5: continue
                e = -1
                if b_ > ps and not ex[i, 0]: e = 0
                elif b_ == ps and not ex[i, 1] and KD[ph[p]] != KD[v]: e = 1
                if e >= 0:
                    ex[i, e] = True
                    ev[i, e, 0] = t; ev[i, e, 1] = p; ev[i, e, 2] = ph[p]; ev[i, e, 3] = v; ev[i, e, 4] = b_ - ps; ev[i, e, 5] = 1 if onp[p] else 0
                    for j in range(T): Z[i, e, 0, j] = ph[j]; Z[i, e, 1, j] = cand[j]
                    ZB[i, e, 0] = ps; ZB[i, e, 1] = b_
                    # Zweig a: Änderung angenommen
                    for j in range(T): x[j] = cand[j]
                    pa, ra = weiter(x, b_, r, 1024, buf, c2)
                    for j in range(T): Z[i, e, 2, j] = x[j]
                    ZB[i, e, 2] = pa
                    pa, ra = weiter(x, pa, ra, 3072, buf, c2)
                    for j in range(T): Z[i, e, 4, j] = x[j]
                    ZB[i, e, 4] = pa
                    # Zweig r: Änderung verworfen, dieselbe weitere Vorschlagsfolge
                    for j in range(T): x[j] = ph[j]
                    pr_, rr = weiter(x, ps, r, 1024, buf, c2)
                    for j in range(T): Z[i, e, 3, j] = x[j]
                    ZB[i, e, 3] = pr_
                    pr_, rr = weiter(x, pr_, rr, 3072, buf, c2)
                    for j in range(T): Z[i, e, 5, j] = x[j]
                    ZB[i, e, 5] = pr_
                for j in range(T): ph[j] = cand[j]
                ps = b_
        nsnap[i] = ns


def st(msg, **kw):
    json.dump(dict(phase=msg, sek=round(time.time() - t0, 1), **kw), open(os.path.join(O, "status.json"), "w"))

z = np.load(os.path.join(B, "distanz.npz")); val = z["dsub"] < 999
G0 = z["G"][val]; Tg = z["best"][val]; ng = len(G0)
PP = np.zeros((ng, 12), np.int64); PD = np.zeros(ng, np.int64)
for g in range(ng):
    p = np.where(G0[g] != Tg[g])[0]; PD[g] = len(p); PP[g, :len(p)] = p
forms = json.load(open(os.path.join(B, "formen.json"))); FL = np.array([len(f) for f in forms], np.int64)
F = np.zeros((len(forms), FL.max()), np.uint8)
for a_, f_ in enumerate(forms): F[a_, :len(f_)] = np.frombuffer(f_.encode(), np.uint8)
KD = np.full(256, 11, np.int64)
for ch, k in zip("[]+-.,<>{}", range(10)): KD[ord(ch)] = k
KD[0] = 10
progs = np.ascontiguousarray(np.repeat(G0, 4, axis=0)); gi = np.repeat(np.arange(ng), 4).astype(np.int64); m = len(progs)
Z = np.zeros((m, 2, 6, T), np.uint8); ZB = np.zeros((m, 2, 6), np.int64); ex = np.zeros((m, 2), np.bool_); ev = np.full((m, 2, 6), -1, np.int64)
snapZ = np.zeros((m, 17, T), np.uint8); nsnap = np.zeros(m, np.int64)
st("zweige")
zweig(progs, gi, PP, PD, 16384, 9201, KD, Z, ZB, ex, ev, snapZ, nsnap)
np.savez_compressed(os.path.join(O, "zweig_teilA.npz"), Z=Z, ZB=ZB, ex=ex, ev=ev, snapZ=snapZ, nsnap=nsnap, gi=gi, PD=PD)
tA = round(time.time() - t0, 1)
Pall = np.ascontiguousarray(Z.reshape(m * 12, T)); M = len(Pall)
exa = np.repeat(ex.reshape(m * 2), 6)
idx = np.where(exa)[0]; Pv = np.ascontiguousarray(Pall[idx]); Mv = len(Pv)
R = {k: np.full(M, -1, np.int64) for k in ["dmin", "nval", "ndist", "nmin", "bf", "bk", "horig", "gorig", "cop"]}; outs = np.full((M, 16), -1, np.int64)
CH = 2048
for s0 in range(0, Mv, CH):
    s1 = min(Mv, s0 + CH); n_ = s1 - s0
    tmp = {k: np.zeros(n_, np.int64) for k in R}; to = np.zeros((n_, 16), np.int64); mo = np.full(n_, -1, np.int64)
    ziele(Pv[s0:s1], F, FL, mo, mo, tmp["dmin"], tmp["nval"], tmp["ndist"], tmp["nmin"], tmp["bf"], tmp["bk"], tmp["horig"], tmp["gorig"], to, tmp["cop"])
    for k in R: R[k][idx[s0:s1]] = tmp[k]
    outs[idx[s0:s1]] = to
    st("ziele", fertig=s1, von=Mv, sek_teilA=tA)
np.savez_compressed(os.path.join(O, "zweig.npz"), Z=Z, ZB=ZB, ex=ex, ev=ev, snapZ=snapZ, nsnap=nsnap, gi=gi, PD=PD, outs=outs.reshape(m, 2, 6, 16), **{"z_" + k: v.reshape(m, 2, 6) for k, v in R.items()})
st("fertig", sek_teilA=tA, m=m, e1=int(ex[:, 0].sum()), n1=int(ex[:, 1].sum()))
open(os.path.join(O, "ALLES_FERTIG"), "w").write("ok")
