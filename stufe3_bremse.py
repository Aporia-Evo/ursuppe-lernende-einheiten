import sys, os, json, time, numpy as np, numba as nb
from numba import njit, prange
B = sys.argv[1]; sys.path.insert(0, B)
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; STEPS = 4096; SK = 4242
O = os.path.join(B, "bremse_out"); os.makedirs(O, exist_ok=True); nb.set_num_threads(int(sys.argv[2])); t0 = time.time()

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
def spur(progs, gi, PP, PV, PD, Bud, seed, tsucc, endb, maxf, tmaxf, ninc, ndec, tnah, probe, endf, endo, snapf, snapo, snapP, snapB, nw, nwb, nwk, pneu, seed2, nimp, nneu, nmz, nwm):
    m = progs.shape[0]
    for i in prange(m):
        g = gi[i]; d = PD[g]
        buf = np.zeros(N2, np.uint8); cand = np.empty(T, np.uint8); ph = np.empty(T, np.uint8); q = np.empty(T, np.uint8)
        onp = np.zeros(T, np.bool_)
        for b in range(d): onp[PP[g, b]] = True
        for j in range(T): ph[j] = progs[i, j]
        ps, mk, c = S.score_bits16(ph, 2, STEPS, K, buf, 0, False)
        f = 0; o = 0; mf = 0; tm = 0; ni = 0; nd = 0; tn = 0; pr = -1
        w0 = 0; w1 = 0; w2 = 0; w3 = 0; ci = 0; cn = 0; cm = 0; last = -1
        rn = S.h3(seed2, 2, i)
        tsucc[i] = -1; r = S.h3(seed, 1, i)
        for t in range(Bud):
            if t % 1024 == 0:
                snapf[i, t // 1024] = f; snapo[i, t // 1024] = o
                for j in range(T): snapP[i, t // 1024, j] = ph[j]
                snapB[i, t // 1024] = ps; last = t // 1024
            if f >= d - 1: tn += 1
            if ps >= 128: break
            r = S.smix(r)
            p = np.int64(r % np.uint64(T)); v = np.uint8((r >> np.uint64(8)) & np.uint64(255))
            for j in range(T): cand[j] = ph[j]
            cand[p] = v
            weg = False
            if onp[p]:
                for bb in range(d):
                    if PP[g, bb] == p and PV[g, bb] == v and ph[p] != v: weg = True
            if weg: w0 += 1
            b_, mk, c = S.score_bits16(cand, 2, STEPS, K, buf, ps, False)
            if weg and b_ < ps: w1 += 1
            if b_ >= ps:
                if b_ == ps and pneu < 1.0:
                    rn = S.smix(rn)
                    u = np.float64(rn >> np.uint64(11)) * (1.0 / 9007199254740992.0)
                    if u >= pneu:
                        cm += 1
                        if weg: w3 += 1
                        continue
                if selfrep1(cand, SK, 0) < 5:
                    if weg: w2 += 1
                    continue
                if onp[p]:
                    tv = 0
                    for bb in range(d):
                        if PP[g, bb] == p: tv = PV[g, bb]
                    was = ph[p] == tv; jetzt = cand[p] == tv
                    if jetzt and not was: f += 1; ni += 1
                    elif was and not jetzt: f -= 1; nd += 1
                else:
                    was = ph[p] != progs[i, p]; jetzt = cand[p] != progs[i, p]
                    if jetzt and not was: o += 1
                    elif was and not jetzt: o -= 1
                if b_ > ps: ci += 1
                else: cn += 1
                for j in range(T): ph[j] = cand[j]
                ps = b_
                if f > mf: mf = f; tm = t + 1
                if f == d - 1 and pr == -1:
                    for j in range(T): q[j] = ph[j]
                    for bb in range(d): q[PP[g, bb]] = PV[g, bb]
                    pr = 1 if (full16(q, 2, buf) and selfrep1(q, SK, 0) >= 5) else 0
                if ps >= 128: tsucc[i] = t + 1
        for k in range(last + 1, 17):
            for j in range(T): snapP[i, k, j] = ph[j]
            snapB[i, k] = ps
        endb[i] = ps; maxf[i] = mf; tmaxf[i] = tm; ninc[i] = ni; ndec[i] = nd; tnah[i] = tn; probe[i] = pr; endf[i] = f; endo[i] = o
        nw[i] = w0; nwb[i] = w1; nwk[i] = w2; nwm[i] = w3; nimp[i] = ci; nneu[i] = cn; nmz[i] = cm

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


def st(msg, **kw):
    json.dump(dict(phase=msg, sek=round(time.time() - t0, 1), **kw), open(os.path.join(O, "status.json"), "w"))

z = np.load(os.path.join(B, "distanz.npz")); val = z["dsub"] < 999
G0 = z["G"][val]; Tg = z["best"][val]; ng = len(G0)
PP = np.zeros((ng, 12), np.int64); PV = np.zeros((ng, 12), np.uint8); PD = np.zeros(ng, np.int64)
for g in range(ng):
    p = np.where(G0[g] != Tg[g])[0]; PD[g] = len(p); PP[g, :len(p)] = p; PV[g, :len(p)] = Tg[g][p]
forms = json.load(open(os.path.join(B, "formen.json"))); FL = np.array([len(f) for f in forms], np.int64)
F = np.zeros((len(forms), FL.max()), np.uint8)
for a_, f_ in enumerate(forms): F[a_, :len(f_)] = np.frombuffer(f_.encode(), np.uint8)
progs = np.ascontiguousarray(np.repeat(G0, 4, axis=0)); gi = np.repeat(np.arange(ng), 4).astype(np.int64); m = len(progs)
ARME = [("p100", 1.0), ("p025", 0.25), ("p000", 0.0)]
FELD = ["tsucc", "endb", "maxf", "tmaxf", "ninc", "ndec", "tnah", "probe", "endf", "endo", "nw", "nwb", "nwk", "nwm", "nimp", "nneu", "nmz"]
res = {}; snaps = {}; zeiten = {}
for name, pn in ARME:
    st("spur_" + name)
    a = {k: np.zeros(m, np.int64) for k in FELD}
    snapf = np.zeros((m, 16), np.int64); snapo = np.zeros((m, 16), np.int64); snapP = np.zeros((m, 17, T), np.uint8); snapB = np.zeros((m, 17), np.int64)
    spur(progs, gi, PP, PV, PD, 16384, 9201, a["tsucc"], a["endb"], a["maxf"], a["tmaxf"], a["ninc"], a["ndec"], a["tnah"], a["probe"], a["endf"], a["endo"], snapf, snapo, snapP, snapB, a["nw"], a["nwb"], a["nwk"], pn, 9301, a["nimp"], a["nneu"], a["nmz"], a["nwm"])
    for k in FELD: res[name + "_" + k] = a[k]
    res[name + "_snapf"] = snapf; res[name + "_snapo"] = snapo; res[name + "_snapP"] = snapP; res[name + "_snapB"] = snapB
    snaps[name] = snapP; zeiten[name] = round(time.time() - t0, 1)
    np.savez_compressed(os.path.join(O, "bremse_teil_" + name + ".npz"), **{k: v for k, v in res.items() if k.startswith(name)})
IDX = [1, 4, 8, 16]
Pl = [snaps["p100"][:, 0]] + [snaps[n][:, s] for n, _ in ARME for s in IDX]
Pall = np.ascontiguousarray(np.concatenate(Pl, 0)); M = len(Pall)
R = {k: np.zeros(M, np.int64) for k in ["dmin", "nval", "ndist", "nmin", "bf", "bk", "horig", "gorig", "cop"]}; outs = np.zeros((M, 16), np.int64)
CH = 2048
for s0 in range(0, M, CH):
    s1 = min(M, s0 + CH); n_ = s1 - s0
    tmp = {k: np.zeros(n_, np.int64) for k in R}; to = np.zeros((n_, 16), np.int64); mo = np.full(n_, -1, np.int64)
    ziele(Pall[s0:s1], F, FL, mo, mo, tmp["dmin"], tmp["nval"], tmp["ndist"], tmp["nmin"], tmp["bf"], tmp["bk"], tmp["horig"], tmp["gorig"], to, tmp["cop"])
    for k in R: R[k][s0:s1] = tmp[k]
    outs[s0:s1] = to
    st("ziele", fertig=s1, von=M, zeiten=zeiten)
for k, v in R.items():
    res["z0_" + k] = v[:m]
    for j, (n, _) in enumerate(ARME):
        res[n + "_z_" + k] = v[m + j * 4 * m: m + (j + 1) * 4 * m].reshape(4, m).T
res["z0_outs"] = outs[:m]
np.savez_compressed(os.path.join(O, "bremse.npz"), PD=PD, gi=gi, IDX=np.array(IDX), **res)
st("fertig", m=m, zeiten=zeiten, erfolge={n: int((res[n + "_tsucc"] >= 0).sum()) for n, _ in ARME})
open(os.path.join(O, "ALLES_FERTIG"), "w").write("ok")
