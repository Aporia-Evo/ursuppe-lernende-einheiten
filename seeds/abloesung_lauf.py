import os, sys, numpy as np, numba as nb
os.environ["NUMBA_CACHE_DIR"]=r"C:\Users\joach\Documents\ursuppe_2b\seeds\cache_abl"
sys.path.insert(0, r"C:\Users\joach\Documents\ursuppe_2b")
import soup2b_lern as S
from numba import njit, prange
T=S.T; N2=S.N2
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
nb.set_num_threads(12)
P=np.load(r"C:\Users\joach\Documents\ursuppe_2b\seeds\abloesung_proben.npz")
marks=np.array([0,1,2,4,10],np.int64); res={}
for s in (2,3,4,5):
    for lev in (0,1):
        for g in (0,1):
            progs=np.repeat(P[f"s{s}_l{lev}_g{g}"],4,axis=0).astype(np.uint8)
            res[f"s{s}_l{lev}_g{g}"]=lives(progs, lev, marks, 256, 31337+10*s+lev, 4096, S.KIND)
            print(s, lev, g, "fertig", flush=True)
np.savez(r"C:\Users\joach\Documents\ursuppe_2b\seeds\abloesung_roh.npz", **res)
