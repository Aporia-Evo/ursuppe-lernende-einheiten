
import sys, os, json, numpy as np
D = sys.argv[1]; L = os.path.join(D, "stufe3_beinahe_lauf"); sys.argv = [sys.argv[0], D]
sys.path.insert(0, D)
import vererbung as VB
aus = json.load(open(os.path.join(L, "beinahe_auswahl.json"))); tp = json.load(open(os.path.join(L, "transfer", "pruefung.json")))
h = lambda s: np.frombuffer(bytes.fromhex(s), np.uint8).copy()
pB = h(aus["beinahe_hex"]); pV = h(aus["voll_hex"]); pN = pV.copy(); pN[14] = 0xbc
bekannt = {"B": pB, "V": pV, "N": pN, "T4": h(tp["4_B_beide"]["hex"]), "G": h(tp["5_G"]["hex"])}
soll = {"B": (15, 15, "vererbt Nullfall"), "V": (16, 0, "einseitig"), "N": (15, 15, "vererbt Nullfall"), "T4": (16, 16, "vererbt voll"), "G": (16, 16, "vererbt voll")}
out = {"teil1": {}}; ok_all = True; abw = []
for nm, X in bekannt.items():
    r = VB.test(X); out["teil1"][nm] = r; g0 = r["generationen"][0]; bz = g0["beziehung"]
    werte = dict(k=r["k"] == soll[nm][0], k_produkt=g0["k_produkt"] == soll[nm][1], beziehung=((bz["art"] == "umkehr_abschnitt" and bz.get("enthaelt_10_53", False)) or (bz["art"] == "ganz_umgekehrt" and bz.get("gleich_umkehr_10_53", False))), zyklus=r["zyklus"] == 2, einstufung=r["einstufung"] == soll[nm][2])
    r["soll_erfuellt"] = werte
    if not all(werte.values()): ok_all = False; abw.append((nm, werte))
    print(nm, "k", r["k"], "kP", g0["k_produkt"], "bez", bz, "zyklus", r["zyklus"], r["einstufung"], werte, flush=True)
out["teil1_ok"] = ok_all; out["teil1_abweichungen"] = abw
if ok_all:
    wc = json.load(open(os.path.join(L, "wettstreit_c.json")))
    v27 = []
    for s, v in wc["N"]["voll_varianten"]:
        X = pN.copy(); X[s] = v; r = VB.test(X); r["aenderung"] = [s, v]; v27.append(r)
    out["teil2_27"] = v27
    print("27:", [(r["aenderung"], r["k_formen"], r["einstufung"], r["zyklus"]) for r in v27], flush=True)
    ke = json.load(open(os.path.join(L, "konkurrenz_ergebnis.json"))); top = []
    for arm in ["B0", "B256", "V0", "V256"]:
        for s in [21, 22, 23]:
            for i, t in enumerate(ke[f"{arm}_s{s}_1024"]["top10"]):
                r = VB.test(h(t["hex"])); r["arm"] = f"{arm}_s{s}"; r["rang"] = i; r["anzahl"] = t["anzahl"]; top.append(r)
    out["teil2_top"] = top
    from collections import Counter
    print("top Einstufung:", Counter(r["einstufung"] for r in top), "Zyklen", Counter(r["zyklus"] for r in top), flush=True)
    rng = np.random.default_rng(7); echte = []
    for nm in ["V0_s22", "B0_s23", "V256_s21"]:
        A = np.load(os.path.join(L, "arme", nm + ".npz"))["n4_1024"]; echte += [A[i].copy() for i in rng.choice(len(A), 32, replace=False)]
    pa = {}
    for nm, X in bekannt.items():
        ref = VB.inter(X, VB.rausch(1))[1]; prods = VB.produkt_mit(X, echte)
        gleich = [bool((p == ref).all()) for p in prods]
        ks = VB.kwerte(np.array(prods)).sum(1)
        pa[nm] = dict(gleich_anteil=float(np.mean(gleich)), n=len(prods), k_produkte_abweichend=[int(k) for k, g in zip(ks, gleich) if not g][:20])
        print("Partner", nm, pa[nm], flush=True)
    out["teil2_partner"] = pa
json.dump(out, open(os.path.join(L, "vererbungstest_ergebnis.json"), "w"), indent=1)
