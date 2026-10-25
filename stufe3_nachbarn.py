import sys, os, json, time, numpy as np, numba as nb
from numba import njit, prange
# Schritt 1 nach dem Einpflanzungstest: Einzelersetzungs-Nachbarn genetischer 2x-Löser
B = sys.argv[1]; sys.path.insert(0, B); nb.set_num_threads(int(sys.argv[2]))
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; SK = 4242; STEPS = 4096; t0 = time.time()
@njit(cache=True)
def selfrep1(prog, seed, i):
    tapes = np.zeros((13, N2), np.uint8); noise = np.empty(T, np.uint8)
    ls = S.smix(np.uint64(seed) * np.uint64(1000003) + np.uint64(i))
    for it in range(13):
        for j in range(T): noise[j] = np.uint8(S.smix(ls ^ S.smix(np.uint64((it + 1) * T + j))) & np.uint64(255))
        for j in range(T):
            tapes[it, j] = prog[j]; tapes[it, T + j] = noise[j]
        S.evaluate(tapes[it], 8192, K)
        for g in range(4):
            for j in range(T):
                tapes[it, j] = tapes[it, T + j]; tapes[it, T + j] = noise[j]
            S.evaluate(tapes[it], 8192, K)
    res0 = 0; res1 = 0
    for j in range(N2):
        for a in range(13):
            if j < T and tapes[a, j] != prog[j]: continue
            c = 1
            for b in range(a + 1, 13):
                if tapes[a, j] == tapes[b, j]: c += 1
            if c > 3:
                if j < T: res0 += 1
                else: res1 += 1
                break
    return min(res0, res1)

@njit(cache=True)
def full16(prog, level, buf):
    for x in range(16):
        o, m, c = S.out_row(prog, x, STEPS, K, buf, False)
        if o != (S.target(level, x) & 255): return False
    return True


@njit(parallel=True, cache=True)
def nachbarn(P, n2, n3, n3k, fund, nf):
    for i in prange(P.shape[0]):
        buf = np.zeros(N2, np.uint8); c = np.empty(T, np.uint8); a2 = 0; a3 = 0; ak = 0
        for p in range(T):
            for v in range(256):
                if v == P[i, p]: continue
                for j in range(T): c[j] = P[i, j]
                c[p] = np.uint8(v)
                if full16(c, 2, buf): a2 += 1
                elif full16(c, 8, buf):
                    a3 += 1
                    if selfrep1(c, SK, 0) >= 5:
                        if ak < fund.shape[1]: fund[i, ak, 0] = p; fund[i, ak, 1] = v
                        ak += 1
        n2[i] = a2; n3[i] = a3; n3k[i] = ak; nf[i] = min(ak, fund.shape[1])

@njit(parallel=True, cache=True)
def ist2x(A, out):
    for i in prange(A.shape[0]):
        buf = np.zeros(N2, np.uint8); out[i] = 1 if full16(A[i], 2, buf) else 0

kd = np.load(os.path.join(B, "kandidaten.npz")); kand = kd["kand"]
namen = sorted(f"haupt_k{c}_kand_d8_s{s}" for c in range(4) for s in (1, 2))
ZEIT = [64, 128, 256, 512]
progs = [kand]; meta = [[-1, 0, a] for a in range(4)]; div = {}
for li, n in enumerate(namen):
    z = np.load(os.path.join(B, "arme", n + ".npz"))
    for ti, ep in enumerate(ZEIT):
        A = np.ascontiguousarray(z[f"nische_{ep}"]); ok = np.zeros(len(A), np.int64); ist2x(A, ok)
        idx = np.where(ok == 1)[0]
        if len(idx) > 64: idx = np.sort(np.random.default_rng(2510 + li * 10 + ti).choice(idx, 64, replace=False))
        progs.append(A[idx]); meta += [[li, ep, int(k)] for k in idx]
        div[f"{n}_{ep}"] = dict(g2x_nische=int(ok.sum()), stichprobe=int(len(idx)), verschieden=int(len(np.unique(A[idx], axis=0))))
P = np.ascontiguousarray(np.concatenate(progs, 0)); M = len(P)
n2 = np.zeros(M, np.int64); n3 = np.zeros(M, np.int64); n3k = np.zeros(M, np.int64); fund = np.full((M, 32, 2), -1, np.int64); nf = np.zeros(M, np.int64)
json.dump(dict(phase="nachbarn", M=M, sek=round(time.time() - t0, 1)), open(os.path.join(B, "nachbarn_status.json"), "w"))
nachbarn(P, n2, n3, n3k, fund, nf)
np.savez_compressed(os.path.join(B, "nachbarn.npz"), P=P, meta=np.array(meta, np.int64), n2=n2, n3=n3, n3k=n3k, fund=fund, nf=nf, namen=np.array(namen))
json.dump(dict(phase="fertig", M=M, sek=round(time.time() - t0, 1), diversitaet=div), open(os.path.join(B, "nachbarn_status.json"), "w"))
open(os.path.join(B, "NACHBARN_FERTIG"), "w").write("ok")
