import subprocess, sys, os, json, time
D = r"C:\Users\joach\Documents\ursuppe_2b"; O = os.path.join(D, "stufe3_vorlauf"); PY = sys.executable
os.makedirs(O, exist_ok=True)
com = ["--seed", "101", "--epochs", "1024", "--niches", "5", "--side", "128", "--log_every", "8", "--ck_every", "256", "--selfrep_every", "512"]
rot = ["--levels", "0,1,2,8,9", "--rotate", "2,3,4", "--rot_tasks", "2,8,9"]
runs = {"W32": rot + ["--period", "32", "--learn", "256", "--threads", "4"],
        "W256": rot + ["--period", "256", "--learn", "256", "--threads", "4"],
        "AF": ["--levels", "0,1,2,8,9", "--learn", "256", "--threads", "4"],
        "BF": ["--levels", "0,1,2,8,9", "--learn", "0", "--threads", "2"]}
ps = {}; t0 = time.time()
for k, ex in runs.items():
    env = dict(os.environ, NUMBA_CACHE_DIR=os.path.join(D, "nbcache_s3_" + k))
    f = open(os.path.join(O, k + "_stdout.txt"), "w")
    ps[k] = (subprocess.Popen([PY, os.path.join(D, "soup3.py"), "--out", os.path.join(O, k)] + com + ex, env=env, stdout=f, stderr=subprocess.STDOUT), f)
st = {}
while ps:
    for k in list(ps):
        r = ps[k][0].poll()
        if r is not None:
            ps[k][1].close(); st[k] = [r, round(time.time() - t0)]; del ps[k]
    json.dump(st, open(os.path.join(O, "status.json"), "w"))
    time.sleep(20)
open(os.path.join(O, "ALLES_FERTIG"), "w").write(json.dumps(st))
print(json.dumps(st))
