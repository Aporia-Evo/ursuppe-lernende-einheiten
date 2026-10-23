import sys, json, numpy as np
from scipy.stats import binomtest
# Aufruf: python stufe3_bremse_auswertung.py bremse.npz spur.npz ausgabe.json
z = np.load(sys.argv[1]); s = np.load(sys.argv[2]); E = {}
PD = z["PD"]; gi = z["gi"]; m = len(gi); D0 = PD[gi]; ARME = ["p100", "p025", "p000"]
E["B0_gleich"] = {k: bool(np.array_equal(z["p100_" + k], s[k])) for k in ["endb", "maxf", "snapf", "tsucc", "ninc", "endo"]}
E["pruefung_z0_gleich_PD"] = int((z["z0_dmin"] == D0).sum())
n0 = z["z0_ndist"]
A = {}
for a in ARME:
    Dt = z[a + "_z_dmin"]; nd = z[a + "_z_ndist"]
    erf = z[a + "_tsucc"] >= 0; ann = (Dt <= (D0 - 2)[:, None]).any(1); mind = Dt.min(1)
    w = n0 > 0; ratio = nd[w, 3] / n0[w]
    A[a] = dict(erf=erf, ann=ann, mind=mind, endb=z[a + "_endb"], ratio_all=np.where(n0 > 0, nd[:, 3] / np.maximum(1, n0), np.nan))
    E[a] = dict(erfolge=int(erf.sum()), annaeherung_anteil=float(ann.mean()), annaeherung_leben=int(ann.sum()),
        median_minD_minus_D0=float(np.median(mind - D0)),
        minD_minus_D0_verteilung={int(k): int(v) for k, v in zip(*np.unique(np.clip(mind - D0, -10, 10), return_counts=True))},
        median_ndist_ende_durch_start=float(np.median(ratio)),
        ndist_median_ueber_zeit=[float(np.median(n0))] + [float(np.median(nd[:, j])) for j in range(4)],
        ohne_ziel_ende_anteil=float((nd[:, 3] == 0).mean()),
        maxf_median=float(np.median(z[a + "_maxf"])), maxf_verteilung={int(k): int(v) for k, v in zip(*np.unique(z[a + "_maxf"], return_counts=True))},
        bits_mittel_ende=float(z[a + "_endb"].mean()), bits_mittel_start=float(z[a + "_snapB"][:, 0].mean()),
        bits_mittel_ueber_zeit=[round(float(z[a + "_snapB"][:, j].mean()), 3) for j in range(17)],
        median_angenommen=float(np.median(z[a + "_nimp"] + z[a + "_nneu"])), median_verbesserungen=float(np.median(z[a + "_nimp"])),
        median_neutral_angenommen=float(np.median(z[a + "_nneu"])), median_muenze_abgelehnt=float(np.median(z[a + "_nmz"])),
        wegvorschlaege=int(z[a + "_nw"].sum()), weg_abgelehnt_bits=int(z[a + "_nwb"].sum()), weg_abgelehnt_kopie=int(z[a + "_nwk"].sum()), weg_abgelehnt_muenze=int(z[a + "_nwm"].sum()),
        byte_drift_median_ende=float(np.median(z[a + "_endo"])))
def mcnemar(x, y):
    b = int((x & ~y).sum()); c = int((~x & y).sum())
    return dict(nur_025=b, nur_100=c, p=float(binomtest(b, b + c, 0.5).pvalue) if b + c > 0 else 1.0)
def vorzeichen(x, y, kleiner_besser):
    g = (x < y) if kleiner_besser else (x > y); l = (x > y) if kleiner_besser else (x < y)
    b = int(g.sum()); c = int(l.sum())
    return dict(besser_025=b, schlechter_025=c, gleich=int(m - b - c), p=float(binomtest(b, b + c, 0.5).pvalue) if b + c > 0 else 1.0)
P, Q = A["p025"], A["p100"]
E["vergleich_erfolge"] = mcnemar(P["erf"], Q["erf"])
E["vergleich_annaeherung"] = mcnemar(P["ann"], Q["ann"])
E["vergleich_minD"] = vorzeichen(P["mind"], Q["mind"], True)
E["vergleich_bits_ende"] = vorzeichen(P["endb"], Q["endb"], False)
ok = ~np.isnan(P["ratio_all"]) & ~np.isnan(Q["ratio_all"])
E["vergleich_zielerhalt"] = vorzeichen(P["ratio_all"][ok], Q["ratio_all"][ok], False) | {"n": int(ok.sum())}
mehr_ziel = E["p025"]["median_ndist_ende_durch_start"] > E["p100"]["median_ndist_ende_durch_start"]
mehr_erf = E["p025"]["erfolge"] > E["p100"]["erfolge"] and E["vergleich_erfolge"]["p"] < 0.05
ann_mehr = E["p025"]["annaeherung_anteil"] > E["p100"]["annaeherung_anteil"] and E["vergleich_annaeherung"]["p"] < 0.05
ann_weniger = E["p025"]["annaeherung_anteil"] < E["p100"]["annaeherung_anteil"] and E["vergleich_annaeherung"]["p"] < 0.05
bits_weniger = E["vergleich_bits_ende"]["schlechter_025"] > E["vergleich_bits_ende"]["besser_025"] and E["vergleich_bits_ende"]["p"] < 0.05
L1 = bool((mehr_erf or ann_mehr) and mehr_ziel)
L2 = bool(mehr_ziel and not ann_mehr and not (E["p025"]["erfolge"] > E["p100"]["erfolge"]) and (ann_weniger or bits_weniger))
alle0 = all(E[a]["erfolge"] == 0 for a in ARME)
L3 = bool(alle0 and not L1 and not L2)
E["Lesart"] = dict(L1_bremse_hilft=L1, L2_bremse_blockiert=L2, L3_begrenzt=L3, alle_arme_null_erfolge=alle0,
    teilbedingungen=dict(mehr_zielerhalt=bool(mehr_ziel), mehr_erfolg_sig=bool(mehr_erf), mehr_annaeherung_sig=bool(ann_mehr), weniger_annaeherung_sig=bool(ann_weniger), weniger_bits_sig=bool(bits_weniger)))
json.dump(E, open(sys.argv[3], "w"), indent=1, ensure_ascii=False)
print(json.dumps({"B0": E["B0_gleich"], "erfolge": {a: E[a]["erfolge"] for a in ARME}, "Lesart": E["Lesart"]}, ensure_ascii=False))
