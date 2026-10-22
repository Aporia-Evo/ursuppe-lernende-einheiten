import sys, os, json, time, numpy as np, numba as nb
from numba import njit, prange
B = sys.argv[1]; sys.path.insert(0, B)
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; STEPS = 4096
O = os.path.join(B, "lerner_out"); os.makedirs(O, exist_ok=True)
nb.set_num_threads(int(sys.argv[2]))

@njit(cache=True)
def score_count(prog, level, buf, need):
    c = 0
    for x in range(16):
        o, m, k = S.out_row(prog, x, STEPS, K, buf, False)
        if o == (S.target(level, x) & 255): c += 1
        if c + (15 - x) < need: return c
    return c

@njit(parallel=True, cache=True)
def leben(progs, level, Bud, seed, tag, var, tsucc, endp):
    m = progs.shape[0]
    for i in prange(m):
        buf = np.zeros(N2, np.uint8); cand = np.empty(T, np.uint8); ph = np.empty(T, np.uint8)
        for j in range(T): ph[j] = progs[i, j]
        if var == 2:
            ps = score_count(ph, level, buf, 0); full = 16
        else:
            ps, mk, c = S.score_bits16(ph, level, STEPS, K, buf, 0, False); full = 128
        tsucc[i] = -1
        if ps >= full: tsucc[i] = 0
        r = S.h3(seed, tag, i)
        for t in range(Bud):
            if ps >= full: break
            r = S.smix(r)
            p = np.int64(r % np.uint64(T)); v = np.uint8((r >> np.uint64(8)) & np.uint64(255))
            if var == 3:
                for j in range(T): cand[j] = progs[i, j]
            else:
                for j in range(T): cand[j] = ph[j]
            cand[p] = v
            if var == 0:
                b, mk, c = S.score_bits16(cand, level, STEPS, K, buf, ps, False); acc = b >= ps
            elif var == 1:
                b, mk, c = S.score_bits16(cand, level, STEPS, K, buf, ps + 1, False); acc = b > ps
            elif var == 2:
                b = score_count(cand, level, buf, ps); acc = b >= ps
            else:
                b, mk, c = S.score_bits16(cand, level, STEPS, K, buf, 128, False); acc = b >= 128
            if acc:
                for j in range(T): ph[j] = cand[j]
                ps = b
                if ps >= full: tsucc[i] = t + 1
        for j in range(T): endp[i, j] = ph[j]

def kopier(arr):
    if len(arr) == 0: return np.zeros(0, np.int64), np.zeros(0, np.int64)
    tapes = np.ascontiguousarray(np.concatenate([arr, arr[:, ::-1]])); out = np.zeros(len(tapes), np.int64)
    S.selfrep(tapes, np.arange(len(tapes), dtype=np.int64), 4242, K, out)
    return out[:len(arr)], out[len(arr):]

t0 = time.time(); st = {}
soup = np.load(os.path.join(B, "ck_AF_768.npy")); ns = 128 * 128
geno = np.ascontiguousarray(soup[2 * ns:3 * ns]); sol = np.load(os.path.join(B, "loesungen.npy"))
pr2 = np.ascontiguousarray(np.repeat(sol, 64, axis=0))
if len(sys.argv) > 3:
    lim = int(sys.argv[3]); geno = np.ascontiguousarray(geno[:lim]); pr2 = np.ascontiguousarray(pr2[:lim]); O = os.path.join(B, "lerner_rauch"); os.makedirs(O, exist_ok=True)
res = {}
for ue, progs, lv, tag in [("U1", geno, 2, 1), ("U2", pr2, 8, 2)]:
    for var, nm in enumerate("ABCD"):
        ts = np.zeros(len(progs), np.int64); ep = np.zeros_like(progs)
        a = time.time(); leben(progs, lv, 1024, 9001, tag, var, ts, ep)
        ok = ts >= 0; kv, kr = kopier(ep[ok])
        np.savez_compressed(os.path.join(O, f"{ue}_{nm}.npz"), tsucc=ts, endp_ok=ep[ok], idx_ok=np.where(ok)[0], kopie_vor=kv, kopie_rueck=kr)
        st[f"{ue}_{nm}"] = dict(erfolge_1024=int(ok.sum()), erfolge_256=int(((ts >= 0) & (ts <= 256)).sum()), sek=round(time.time() - a, 1))
        json.dump(st, open(os.path.join(O, "status.json"), "w"), indent=1)
open(os.path.join(O, "ALLES_FERTIG"), "w").write(str(round(time.time() - t0)))
