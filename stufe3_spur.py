import sys, os, json, time, numpy as np, numba as nb
from numba import njit, prange
B = sys.argv[1]; sys.path.insert(0, B)
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; STEPS = 4096; SK = 4242
O = os.path.join(B, "spur_out"); os.makedirs(O, exist_ok=True); nb.set_num_threads(int(sys.argv[2])); t0 = time.time()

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
def spur(progs, gi, PP, PV, PD, Bud, seed, tsucc, endb, maxf, tmaxf, ninc, ndec, tnah, probe, endf, endo, snapf, snapo):
    m = progs.shape[0]
    for i in prange(m):
        g = gi[i]; d = PD[g]
        buf = np.zeros(N2, np.uint8); cand = np.empty(T, np.uint8); ph = np.empty(T, np.uint8); q = np.empty(T, np.uint8)
        onp = np.zeros(T, np.bool_)
        for b in range(d): onp[PP[g, b]] = True
        for j in range(T): ph[j] = progs[i, j]
        ps, mk, c = S.score_bits16(ph, 2, STEPS, K, buf, 0, False)
        f = 0; o = 0; mf = 0; tm = 0; ni = 0; nd = 0; tn = 0; pr = -1
        tsucc[i] = -1; r = S.h3(seed, 1, i)
        for t in range(Bud):
            if t % 1024 == 0:
                snapf[i, t // 1024] = f; snapo[i, t // 1024] = o
            if f >= d - 1: tn += 1
            if ps >= 128: break
            r = S.smix(r)
            p = np.int64(r % np.uint64(T)); v = np.uint8((r >> np.uint64(8)) & np.uint64(255))
            for j in range(T): cand[j] = ph[j]
            cand[p] = v
            b_, mk, c = S.score_bits16(cand, 2, STEPS, K, buf, ps, False)
            if b_ >= ps:
                if selfrep1(cand, SK, 0) < 5: continue
                # Fortschritt und Drift fortschreiben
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
                for j in range(T): ph[j] = cand[j]
                ps = b_
                if f > mf: mf = f; tm = t + 1
                if f == d - 1 and pr == -1:
                    for j in range(T): q[j] = ph[j]
                    for bb in range(d): q[PP[g, bb]] = PV[g, bb]
                    pr = 1 if (full16(q, 2, buf) and selfrep1(q, SK, 0) >= 5) else 0
                if ps >= 128: tsucc[i] = t + 1
        endb[i] = ps; maxf[i] = mf; tmaxf[i] = tm; ninc[i] = ni; ndec[i] = nd; tnah[i] = tn; probe[i] = pr; endf[i] = f; endo[i] = o

z = np.load(os.path.join(B, "distanz.npz")); val = z["dsub"] < 999
G0 = z["G"][val]; Tg = z["best"][val]; ng = len(G0)
PP = np.zeros((ng, 12), np.int64); PV = np.zeros((ng, 12), np.uint8); PD = np.zeros(ng, np.int64)
for g in range(ng):
    p = np.where(G0[g] != Tg[g])[0]; PD[g] = len(p); PP[g, :len(p)] = p; PV[g, :len(p)] = Tg[g][p]
progs = np.ascontiguousarray(np.repeat(G0, 4, axis=0)); gi = np.repeat(np.arange(ng), 4).astype(np.int64); m = len(progs)
a = {k: np.zeros(m, np.int64) for k in ["tsucc", "endb", "maxf", "tmaxf", "ninc", "ndec", "tnah", "probe", "endf", "endo"]}
snapf = np.zeros((m, 16), np.int64); snapo = np.zeros((m, 16), np.int64)
spur(progs, gi, PP, PV, PD, 16384, 9201, a["tsucc"], a["endb"], a["maxf"], a["tmaxf"], a["ninc"], a["ndec"], a["tnah"], a["probe"], a["endf"], a["endo"], snapf, snapo)
np.savez_compressed(os.path.join(O, "spur.npz"), PD=PD, gi=gi, snapf=snapf, snapo=snapo, **a)
json.dump(dict(sek=round(time.time() - t0, 1), m=m, erfolge=int((a["tsucc"] >= 0).sum())), open(os.path.join(O, "status.json"), "w"))
open(os.path.join(O, "ALLES_FERTIG"), "w").write("ok")
