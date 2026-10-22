import os, json, base64, io, requests, numpy as np, csv
B="https://jh.ide3.de/user/mavan/api/contents/ursuppe_2b/invasion"; H={"Authorization":"token "+os.environ["JUPYTER_HUB"].strip()}
st=json.loads(requests.get(B+"/status.json",headers=H,params={"content":1}).json()["content"])
print("Status", st["zeit"], "fertig", [d for d,_ in st["fertig"]], "laufend", st["laufend"])
P=np.load("invasion_programme.npz"); CMD=set(b"[]+-.,<>{}")
def skel(g):
    s=bytes(b for b in g.tobytes() if b in CMD); return min(s,s[::-1])
SK={k:skel(P[k]) for k in P.files}
for d,_ in st["fertig"]:
    j=requests.get(B+f"/{d}/ck_000002560.npy",headers=H,params={"format":"base64","content":1}).json()
    C=np.load(io.BytesIO(base64.b64decode(j["content"])))
    arm=d.split("_")[0]; other=("N" if arm[0]=="C" else "C")+arm[1:]
    fam=[sum(1 for g in C[n*16384:(n+1)*16384] if skel(g)==SK[arm])/16384 for n in range(3)]
    oth=[sum(1 for g in C[n*16384:(n+1)*16384] if skel(g)==SK[other])/16384 for n in range(3)]
    t=requests.get(B+f"/{d}/task_log.csv",headers=H,params={"content":1}).json()["content"]
    rows=[r for r in csv.DictReader(io.StringIO(t)) if r["niche"]=="2"]
    ph=np.mean([float(r["full_pheno_frac"]) for r in rows if int(r["epoch"])>2048])
    print(d, "Familie x/x+1/2x", [round(v,3) for v in fam], "Gegengeruest", [round(v,3) for v in oth], "2x-Bestand im Mittel", round(ph,5))
