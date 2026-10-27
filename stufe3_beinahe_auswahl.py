import sys, os, json, numpy as np
from numba import njit, prange
# Auswahl des Beinahe-Lösers nach Astras Regel und Prüfung der Kontrollwerte
B = sys.argv[1]; sys.path.insert(0, B)
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; SK = 4242; STEPS = 4096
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
def ausg(A, out):
    for i in prange(A.shape[0]):
        buf = np.zeros(N2, np.uint8)
        for x in range(16):
            o, m, c = S.out_row(A[i], x, STEPS, K, buf, False); out[i, x] = o
A = np.load(os.path.join(B, "stufe3_nische3_lauf", "arme", "K256_s11.npz"))["n4_1024"]
u, inv, cnt = np.unique(A, axis=0, return_inverse=True, return_counts=True)
O = np.zeros((len(u), 16), np.int64); ausg(np.ascontiguousarray(u), O)
ziel = np.array([(2 * x + 1) & 255 for x in range(16)])
kand = [i for i in range(len(u)) if (O[i, 1:] == ziel[1:]).all() and O[i, 0] != ziel[0]]
kand = [i for i in kand if selfrep1(u[i], SK, 0) >= 5]
kand.sort(key=lambda i: (-cnt[i], bytes(u[i])))
b = kand[0]; P = u[b].copy(); V = P.copy(); V[14] = ord('>')
buf = np.zeros(N2, np.uint8)
ov = np.zeros((1, 16), np.int64); ausg(V[None, :].copy(), ov)
gleich = [i for i in kand if cnt[i] == cnt[b]]
R = dict(beinahe_hex=P.tobytes().hex(), beinahe_text=bytes(P).decode("latin1"), anzahl=int(cnt[b]), gleichstand=len(gleich) > 1, ausgabe_beinahe=O[b].tolist(),
         selfrep1_beinahe=int(selfrep1(P, SK, 0)), fundplaetze=np.where(inv.ravel() == b)[0].tolist(), stelle14_alt=chr(P[14]),
         voll_hex=V.tobytes().hex(), voll_text=bytes(V).decode("latin1"), ausgabe_voll=ov[0].tolist(), voll_2x1=bool(full16(V, 9, buf)),
         selfrep1_voll={str(sk): int(selfrep1(V, sk, 0)) for sk in [4242, 1, 2, 3, 4, 5, 6, 7, 8]},
         selfrep1_beinahe_seeds={str(sk): int(selfrep1(P, sk, 0)) for sk in [4242, 1, 2, 3, 4, 5, 6, 7, 8]},
         kandidaten_gesamt=len(kand), naechste=[[int(cnt[i]), int(O[i, 0])] for i in kand[1:4]])
os.makedirs(os.path.join(B, "stufe3_beinahe_lauf"), exist_ok=True)
json.dump(R, open(os.path.join(B, "stufe3_beinahe_lauf", "beinahe_auswahl.json"), "w"), indent=1, ensure_ascii=False)
