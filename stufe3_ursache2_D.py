import sys, os, json, numpy as np, numba as nb
from numba import njit, prange
D = r"C:\Users\joach\Documents\ursuppe_2b"; sys.path.insert(0, D)
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; STEPS = 4096; O = os.path.join(D, "stufe3_ursache2"); nb.set_num_threads(12)

@njit(parallel=True, cache=True)
def spur(progs, level, B, seed, tag, drift, ok, s0, s1):
    m = progs.shape[0]
    for i in prange(m):
        buf = np.zeros(N2, np.uint8); cand = np.empty(T, np.uint8); ph = np.empty(T, np.uint8)
        for j in range(T): ph[j] = progs[i, j]
        ps, mk, c = S.score_bits16(ph, level, STEPS, K, buf, 0, False); s0[i] = ps
        r = S.h3(seed, tag, i)
        for t in range(B):
            if ps >= 128: break
            r = S.smix(r)
            p = np.int64(r % np.uint64(T)); v = np.uint8((r >> np.uint64(8)) & np.uint64(255))
            for j in range(T): cand[j] = ph[j]
            cand[p] = v
            if drift:
                b, mk, c = S.score_bits16(cand, level, STEPS, K, buf, ps, False)
                if b >= ps:
                    for j in range(T): ph[j] = cand[j]
                    ps = b
            else:
                b, mk, c = S.score_bits16(cand, level, STEPS, K, buf, 128, False)
                if b >= 128:
                    for j in range(T): ph[j] = cand[j]
                    ps = b
        s1[i] = ps; ok[i] = ps >= 128

sol = np.load(os.path.join(O, "loesungen.npy")); u = np.load(os.path.join(D, "stufe3_ursache", "loesungen.npy")); C = np.load(os.path.join(D, "stufe3_ursache", "zaehlung.npy"))
n_i = np.array([C[np.where((u == s).all(1))[0][0], 0, 0] for s in sol])
analyt = float(np.mean(1 - (1 - n_i / 16384.0) ** 256))
pr = np.repeat(sol, 64, axis=0); res = dict(n_ersetz=n_i.tolist(), analytisch=analyt)
for nm, dr in [("echt", True), ("ohne_drift", False)]:
    ok = np.zeros(len(pr), np.bool_); s0 = np.zeros(len(pr), np.int64); s1 = np.zeros(len(pr), np.int64)
    spur(pr, 8, 256, 777, 1, dr, ok, s0, s1)
    f = ~ok
    res[nm] = dict(erfolge=int(ok.sum()), anteil=float(ok.mean()), erfolglos_bits_gestiegen=float((s1[f] > s0[f]).mean()) if f.any() else None,
                   start_bits_mittel=float(s0.mean()), end_bits_erfolglos_mittel=float(s1[f].mean()) if f.any() else None)
res["D1"] = abs(res["ohne_drift"]["anteil"] - analyt) < 0.1; res["D2"] = bool(res["echt"]["erfolglos_bits_gestiegen"] > 0.5)
res["echt_gleich_L"] = res["echt"]["erfolge"]
json.dump(res, open(os.path.join(O, "nachtrag_D.json"), "w"), indent=1); print(json.dumps(res))
