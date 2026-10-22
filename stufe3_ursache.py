import sys, os, json, numpy as np, numba as nb
from numba import njit, prange
D = r"C:\Users\joach\Documents\ursuppe_2b"; sys.path.insert(0, D)
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; STEPS = 4096
O = os.path.join(D, "stufe3_ursache"); os.makedirs(O, exist_ok=True)
nb.set_num_threads(12)

@njit(cache=True)
def full16(prog, level, buf):
    for x in range(16):
        o, m, c = S.out_row(prog, x, STEPS, K, buf, False)
        if o != (S.target(level, x) & 255): return False
    return True

@njit(parallel=True, cache=True)
def learn_all(geno, level, L, seed, pheno, ok):
    n = geno.shape[0]
    for i in prange(n):
        buf = np.zeros(N2, np.uint8); cand = np.empty(T, np.uint8)
        for j in range(T): pheno[i, j] = geno[i, j]
        ps, m, c = S.score_bits16(pheno[i], level, STEPS, K, buf, 0, False)
        r = S.h3(seed, 0, i)
        for t in range(L):
            if ps >= 128: break
            r = S.smix(r)
            p = np.int64(r % np.uint64(T)); v = np.uint8((r >> np.uint64(8)) & np.uint64(255))
            for j in range(T): cand[j] = pheno[i, j]
            cand[p] = v
            b, m, c = S.score_bits16(cand, level, STEPS, K, buf, ps, False)
            if b >= ps:
                for j in range(T): pheno[i, j] = cand[j]
                ps = b
        ok[i] = ps >= 128

@njit(parallel=True, cache=True)
def nachbarn(prog, levels, cnt):
    # cnt[art, stelle, aufgabe]: art 0 Ersetzung, 1 Einfuegung, 2 Loeschung
    nl = levels.shape[0]
    for p in prange(T):
        buf = np.zeros(N2, np.uint8); q = np.empty(T, np.uint8)
        for v in range(256):
            if v != prog[p]:
                for j in range(T): q[j] = prog[j]
                q[p] = v
                for a in range(nl):
                    if full16(q, levels[a], buf): cnt[0, p, a] += 1
            for j in range(p): q[j] = prog[j]
            q[p] = v
            for j in range(p + 1, T): q[j] = prog[j - 1]
            for a in range(nl):
                if full16(q, levels[a], buf): cnt[1, p, a] += 1
        for j in range(p): q[j] = prog[j]
        for j in range(p, T - 1): q[j] = prog[j + 1]
        q[T - 1] = 0
        for a in range(nl):
            if full16(q, levels[a], buf): cnt[2, p, a] += 1

LV = np.array([8, 9], np.int64); res = {}
def zaehle(prog):
    c = np.zeros((3, T, 2), np.int64); nachbarn(prog, LV, c); return c.sum(1)  # (art, aufgabe)
hand = np.zeros(T, np.uint8); hs = b"><[->++<]"; hand[:len(hs)] = np.frombuffer(hs, np.uint8)
hc = zaehle(hand); res["U0_hand"] = hc.tolist()
res["U0"] = bool(hc[0, 0] == 0 and hc[0, 1] == 0 and hc[1, 0] >= 1 and hc[1, 1] >= 1)
soup = np.load(os.path.join(D, "stufe3_vorlauf", "AF", "ck_000000768.npy")); ns = 128 * 128
geno = soup[2 * ns:3 * ns].copy()
ph = np.zeros_like(geno); ok = np.zeros(ns, np.bool_)
learn_all(geno, 2, 1024, 20261021, ph, ok)
sol = ph[ok]; res["gelernt_2x_baender"] = int(ok.sum())
u = np.unique(sol, axis=0); res["verschieden"] = int(len(u))
if len(u) > 300: u = u[np.random.default_rng(1).choice(len(u), 300, replace=False)]
res["geprueft"] = int(len(u)); res["U1"] = bool(res["verschieden"] >= 30)
C = np.array([zaehle(x) for x in u])  # (loesung, art, aufgabe)
np.save(os.path.join(O, "zaehlung.npy"), C); np.save(os.path.join(O, "loesungen.npy"), u)
arten = ["ersetzen", "einfuegen", "loeschen"]; auf = {0: "3x", 1: "2x+1"}
for a in range(2):
    for k in range(3):
        res[f"{auf[a]}_{arten[k]}_anteil"] = float((C[:, k, a] > 0).mean()) if len(C) else None
        res[f"{auf[a]}_{arten[k]}_mittel"] = float(C[:, k, a].mean()) if len(C) else None
def ratio(a):
    e = res[f"{auf[a]}_einfuegen_anteil"]; s = res[f"{auf[a]}_ersetzen_anteil"]
    return None if e is None else (float("inf") if s == 0 and e > 0 else (e / s if s > 0 else None))
res["U2_ratio_3x"] = ratio(0); res["U3_ratio_2x1"] = ratio(1)
res["U2"] = bool(res["U2_ratio_3x"] is not None and res["U2_ratio_3x"] >= 3)
res["U3"] = bool(res["U3_ratio_2x1"] is not None and res["U3_ratio_2x1"] >= 3)
res["U4"] = bool(len(C) and res["3x_ersetzen_anteil"] < 0.2 and res["2x+1_ersetzen_anteil"] < 0.2)
ex = lambda x: "".join(chr(b) for b in x if chr(b) in "[]+-.,<>{}")
res["beispiele_gerueste"] = [ex(x) for x in u[:8]]
json.dump(res, open(os.path.join(O, "ursache.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
