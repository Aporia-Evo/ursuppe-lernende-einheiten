
import json, os, sys, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
L = sys.argv[1]; out = sys.argv[2]
SEEDS = [21, 22, 23]; farben = {21: "#1b6ca8", 22: "#d17a00", 23: "#6a3d9a"}
arme = [("V0", "V ohne Lernen (L = 0)"), ("V256", "V mit Lernen (L = 256)"), ("B0", "B ohne Lernen (L = 0)"), ("B256", "B mit Lernen (L = 256)")]
fig, axs = plt.subplots(2, 4, figsize=(11, 5.2), sharex=True)
for k, (a, titel) in enumerate(arme):
    for s in SEEDS:
        p = os.path.join(L, "arme", f"{a}_s{s}.json")
        if not os.path.exists(p): continue
        r = json.load(open(p))["reihe"]
        x = [q["epochen"] for q in r]
        axs[0, k].plot(x, [max(q["g21k"], 0.5) for q in r], color=farben[s], lw=1.3, label=f"Seed {s}")
        axs[1, k].plot(x, [q["pass_frac"] for q in r], color=farben[s], lw=1.3)
    axs[0, k].set_yscale("log"); axs[0, k].set_ylim(0.4, 20000); axs[0, k].axhline(1000, color="0.6", lw=0.8, ls="--")
    axs[0, k].set_title(titel, fontsize=9, loc="left")
    axs[1, k].set_ylim(-0.03, 1.0); axs[1, k].set_xlabel("Epoche nach dem Einsetzen")
    if k:
        axs[0, k].tick_params(labelleft=False); axs[1, k].tick_params(labelleft=False)
axs[0, 0].set_ylabel("kopierende genetische\n2x+1-Löser (geschätzt)")
axs[1, 0].set_ylabel("Bestehensquote Nische 4")
axs[0, 3].text(20, 1300, "Ausbreitungsschwelle 1000", fontsize=7, color="0.4")
for k in range(4): axs[0, k].set_yticks([0.5, 1, 10, 100, 1000, 10000]); axs[0, k].set_yticklabels(["0", "1", "10", "100", "1k", "10k"])
axs[0, 2].legend(frameon=False, fontsize=7, loc="upper left")
fig.tight_layout(); fig.subplots_adjust(wspace=0.06)
fig.savefig(out, dpi=200)
