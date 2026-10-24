import sys, os, json, glob
# Aufruf: python stufe3_einpflanzen_auswertung.py <ordner mit arme/, einlauf_s*.json> ausgabe.json
B = sys.argv[1]; E = {}
arme = {os.path.basename(f)[:-5]: json.load(open(f)) for f in glob.glob(os.path.join(B, "arme", "*.json"))}
def wert(a, ep, k):
    for r in a["reihe"]:
        if r["epochen"] == ep: return r[k]
    return None
tab = {}
for n, a in sorted(arme.items()):
    tab[n] = {f"g2x_{e}": wert(a, e, "g2x") for e in (0, 64, 128, 256, 512)}
    tab[n].update(exakt_512=wert(a, 512, "exakt"), kopie_512=[wert(a, 512, "kopie_ok"), wert(a, 512, "kopie_n")],
                  pass_512=wert(a, 512, "pass_frac"), pheno_full_512=wert(a, 512, "pheno_full"), g2x_max=max(r["g2x"] for r in a["reihe"]), sek=a["sek"])
E["tabelle"] = tab
for s in (1, 2):
    p = os.path.join(B, f"einlauf_s{s}.json")
    if os.path.exists(p):
        j = json.load(open(p)); E[f"einlauf_s{s}"] = dict(sek_je_epoche=j["sek_je_epoche"], pass_ende=j["pass_verlauf"][-1], messung=j["messung_nach_einlauf"])
haupt_k = [n for n in arme if n.startswith("haupt_") and "_kand_" in n]; haupt_e = [n for n in arme if n.startswith("haupt_") and "_eltern_" in n]
g512 = {n: tab[n]["g2x_512"] for n in arme}
n_k = len(haupt_k); erh = sum(g512[n] > 0 for n in haupt_k); verl = sum(g512[n] == 0 for n in haupt_k)
ausb = sum(g512[n] > 8 and g512[n] > tab[n]["g2x_64"] for n in haupt_k)
E["hauptbedingung"] = dict(kandidatenlaeufe=n_k, g2x_ueber_0=erh, g2x_gleich_0=verl, g2x_ueber_8_und_steigend=ausb,
                          g2x_ueber_8=sum(g512[n] > 8 for n in haupt_k))
if erh >= 6 and ausb >= 5: les = "Ausbreitung"
elif erh >= 6: les = "Erhalt"
elif verl >= 6: les = "Verlust"
else: les = "gemischt"
E["Lesart"] = les
E["E1"] = all(0.0015 <= E[f"einlauf_s{s}"]["pass_ende"][1] <= 0.004 for s in (1, 2) if f"einlauf_s{s}" in E)
E["E2_erhalt"] = erh >= 6
E["E3_ausbreitung"] = les == "Ausbreitung"
E["E4_eltern_max_g2x_512"] = max(g512[n] for n in haupt_e) if haupt_e else None
E["E4"] = all(g512[n] <= 1 for n in haupt_e)
ex = sum((tab[n]["exakt_512"] or 0) > 0 for n in haupt_k)
E["E5_exakt_laeufe"] = ex; E["E5"] = ex < erh
ko = [tab[n]["kopie_512"][0] / tab[n]["kopie_512"][1] for n in haupt_k if g512[n] > 0 and tab[n]["kopie_512"][1] > 0]
E["E6_mittel_kopieanteil"] = sum(ko) / len(ko) if ko else None; E["E6"] = bool(ko) and E["E6_mittel_kopieanteil"] >= 0.8
d1 = [n for n in arme if n.startswith("erg_") and "_kand_" in n and "_d1_" in n]; d64 = [n for n in arme if n.startswith("erg_") and "_kand_" in n and "_d64_" in n]
E["E7"] = sum(g512[n] == 0 for n in d1) >= 1; E["E7_werte"] = {n: g512[n] for n in d1}
E["E8"] = all(g512[n] > 64 for n in d64) and len(d64) == 2; E["E8_werte"] = {n: g512[n] for n in d64}
json.dump(E, open(sys.argv[2], "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: E[k] for k in ["hauptbedingung", "Lesart", "E1", "E4", "E5", "E6", "E7", "E8"]}, ensure_ascii=False))
