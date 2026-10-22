import os, sys, json, numpy as np, numba as nb
os.environ["NUMBA_CACHE_DIR"]=r"C:\Users\joach\Documents\ursuppe_2b\seeds\cache_kombi"
sys.path.insert(0, r"C:\Users\joach\Documents\ursuppe_2b")
import soup2b_lern as S
import lernbar as LB
from numba import njit, prange
nb.set_num_threads(12)
T=S.T; N2=S.N2; KIND=S.KIND
OUT=r"C:\Users\joach\Documents\ursuppe_2b\seeds\kombi"; os.makedirs(OUT, exist_ok=True)
@njit
def ncorr(ph, level, steps, kind, buf):
    k=0
    for x in range(16):
        o, m = S.out_row(ph, x, steps, kind, buf, False)
        if o == (S.target(level, x) & 255): k+=1
    return k
@njit(parallel=True)
def lives(progs, level, marks, L, seed, steps, kind):
    K=progs.shape[0]; nm=marks.shape[0]; out=np.zeros((K,nm),np.int64)
    for i in prange(K):
        buf=np.zeros(N2,np.uint8); cand=np.empty(T,np.uint8); ph=progs[i].copy()
        b, m = S.score_bits16(ph, level, steps, kind, buf, 0, True); ps=b; pm=m; mi=0
        if marks[0]==0:
            out[i,0]=ncorr(ph,level,steps,kind,buf); mi=1
        for e in range(1, marks[nm-1]+1):
            r = S.h3(seed, e*7+6, i)
            for t in range(L):
                if ps >= 128: break
                r = S.smix(r)
                p = np.int64(r % np.uint64(T)); v = np.uint8((r >> np.uint64(8)) & np.uint64(255))
                if ((pm >> np.uint64(p)) & np.uint64(1)) == 0 and kind[ph[p]] >= 10 and kind[v] >= 10:
                    ph[p] = v; continue
                for j in range(T): cand[j] = ph[j]
                cand[p] = v
                b2, m2 = S.score_bits16(cand, level, steps, kind, buf, ps, True)
                if b2 >= ps:
                    for j in range(T): ph[j] = cand[j]
                    ps = b2; pm = m2
            if mi < nm and marks[mi] == e:
                out[i,mi]=ncorr(ph,level,steps,kind,buf); mi+=1
    return out
from math import comb
PP=np.array([comb(k,3)/comb(16,3) for k in range(17)])
CMD=set(b"[]+-.,<>{}")
xs=np.arange(16); TG2=((2*xs)&255).astype(np.uint8); PC8=LB.pc8.astype(np.int64)
P=np.load(r"C:\Users\joach\Documents\ursuppe_2b\seeds\abloesung_proben.npz")
# Konstruktion
cands=[]; meta=[]; invalid=0
for s in (2,3,4,5):
    Ns=P[f"s{s}_l1_g1"][:16]; Fs=P[f"s{s}_l1_g0"][:16]
    for fi,f in enumerate(Fs):
        pos=[p for p in range(6,58) if f[p] in CMD]
        for var in (0,1):
            tp=pos if var==0 else [63-p for p in pos]
            for ni,nprog in enumerate(Ns):
                if any(nprog[q] in CMD for q in tp): invalid+=1; continue
                c=nprog.copy()
                for p,q in zip(pos,tp): c[q]=f[p]
                cands.append(c); meta.append((s,ni,fi,var,len(pos)))
cands=np.array(cands,np.uint8); meta=np.array(meta); print("Kandidaten", len(cands), "ungueltig", invalid, flush=True)
parN=np.array([P[f"s{m[0]}_l1_g1"][m[1]] for m in meta],np.uint8); parF=np.array([P[f"s{m[0]}_l1_g0"][m[2]] for m in meta],np.uint8)
# Phase 1
marks=np.array([0,1],np.int64)
kc=lives(np.repeat(cands,64,axis=0),1,marks,256,5150,4096,KIND).reshape(len(cands),64,2)
kn=lives(np.repeat(parN,64,axis=0),1,marks,256,5150,4096,KIND).reshape(len(cands),64,2)
pc0=PP[kc[:,:,0]].mean(1); pc256=PP[kc[:,:,1]].mean(1); pn0=PP[kn[:,:,0]].mean(1); pn256=PP[kn[:,:,1]].mean(1)
print("Phase 1 x+1 fertig", flush=True)
h,b,fs,f=LB.lifetimes2(np.repeat(cands,64,axis=0), np.array([2560]), 4096, LB.KIND, TG2, PC8, 5150)
hits=h[:,0].reshape(len(cands),64).sum(1)
print("Phase 1 2x fertig, Kandidaten mit Treffer", int((hits>0).sum()), flush=True)
np.savez(os.path.join(OUT,"phase1.npz"), cands=cands, meta=meta, pc0=pc0, pc256=pc256, pn0=pn0, pn256=pn256, hits=hits, invalid=invalid)
ok=(pc256>=pn256-0.05)&(hits>=1)
order=np.lexsort((-pc256, -hits)); sel=[]; per={}
for i in order:
    if not ok[i]: continue
    s=meta[i][0]
    if per.get(s,0)>=4: continue
    sel.append(i); per[s]=per.get(s,0)+1
    if len(sel)>=16: break
print("ausgewaehlt", len(sel), flush=True)
# Phase 2
rng=np.random.default_rng(8086); partners=rng.integers(0,256,(64,T),dtype=np.uint8)
def copytest(prog):
    ex=0
    for q in range(64):
        tape=np.zeros(N2,np.uint8); tape[:T]=prog; tape[T:]=partners[q]
        S.evaluate(tape, 8192, KIND)
        bpart=tape[T:]
        if np.array_equal(bpart,prog) or np.array_equal(bpart,prog[::-1]): ex+=1
    return ex/64
def selfrep1(prog):
    o=np.zeros(1,np.int64); S.selfrep(prog.reshape(1,T).copy(), np.zeros(1,np.int64), 8086, KIND, o); return int(o[0])
res=[]
for i in sel:
    progs={"C":cands[i],"N":parN[i],"F":parF[i]}
    for k in list(progs): progs["R"+k]=progs[k][::-1].copy()
    row={"idx":int(i),"seed":int(meta[i][0]),"ni":int(meta[i][1]),"fi":int(meta[i][2]),"var":int(meta[i][3])}
    for k,pr in progs.items():
        kk=lives(np.repeat(pr.reshape(1,T),2048,axis=0),1,marks,256,8086,4096,KIND)
        hh,_,_,_=LB.lifetimes2(np.repeat(pr.reshape(1,T),4096,axis=0), np.array([2560]), 4096, LB.KIND, TG2, PC8, 8086)
        row[k]=dict(p0=float(PP[kk[:,0]].mean()), p256=float(PP[kk[:,1]].mean()), hits2x=int(hh[:,0].sum()), kopie=copytest(pr), selfrep=selfrep1(pr))
    res.append(row); print("bestaetigt", len(res), row["C"], row["N"]["hits2x"], row["F"]["hits2x"], flush=True)
json.dump(res, open(os.path.join(OUT,"phase2.json"),"w"), indent=1)
print("fertig", flush=True)
