import subprocess, os, sys, json, shutil, numpy as np
D=r"C:\Users\joach\Documents\ursuppe_2b"; O=os.path.join(D,"fehler_astra"); os.makedirs(O,exist_ok=True)
PY=sys.executable; res={}
env=dict(os.environ, NUMBA_CACHE_DIR=os.path.join(D,"nbcache_fix"))
com=["--seed","1","--epochs","64","--threads","12","--niches","3","--side","128","--log_every","16","--ck_every","64"]
for L,nm in [(0,"F1"),(256,"F2")]:
    out=os.path.join(O,f"neu_L{L}"); shutil.rmtree(out,ignore_errors=True)
    p=subprocess.run([PY,os.path.join(D,"soup3.py"),"--out",out]+com+["--learn",str(L)],env=env,capture_output=True,text=True)
    a=np.load(os.path.join(D,"stufe3_vor",f"alt_L{L}","ck_000000064.npy")); b=np.load(os.path.join(out,"ck_000000064.npy"))
    ra=[l.split(",")[:12] for l in open(os.path.join(D,"stufe3_vor",f"alt_L{L}","task_log.csv"))]; rb=[l.split(",")[:12] for l in open(os.path.join(out,"task_log.csv"))]
    res[nm]=dict(rc=p.returncode, gleich=bool(np.array_equal(a,b) and ra==rb))
p=subprocess.run([PY,os.path.join(D,"soup3.py"),"--out",os.path.join(O,"f3"),"--learn","1","--select","bits","--epochs","1"],env=env,capture_output=True,text=True)
res["F3"]=dict(rc=p.returncode, meldung=p.stderr.strip().splitlines()[-1][:120] if p.stderr.strip() else "")
r4=os.path.join(O,"f4"); shutil.rmtree(r4,ignore_errors=True); os.makedirs(r4)
shutil.copy(os.path.join(O,"neu_L0","ck_000000064.npy"),os.path.join(r4,"ck_000000064.npy"))
open(os.path.join(r4,"ck_000000128.npy.tmp.npy"),"wb").write(b"kaputt")
p=subprocess.run([PY,os.path.join(D,"soup3.py"),"--out",r4,"--resume","--seed","1","--epochs","65","--threads","12","--niches","3","--side","128","--log_every","1","--ck_every","4096"],env=env,capture_output=True,text=True)
log=open(os.path.join(r4,"task_log.csv")).read().splitlines() if os.path.exists(os.path.join(r4,"task_log.csv")) else []
res["F4"]=dict(rc=p.returncode, erste_epoche=log[1].split(",")[0] if len(log)>1 else None, fehler=p.stderr.strip()[-150:] if p.returncode else "")
p=subprocess.run([PY,os.path.join(D,"soup3.py"),"--out",os.path.join(O,"f5"),"--side","1","--epochs","1"],env=env,capture_output=True,text=True)
res["F5"]=dict(rc=p.returncode, meldung=p.stderr.strip().splitlines()[-1][:120] if p.stderr.strip() else "")
json.dump(res,open(os.path.join(O,"tests.json"),"w"),indent=1); print(json.dumps(res,ensure_ascii=False))
