import sys, json, numpy as np
from scipy.stats import mannwhitneyu
# Aufruf: python stufe3_zweig_auswertung.py zweig.npz spur2.npz ausgabe.json
z = np.load(sys.argv[1]); s2 = np.load(sys.argv[2]); E = {}
ex = z["ex"]; ev = z["ev"]; nd = z["z_ndist"]; nv = z["z_nval"]; ZB = z["ZB"]; m = len(ex)
ZUST = ["vor", "a_sofort", "a_1024", "r_1024", "a_4096", "r_4096"]
# Z0 Nachspielen gleich spur2
ns = z["nsnap"]; P = z["snapZ"]; P2 = s2["snapP"]
E["Z0_gleich_leben"] = int(sum(np.array_equal(P[i, :ns[i]], P2[i, :ns[i]]) for i in range(m))); E["Z0_von"] = m
E["schnappschuesse_verglichen"] = int(ns.sum())
E["Z1_leben_mit_E1"] = int(ex[:, 0].sum()); E["leben_mit_N1"] = int(ex[:, 1].sum())
def q(e, s, nur_vor_pos=True):
    w = ex[:, e] & (nd[:, e, 0] > 0)
    return nd[w, e, s] / nd[w, e, 0]
for e, name in [(0, "E1"), (1, "N1")]:
    w = ex[:, e]
    E[f"{name}_vor_ndist0"] = int((w & (nd[:, e, 0] == 0)).sum())
    E[f"{name}_median_q"] = {ZUST[s]: float(np.median(q(e, s))) for s in range(1, 6)}
    E[f"{name}_ndist_median"] = {ZUST[s]: float(np.median(nd[w, e, s])) for s in range(6)}
    E[f"{name}_anteil_ohne_ziel"] = {ZUST[s]: round(float((nv[w, e, s] == 0).mean()), 4) for s in range(6)}
    E[f"{name}_zeitpunkt_quartile"] = [float(np.percentile(ev[w, e, 0], p_)) for p_ in (0, 25, 50, 75, 100)]
    E[f"{name}_auf_weg_anteil"] = float((ev[w, e, 5] == 1).mean())
    E[f"{name}_bits_mittel"] = {ZUST[s]: round(float(ZB[w, e, s].mean()), 3) for s in range(6)}
E["Z2_median_q_E1_sofort"] = E["E1_median_q"]["a_sofort"]
E["Z3_median_q_N1_sofort"] = E["N1_median_q"]["a_sofort"]
u = mannwhitneyu(q(0, 1), q(1, 1), alternative="less"); E["Z4_mwu_p"] = float(u.pvalue); E["Z4_mwu_U"] = float(u.statistic)
w0 = ex[:, 0] & (nd[:, 0, 0] > 0)
E["Z5_E1_sofort_ohne_ziel_anteil"] = float((nv[w0, 0, 1] == 0).mean())
E["Z5_E1_sofort_ohne_ziel_anteil_alle_E1"] = float((nv[ex[:, 0], 0, 1] == 0).mean())
a4 = nd[ex[:, 0], 0, 4]; r4 = nd[ex[:, 0], 0, 5]
E["Z6_paare"] = int(len(a4)); E["Z6_a_kleiner_r"] = int((a4 < r4).sum()); E["Z6_gleich"] = int((a4 == r4).sum()); E["Z6_a_groesser_r"] = int((a4 > r4).sum())
E["Z6_anteil_a_kleiner_r"] = float((a4 < r4).mean())
E["Z6_anteil_ohne_gleichstand"] = float((a4 < r4).sum() / max(1, (a4 != r4).sum()))
a1 = nd[ex[:, 0], 0, 2]; r1 = nd[ex[:, 0], 0, 3]
E["nach1024_a_kleiner_gleich_groesser"] = [int((a1 < r1).sum()), int((a1 == r1).sum()), int((a1 > r1).sum())]
b4 = nd[ex[:, 1], 1, 4]; c4 = nd[ex[:, 1], 1, 5]
E["N1_nach4096_a_kleiner_gleich_groesser"] = [int((b4 < c4).sum()), int((b4 == c4).sum()), int((b4 > c4).sum())]
E["Z7_median_r4096_durch_vor_E1"] = E["E1_median_q"]["r_4096"]
E["Z8_median_bitgewinn_E1"] = float(np.median(ev[ex[:, 0], 0, 4]))
E["bitgewinn_E1_verteilung"] = {int(k): int(v) for k, v in zip(*np.unique(ev[ex[:, 0], 0, 4], return_counts=True))}
E["Regel1_sofortwirkung"] = bool(E["Z2_median_q_E1_sofort"] <= 0.5 and E["Z4_mwu_p"] < 0.01)
E["Regel2_folgewirkung"] = bool(E["Z6_anteil_a_kleiner_r"] >= 0.6)
E["Regel3_prozess"] = bool((not E["Regel2_folgewirkung"]) and E["Z7_median_r4096_durch_vor_E1"] <= 0.5)
json.dump(E, open(sys.argv[3], "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: E[k] for k in ["Z0_gleich_leben", "Z1_leben_mit_E1", "Regel1_sofortwirkung", "Regel2_folgewirkung", "Regel3_prozess"]}))
