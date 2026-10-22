import os, json, numpy as np
CMD=set(b"[]+-.,<>{}")
SK={"C768": "{[.>{]++.,}},.++]{>.[{", "N768": "{[.>{]+.,}},.+]{>.[{", "C277": "{[.>{]}+++,+}]{>.[{", "N277": "{[.>{]}+,+}]{>.[{"}
def skel(g):
    s=bytes(b for b in g.tobytes() if b in CMD); return min(s, s[::-1]).decode('latin1')
res={}
for run in sorted(d for d in os.listdir('.') if os.path.isdir(d) and d[:1] in 'CN'):
    res[run]={}
    for f in sorted(x for x in os.listdir(run) if x.startswith('ck_') and x.endswith('.npy')):
        C=np.load(os.path.join(run,f)); ep=int(f[3:-4]); row={}
        for nn in range(3):
            ss=[skel(g) for g in C[nn*16384:(nn+1)*16384]]
            row[str(nn)]={k: sum(1 for s in ss if s==v) for k,v in SK.items()}
        res[run][ep]=row
json.dump(res, open('zaehlung.json','w'), indent=1)
print('gezaehlt', len(res))
