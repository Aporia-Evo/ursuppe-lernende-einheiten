import sys, os, json, glob
# Aufruf: python stufe3_nische3_auswertung.py <lauf-ordner> ausgabe.json
B = sys.argv[1]; E = {}
arme = {os.path.basename(f)[:-5]: json.load(open(f)) for f in glob.glob(os.path.join(B, "arme", "*.json"))}
st = json.load(open(os.path.join(B, "status.json")))
E["N0"] = all(t["gleich"] for t in st["tests"].values()); E["tests"] = st["tests"]
def reihe(n, key, nische): return [(r["epochen"], r[key][nische]) for r in arme[n]["reihe"]]
def am(n, key, nische, ep):
    for e_, v in reihe(n, key, nische):
        if e_ == ep: return v
tab = {}
for n in sorted(arme):
    g3 = reihe(n, "g_eigen", 3); g4 = reihe(n, "g_eigen", 4)
    erst3 = next((e_ for e_, v in g3 if v > 0), None); erst4 = next((e_ for e_, v in g4 if v > 0), None)
    r = arme[n]["reihe"]
    tab[n] = dict(vollstaendig=not arme[n].get("teil", False), epochen=r[-1]["epochen"], g3x_max=max(v for _, v in g3), g3x_ende=g3[-1][1], g3x_erst=erst3,
                  g3x_bei={ep: am(n, "g_eigen", 3, ep) for ep in (256, 512, 768, 1024)},
                  g2x_n3_bei={ep: am(n, "g2x", 3, ep) for ep in (256, 512, 768, 1024)}, g2x_n2_ende=r[-1]["g2x"][2],
                  g_eigen_ende=r[-1]["g_eigen"], g2x1_max=max(v for _, v in g4), g2x1_erst=erst4,
                  muster_n3_bei={ep: next((x["n3_muster"] for x in r if x["epochen"] == ep), None) for ep in (256, 512, 768, 1024)},
                  kopie_n3_ende=[r[-1]["n3_kopie_ok"], r[-1]["n3_kopie_n"]], pass_ende=r[-1]["pass_frac"], sek=arme[n]["sek"])
E["tabelle"] = tab
K = [n for n in arme if n.startswith("K256")]; EL = [n for n in arme if n.startswith("E256")]; K0 = [n for n in arme if n.startswith("K0")]
ent = sum(tab[n]["g3x_max"] > 0 for n in K); ueb = sum((tab[n]["g3x_ende"] or 0) >= 1000 for n in K); nein = all(tab[n]["g3x_max"] == 0 for n in K)
E["Lesart"] = "Uebernahme" if ueb >= 2 else ("Entstehen" if ent >= 2 else ("Nein" if nein else "vereinzelt"))
E["K256_mit_g3x"] = ent; E["K256_g3x_ueber_1000_ende"] = ueb
E["K0_mit_g3x"] = sum(tab[n]["g3x_max"] > 0 for n in K0); E["E256_mit_g3x"] = sum(tab[n]["g3x_max"] > 0 for n in EL)
E["Lernen_noetig"] = bool(ent >= 2 and E["K0_mit_g3x"] == 0)
E["N1"] = all((tab[n]["g2x_n3_bei"][1024] or 0) > 100 for n in K) and len(K) == 4
E["N2"] = E["Lesart"] in ("Entstehen", "Uebernahme"); E["N3"] = E["Lesart"] == "Uebernahme"
E["N4"] = E["E256_mit_g3x"] == 0; E["N5"] = E["K0_mit_g3x"] <= 1
E["N6"] = sum(tab[n]["g2x1_max"] > 0 for n in K) >= 2; E["N6_zahl"] = sum(tab[n]["g2x1_max"] > 0 for n in K)
E["N7"] = all(tab[n]["g2x_n2_ende"] > 14000 for n in K)
json.dump(E, open(sys.argv[2], "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: E[k] for k in ["Lesart", "K256_mit_g3x", "K0_mit_g3x", "E256_mit_g3x", "N0", "N1", "N4", "N5", "N6", "N7"]}, ensure_ascii=False))
