import sys, os, json, itertools, numpy as np
from numba import njit
# Begrenzte Umbauprüfung nach stufe3_nachbarn: <[->++<]a -> <[->+++<] an den Stellen 6 bis 14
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



kd = np.load(os.path.join(B, "stufe3_einpflanzen_lauf", "kandidaten.npz")); kand = kd["kand"]
buf = np.zeros(N2, np.uint8)
CH = [(12, ord('+')), (13, ord('<')), (14, ord(']'))]
R = {"kandidaten": []}
for c in range(4):
    k = kand[c]; assert bytes(k[6:15]) == b"<[->++<]a", bytes(k[6:15])
    zs = {}
    for m in range(8):
        q = k.copy()
        for b in range(3):
            if (m >> b) & 1: q[CH[b][0]] = CH[b][1]
        b2 = S.score_bits16(q, 2, STEPS, K, buf, 0, False)[0]; b3 = S.score_bits16(q, 8, STEPS, K, buf, 0, False)[0]
        zs[m] = dict(teil=[CH[b][0] for b in range(3) if (m >> b) & 1], kette=bytes(q[6:15]).decode("latin1"), l2x=bool(full16(q, 2, buf)), l3x=bool(full16(q, 8, buf)),
                     bits2=int(b2), bits3=int(b3), kopie=int(selfrep1(q, SK, 0)))
    wege = []
    for perm in itertools.permutations(range(3)):
        mm = [0]; acc = 0
        for b in perm: acc |= 1 << b; mm.append(acc)
        zw = mm[1:-1]
        wege.append(dict(reihenfolge=[CH[b][0] for b in perm], alle_2x=all(zs[x]["l2x"] for x in zw), alle_kopie=all(zs[x]["kopie"] >= 5 for x in zw),
                         alle_beides=all(zs[x]["l2x"] and zs[x]["kopie"] >= 5 for x in zw)))
    R["kandidaten"].append(dict(zustaende=zs, wege=wege))
z = np.load(os.path.join(B, "stufe3_nachbarn_lauf", "nachbarn.npz")); P = z["P"]; meta = z["meta"]; w = (meta[:, 1] == 512) & (meta[:, 0] >= 0)
A = P[w]; kl = K.astype(np.int64)[A]
u, cnt = np.unique(A[:, :15], axis=0, return_counts=True); o = np.argsort(-cnt)[:5]
R["logik"] = dict(n=int(len(A)), ketten_0_14=int(len(u)), skelette=int(len(np.unique(kl, axis=0))), skelette_kandidaten=int(len(np.unique(K.astype(np.int64)[kand], axis=0))),
                  haeufigste_ketten=[[bytes(u[i]).decode("latin1"), int(cnt[i])] for i in o])
json.dump(R, open(os.path.join(B, "stufe3_umbau_lauf", "stufe3_umbau_ergebnis.json"), "w"), indent=1, ensure_ascii=False)
