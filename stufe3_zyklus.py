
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

aus = json.load(open(os.path.join(L, "beinahe_auswahl.json")))
pV = np.frombuffer(bytes.fromhex(aus["voll_hex"]), np.uint8).copy(); pN = pV.copy(); pN[14] = 0xbc
def zw(p): q = p.copy(); q[10:54] = p[10:54][::-1]; return q
@njit(cache=True)
def rausch(seed):
    ls = S.smix(np.uint64(seed) * np.uint64(1000003) + np.uint64(0)); n = np.empty(T, np.uint8)
    for j in range(T): n[j] = np.uint8(S.smix(ls ^ S.smix(np.uint64(1 * T + j))) & np.uint64(255))
    return n
def inter(X, P):
    tape = np.empty(N2, np.uint8); tape[:T] = X; tape[T:] = P; S.evaluate(tape, 8192, K); return tape[:T].copy(), tape[T:].copy()
def kwert(A):
    A = np.ascontiguousarray(np.atleast_2d(A)); R = np.zeros((len(A), 16), np.uint8); richtig(A, R); return R.sum(1), R
def top_voll(name, n=10):
    A = np.load(os.path.join(L, "arme", name + ".npz"))["n4_1024"]
    U, inv, cnt = np.unique(A, axis=0, return_inverse=True, return_counts=True); k, R = kwert(U)
    idx = [i for i in np.argsort(-cnt, kind="stable") if k[i] == 16][:n]
    hm = {U[i].tobytes(): int(cnt[i]) for i in range(len(U))}
    return [(U[i].copy(), int(cnt[i])) for i in idx], hm
partner = [rausch(s) for s in range(1, 9)] + [pN]
erg = {}
gruppen = {"Kontrolle": ([(pV, 0), (pN, 0)], {}), "V0_s22": top_voll("V0_s22"), "B0_s23": top_voll("B0_s23")}
for g, (liste, hm) in gruppen.items():
    erg[g] = []
    for X, anz in liste:
        prods = []; unver = []
        for P in partner:
            X2, P2 = inter(X, P); prods.append(P2); unver.append(bool((X2 == X).all()))
        P1 = prods[0]; kX = int(kwert(X)[0][0]); kP, RP = kwert(P1)
        gleich_alle = all((p == P1).all() for p in prods)
        spiegel = bool((P1 == zw(X)).all()); selbst = bool((P1 == X).all())
        zur = []
        for s in range(101, 109):
            _, P3 = inter(P1, rausch(s)); zur.append(bool((P3 == X).all()))
        diff = [int(i) for i in np.where(P1 != X)[0]]
        erg[g].append(dict(anzahl=anz, k_X=kX, k_produkt=int(kP[0]), produkt_falsch=[int(i) for i in np.where(RP[0] == 0)[0]], X_unveraendert_alle=all(unver),
                           produkt_gleich_alle_partner=gleich_alle, produkt_ist_spiegel_10_53=spiegel, produkt_ist_X=selbst, rueckkehr_alle=all(zur), rueckkehr_n=sum(zur),
                           produkt_anzahl_im_schnappschuss=hm.get(P1.tobytes(), None), diff_stellen=diff[:40], hex=X.tobytes().hex(), produkt_hex=P1.tobytes().hex()))
        e = erg[g][-1]; print(g, {k_: e[k_] for k_ in ["anzahl", "k_X", "k_produkt", "X_unveraendert_alle", "produkt_gleich_alle_partner", "produkt_ist_spiegel_10_53", "produkt_ist_X", "rueckkehr_n", "produkt_anzahl_im_schnappschuss"]}, "diff", e["diff_stellen"][:12], flush=True)
json.dump(erg, open(os.path.join(L, "zyklus_ergebnis.json"), "w"), indent=1)
