import os, subprocess, json, datetime, sys
BASE = r"C:\Users\joach\Documents\ursuppe_2b"; os.chdir(BASE)
PY = sys.executable; OUT = os.path.join(BASE, "seeds"); os.makedirs(os.path.join(OUT, "lb"), exist_ok=True)
def status(**kw):
    kw["zeit"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    p = os.path.join(OUT, "status_lokal.json"); json.dump(kw, open(p + ".tmp", "w")); os.replace(p + ".tmp", p)
def env(name):
    e = dict(os.environ); e["NUMBA_CACHE_DIR"] = os.path.join(OUT, "cache_" + name); return e
ARGS = ["--epochs","4096","--threads","3","--niches","3","--side","128","--cnp","0.05","--steps","4096","--p_succ","1.0","--p_base","0.3",
        "--select","exact","--log_every","128","--ck_every","1024","--selfrep_every","4096","--selfrep_sample","256","--learn","0","--resume"]
procs = {}
for s in (2, 3, 4, 5):
    d = os.path.join(OUT, f"B_s{s}")
    if os.path.exists(os.path.join(d, "DONE")): continue
    procs[d] = subprocess.Popen([PY, "soup2b_lern.py", "--out", d, "--seed", str(s)] + ARGS, stdout=open(d + ".out", "a"), stderr=subprocess.STDOUT, env=env(f"B_s{s}"))
status(phase="B", laeufe=[os.path.basename(d) for d in procs])
codes = {os.path.basename(d): p.wait() for d, p in procs.items()}
status(phase="B fertig", exit=codes)
ck = lambda run, ep: os.path.join(BASE, run, f"ck_{ep:09d}.npy")
jobs = [(ck("lern256_A_L256", 1024), "A1_1024"), (ck("lern256_A_L256", 4096), "A1_4096"), (ck("lern256_B_L0", 1024), "B1_1024"), (ck("lern256_B_L0", 4096), "B1_4096"),
        (ck("lern256_A_L256", 2048), "A1_2048"), (ck("lern256_A_L256", 3072), "A1_3072"), (ck("lern256_B_L0", 2048), "B1_2048"), (ck("lern256_B_L0", 3072), "B1_3072")]
jobs += [(os.path.join(OUT, f"B_s{s}", f"ck_{ep:09d}.npy"), f"B{s}_{ep}") for s in (2, 3, 4, 5) for ep in (1024, 2048, 3072, 4096)]
done = []
for c, name in jobs:
    out = os.path.join(OUT, "lb", name + ".npz")
    if os.path.exists(out): done.append(name); continue
    status(phase="lernbar", aktuell=name, fertig=done)
    r = subprocess.run([PY, "lernbar.py", "--ck", c, "--out", out, "--threads", "12"], stdout=open(os.path.join(OUT, "lernbar_lokal.out"), "a"), stderr=subprocess.STDOUT, env=env("lb"))
    done.append(name if r.returncode == 0 else name + " FEHLER")
status(phase="fertig", fertig=done)
