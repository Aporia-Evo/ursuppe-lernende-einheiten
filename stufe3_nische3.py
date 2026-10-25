import sys, os, json, time, subprocess, numpy as np, numba as nb
from numba import njit, prange
# 3x-Nischentest Stufe 3, Treiber nach stufe3_einpflanzen.py. Verwendet die njit-Funktionen aus soup3.py unverändert und bildet main() (learn > 0) nach.
MODUS = sys.argv[1]; B = sys.argv[2]; sys.path.insert(0, B)
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; SK = 4242; STEPS = 4096
P = dict(niches=5, side=128, cnp=0.05, steps=4096, p_succ=1.0, p_base=0.3, learn=256, levels=[0, 1, 2, 8, 9])
NS = P["side"] ** 2; N = P["niches"] * NS; NI = 2; LO = NI * NS; HI = LO + NS
THR = int(round((1 / 4096) * 2 ** 30)); CNP = int(round(P["cnp"] * 2 ** 24)); NLEV = np.array(P["levels"], np.int64)
E0 = 768; EIN = 64; EP = E0 + EIN; DAUER = 1024; N3 = 3; PAT = np.frombuffer(b'[->+++<]', np.uint8)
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
def kopie(arr, idx, out):
    for q in prange(idx.shape[0]): out[q] = selfrep1(arr[idx[q]], SK, 0)

def neuer_zustand(soup):
    st = dict(soup=soup.copy(), prev=soup.copy(), pheno=soup.copy(), pscore=np.zeros(N, np.int32), pmask=np.zeros(N, np.uint64),
              passed=np.zeros(N, np.bool_), order=np.zeros(N, np.int64), used=np.zeros(N, np.bool_), pairs=np.zeros((N // 2, 2), np.int64))
    st["prev"][:, 0] ^= 1
    return st

def epoche(st, seed, ep, sk, learn=256):
    soup = st["soup"]
    if learn > 0:
        S.task_step_learn(soup, st["prev"], st["pheno"], st["pscore"], st["pmask"], st["passed"], NS, seed, ep, P["steps"], K, learn, True,
                          sk["births"], sk["acc"], sk["skp"], NLEV, np.zeros(P["niches"], np.uint8), sk["tst"])
    else:
        S.task_step(soup, st["prev"], st["passed"], sk["sbits"], NS, seed, ep, P["steps"], K, False, sk["births"], NLEV, sk["tst"])
    m, cross = S.make_pairs(N, NS, P["side"], CNP, seed, ep, st["order"], st["used"], st["pairs"])
    S.mutate(soup, seed, ep, THR)
    S.interact(soup, st["pairs"], m, st["passed"], sk["sbits"], seed, ep, K, P["p_succ"], P["p_base"], False, sk["ist"])

def schmier():
    return dict(births=np.zeros(N, np.int64), acc=np.zeros(N, np.int64), skp=np.zeros(N, np.int64), tst=np.zeros(N, np.int64), ist=np.zeros(N, np.int64), sbits=np.zeros(N, np.int32))

def messen(st):
    soup = st["soup"]; ph = st["pheno"]
    fe = np.zeros(N, np.uint8); f2 = np.zeros(N, np.uint8); fp = np.zeros(N, np.uint8)
    S.full_correct_arr(soup, NS, P["steps"], K, fe, NLEV); S.full_correct_arr(soup, NS, P["steps"], K, f2, np.full(P["niches"], 2, np.int64)); S.full_correct_arr(ph, NS, P["steps"], K, fp, NLEV)
    r = dict(g_eigen=fe.reshape(P["niches"], NS).sum(1).tolist(), g2x=f2.reshape(P["niches"], NS).sum(1).tolist(), pheno_eigen=fp.reshape(P["niches"], NS).sum(1).tolist(),
             pass_frac=[round(float(x), 6) for x in st["passed"].reshape(P["niches"], NS).mean(1)])
    lo = N3 * NS; g3 = np.ascontiguousarray(soup[lo:lo + NS]); idx = np.where(fe[lo:lo + NS] == 1)[0]
    if len(idx) > 256: idx = np.sort(np.random.default_rng(7).choice(idx, 256, replace=False))
    ko = np.zeros(len(idx), np.int64)
    if len(idx): kopie(g3, idx.astype(np.int64), ko)
    win = np.lib.stride_tricks.sliding_window_view(g3, 8, axis=1)
    r.update(n3_kopie_n=int(len(idx)), n3_kopie_ok=int((ko >= 5).sum()), n3_muster=int((win == PAT).all(-1).any(-1).sum()))
    return r

def speichern(st, pfad):
    np.savez(pfad, **st)

def laden(pfad):
    z = np.load(pfad); return {k: z[k].copy() for k in ["soup", "prev", "pheno", "pscore", "pmask", "passed", "order", "used", "pairs"]}

if MODUS == "test":
    seed = int(sys.argv[3]); learn = int(sys.argv[4]); thr = int(sys.argv[5]); nb.set_num_threads(thr)
    ck = np.load(os.path.join(B, "ck_AF_768.npy")); st = neuer_zustand(ck); sk = schmier()
    for ep in range(E0, E0 + 4): epoche(st, seed, ep, sk, learn)
    ref = np.load(os.path.join(B, f"test_resume_L{learn}", "ck_000000771.npy"))
    json.dump(dict(gleich=bool(np.array_equal(ref, st["soup"])), abweichende_zeilen=int((ref != st["soup"]).any(1).sum())), open(os.path.join(B, f"test_ergebnis_L{learn}.json"), "w"))

elif MODUS == "einlauf":
    seed = int(sys.argv[3]); thr = int(sys.argv[4]); nb.set_num_threads(thr)
    ck = np.load(os.path.join(B, "ck_AF_768.npy")); st = neuer_zustand(ck); sk = schmier()
    t0 = time.time()
    for ep in range(E0, EP): epoche(st, seed, ep, sk, 256)
    sek = (time.time() - t0) / EIN
    speichern(st, os.path.join(B, f"zustand_s{seed}.npz"))
    json.dump(dict(seed=seed, threads=thr, sek_je_epoche=sek, messung_nach_einlauf=messen(st)), open(os.path.join(B, f"einlauf_s{seed}.json"), "w"))

elif MODUS == "arm":
    seed = int(sys.argv[3]); name = sys.argv[4]; typ = sys.argv[5]; learn = int(sys.argv[6]); thr = int(sys.argv[7]); nb.set_num_threads(thr)
    kd = np.load(os.path.join(B, "kandidaten.npz")); prog = kd["kand"][0] if typ == "kand" else kd["eltern"][0]
    plaetze = LO + kd["plaetze"][:8]
    st = laden(os.path.join(B, f"zustand_s{seed}.npz")); sk = schmier()
    st["soup"][plaetze] = prog
    reihe = [dict(epochen=0, **messen(st))]; schnapp = {}
    t0 = time.time()
    for k in range(DAUER):
        epoche(st, seed, EP + k, sk, learn)
        if (k + 1) % 8 == 0: reihe.append(dict(epochen=k + 1, **messen(st)))
        if (k + 1) in (256, 512, 768, 1024):
            schnapp[f"n3_{k + 1}"] = st["soup"][3 * NS:4 * NS].copy(); schnapp[f"n4_{k + 1}"] = st["soup"][4 * NS:5 * NS].copy()
            json.dump(dict(name=name, seed=seed, typ=typ, learn=learn, sek=round(time.time() - t0, 1), reihe=reihe, teil=True), open(os.path.join(B, "arme", name + ".json"), "w"))
    np.savez_compressed(os.path.join(B, "arme", name + ".npz"), prog=prog, plaetze=plaetze, **schnapp)
    json.dump(dict(name=name, seed=seed, typ=typ, learn=learn, sek=round(time.time() - t0, 1), reihe=reihe), open(os.path.join(B, "arme", name + ".json"), "w"))

elif MODUS == "lauf":
    PY = sys.executable; env = dict(os.environ, NUMBA_CACHE_DIR=os.path.join(B, "nbc")); SKR = os.path.join(B, "stufe3_nische3.py")
    os.makedirs(os.path.join(B, "arme"), exist_ok=True)
    def st_(msg, **kw): json.dump(dict(phase=msg, zeit=time.strftime("%H:%M:%S"), **kw), open(os.path.join(B, "status.json"), "w"))
    def run(args, log): return subprocess.Popen([PY, SKR] + args, cwd=B, env=env, stdout=open(os.path.join(B, log), "w"), stderr=subprocess.STDOUT)
    import shutil
    tests = {}
    for L in (256, 0):
        st_("test_soup3_L%d" % L); d = os.path.join(B, f"test_resume_L{L}"); os.makedirs(d, exist_ok=True); shutil.copy(os.path.join(B, "ck_AF_768.npy"), os.path.join(d, "ck_000000768.npy"))
        subprocess.run([PY, os.path.join(B, "soup3.py"), "--out", d, "--seed", "11", "--epochs", "771", "--threads", "16", "--niches", "5", "--side", "128",
                        "--cnp", "0.05", "--steps", "4096", "--p_succ", "1.0", "--p_base", "0.3", "--select", "exact", "--log_every", "8", "--ck_every", "771",
                        "--selfrep_every", "512", "--selfrep_sample", "256", "--resume", "--learn", str(L), "--levels", "0,1,2,8,9"], cwd=B, env=env, stdout=open(os.path.join(B, f"test_soup3_L{L}.log"), "w"), stderr=subprocess.STDOUT)
        run(["test", B, "11", str(L), "16"], f"test_treiber_L{L}.log").wait()
        tests[L] = json.load(open(os.path.join(B, f"test_ergebnis_L{L}.json")))
    if not all(t["gleich"] for t in tests.values()): st_("FEHLER_test", tests=tests); open(os.path.join(B, "ALLES_FERTIG"), "w").write("fehler"); sys.exit()
    SEEDS = [11, 12, 13, 14]
    st_("einlauf_s11", tests=tests); run(["einlauf", B, "11", "16"], "einlauf_s11.log").wait()
    t16 = json.load(open(os.path.join(B, "einlauf_s11.json")))["sek_je_epoche"]
    proj = (12 * DAUER + 3 * EIN) * t16 / 3600.0
    k0_seeds = SEEDS if proj <= 12 else (SEEDS[:2] if (8 * DAUER + 2 * DAUER + 3 * EIN) * t16 / 3600.0 <= 12 else [])
    for s in SEEDS[1:]:
        st_("einlauf_s%d" % s, tests=tests, sek16=t16, hochrechnung_h=round(proj, 2)); run(["einlauf", B, str(s), "16"], f"einlauf_s{s}.log").wait()
    arme = []
    for s in SEEDS:
        arme.append([s, f"K256_s{s}", "kand", 256]); arme.append([s, f"E256_s{s}", "eltern", 256])
        if s in k0_seeds: arme.append([s, f"K0_s{s}", "kand", 0])
    offen = list(arme); laufend = []; fertig = 0; W = 4; TH = 4
    while offen or laufend:
        while offen and len(laufend) < W:
            s, name, typ, L = offen.pop(0)
            laufend.append(run(["arm", B, str(s), name, typ, str(L), str(TH)], "log_" + name + ".txt"))
        time.sleep(30)
        still = [p for p in laufend if p.poll() is None]; fertig += len(laufend) - len(still); laufend = still
        st_("arme", tests=tests, sek16=t16, hochrechnung_h=round(proj, 2), k0_seeds=k0_seeds, fertig=fertig, von=len(arme))
    st_("fertig", tests=tests, sek16=t16, hochrechnung_h=round(proj, 2), k0_seeds=k0_seeds, n_arme=len(arme))
    open(os.path.join(B, "ALLES_FERTIG"), "w").write("ok")
