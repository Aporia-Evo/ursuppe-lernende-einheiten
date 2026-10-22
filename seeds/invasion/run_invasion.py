import os, subprocess, json, time, datetime, shutil
os.chdir(os.path.expanduser("~/ursuppe_2b/invasion"))
PY="/opt/tljh/user/bin/python"
ARGS=["--epochs","2560","--threads","4","--niches","3","--side","128","--cnp","0.05","--steps","4096","--p_succ","1.0","--p_base","0.3",
      "--select","exact","--log_every","64","--ck_every","64","--selfrep_every","4096","--selfrep_sample","256","--learn","256","--resume"]
def status(**kw):
    kw["zeit"]=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    json.dump(kw, open("status.json.tmp","w")); os.replace("status.json.tmp","status.json")
jobs=[]
for seed in (2,102,202):
    for arm in ("C768","N768","C277","N277"):
        d=f"{arm}_r{seed}"; os.makedirs(d, exist_ok=True)
        if not any(f.startswith("ck_") for f in os.listdir(d)): shutil.copy(f"start_{arm}.npy", os.path.join(d,"ck_000002048.npy"))
        if not os.path.exists(os.path.join(d,"DONE")): jobs.append((d,seed))
running={}; done=[]
while jobs or running:
    while jobs and len(running)<4:
        d,seed=jobs.pop(0); e=dict(os.environ); e["NUMBA_CACHE_DIR"]=os.path.abspath("cache_"+d)
        running[d]=subprocess.Popen([PY,"soup2b_lern.py","--out",d,"--seed",str(seed)]+ARGS, stdout=open(d+".out","a"), stderr=subprocess.STDOUT, env=e)
    for d,p in list(running.items()):
        if p.poll() is not None: done.append((d,p.returncode)); del running[d]
    status(phase="laeufe", laufend=list(running), fertig=done, offen=[j[0] for j in jobs]); time.sleep(20)
status(phase="zaehlen", fertig=done)
subprocess.run([PY,"zaehlen.py"], stdout=open("zaehlen.out","w"), stderr=subprocess.STDOUT)
status(phase="fertig", fertig=done); open("ALLES_FERTIG","w").write("1")
