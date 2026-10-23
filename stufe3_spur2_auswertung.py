import sys, json, numpy as np
# Aufruf: python stufe3_spur2_auswertung.py spur2.npz spur.npz ausgabe.json
z = np.load(sys.argv[1]); z0 = np.load(sys.argv[2]); E = {}
PD = z["PD"]; gi = z["gi"]; m = len(gi); D0 = PD[gi]
# Q0 Wiederholung
felder = ["snapf", "snapo", "tsucc", "endb", "maxf", "tmaxf", "ninc", "ndec", "tnah", "probe", "endf", "endo"]
E["Q0_gleich"] = {k: bool(np.array_equal(z[k], z0[k])) for k in felder}
# Q1 bis Q3 Wegvorschläge
nw, nwb, nwk = z["nw"], z["nwb"], z["nwk"]
E["Q1_median_wegvorschlaege"] = float(np.median(nw)); E["wegvorschlaege_verteilung_quartile"] = [float(np.percentile(nw, q)) for q in (0, 25, 50, 75, 100)]
E["Q2_anteil_abgelehnt_gepoolt"] = float((nwb + nwk).sum() / max(1, nw.sum()))
E["anteil_abgelehnt_median_je_leben"] = float(np.median((nwb + nwk)[nw > 0] / nw[nw > 0]))
E["Q3_summe_abgelehnt_bits"] = int(nwb.sum()); E["Q3_summe_abgelehnt_kopie"] = int(nwk.sum()); E["summe_wegvorschlaege"] = int(nw.sum())
E["pruefung_angenommen_gleich_ninc"] = bool(np.array_equal(nw - nwb - nwk, z["ninc"]))
# Ziele
Dt = z["z_dmin"]; ho = z["z_horig"]; go = z["z_gorig"]; nval = z["z_nval"]; ndist = z["z_ndist"]; nmin = z["z_nmin"]
E["pruefung_D0_gleich_PD"] = int((Dt[:, 0] == D0).sum())
E["zustaende_ohne_ziel"] = int((Dt >= 999).sum())
hoe = np.where(go == 1, ho, 999)
def ann(schwelle, hvar):
    c = (Dt[:, 1:] <= (D0 - schwelle)[:, None]) & (Dt[:, 1:] < hvar[:, 1:])
    return c
for name, hv in [("gueltig", hoe), ("woertlich", ho)]:
    for s in (2, 1):
        c = ann(s, hv); jl = c.any(1)
        lauf = np.zeros(m, np.int64)
        for i in range(m):
            best = cur = 0
            for v in c[i]:
                cur = cur + 1 if v else 0; best = max(best, cur)
            lauf[i] = best
        E[f"annaeherung_{name}_D0minus{s}"] = dict(leben=int(jl.sum()), anteil=float(jl.mean()),
            laengste_folge_verteilung={int(k): int(v) for k, v in zip(*np.unique(lauf[jl], return_counts=True))} if jl.any() else {})
a2 = E["annaeherung_gueltig_D0minus2"]["anteil"]
E["Lesart"] = "ja" if a2 >= 0.05 else ("nein" if a2 < 0.01 else "selten")
dmin1 = np.where(Dt[:, 1:] >= 999, 999, Dt[:, 1:]).min(1)
E["Q5_median_minD_minus_D0"] = float(np.median(dmin1 - D0))
E["minD_minus_D0_verteilung"] = {int(k): int(v) for k, v in zip(*np.unique(np.clip(dmin1 - D0, -10, 10), return_counts=True))}
dend = Dt[:, 16] - D0
E["Q6_median_Dende_minus_D0"] = float(np.median(dend))
E["Dende_minus_D0_verteilung"] = {int(k): int(v) for k, v in zip(*np.unique(np.clip(dend, -10, 10), return_counts=True))}
E["Q7_anteil_zielwechsel_ende"] = float((hoe[:, 16] > Dt[:, 16]).mean())
E["anteil_urspruengliche_konstruktion_ungueltig_ende"] = float((go[:, 16] == 0).mean())
E["zielwechsel_ueber_zeit"] = [round(float((hoe[:, t] > Dt[:, t]).mean()), 4) for t in range(17)]
r = nval[:, 16] / np.maximum(1, nval[:, 0])
E["Q8_median_nval_verhaeltnis"] = float(np.median(r))
E["nval_median_ueber_zeit"] = [float(np.median(nval[:, t])) for t in range(17)]
E["ndist_median_ueber_zeit"] = [float(np.median(ndist[:, t])) for t in range(17)]
E["nmin_median_ueber_zeit"] = [float(np.median(nmin[:, t])) for t in range(17)]
E["D_mittel_ueber_zeit"] = [round(float(np.mean(np.minimum(Dt[:, t], 99))), 3) for t in range(17)]
# Funktion
KIND = np.full(256, 11, np.int64)
for ch, k in zip("[]+-.,<>{}", range(10)): KIND[ord(ch)] = k
KIND[0] = 10
P = z["snapP"]; onp = np.zeros((m, 64), bool)
# Wegpositionen aus dem ursprünglichen Ziel: Stellen, an denen Start und erste Zielkonstruktion abweichen
onp_src = None
try:
    import os
    dz = np.load(os.path.join(os.path.dirname(sys.argv[1]), "distanz.npz")); val = dz["dsub"] < 999
    G0 = dz["G"][val]; Tg = dz["best"][val]
    for i in range(m): onp[i] = G0[gi[i]] != Tg[gi[i]]
    onp_src = "distanz.npz"
except Exception as e:
    onp_src = "fehlt: " + str(e)[:80]
E["wegpositionen_quelle"] = onp_src
kl = KIND[P]; kd = ((kl[:, 16] != kl[:, 0]) & ~onp).sum(1); bd = ((P[:, 16] != P[:, 0]) & ~onp).sum(1)
E["Q9_median_befehlsklassen_drift_ende"] = float(np.median(kd))
E["befehlsklassen_drift_verteilung"] = {int(k): int(v) for k, v in zip(*np.unique(kd, return_counts=True))}
E["byte_drift_median_ende_pruefung"] = float(np.median(bd))
E["befehlsklassen_drift_mittel_ueber_zeit"] = [round(float((((kl[:, t] != kl[:, 0]) & ~onp).sum(1)).mean()), 3) for t in range(17)]
outs = z["outs"]
E["Q10_anteil_ausgaben_geaendert_ende"] = float((outs[:, 16] != outs[:, 0]).any(1).mean())
E["ausgaben_geaendert_ueber_zeit"] = [round(float((outs[:, t] != outs[:, 0]).any(1).mean()), 4) for t in range(17)]
cop = z["z_cop"]
E["Q11_alle_zustaende_kopieren"] = bool((cop >= 5).all()); E["zustaende_kopie_unter5"] = int((cop < 5).sum())
B = z["snapB"]
E["bits_mittel_ueber_zeit"] = [round(float(B[:, t].mean()), 3) for t in range(17)]
E["bits_ende_hoeher_gleich_niedriger"] = [int((B[:, 16] > B[:, 0]).sum()), int((B[:, 16] == B[:, 0]).sum()), int((B[:, 16] < B[:, 0]).sum())]
json.dump(E, open(sys.argv[3], "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: E[k] for k in ["Q0_gleich", "Q1_median_wegvorschlaege", "Q2_anteil_abgelehnt_gepoolt", "Lesart"]}, ensure_ascii=False))
