import subprocess, sys, os, json, time, numpy as np, csv
D = r"C:\Users\joach\Documents\ursuppe_2b"; O = os.path.join(D, "stufe3_vor"); PY = sys.executable
def run(script, out, extra, cache):
    env = dict(os.environ, NUMBA_CACHE_DIR=os.path.join(D, cache))
    t = time.time()
    p = subprocess.run([PY, os.path.join(D, script), "--out", os.path.join(O, out)] + extra, env=env, capture_output=True, text=True)
    open(os.path.join(O, out + "_stdout.txt"), "w").write(p.stdout + "\n--- stderr ---\n" + p.stderr)
    return p.returncode, round(time.time() - t, 1)
st = {}
com = ["--seed", "1", "--epochs", "64", "--threads", "12", "--niches", "3", "--side", "128", "--log_every", "16", "--ck_every", "64"]
for L in (0, 256):
    st[f"alt_L{L}"] = run("soup2b_lern.py", f"alt_L{L}", com + ["--learn", str(L)], "nbcache_s2b_vor")
    st[f"neu_L{L}"] = run("soup3.py", f"neu_L{L}", com + ["--learn", str(L)], "nbcache_s3")
    json.dump(st, open(os.path.join(O, "status.json"), "w"))
st["v5"] = run("soup3.py", "v5_rauch", ["--seed", "99", "--epochs", "16", "--threads", "12", "--niches", "5", "--side", "128", "--log_every", "1",
    "--levels", "0,1,2,8,9", "--rotate", "2,3,4", "--rot_tasks", "2,8,9", "--period", "4", "--learn", "256"], "nbcache_s3")
res = {"status": st}
def rows(p):
    with open(p) as f: return list(csv.reader(f))
for L in (0, 256):
    a = os.path.join(O, f"alt_L{L}"); b = os.path.join(O, f"neu_L{L}")
    try:
        ca = np.load(os.path.join(a, "ck_000000064.npy")); cb = np.load(os.path.join(b, "ck_000000064.npy"))
        ra = rows(os.path.join(a, "task_log.csv")); rb = rows(os.path.join(b, "task_log.csv"))
        ka = [r[:12] for r in ra]; kb = [r[:12] for r in rb]
        res[f"V{2 if L == 0 else 3}"] = dict(ck_gleich=bool(np.array_equal(ca, cb)), log_zeilen=(len(ra), len(rb)), log_gleich=ka == kb,
            sec_alt=[r[12] for r in ra[1:]][-1], sec_neu=[r[12] for r in rb[1:]][-1])
    except Exception as e:
        res[f"V{2 if L == 0 else 3}"] = dict(fehler=repr(e))
try:
    r5 = rows(os.path.join(O, "v5_rauch", "task_log.csv")); h = r5[0]
    lv = {}; ok = True
    for r in r5[1:]:
        ep = int(r[0]); nn = int(r[1]); lv.setdefault(ep, [None] * 5)[nn] = int(r[h.index("level_now")])
        if int(r[h.index("steps_task")]) <= 0: ok = False
    soll = {ep: [0, 1] + [[2, 8, 9][(k + ep // 4) % 3] for k in range(3)] for ep in lv}
    res["V5"] = dict(epochen=len(lv), plan_gleich=lv == soll, schritte_positiv=ok, level_ep=[lv[e] for e in sorted(lv)][::4],
        sec_je_epoche=[r[h.index("sec_per_epoch")] for r in r5[1:] if r[1] == "0"])
except Exception as e:
    res["V5"] = dict(fehler=repr(e))
json.dump(res, open(os.path.join(O, "vergleich.json"), "w"), indent=1)
open(os.path.join(O, "ALLES_FERTIG"), "w").write("ok")
