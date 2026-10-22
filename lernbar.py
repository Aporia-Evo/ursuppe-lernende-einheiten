"""lernbar.py: Offline-Lernbarkeit für 2x, unverändert aus der lernzeit-Messung vom 19.10.2026 (lifetimes2, Seed 777, 3 Leben je Band,
Messpunkte 40/160/640/2560/10240, Schrittgrenze 4096). Aufruf: python lernbar.py --ck PFAD --out DATEI.npz [--threads T]
Klassen: Beinahe (x+1 für x>=1, falsch bei x=0), x+1 voll, x, Rest; Ausgaben unter 4096 Schritten."""
import argparse, os, hashlib
import numpy as np, numba as nb
from numba import njit
T = 64; N2 = 128
KIND = np.full(256, 11, np.int8)
for ch, k in zip("[]+-.,<>{}", range(10)): KIND[ord(ch)] = k
KIND[0] = 10

@njit(cache=True)
def evaluate(tape, steps, kind):
    pc = 0; h0 = 0; h1 = 0
    for i in range(steps):
        h0 &= N2 - 1; h1 &= N2 - 1
        k = kind[tape[pc]]
        if k == 6: h0 -= 1
        elif k == 7: h0 += 1
        elif k == 8: h1 -= 1
        elif k == 9: h1 += 1
        elif k == 2: tape[h0] = (tape[h0] + 1) & 255
        elif k == 3: tape[h0] = (tape[h0] - 1) & 255
        elif k == 4: tape[h1] = tape[h0]
        elif k == 5: tape[h0] = tape[h1]
        elif k == 0:
            if kind[tape[h0]] == 10:
                sc = 1; pc += 1
                while pc < N2 and sc > 0:
                    kk = kind[tape[pc]]
                    if kk == 1: sc -= 1
                    if kk == 0: sc += 1
                    pc += 1
                pc -= 1
                if sc != 0: pc = N2
        elif k == 1:
            if kind[tape[h0]] != 10:
                so = 1; pc -= 1
                while pc >= 0 and so > 0:
                    kk = kind[tape[pc]]
                    if kk == 1: so += 1
                    if kk == 0: so -= 1
                    pc -= 1
                pc += 1
                if so != 0: pc = -1
        if pc < 0: break
        pc += 1
        if pc >= N2: break

pc8 = np.array([bin(i).count("1") for i in range(256)], dtype=np.int64)

@njit(cache=True)
def bits16(prog, steps, kind, tg, pc8):
    b = 0
    for x in range(16):
        t = np.zeros(128, np.uint8); t[0] = x; t[64:] = prog
        evaluate(t, steps, kind); b += 8 - pc8[t[1] ^ tg[x]]
    return b

@njit(parallel=True)
def outs_all(arr, steps, kind):
    n = arr.shape[0]; O = np.zeros((n, 16), np.uint8)
    for i in nb.prange(n):
        for x in range(16):
            t = np.zeros(128, np.uint8); t[0] = x; t[64:] = arr[i]
            evaluate(t, steps, kind); O[i, x] = t[1]
    return O

@njit(parallel=True)
def lifetimes2(starts, S_marks, steps, kind, tg, pc8, seed):
    K = starts.shape[0]; nm = S_marks.shape[0]
    hit = np.zeros((K, nm), np.int8); best = np.zeros((K, nm), np.int32)
    first = -np.ones(K, np.int64); final = np.zeros((K, 64), np.uint8)
    for k in nb.prange(K):
        np.random.seed(seed + k)
        ph = starts[k].copy(); sc = bits16(ph, steps, kind, tg, pc8); mi = 0
        for s in range(S_marks[-1]):
            if sc < 128:
                c = ph.copy(); c[np.random.randint(64)] = np.random.randint(256)
                b = bits16(c, steps, kind, tg, pc8)
                if b >= sc:
                    ph = c; sc = b
                    if sc == 128: first[k] = s + 1
            if s + 1 == S_marks[mi]:
                best[k, mi] = sc; hit[k, mi] = sc == 128; mi += 1
        final[k] = ph
    return hit, best, first, final

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ck", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--threads", type=int, default=12); ap.add_argument("--seed", type=int, default=777)
    a = ap.parse_args(); nb.set_num_threads(a.threads)
    nA = 16384; xs = np.arange(16); tg = ((2 * xs) & 255).astype(np.uint8)
    Sm = np.array([40, 160, 640, 2560, 10240])
    G = np.load(a.ck)[2 * nA:3 * nA].astype(np.uint8)
    h, b, fs, f = lifetimes2(np.repeat(G, 3, axis=0), Sm, 4096, KIND, tg, pc8.astype(np.int64), a.seed)
    O = outs_all(G, 4096, KIND)
    cls = np.full(nA, 3, np.int8)                       # 3 Rest
    cls[(O == xs).all(1)] = 2                           # 2 x
    ab1 = (O[:, 1:] == (xs[1:] + 1)).all(1)
    cls[ab1 & (O[:, 0] == 1)] = 1                       # 1 x+1 voll
    cls[ab1 & (O[:, 0] != 1)] = 0                       # 0 Beinahe
    geno2x = (O == tg).all(1)
    np.savez_compressed(a.out, hit=h, best=b, first=fs, final=f, cls=cls, geno2x=geno2x, S=Sm,
                        ck_sha=hashlib.sha256(G.tobytes()).hexdigest())
    print(os.path.basename(a.ck), "Treffer je Marke", h.sum(0).tolist(), "Klassen", np.bincount(cls, minlength=4).tolist(), "geno2x", int(geno2x.sum()), flush=True)

if __name__ == "__main__":
    main()
