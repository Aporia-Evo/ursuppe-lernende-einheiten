import os, sys, numpy as np
os.environ["NUMBA_CACHE_DIR"]=r"C:\Users\joach\Documents\ursuppe_2b\seeds\cache_n5"
sys.path.insert(0, r"C:\Users\joach\Documents\ursuppe_2b")
import soup2b_lern as S
P=np.load(r"C:\Users\joach\Documents\ursuppe_2b\seeds\n5_proben.npz")
for s in (2,3,4,5):
    out=[]
    for g in ("R","B"):
        soup=np.ascontiguousarray(P[f"{g}{s}"]).astype(np.uint8); idx=np.arange(soup.shape[0],dtype=np.int64); o=np.zeros(len(idx),np.int64)
        S.selfrep(soup, idx, 12345, S.KIND, o); out.append((g, float((o>=5).mean()), float(np.median(o))))
    print(s, out, flush=True)
