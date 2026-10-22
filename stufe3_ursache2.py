import sys, os, json, subprocess, numpy as np, numba as nb
from numba import njit, prange
D = r"C:\Users\joach\Documents\ursuppe_2b"; sys.path.insert(0, D)
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; STEPS = 4096
O = os.path.join(D, "stufe3_ursache2"); os.makedirs(O, exist_ok=True)
nb.set_num_threads(12); res = {}

@njit(cache=True)
def full16(prog, level, buf):
    for x in range(16):
        o, m, c = S.out_row(prog, x, STEPS, K, buf, False)
        if o != (S.target(level, x) & 255): return False
    return True

@njit(parallel=True, cache=True)
def learn_all(geno, level, L, seed, pheno, ok):
    # identisch zu stufe3_ursache.py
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
def leben(progs, lv1, lv2, B1, Btot, seed, tag, ok):
    m = progs.shape[0]
    fin = lv2 if lv2 >= 0 else lv1
    for i in prange(m):
        buf = np.zeros(N2, np.uint8); cand = np.empty(T, np.uint8); ph = np.empty(T, np.uint8)
        for j in range(T): ph[j] = progs[i, j]
        level = lv1
        ps, mk, c = S.score_bits16(ph, level, STEPS, K, buf, 0, False)
        r = S.h3(seed, tag, i)
        for t in range(Btot):
            if lv2 >= 0 and level == lv1 and (t >= B1 or ps >= 128):
                level = lv2
                ps, mk, c = S.score_bits16(ph, level, STEPS, K, buf, 0, False)
            if ps >= 128: break
            r = S.smix(r)
            p = np.int64(r % np.uint64(T)); v = np.uint8((r >> np.uint64(8)) & np.uint64(255))
            for j in range(T): cand[j] = ph[j]
            cand[p] = v
            b, mk, c = S.score_bits16(cand, level, STEPS, K, buf, ps, False)
            if b >= ps:
                for j in range(T): ph[j] = cand[j]
                ps = b
        ok[i] = (level == fin) and ps >= 128

# V0
buf = np.zeros(N2, np.uint8); h = np.zeros(T, np.uint8); hs = b"><[->++++<]"; h[:len(hs)] = np.frombuffer(hs, np.uint8)
res["V0_hand4x"] = bool(full16(h, 11, buf))
env = dict(os.environ)
subprocess.run([sys.executable, os.path.join(D, "soup3.py"), "--out", os.path.join(O, "neu_L0"), "--seed", "1", "--epochs", "64", "--threads", "12", "--niches", "3", "--side", "128", "--log_every", "16", "--ck_every", "64", "--learn", "0"], env=env, capture_output=True)
a = np.load(os.path.join(D, "stufe3_vor", "alt_L0", "ck_000000064.npy")); b = np.load(os.path.join(O, "neu_L0", "ck_000000064.npy"))
ra = [l.split(",")[:12] for l in open(os.path.join(D, "stufe3_vor", "alt_L0", "task_log.csv"))]
rb = [l.split(",")[:12] for l in open(os.path.join(O, "neu_L0", "task_log.csv"))]
res["V0_V2_gleich"] = bool(np.array_equal(a, b) and ra == rb)
# Loesungen und Geburtserbgut wiederherstellen
soup = np.load(os.path.join(D, "stufe3_vorlauf", "AF", "ck_000000768.npy")); ns = 128 * 128
geno = soup[2 * ns:3 * ns].copy(); ph = np.zeros_like(geno); ok = np.zeros(ns, np.bool_)
learn_all(geno, 2, 1024, 20261021, ph, ok)
idx = np.where(ok)[0]; sol = ph[idx]; gb = geno[idx]
alt = np.load(os.path.join(D, "stufe3_ursache", "loesungen.npy"))
res["loesungen_wie_zuvor"] = bool(np.array_equal(np.unique(sol, axis=0), alt)); res["n"] = int(len(idx))
np.save(os.path.join(O, "loesungen.npy"), sol); np.save(os.path.join(O, "geburtserbgut.npy"), gb)
# K Kopiertest
def kopier(arr):
    tapes = np.concatenate([arr, arr[:, ::-1].copy()]); out = np.zeros(len(tapes), np.int64)
    S.selfrep(tapes, np.arange(len(tapes), dtype=np.int64), 4242, K, out)
    f = out[:len(arr)] >= 5; r = out[len(arr):] >= 5
    return dict(vor=int(f.sum()), rueck=int(r.sum()), eine=int((f | r).sum()), werte_vor=out[:len(arr)].tolist(), werte_rueck=out[len(arr):].tolist())
res["K_geburt"] = kopier(gb); res["K_loesung"] = kopier(sol)
res["K1"] = res["K_geburt"]["eine"] >= 12; res["K2"] = res["K_loesung"]["eine"] <= 4
# Lernen
LIV = 64; rep = lambda arr, k: np.repeat(arr, k, axis=0)
def rate(arr, lv1, lv2, B1, Btot, tag, k=LIV):
    pr = rep(arr, k); o = np.zeros(len(pr), np.bool_); leben(pr, lv1, lv2, B1, Btot, 777, tag, o)
    return dict(erfolge=int(o.sum()), leben=int(len(o)), anteil=float(o.mean()), je_programm=o.reshape(len(arr), k).sum(1).tolist())
L = {}
L["3x_256"] = rate(sol, 8, -1, 0, 256, 1); L["3x_1024"] = rate(sol, 8, -1, 0, 1024, 2)
L["4x_256"] = rate(sol, 11, -1, 0, 256, 3); L["4x_1024"] = rate(sol, 11, -1, 0, 1024, 4)
L["2x1_1024"] = rate(sol, 9, -1, 0, 1024, 5)
res["L"] = L
res["L1"] = 0.2 <= L["3x_256"]["anteil"] <= 0.7; res["L2"] = L["4x_1024"]["anteil"] < L["3x_256"]["anteil"]; res["L3"] = L["2x1_1024"]["anteil"] <= 0.02
G = {}
for nm, lv in [("2x", 2), ("3x", 8), ("4x", 11), ("2x1", 9)]: G[nm] = rate(gb, lv, -1, 0, 1024, 10 + lv)
res["G"] = G; res["G1"] = 0.02 <= G["2x"]["anteil"] <= 0.4; res["G2"] = G["3x"]["anteil"] < 0.02
SS = dict(direkt=rate(gb, 8, -1, 0, 1024, 50), trittstein=rate(gb, 2, 8, 512, 1024, 50))
res["S"] = SS
res["S1"] = SS["trittstein"]["erfolge"] >= 10 and SS["trittstein"]["erfolge"] >= 2 * SS["direkt"]["erfolge"]
# Stichprobe der Population (nur Beschreibung)
pi = np.random.default_rng(7).choice(ns, 512, replace=False); pg = geno[pi]
P = {}
for nm, lv in [("2x", 2), ("3x", 8), ("4x", 11), ("2x1", 9)]: P[nm] = rate(pg, lv, -1, 0, 1024, 100 + lv, k=4)
P["S_direkt"] = rate(pg, 8, -1, 0, 1024, 150, k=4); P["S_trittstein"] = rate(pg, 2, 8, 512, 1024, 150, k=4)
P["K"] = kopier(pg[:128])
for d in P.values(): d.pop("je_programm", None); d.pop("werte_vor", None); d.pop("werte_rueck", None)
res["Population"] = P
json.dump(res, open(os.path.join(O, "ursache2.json"), "w"), indent=1)
kurz = {k: v for k, v in res.items() if k in ("V0_hand4x", "V0_V2_gleich", "loesungen_wie_zuvor", "n", "K1", "K2", "L1", "L2", "L3", "G1", "G2", "S1")}
print(json.dumps(kurz))
