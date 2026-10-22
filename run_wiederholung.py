import subprocess, sys, os, json, time
BASE = r"C:\Users\joach\Documents\ursuppe_2b"
py = sys.executable
env = dict(os.environ, NUMBA_CACHE_DIR=os.path.join(BASE, "numba_cache"))
status = os.path.join(BASE, "wiederholung", "status.json"); os.makedirs(os.path.dirname(status), exist_ok=True)
done = json.load(open(status)) if os.path.exists(status) else {}
for seed in range(1, 6):
    for L in (0, 4):
        tag = f"s{seed}_L{L}"
        out = os.path.join(BASE, "wiederholung", tag)
        if done.get(tag) == "ok": continue
        t0 = time.time()
        r = subprocess.run([py, os.path.join(BASE, "soup2b_lern.py"), "--out", out, "--seed", str(seed), "--epochs", "4096",
                            "--niches", "2", "--side", "128", "--learn", str(L), "--log_every", "64", "--ck_every", "4096",
                            "--selfrep_every", "4096", "--selfrep_sample", "256", "--threads", "7"] + (["--resume"] if os.path.exists(out) else []),
                           capture_output=True, text=True, env=env)
        done[tag] = "ok" if r.returncode == 0 else f"fehler {r.returncode}: {r.stderr[-300:]}"
        done[tag + "_sek"] = round(time.time() - t0)
        json.dump(done, open(status, "w"), indent=1)
