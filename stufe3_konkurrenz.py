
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
def hexprog(h): return np.frombuffer(bytes.fromhex(h), np.uint8)
hB = aus["beinahe_hex"]; hV = aus["voll_hex"]
pB = hexprog(hB); pV = hexprog(hV)
C3 = comb(16, 3); W = np.array([comb(k, 3) / C3 for k in range(17)])
SEEDS = np.array([4242, 1, 2, 3, 4, 5, 6, 7, 8], np.int64)
erg = {}
for typ in ["B0", "B256", "V0", "V256"]:
    for s in [21, 22, 23]:
        name = f"{typ}_s{s}"; z = np.load(os.path.join(L, "arme", name + ".npz")); reihe = json.load(open(os.path.join(L, "arme", name + ".json")))["reihe"]
        mess = {q["epochen"]: q for q in reihe}
        for ep in [256, 512, 768, 1024]:
            A = np.ascontiguousarray(z[f"n4_{ep}"]); U, inv, cnt = np.unique(A, axis=0, return_inverse=True, return_counts=True); inv = inv.ravel()
            R = np.zeros((len(U), 16), np.uint8); richtig(np.ascontiguousarray(U), R)
            k = R.sum(1); kg = k[inv]
            null = (k == 15) & (R[:, 0] == 0)
            top = np.argsort(-cnt, kind="stable")[:10]
            KO = np.zeros((len(top), len(SEEDS)), np.int64); kop(np.ascontiguousarray(U[top]), SEEDS, KO)
            topl = [dict(anzahl=int(cnt[t]), k=int(k[t]), falsch=[int(x) for x in np.where(R[t] == 0)[0]], selfrep_4242=int(KO[i, 0]),
                         seeds_ok_1_8=int((KO[i, 1:] >= 5).sum()), ham_B=int((U[t] != pB).sum()), ham_V=int((U[t] != pV).sum()), hex=U[t].tobytes().hex())
                    for i, t in enumerate(top)]
            erg[f"{name}_{ep}"] = dict(arm=name, typ=typ, seed=s, epoche=ep, n_verschieden=int(len(U)),
                k_hist=[int(x) for x in np.bincount(kg, minlength=17)], k_mittel=round(float(kg.mean()), 3),
                nullfall=round(float(null[inv].mean()), 4), x0_falsch=round(float((R[inv, 0] == 0).mean()), 4),
                voll=round(float((kg == 16).mean()), 4), erwartet_pass=round(float(W[kg].mean()), 4),
                gemessen_pass=mess[ep]["pass_frac"], top10=topl)
            e = erg[f"{name}_{ep}"]
            print(name, ep, "k_mittel", e["k_mittel"], "voll", e["voll"], "null", e["nullfall"], "erw", e["erwartet_pass"], "gem", e["gemessen_pass"],
                  "top5", [(t["anzahl"], t["k"], t["falsch"][:3], t["selfrep_4242"], t["ham_B"], t["ham_V"]) for t in topl[:5]], flush=True)
json.dump(erg, open(os.path.join(L, "konkurrenz_ergebnis.json"), "w"), indent=1)
def pr(key): return erg[key]
V = {}
V["K1"] = sum(pr(f"V0_s{s}_512")["nullfall"] >= 0.5 for s in [21, 22, 23]), 3
V["K2"] = sum(abs(pr(f"{t}_s{s}_1024")["erwartet_pass"] - pr(f"{t}_s{s}_1024")["gemessen_pass"]) <= 0.03 for t in ["B0", "V0"] for s in [21, 22, 23]), 6
V["K3"] = sum(pr(f"{t}_s{s}_512")["gemessen_pass"] - pr(f"{t}_s{s}_512")["erwartet_pass"] >= 0.3 for t in ["B256", "V256"] for s in [21, 22, 23]), 6
V["K4"] = sum(sum(x["selfrep_4242"] >= 5 for x in pr(f"{t}_s{s}_512")["top10"][:5]) >= 3 for t in ["B0", "V0"] for s in [21, 22, 23]), 6
V["K5"] = sum(pr(f"{t}256_s{s}_512")["k_mittel"] < pr(f"{t}0_s{s}_512")["k_mittel"] for t in "BV" for s in [21, 22, 23]), 6
V["K6"] = sum(pr(f"V0_s{s}_512")["nullfall"] > pr(f"V256_s{s}_512")["nullfall"] for s in [21, 22, 23]), 3
schw = dict(K1=3, K2=6, K3=6, K4=5, K5=6, K6=3)
out = {k: dict(treffer=int(v[0]), von=v[1], erfuellt=bool(v[0] >= schw[k])) for k, v in V.items()}
json.dump(out, open(os.path.join(L, "konkurrenz_vorhersagen.json"), "w"), indent=1)
print(out)
