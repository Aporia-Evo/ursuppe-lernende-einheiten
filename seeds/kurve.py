import os, sys, json, numpy as np
os.environ["NUMBA_CACHE_DIR"] = r"C:\Users\joach\Documents\ursuppe_2b\seeds\cache_kurve"
sys.path.insert(0, r"C:\Users\joach\Documents\ursuppe_2b")
import numba as nb; nb.set_num_threads(12)
import lernbar as LB
P = np.load(r"invasion_programme.npz")
xs = np.arange(16); TG2 = ((2*xs)&255).astype(np.uint8); PC8 = LB.pc8.astype(np.int64)
marks = np.array([256, 512, 1024, 2560]); out = {}
for k in ("C768","N768","C277","N277"):
    for rev in (False, True):
        pr = P[k][::-1].copy() if rev else P[k].copy()
        h,_,_,_ = LB.lifetimes2(np.repeat(pr.reshape(1,64),4096,axis=0), marks, 4096, LB.KIND, TG2, PC8, 8086)
        name = ("R" if rev else "") + k; out[name] = h.sum(0).tolist(); print(name, out[name], flush=True)
json.dump(out, open(r"kombi\lernkurve.json","w"), indent=1)
