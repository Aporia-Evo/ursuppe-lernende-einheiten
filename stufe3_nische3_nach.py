import sys, os, json, glob, numpy as np
from math import comb
from numba import njit, prange
# Nachauswertung stufe3_nische3, post hoc (siehe stufe3_nische3_NACHTRAG.md)
B = sys.argv[1]; L3 = sys.argv[2]; sys.path.insert(0, B)
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; SK = 4242; STEPS = 4096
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
def richtig(A, level, out):
    for i in prange(A.shape[0]):
        buf = np.zeros(N2, np.uint8); k = 0
        for x in range(16):
            o, m, c = S.out_row(A[i], x, STEPS, K, buf, False)
            if o == (S.target(level, x) & 255): k += 1
        out[i] = k

kand = np.load(os.path.join(L3, "..", "stufe3_einpflanzen_lauf", "kandidaten.npz"))["kand"][0]
E = {"F1": {}, "F2": {}, "F3": {}}
sum_ok = 0; sum_n = 0
for f in sorted(glob.glob(os.path.join(L3, "arme", "*.json"))):
    n = os.path.basename(f)[:-5]; j = json.load(open(f)); r = j["reihe"]
    sum_ok += sum(x["n3_kopie_ok"] for x in r); sum_n += sum(x["n3_kopie_n"] for x in r)
    z = np.load(os.path.join(L3, "arme", n + ".npz"))
    # Frage 1: G3x-Genome in den Schnappschüssen von Nische 3
    funde = []
    for ep in (256, 512, 768, 1024):
        A = np.ascontiguousarray(z[f"n3_{ep}"]); k3 = np.zeros(len(A), np.int64); richtig(A, 8, k3)
        for i in np.where(k3 == 16)[0]:
            funde.append(dict(ep=ep, platz=int(i), selfrep1=int(selfrep1(A[i], SK, 0)), anfang=bytes(A[i][:21]).decode("latin1"), abstand_k0=int((A[i] != kand).sum())))
    E["F1"][n] = funde
    # Frage 2: Nische 4, richtige Eingaben je Genom
    f2 = {}
    for ep in (256, 512, 768, 1024):
        A = np.ascontiguousarray(z[f"n4_{ep}"]); k9 = np.zeros(len(A), np.int64); k2 = np.zeros(len(A), np.int64); richtig(A, 9, k9); richtig(A, 2, k2)
        erw = float(np.mean([comb(int(k), 3) / comb(16, 3) for k in k9]))
        gem = next(x["pass_frac"][4] for x in r if x["epochen"] == ep)
        f2[ep] = dict(erwartet_genetisch=round(erw, 4), gemessen=gem, k9_verteilung={int(a): int(b) for a, b in zip(*np.unique(k9, return_counts=True))},
                      genome_2x_voll=int((k2 == 16).sum()), genome_2x1_voll=int((k9 == 16).sum()))
    E["F2"][n] = f2
    # Frage 3: Nische 2, genetisch gegen phänotypisch
    E["F3"][n] = [[x["epochen"], x["g2x"][2], x["pheno_eigen"][2], x["pass_frac"][2]] for x in r if x["epochen"] % 128 == 0]
E["F1_reihen_kopie"] = [sum_ok, sum_n]
json.dump(E, open(os.path.join(L3, "stufe3_nische3_nachauswertung.json"), "w"), indent=1, ensure_ascii=False)
