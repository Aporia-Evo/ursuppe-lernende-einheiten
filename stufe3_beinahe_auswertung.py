
import json, os, glob, sys
import numpy as np
L = sys.argv[1] if len(sys.argv) > 1 else r"C:\Users\joach\Documents\ursuppe_2b\stufe3_beinahe_lauf"
SEEDS = [21, 22, 23]
EP = 768 + 64
arme = {}
for f in sorted(glob.glob(os.path.join(L, "arme", "*.json"))):
    j = json.load(open(f)); arme[j["name"]] = j
res = {}
for n, j in arme.items():
    r = j["reihe"]
    # Spalten: ep relativ, phase (0 mutation, 1 interaktion), slot, label, selfrep (-1 = nicht gemessen, weil nicht neu), neu
    e = np.array([[x[0] - EP, 0 if x[1] == "mutation" else 1, x[2], x[3], x[4], x[5]] for x in j["ereignisse"]], dtype=np.int64).reshape(-1, 6)
    end = r[-1]
    neu_k = e[(e[:, 5] == 1) & (e[:, 4] >= 5)]
    # Konsistenz: Zuwachs von g21 zwischen Messungen darf Zahl der Uebergaenge nicht uebersteigen
    verstoss = 0
    for a, b in zip(r[:-1], r[1:]):
        k = int(((e[:, 0] >= a["epochen"]) & (e[:, 0] < b["epochen"])).sum())
        if b["g21"] - a["g21"] > k: verstoss += 1
    res[n] = dict(seed=j["seed"], typ=j["typ"], learn=j["learn"], sek=round(j["sek"]),
        g21_end=end["g21"], kopie_ok_end=end["kopie_ok"], kopie_n_end=end["kopie_n"], g21k_end=end["g21k"],
        erhalt=end["g21k"] > 0, ausbreitung=end["g21k"] >= 1000,
        n_ereignisse=int(len(e)), n_neu=int((e[:, 5] == 1).sum()), n_neu_kopierend=int(len(neu_k)),
        n_kopierend_alle=int((e[:, 4] >= 5).sum()),
        erstes_neu_kopierend=(neu_k[0].tolist() if len(neu_k) else None),
        neu_kopierend_markiert=int((neu_k[:, 3] == 1).sum()) if len(neu_k) else 0,
        neu_kopierend_phase_mut=int((neu_k[:, 1] == 0).sum()) if len(neu_k) else 0,
        entstehung=(j["typ"] == "B" and len(neu_k) > 0),
        markiert_end=end["markiert"], markiert_loeser_end=end["markiert_loeser"],
        pass_end=end["pass_frac"], pheno_voll_end=end["pheno_voll"],
        exakt_B_end=end["exakt_B"], exakt_V_end=end["exakt_V"],
        max_abweichung_prot=max(x["abweichung_prot"] for x in r), konsistenz_verstoesse=verstoss,
        g21k_max=max(x["g21k"] for x in r))
def zaehl(pred, typ, L_):
    ok = [s for s in SEEDS if f"{typ}{L_}_s{s}" in res and pred(res[f"{typ}{L_}_s{s}"])]
    da = [s for s in SEEDS if f"{typ}{L_}_s{s}" in res]
    return len(ok), len(da)
E = {}
E["E1 V0 Ausbreitung"] = zaehl(lambda x: x["ausbreitung"], "V", 0)
E["E2 V256 Ausbreitung"] = zaehl(lambda x: x["ausbreitung"], "V", 256)
E["E3 B0 Entstehung"] = zaehl(lambda x: x["entstehung"], "B", 0)
E["E4 B256 Entstehung"] = zaehl(lambda x: x["entstehung"], "B", 256)
E["E6 B0 markiert>=1000"] = zaehl(lambda x: x["markiert_end"] >= 1000, "B", 0)
E["E7 B256 pass>=0.8"] = zaehl(lambda x: x["pass_end"] >= 0.8, "B", 256)
wirk = {}
for typ in "BV":
    h = f = gl = 0; n = 0
    for s in SEEDS:
        a, b = f"{typ}256_s{s}", f"{typ}0_s{s}"
        if a in res and b in res:
            n += 1; x, y = res[a]["g21k_end"], res[b]["g21k_end"]
            h += y > x; f += x > y; gl += x == y
    wirk[typ] = dict(n=n, L0_hoeher=h, L256_hoeher=f, gleich=gl,
        lesart=("Lernen hemmt" if h >= 3 else "Lernen fördert" if f >= 3 else "unentschieden"))
E["E5 B Lernen hemmt"] = (wirk["B"]["L0_hoeher"], wirk["B"]["n"])
out = dict(arme=res, vorhersagen={k: dict(erfuellt=v[0], von=v[1], ergebnis=("erfüllt" if v[0] >= 3 else ("gemischt" if v[0] == 2 else "nicht erfüllt"))) for k, v in E.items()}, wirkung=wirk)
json.dump(out, open(os.path.join(L, "beinahe_auswertung.json"), "w"), indent=1, ensure_ascii=False)
for n, x in res.items():
    print(n, {k: x[k] for k in ["g21_end", "kopie_ok_end", "kopie_n_end", "g21k_end", "g21k_max", "n_neu", "n_neu_kopierend", "markiert_end", "pass_end", "pheno_voll_end", "max_abweichung_prot", "konsistenz_verstoesse", "sek"]})
for k, v in out["vorhersagen"].items(): print(k, v)
print(wirk)
