import os, sys, numpy as np
os.environ["NUMBA_CACHE_DIR"] = r"C:\Users\joach\Documents\ursuppe_2b\seeds\cache_m2"
sys.path.insert(0, r"C:\Users\joach\Documents\ursuppe_2b")
import numba as nb; nb.set_num_threads(12)
import lernbar as LB
UG = np.load(r"C:\Users\joach\Documents\ursuppe_2b\seeds\mitschnitt2\uniq_geno.npy")
O = LB.outs_all(UG, 4096, LB.KIND)
np.save(r"C:\Users\joach\Documents\ursuppe_2b\seeds\mitschnitt2\uniq_out.npy", O)
print("fertig", O.shape)
