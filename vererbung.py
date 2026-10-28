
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
MAXFORMEN = 64
def test(X, g=4):
    """Fassung 2: verfolgt alle verschiedenen Produkte, meldet Partnerabhaengigkeit, Ausloeserveraenderung,
    Rueckkehr nur innerhalb von g Schritten und Kopierkontrollen getrennt."""
    X = np.asarray(X, np.uint8).copy(); xk = X.tobytes()
    formen = {xk: X}; kanten = []; partnerabh = False; ausl_ver = False
    front = [X]; rueckkehr = None; anderer_zyklus = False; abgebrochen = False
    for i in range(g):
        neu = []
        for cur in front:
            prods = []; 
            for s in GEN_SEEDS[i]:
                a2, p2 = inter(cur, rausch(s)); prods.append(p2)
                if not (a2 == cur).all(): ausl_ver = True
            versch = {q.tobytes(): q for q in prods}
            if len(versch) > 1: partnerabh = True
            for pk, P in versch.items():
                kanten.append(dict(gen=i, von=cur.tobytes().hex(), nach=pk.hex(), beziehung=beziehung(cur, P)))
                if pk == xk:
                    if rueckkehr is None: rueckkehr = i + 1
                elif pk in formen:
                    anderer_zyklus = True
                else:
                    if len(formen) >= MAXFORMEN: abgebrochen = True; continue
                    formen[pk] = P; neu.append(P)
        front = neu
        if not front: break
    F = np.array(list(formen.values())); RF = kwerte(F); ks = RF.sum(1)
    KO = np.zeros((len(F), 1), np.int64); kop(np.ascontiguousarray(F), np.array([4242], np.int64), KO)
    null = (ks == 15) & (RF[:, 0] == 0)
    if partnerabh: st = "partnerabhaengig - Vererbung nicht abschliessend bestimmt"
    elif ausl_ver: st = "Ausloeser veraendert - nicht bestimmt"
    elif rueckkehr is None: st = f"keine Rueckkehr innerhalb von {g} Schritten"
    elif (ks == 16).all(): st = "vererbt voll"
    elif ks[0] == 16: st = "einseitig"
    elif null.all(): st = "vererbt Nullfall"
    else: st = "sonst"
    g0 = [k_ for k_ in kanten if k_["gen"] == 0]
    return dict(hex=X.tobytes().hex(), k=int(ks[0]), falsch=[int(x) for x in np.where(RF[0] == 0)[0]],
                rueckkehr_nach=rueckkehr, anderer_zyklus=anderer_zyklus, partnerabhaengig=partnerabh, ausloeser_veraendert=ausl_ver, abgebrochen=abgebrochen,
                k_formen=[int(x) for x in ks], selfrep_formen=[int(x) for x in KO[:, 0]], kopierkontrolle_alle_ge5=bool((KO[:, 0] >= 5).all()),
                einstufung=st, kanten=kanten, beziehung_gen0=[k_["beziehung"] for k_ in g0])
def produkt_mit(X, partner):
    return [inter(X, P)[1] for P in partner]
