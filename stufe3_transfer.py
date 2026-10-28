
import sys, os, json, numpy as np, numba as nb
from numba import njit, prange
from math import comb
D = sys.argv[1]; L = os.path.join(D, "stufe3_beinahe_lauf"); sys.path.insert(0, D); MODUS = sys.argv[2]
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

import time
P = dict(niches=5, side=128, cnp=0.05, steps=4096, p_succ=1.0, p_base=0.3, levels=[0, 1, 2, 8, 9])
NS = P["side"] ** 2; N = P["niches"] * NS
THR0 = int(round((1 / 4096) * 2 ** 30)); CNP = int(round(P["cnp"] * 2 ** 24)); NLEV = np.array(P["levels"], np.int64)
EP = 768 + 64; DAUER = 256; LO4 = 4 * NS; HI4 = LO4 + NS; NK = 6
aus = json.load(open(os.path.join(L, "beinahe_auswahl.json")))
pV0 = np.frombuffer(bytes.fromhex(aus["voll_hex"]), np.uint8).copy(); pN = pV0.copy(); pN[14] = 0xbc
pV = pV0.copy()
def zw(p): q = p.copy(); q[10:54] = p[10:54][::-1]; return q
tV = zw(pV); tN = zw(pN); M14 = np.ones(64, bool); M14[14] = False
KLASSEN = ["T4", "N", "T4_stelle14_andere", "Zwilling_T4", "Zwilling_N", "sonst"]
def klassen(A):
    k = np.full(len(A), 5, np.int64)
    eV = (A == pV).all(1); eN = (A == pN).all(1); e14 = (A[:, M14] == pV[M14]).all(1) & ~eV & ~eN
    k[(A == tN).all(1)] = 4; k[(A == tV).all(1)] = 3; k[e14] = 2; k[eN] = 1; k[eV] = 0
    return k
@njit(cache=True)
def gelaufen(pairs, m, passed, seed, epoch, p_succ, p_base, out):
    for q in range(m):
        a = pairs[q, 0]; r = S.h3(seed, epoch * 7 + 5, a)
        u = (r >> np.uint64(11)) * (1.0 / 9007199254740992.0)
        p = p_succ if passed[a] else p_base
        out[q] = 1 if u < p else 0
def laden(pfad):
    z = np.load(pfad); return {k: z[k].copy() for k in ["soup", "prev", "pheno", "pscore", "pmask", "passed", "order", "used", "pairs"]}
def schmier(): return dict(births=np.zeros(N, np.int64), tst=np.zeros(N, np.int64), ist=np.zeros(N, np.int64), sbits=np.zeros(N, np.int32))
def start(seed, quelle):
    st = laden(os.path.join(L, f"zustand_s{quelle}.npz"))
    perm = np.random.default_rng(seed).permutation(NS)
    st["soup"][LO4 + perm[:NS // 2]] = pV; st["soup"][LO4 + perm[NS // 2:]] = pN
    return st
def epoche(st, seed, ep, sk, thr, prot=None):
    soup = st["soup"]
    S.task_step(soup, st["prev"], st["passed"], sk["sbits"], NS, seed, ep, STEPS, K, False, sk["births"], NLEV, sk["tst"])
    m, cross = S.make_pairs(N, NS, P["side"], CNP, seed, ep, st["order"], st["used"], st["pairs"])
    if thr > 0: S.mutate(soup, seed, ep, thr)
    if prot is not None:
        kpre = klassen(soup[LO4:HI4]); ran = np.zeros(m, np.int64); gelaufen(st["pairs"], m, st["passed"], seed, ep, P["p_succ"], P["p_base"], ran)
        pa = st["pairs"][:m].copy()
    S.interact(soup, st["pairs"], m, st["passed"], sk["sbits"], seed, ep, K, P["p_succ"], P["p_base"], False, sk["ist"])
    if prot is not None:
        kpost = klassen(soup[LO4:HI4]); prot(ep, kpre, kpost, pa, ran, st["passed"][LO4:HI4])
def funktion(A):
    U, inv, cnt = np.unique(np.ascontiguousarray(A), axis=0, return_inverse=True, return_counts=True); inv = inv.ravel()
    R = np.zeros((len(U), 16), np.uint8); richtig(np.ascontiguousarray(U), R); k = R.sum(1)
    voll = k == 16; null = (k == 15) & (R[:, 0] == 0)
    out = {}
    for nm, msk in [("voll", voll), ("null", null)]:
        idx = np.where(msk[inv])[0]; n = len(idx)
        if n > 256: idx = np.sort(np.random.default_rng(7).choice(idx, 256, replace=False))
        ko = np.zeros((len(idx), 1), np.int64)
        if len(idx): kop(np.ascontiguousarray(A[idx]), np.array([4242], np.int64), ko)
        ant = float((ko[:, 0] >= 5).mean()) if len(idx) else 0.0
        out[nm] = int(n); out[nm + "_kop_anteil"] = round(ant, 4); out[nm + "_kop_geschaetzt"] = round(n * ant, 1)
    return out
class Prot:
    def __init__(self):
        self.mat = np.zeros((DAUER // 16, NK, NK, NK, NK), np.int64)
        self.zahl = np.zeros((DAUER, NK), np.int64); self.best = np.zeros((DAUER, NK), np.int64)
        self.ausl = np.zeros((DAUER, NK), np.int64); self.ausl_lauf = np.zeros((DAUER, NK), np.int64); self.partner_lauf = np.zeros((DAUER, NK), np.int64)
        self.ep0 = EP
    def __call__(self, ep, kpre, kpost, pa, ran, passed4):
        t = ep - self.ep0
        self.zahl[t] = np.bincount(kpre, minlength=NK); self.best[t] = np.bincount(kpre, weights=passed4.astype(np.int64), minlength=NK)
        a = pa[:, 0]; b = pa[:, 1]; ia = (a >= LO4) & (a < HI4); ib = (b >= LO4) & (b < HI4)
        ka = kpre[a[ia] - LO4]; self.ausl[t] = np.bincount(ka, minlength=NK); self.ausl_lauf[t] = np.bincount(ka, weights=ran[ia], minlength=NK)
        kb = kpre[b[ib] - LO4]; self.partner_lauf[t] = np.bincount(kb, weights=ran[ib], minlength=NK)
        both = ia & ib & (ran == 1)
        A_ = a[both] - LO4; B_ = b[both] - LO4
        np.add.at(self.mat[t // 16], (kpre[A_], kpre[B_], kpost[A_], kpost[B_]), 1)
@njit(cache=True)
def rausch(seed):
    ls = S.smix(np.uint64(seed) * np.uint64(1000003) + np.uint64(0)); n = np.empty(T, np.uint8)
    for j in range(T): n[j] = np.uint8(S.smix(ls ^ S.smix(np.uint64(1 * T + j))) & np.uint64(255))
    return n
def inter(X, Pp):
    tape = np.empty(N2, np.uint8); tape[:T] = X; tape[T:] = Pp; S.evaluate(tape, 8192, K); return tape[:T].copy(), tape[T:].copy()
def kwert(X):
    R = np.zeros((1, 16), np.uint8); richtig(np.ascontiguousarray(X[None, :]), R); return int(R.sum()), [int(i) for i in np.where(R[0] == 0)[0]]

partner = [rausch(s) for s in range(1, 9)] + [pN]
zy = json.load(open(os.path.join(L, "zyklus_ergebnis.json")))
pB = np.frombuffer(bytes.fromhex(aus["beinahe_hex"]), np.uint8).copy(); G = np.frombuffer(bytes.fromhex(zy["V0_s22"][0]["hex"]), np.uint8).copy()
def var(base, ae):
    x = base.copy()
    for s, v in ae: x[s] = v
    return x
VAR = [("1_B", var(pB, [])), ("2_B_plus15", var(pB, [(15, 43)])), ("3_B_gr21", var(pB, [(21, 62)])), ("4_B_beide", var(pB, [(15, 43), (21, 62)])),
       ("5_G", var(G, [])), ("6_G_15zurueck", var(G, [(15, 97)])), ("7_G_21zurueck", var(G, [(21, 97)])), ("8_G_beide_zurueck", var(G, [(15, 97), (21, 97)]))]
def pruefe(X):
    kX, fX = kwert(X); KO = np.zeros((1, 9), np.int64); kop(np.ascontiguousarray(X[None, :]), np.array([4242, 1, 2, 3, 4, 5, 6, 7, 8], np.int64), KO)
    prods = []; unver = []
    for Pp in partner:
        X2, P2 = inter(X, Pp); prods.append(P2); unver.append(bool((X2 == X).all()))
    P1 = prods[0]; kP, fP = kwert(P1)
    zur = [bool((inter(P1, rausch(s))[1] == X).all()) for s in range(101, 109)]
    d = dict(k=kX, falsch=fX, selfrep=KO[0].tolist(), ausloeser_erhalten_alle=all(unver), produkt_gleich_alle=all((q == P1).all() for q in prods),
             k_produkt=kP, falsch_produkt=fP, produkt_ist_spiegel=bool((P1 == zw(X)).all()), rueckkehr_n=sum(zur), hex=X.tobytes().hex(), produkt_hex=P1.tobytes().hex())
    d["bedingung"] = bool(kX == 16 and kP == 16 and all(zur) and all(unver) and KO[0, 0] >= 5)
    return d
os.makedirs(os.path.join(L, "transfer"), exist_ok=True); erg = {}
for nm, X in VAR:
    erg[nm] = pruefe(X); e = erg[nm]
    print(nm, {k_: e[k_] for k_ in ["k", "falsch", "k_produkt", "falsch_produkt", "produkt_ist_spiegel", "rueckkehr_n", "ausloeser_erhalten_alle", "produkt_gleich_alle", "bedingung"]}, "selfrep", e["selfrep"][:3], flush=True)
json.dump(erg, open(os.path.join(L, "transfer", "pruefung.json"), "w"), indent=1)
if erg["4_B_beide"]["bedingung"]:
    pV = dict(VAR)["4_B_beide"].copy(); tV = zw(pV)
    nb.set_num_threads(16)
    for seed, quelle in [(31, 21), (32, 22), (33, 23)]:
        name = f"T_ohne_s{seed}"; t0 = time.time()
        st = start(seed, quelle); sk = schmier(); pr = Prot(); reihe = [dict(epochen=0, **funktion(st["soup"][LO4:HI4]))]
        for k in range(DAUER):
            epoche(st, seed, EP + k, sk, 0, pr)
            if (k + 1) % 8 == 0: reihe.append(dict(epochen=k + 1, **funktion(st["soup"][LO4:HI4])))
        kend = np.bincount(klassen(st["soup"][LO4:HI4]), minlength=NK)
        np.savez_compressed(os.path.join(L, "transfer", name + ".npz"), mat=pr.mat, zahl=pr.zahl, best=pr.best, ausl=pr.ausl, ausl_lauf=pr.ausl_lauf, partner_lauf=pr.partner_lauf, n4_ende=st["soup"][LO4:HI4])
        json.dump(dict(name=name, seed=seed, quelle=quelle, thr=0, sek=round(time.time() - t0, 1), klassen=KLASSEN, klassen_ende=[int(x) for x in kend], reihe=reihe),
                  open(os.path.join(L, "transfer", name + ".json"), "w"))
        print(name, round(time.time() - t0), "s", dict(zip(KLASSEN, kend.tolist())), reihe[-1], flush=True)
