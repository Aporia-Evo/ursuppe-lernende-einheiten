import pandas as pd, numpy as np, json, os, sys
O = r"C:\Users\joach\Documents\ursuppe_2b\stufe3_vorlauf"
L = {k: pd.read_csv(os.path.join(O, k, "task_log.csv")) for k in ["W32", "W256", "AF", "BF"]}
res = {}
win = lambda d: d[(d.epoch >= 512) & (d.epoch <= 1024)]
af = win(L["AF"]); loop = [2, 3, 4]
af_task = {int(r.level): float(g.pass_frac.mean()) for r, g in [(g.iloc[0], g) for _, g in af[af.niche.isin(loop)].groupby("niche")]}
res["AF_pass_je_aufgabe"] = af_task
res["AF_full_pheno_je_aufgabe"] = {int(g.level.iloc[0]): float(g.full_pheno_frac.mean()) for _, g in af[af.niche.isin(loop)].groupby("niche")}
res["Signal"] = sum(v >= 0.001 for v in af_task.values()) >= 2
bf = L["BF"]; res["H2_BF_null"] = bool((bf[(bf.epoch >= 8) & bf.niche.isin(loop)].pass_frac == 0).all())
res["BF_max_pass_schleife"] = float(bf[(bf.epoch >= 8) & bf.niche.isin(loop)].pass_frac.max())
res["H3_AF_unter_0005"] = all(v < 0.005 for v in af_task.values())
for k, T in [("W32", 32), ("W256", 256)]:
    d = L[k]; ev = []
    for nn in loop:
        dn = d[d.niche == nn].set_index("epoch")
        for s in range(512, 1024, T):
            fr = float(dn.loc[s, "pass_frac"]); lv = int(dn.loc[s, "level"])
            sp = dn[(dn.index >= s + T // 2) & (dn.index < s + T)]
            ev.append(dict(nische=nn, s=s, stufe=lv, frueh=fr, spaet=float(sp.pass_frac.mean())))
    e = pd.DataFrame(ev)
    anteil = float((e.spaet > e.frueh).mean())
    ref = float(np.mean([af_task[int(x)] for x in e.stufe]))
    w = win(d); m = float(w[w.niche.isin(loop)].pass_frac.mean())
    res[k] = dict(ereignisse=len(e), anteil_spaet_gr_frueh=anteil, mittel_spaet=float(e.spaet.mean()), mittel_frueh=float(e.frueh.mean()),
                  AF_referenz=ref, verhaeltnis_spaet_AF=float(e.spaet.mean() / ref) if ref > 0 else None, mittel_pass_fenster=m,
                  je_stufe_spaet={int(a): float(b) for a, b in e.groupby("stufe").spaet.mean().items()},
                  geeignet=bool(res["Signal"] and anteil >= 2 / 3 and ref > 0 and e.spaet.mean() >= 0.5 * ref))
    e.to_csv(os.path.join(O, k + "_ereignisse.csv"), index=False)
res["AF_mittel_pass_fenster"] = float(af[af.niche.isin(loop)].pass_frac.mean())
g = [k for k in ["W32", "W256"] if res[k]["geeignet"]]
if not res["Signal"]: wahl = "zu wenig Signal"
elif not g: wahl = "zu wenig Signal unter Wechsel"
elif len(g) == 1: wahl = g[0]
else:
    a, b = res["W32"]["mittel_pass_fenster"], res["W256"]["mittel_pass_fenster"]
    wahl = "W32" if max(a, b) / max(min(a, b), 1e-12) < 1.2 else ("W32" if a > b else "W256")
res["Wahl"] = wahl
res["sec_je_epoche_fenster"] = {k: float(win(d)[win(d).niche == 0].sec_per_epoch.mean()) for k, d in L.items()}
res["einstieg"] = {k: {int(nn): dict(pass_=float(g.pass_frac.mean()), full_geno=float(g.full_geno_frac.mean())) for nn, g in win(d)[win(d).niche.isin([0, 1])].groupby("niche")} for k, d in L.items()}
res["geno_schleife_max"] = {k: float(win(d)[win(d).niche.isin(loop)].full_geno_frac.max()) for k, d in L.items()}
json.dump(res, open(os.path.join(O, "auswertung.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
