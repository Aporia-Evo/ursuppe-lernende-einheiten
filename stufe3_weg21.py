import sys, os, json, itertools, numpy as np
from numba import njit, prange
# stufe3_weg21: kleinste Änderungsmengen von k0 zu kopierfähigen genetischen 2x+1-Lösern und Wege dorthin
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
def teilmengen(k0, pos, val, l9, l2, b9):
    d = pos.shape[0]
    for m in prange(1 << d):
        buf = np.zeros(N2, np.uint8); q = k0.copy()
        for b in range(d):
            if (m >> b) & 1: q[pos[b]] = val[b]
        l9[m] = full16(q, 9, buf); l2[m] = full16(q, 2, buf)
        b9[m] = S.score_bits16(q, 9, STEPS, K, buf, 0, False)[0]

def bau(k0, pos, val, m):
    q = k0.copy()
    for b in range(len(pos)):
        if (m >> b) & 1: q[pos[b]] = val[b]
    return q

k0 = np.load(os.path.join(B, "stufe3_einpflanzen_lauf", "kandidaten.npz"))["kand"][0]
N3 = json.load(open(os.path.join(B, "stufe3_nische3_lauf", "stufe3_nische3_nach3.json"), encoding="utf-8"))
buf = np.zeros(N2, np.uint8); E = {}
for n, v in sorted(N3.items()):
    if v.get("kopierend", 0) == 0: continue
    P = np.frombuffer(v["haeufigstes"].encode("latin1"), np.uint8).copy()
    pos = np.array([p for p in range(T) if K[P[p]] != K[k0[p]]], np.int64); val = P[pos].astype(np.uint8); d = len(pos)
    voll = bau(k0, pos, val, (1 << d) - 1)
    r = dict(programm=v["haeufigstes"], d=d, stellen=[[int(p), chr(k0[p]), chr(P[p])] for p in pos],
             voll_2x1=bool(full16(voll, 9, buf)), voll_kopie=int(selfrep1(voll, SK, 0)), original_2x1=bool(full16(P, 9, buf)))
    l9 = np.zeros(1 << d, np.bool_); l2 = np.zeros(1 << d, np.bool_); b9 = np.zeros(1 << d, np.int64)
    teilmengen(k0, pos, val, l9, l2, b9)
    pc = np.array([bin(m).count("1") for m in range(1 << d)])
    kand_m = sorted(np.where(l9)[0].tolist(), key=lambda m: pc[m])
    minimal = []; kmin = None
    for m in kand_m:
        if kmin is not None and pc[m] > kmin: break
        if selfrep1(bau(k0, pos, val, m), SK, 0) >= 5:
            kmin = pc[m]; minimal.append(m)
    r["teilmengen_mit_2x1"] = int(l9.sum())
    r["kleinste_zahl"] = int(kmin) if kmin is not None else None
    r["kleinste_mengen"] = [[[int(pos[b]), chr(val[b])] for b in range(d) if (m >> b) & 1] for m in minimal]
    wege = []
    for M in minimal:
        bits = [b for b in range(d) if (M >> b) & 1]; mm = len(bits)
        sub = {}
        for s in range(1 << mm):
            g = 0
            for i, b in enumerate(bits):
                if (s >> i) & 1: g |= 1 << b
            sub[s] = g
        kop = {s: selfrep1(bau(k0, pos, val, sub[s]), SK, 0) >= 5 for s in range(1 << mm)}
        voll_s = (1 << mm) - 1
        def gibt_weg(knoten_ok, kante_ok):
            reach = {0: True}
            for s in sorted(range(1, 1 << mm), key=lambda s: bin(s).count("1")):
                ok = knoten_ok(s) or s == voll_s
                reach[s] = ok and any(reach.get(s ^ (1 << i), False) and kante_ok(sub[s ^ (1 << i)], sub[s]) for i in range(mm) if (s >> i) & 1)
            return bool(reach[voll_s])
        wege.append(dict(menge=[int(pos[b]) for b in bits],
                         kopie=gibt_weg(lambda s: kop[s], lambda a, b_: True),
                         bits_nicht_fallend=gibt_weg(lambda s: True, lambda a, b_: b9[b_] >= b9[a]),
                         kopie_und_bits=gibt_weg(lambda s: kop[s], lambda a, b_: b9[b_] >= b9[a]),
                         zwischen_2x=gibt_weg(lambda s: bool(l2[sub[s]]), lambda a, b_: True),
                         bits_entlang=[int(b9[sub[s]]) for s in sorted(range(1 << mm), key=lambda s: bin(s).count("1"))]))
    r["wege"] = wege; r["bits_k0"] = int(b9[0])
    E[n] = r
os.makedirs(os.path.join(B, "stufe3_weg21_lauf"), exist_ok=True)
json.dump(E, open(os.path.join(B, "stufe3_weg21_lauf", "stufe3_weg21_ergebnis.json"), "w"), indent=1, ensure_ascii=False)
