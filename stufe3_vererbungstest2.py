
import sys, os, json, numpy as np
from collections import Counter
D = sys.argv[1]; L = os.path.join(D, "stufe3_beinahe_lauf"); sys.argv = [sys.argv[0], D]; sys.path.insert(0, D)
import vererbung as VB
aus = json.load(open(os.path.join(L, "beinahe_auswahl.json"))); tp = json.load(open(os.path.join(L, "transfer", "pruefung.json")))
alt = json.load(open(os.path.join(L, "vererbungstest_ergebnis.json")))
h = lambda s: np.frombuffer(bytes.fromhex(s), np.uint8).copy()
pB = h(aus["beinahe_hex"]); pV = h(aus["voll_hex"]); pN = pV.copy(); pN[14] = 0xbc
bekannt = {"B": pB, "V": pV, "N": pN, "T4": h(tp["4_B_beide"]["hex"]), "G": h(tp["5_G"]["hex"])}
out = {"teil1": {}}
for nm, X in bekannt.items():
    r = VB.test(X); out["teil1"][nm] = r
    print(nm, r["einstufung"], "alt:", alt["teil1"][nm]["einstufung"], "k_formen", r["k_formen"], "rueckkehr", r["rueckkehr_nach"], "selfrep", r["selfrep_formen"], flush=True)
wc = json.load(open(os.path.join(L, "wettstreit_c.json"))); n27 = []
for s, v in wc["N"]["voll_varianten"]:
    X = pN.copy(); X[s] = v; r = VB.test(X); r["aenderung"] = [s, v]; n27.append(r)
out["n27"] = n27; print("N27", Counter(r["einstufung"] for r in n27), flush=True)
# Einzelersetzungen direkt ab B
X = []; meta = []
for s in range(64):
    for v in range(256):
        if v == pB[s]: continue
        q = pB.copy(); q[s] = v; X.append(q); meta.append((s, v))
X = np.ascontiguousarray(np.array(X)); R = VB.kwerte(X); k = R.sum(1)
idx = np.where(k == 16)[0]; KO = np.zeros((len(idx), 1), np.int64); VB.kop(np.ascontiguousarray(X[idx]), np.array([4242], np.int64), KO)
vk = [int(i) for i, s_ in zip(idx, KO[:, 0]) if s_ >= 5]
b_ein = []
for i in vk:
    r = VB.test(X[i]); r["aenderung"] = [int(meta[i][0]), int(meta[i][1])]; b_ein.append(r)
out["b_einzel"] = dict(n_varianten=int(len(X)), n_voll=int(len(idx)), n_voll_kopierend=len(vk), tests=b_ein)
print("B einzel: voll", len(idx), "voll kopierend", len(vk), "Aenderungen", sorted(r["aenderung"] for r in b_ein), Counter(r["einstufung"] for r in b_ein), flush=True)
ke = json.load(open(os.path.join(L, "konkurrenz_ergebnis.json"))); top = []; diff = 0
for j, (arm) in enumerate([f"{a}_s{s}" for a in ["B0", "B256", "V0", "V256"] for s in [21, 22, 23]]):
    for i, t in enumerate(ke[f"{arm}_1024"]["top10"]):
        r = VB.test(h(t["hex"])); r["arm"] = arm; r["rang"] = i; top.append(r)
for r, a in zip(top, alt["teil2_top"]):
    if r["einstufung"] != a["einstufung"]: diff += 1
out["top"] = top; out["top_abweichungen_zu_fassung1"] = diff
print("top", Counter(r["einstufung"] for r in top), "Abweichungen zu Fassung 1:", diff, "Kopierkontrolle nicht alle >=5:", sum(not r["kopierkontrolle_alle_ge5"] for r in top), flush=True)
json.dump(out, open(os.path.join(L, "vererbungstest2_ergebnis.json"), "w"), indent=1)
