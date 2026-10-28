
import sys, os, json, numpy as np, numba as nb
from numba import njit, prange
from math import comb
D = sys.argv[1]; L = os.path.join(D, "stufe3_beinahe_lauf"); sys.path.insert(0, D)
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; STEPS = 4096; LEVEL = 9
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
@njit(parallel=True, cache=True)
def richtig(U, out):
    for q in prange(U.shape[0]):
        buf = np.zeros(N2, np.uint8)
        for x in range(16):
            o, m, c = S.out_row(U[q], x, STEPS, K, buf, False)
            out[q, x] = 1 if o == (S.target(LEVEL, x) & 255) else 0
@njit(parallel=True, cache=True)
def kop(U, seeds, out):
    for q in prange(U.shape[0]):
        for s in range(seeds.shape[0]): out[q, s] = selfrep1(U[q], seeds[s], 0)

# vererbung.py: Vererbungstest. Beobachtet nur, veraendert keine Regel der Suppe.
@njit(cache=True)
def rausch(seed):
    ls = S.smix(np.uint64(seed) * np.uint64(1000003) + np.uint64(0)); n = np.empty(T, np.uint8)
    for j in range(T): n[j] = np.uint8(S.smix(ls ^ S.smix(np.uint64(1 * T + j))) & np.uint64(255))
    return n
def inter(X, P):
    tape = np.empty(N2, np.uint8); tape[:T] = X; tape[T:] = P; S.evaluate(tape, 8192, K); return tape[:T].copy(), tape[T:].copy()
def kwerte(A):
    A = np.ascontiguousarray(np.atleast_2d(A)); R = np.zeros((len(A), 16), np.uint8); richtig(A, R); return R
def beziehung(X, P):
    if (P == X).all(): return dict(art="identisch")
    if (P == X[::-1]).all():
        z = X.copy(); z[10:54] = X[10:54][::-1]
        return dict(art="ganz_umgekehrt", gleich_umkehr_10_53=bool((P == z).all()), rand_spiegelbildlich=bool((X[:10] == X[54:][::-1]).all()))
    seg = []
    for a in range(T - 1):
        for b in range(a + 2, T + 1):
            if (P[:a] == X[:a]).all() and (P[b:] == X[b:]).all() and (P[a:b] == X[a:b][::-1]).all(): seg.append((a, b))
    if seg:
        mn = min(seg, key=lambda s: (s[1] - s[0], s[0])); mx = max(seg, key=lambda s: (s[1] - s[0], -s[0]))
        return dict(art="umkehr_abschnitt", kleinster=[mn[0], mn[1] - 1], groesster=[mx[0], mx[1] - 1], anzahl_abschnitte=len(seg), enthaelt_10_53=(10, 54) in seg)
    return dict(art="sonst", hamming=int((P != X).sum()))
GEN_SEEDS = [list(range(1, 9)), list(range(101, 109)), list(range(201, 209)), list(range(301, 309))]
def test(X, g=4):
    X = np.asarray(X, np.uint8).copy(); formen = [X]; gens = []; zyklus = None; cur = X
    for i in range(g):
        prods = []; erh = []
        for s in GEN_SEEDS[i]:
            a2, p2 = inter(cur, rausch(s)); prods.append(p2); erh.append(bool((a2 == cur).all()))
        P = prods[0]; R = kwerte(np.array([cur, P]))
        gens.append(dict(gen=i, k_ausloeser=int(R[0].sum()), k_produkt=int(R[1].sum()), falsch_produkt=[int(x) for x in np.where(R[1] == 0)[0]],
                         ausloeser_erhalten_alle=all(erh), verschiedene_produkte=len({q.tobytes() for q in prods}), beziehung=beziehung(cur, P), produkt_hex=P.tobytes().hex()))
        if (P == X).all(): zyklus = i + 1; break
        formen.append(P); cur = P
    RF = kwerte(np.array(formen)); ks = RF.sum(1)
    null = (ks == 15) & (RF[:, 0] == 0)
    if ks[0] == 16 and (ks == 16).all() and zyklus: st = "vererbt voll"
    elif ks[0] == 16 and (ks < 16).any(): st = "einseitig"
    elif null.all() and zyklus: st = "vererbt Nullfall"
    else: st = "sonst"
    KO = np.zeros((1, 1), np.int64); kop(np.ascontiguousarray(X[None, :]), np.array([4242], np.int64), KO)
    return dict(hex=X.tobytes().hex(), k=int(ks[0]), falsch=[int(x) for x in np.where(RF[0] == 0)[0]], selfrep_4242=int(KO[0, 0]), zyklus=zyklus,
                k_formen=[int(x) for x in ks], einstufung=st, generationen=gens)
def produkt_mit(X, partner):
    return [inter(X, P)[1] for P in partner]
