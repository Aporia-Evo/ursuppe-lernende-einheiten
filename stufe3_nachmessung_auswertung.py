"""Auswertung der Nachmessung (stufe3_nachmessung_ERGEBNIS.md), nachgereicht als eigene Datei.
Aufruf: python stufe3_nachmessung_auswertung.py <ordner_mit_tritt.npz_und_nachmessung.npz>
Ergibt die Zahlen N1 bis N5, darunter 326 erreichbare Loesungen und 323 Gefaelle.
Eingeschraenktes Modell: Betrachtet werden nur Aenderungen innerhalb des Weges vom Erbgut zum jeweils naechsten
vertraeglichen Ziel aus stufe3_distanz. Der echte Lerner kann diese Wege verlassen.
"""
import sys, os, json, numpy as np
from collections import Counter
d0 = sys.argv[1]
zt = np.load(os.path.join(d0, "tritt.npz")); okc = zt["okc"]
y = np.load(os.path.join(d0, "nachmessung.npz")); PD = y["PD"]; outs = y["outs"]; bits = y["bits"]
assert (zt["PD"] == PD).all()
res = dict(N1_anteil_andere_ausgaben=[], N5_ausgabevektoren=[], hoeher=[], gleich=[], tiefer=[], N2_loesung_erreichbar=[], N3_gefaelle=[], gewinn=[], N4_distanz=[])
for i in range(len(PD)):
    d = int(PD[i]); n = 1 << d; full = n - 1; o = outs[i, :n]; b = bits[i, :n]; ok = okc[i, :n]
    inner = np.arange(1, full); pcs = np.array([bin(k).count("1") for k in range(n)])
    res["N1_anteil_andere_ausgaben"].append(float((o[inner] != o[0]).any(1).mean()) if len(inner) else 0.0)
    res["N5_ausgabevektoren"].append(len({o[k].tobytes() for k in range(n) if ok[k]}))
    res["hoeher"].append(float((b[inner] > b[0]).mean())); res["gleich"].append(float((b[inner] == b[0]).mean())); res["tiefer"].append(float((b[inner] < b[0]).mean()))
    sol = (b == 128) & ok
    res["N4_distanz"].append(int(pcs[sol].min()) if sol.any() else 99)
    # Erreichbarkeit nach der Regel: einzelne Aenderung, kopierfaehig, Bitwert nie niedriger (Lerner A mit Kopierschutz)
    R = np.zeros(n, bool); R[0] = ok[0]
    for k in sorted(range(1, n), key=lambda k: pcs[k]):
        if not ok[k]: continue
        for bb in range(d):
            if (k >> bb) & 1:
                p_ = k ^ (1 << bb)
                if R[p_] and b[k] >= b[p_]: R[k] = True; break
    res["N2_loesung_erreichbar"].append(bool((R & sol).any()))
    ns_ = R & ~sol; ns_[0] = False
    res["N3_gefaelle"].append(bool((b[ns_] > b[0]).any())); res["gewinn"].append(int(b[ns_].max() - b[0]) if ns_.any() else 0)
out = dict(N1_mittel=float(np.mean(res["N1_anteil_andere_ausgaben"])), N1_median=float(np.median(res["N1_anteil_andere_ausgaben"])),
           N5_median=float(np.median(res["N5_ausgabevektoren"])), bits_hoeher=float(np.mean(res["hoeher"])), bits_gleich=float(np.mean(res["gleich"])), bits_tiefer=float(np.mean(res["tiefer"])),
           N2_erreichbar=int(sum(res["N2_loesung_erreichbar"])), N3_gefaelle=int(sum(res["N3_gefaelle"])), gewinn_median=float(np.median(res["gewinn"])), gewinn_max=int(max(res["gewinn"])),
           N4_median=float(np.median(res["N4_distanz"])), N4_verteilung={str(k): v for k, v in sorted(Counter(res["N4_distanz"]).items())}, n=len(PD))
print(json.dumps(out, indent=1))
