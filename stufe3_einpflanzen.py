import sys, os, json, time, subprocess, numpy as np, numba as nb
from numba import njit, prange
# Einpflanzungstest Stufe 3, Treiber. Verwendet die njit-Funktionen aus soup3.py unverändert und bildet main() (learn > 0) nach.
MODUS = sys.argv[1]; B = sys.argv[2]; sys.path.insert(0, B)
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; SK = 4242; STEPS = 4096
P = dict(niches=5, side=128, cnp=0.05, steps=4096, p_succ=1.0, p_base=0.3, learn=256, levels=[0, 1, 2, 8, 9])
NS = P["side"] ** 2; N = P["niches"] * NS; NI = 2; LO = NI * NS; HI = LO + NS
THR = int(round((1 / 4096) * 2 ** 30)); CNP = int(round(P["cnp"] * 2 ** 24)); NLEV = np.array(P["levels"], np.int64)
E0 = 768; EIN = 64; EP = E0 + EIN; DAUER = 512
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

def epoche(st, seed, ep, sk):
    soup = st["soup"]
    S.task_step_learn(soup, st["prev"], st["pheno"], st["pscore"], st["pmask"], st["passed"], NS, seed, ep, P["steps"], K, P["learn"], True,
                      sk["births"], sk["acc"], sk["skp"], NLEV, np.zeros(P["niches"], np.uint8), sk["tst"])
    m, cross = S.make_pairs(N, NS, P["side"], CNP, seed, ep, st["order"], st["used"], st["pairs"])
    S.mutate(soup, seed, ep, THR)
    S.interact(soup, st["pairs"], m, st["passed"], sk["sbits"], seed, ep, K, P["p_succ"], P["p_base"], False, sk["ist"])

def schmier():
    return dict(births=np.zeros(N, np.int64), acc=np.zeros(N, np.int64), skp=np.zeros(N, np.int64), tst=np.zeros(N, np.int64), ist=np.zeros(N, np.int64), sbits=np.zeros(N, np.int32))

def messen(st, prog):
    g = np.ascontiguousarray(st["soup"][LO:HI]); ph = np.ascontiguousarray(st["pheno"][LO:HI])
    fg = np.zeros(NS, np.uint8); fp = np.zeros(NS, np.uint8); nl = np.array([NI], np.int64)
    S.full_correct_arr(g, NS, P["steps"], K, fg, nl); S.full_correct_arr(ph, NS, P["steps"], K, fp, nl)
    idx = np.where(fg == 1)[0]
    if len(idx) > 256: idx = np.sort(np.random.default_rng(7).choice(idx, 256, replace=False))
    ko = np.zeros(len(idx), np.int64)
    if len(idx): kopie(g, idx.astype(np.int64), ko)
    return dict(g2x=int(fg.sum()), exakt=int((g == prog[None, :]).all(1).sum()) if prog is not None else -1,
                kopie_n=int(len(idx)), kopie_ok=int((ko >= 5).sum()), pass_frac=float(st["passed"][LO:HI].mean()), pheno_full=int(fp.sum()))

def speichern(st, pfad, **extra):
    np.savez(pfad, **st, **extra)

def laden(pfad):
    z = np.load(pfad); return {k: z[k].copy() for k in ["soup", "prev", "pheno", "pscore", "pmask", "passed", "order", "used", "pairs"]}

if MODUS == "test":
    seed = int(sys.argv[3]); thr = int(sys.argv[4]); nb.set_num_threads(thr)
    ck = np.load(os.path.join(B, "ck_AF_768.npy")); st = neuer_zustand(ck); sk = schmier()
    for ep in range(E0, E0 + 4): epoche(st, seed, ep, sk)
    ref = np.load(os.path.join(B, "test_resume", "ck_000000771.npy"))
    json.dump(dict(gleich=bool(np.array_equal(ref, st["soup"])), abweichende_zeilen=int((ref != st["soup"]).any(1).sum())), open(os.path.join(B, "test_ergebnis.json"), "w"))

elif MODUS == "einlauf":
    seed = int(sys.argv[3]); thr = int(sys.argv[4]); nb.set_num_threads(thr)
    ck = np.load(os.path.join(B, "ck_AF_768.npy")); st = neuer_zustand(ck); sk = schmier(); verlauf = []
    t0 = time.time()
    for ep in range(E0, EP):
        epoche(st, seed, ep, sk)
        if (ep - E0 + 1) % 8 == 0: verlauf.append([ep + 1, float(st["passed"][LO:HI].mean())])
    sek = (time.time() - t0) / EIN
    speichern(st, os.path.join(B, f"zustand_s{seed}.npz"))
    json.dump(dict(seed=seed, threads=thr, sek_je_epoche=sek, pass_verlauf=verlauf, messung_nach_einlauf=messen(st, None)), open(os.path.join(B, f"einlauf_s{seed}.json"), "w"))

elif MODUS == "arm":
    seed = int(sys.argv[3]); name = sys.argv[4]; ci = int(sys.argv[5]); typ = sys.argv[6]; dosis = int(sys.argv[7]); thr = int(sys.argv[8]); nb.set_num_threads(thr)
    kd = np.load(os.path.join(B, "kandidaten.npz")); prog = kd["kand"][ci] if typ == "kand" else kd["eltern"][ci]
    plaetze = LO + kd["plaetze"][:dosis]
    st = laden(os.path.join(B, f"zustand_s{seed}.npz")); sk = schmier()
    st["soup"][plaetze] = prog
    reihe = [dict(epochen=0, **messen(st, prog))]; schnapp = {}
    t0 = time.time()
    for k in range(DAUER):
        epoche(st, seed, EP + k, sk)
        if (k + 1) % 8 == 0: reihe.append(dict(epochen=k + 1, **messen(st, prog)))
        if (k + 1) in (64, 128, 256, 512): schnapp[f"nische_{k + 1}"] = st["soup"][LO:HI].copy()
    os.makedirs(os.path.join(B, "arme"), exist_ok=True)
    np.savez_compressed(os.path.join(B, "arme", name + ".npz"), prog=prog, plaetze=plaetze, **schnapp)
    json.dump(dict(name=name, seed=seed, kandidat=ci, typ=typ, dosis=dosis, sek=round(time.time() - t0, 1), reihe=reihe), open(os.path.join(B, "arme", name + ".json"), "w"))

elif MODUS == "lauf":
    # Ablaufplaner auf dem Hub
    PY = sys.executable; O = B; env = dict(os.environ, NUMBA_CACHE_DIR=os.path.join(B, "nbc"))
    def st_(msg, **kw): json.dump(dict(phase=msg, zeit=time.strftime("%H:%M:%S"), **kw), open(os.path.join(O, "status.json"), "w"))
    def run(args, thr, log):
        return subprocess.Popen([PY, os.path.join(B, "stufe3_einpflanzen.py")] + args + [str(thr)] if args[0] != "arm" else [PY, os.path.join(B, "stufe3_einpflanzen.py")] + args, cwd=B, env=env, stdout=open(os.path.join(B, log), "w"), stderr=subprocess.STDOUT)
    # Kandidaten
    z = np.load(os.path.join(B, "distanz.npz")); val = np.where(z["dsub"] < 999)[0]
    wahl = np.random.default_rng(2410).choice(len(val), 4, replace=False); gi = val[wahl]
    kand = z["best"][gi].copy(); elt = z["G"][gi].copy()
    buf = np.zeros(N2, np.uint8); pruef = []
    for a in range(4):
        okk = bool(full16(kand[a], 2, buf)); kk = int(selfrep1(kand[a], SK, 0)); oke = bool(full16(elt[a], 2, buf)); ke = int(selfrep1(elt[a], SK, 0))
        pruef.append(dict(index=int(gi[a]), kand_2x=okk, kand_kopie=kk, eltern_2x=oke, eltern_kopie=ke, abstand=int((kand[a] != elt[a]).sum())))
    plaetze = np.random.default_rng(2411).choice(NS, 64, replace=False).astype(np.int64)
    np.savez(os.path.join(B, "kandidaten.npz"), kand=kand, eltern=elt, plaetze=plaetze, index=gi)
    json.dump(pruef, open(os.path.join(B, "kandidaten.json"), "w"))
    if not all(p["kand_2x"] and p["kand_kopie"] >= 5 for p in pruef): st_("FEHLER_kandidaten", pruef=pruef); open(os.path.join(O, "ALLES_FERTIG"), "w").write("fehler"); sys.exit()
    # Gleichheitstest
    st_("test_soup3")
    os.makedirs(os.path.join(B, "test_resume"), exist_ok=True)
    import shutil; shutil.copy(os.path.join(B, "ck_AF_768.npy"), os.path.join(B, "test_resume", "ck_000000768.npy"))
    r = subprocess.run([PY, os.path.join(B, "soup3.py"), "--out", os.path.join(B, "test_resume"), "--seed", "1", "--epochs", "771", "--threads", "16", "--niches", "5", "--side", "128",
                        "--cnp", "0.05", "--steps", "4096", "--p_succ", "1.0", "--p_base", "0.3", "--select", "exact", "--log_every", "8", "--ck_every", "771",
                        "--selfrep_every", "512", "--selfrep_sample", "256", "--resume", "--learn", "256", "--levels", "0,1,2,8,9"], cwd=B, env=env, stdout=open(os.path.join(B, "test_soup3.log"), "w"), stderr=subprocess.STDOUT)
    st_("test_treiber"); run(["test", B, "1"], 16, "test_treiber.log").wait()
    te = json.load(open(os.path.join(B, "test_ergebnis.json")))
    if not te["gleich"]: st_("FEHLER_test", **te); open(os.path.join(O, "ALLES_FERTIG"), "w").write("fehler"); sys.exit()
    # Einlauf Seed 1, Zeitmessung
    st_("einlauf_s1", test=te); run(["einlauf", B, "1"], 16, "einlauf_s1.log").wait()
    t16 = json.load(open(os.path.join(B, "einlauf_s1.json")))["sek_je_epoche"]
    proj = (24 * DAUER + EIN) * t16 / 3600.0
    mit_s2 = proj <= 12.0
    arme = []
    for c in range(4):
        for typ in ("kand", "eltern"):
            for s in ((1, 2) if mit_s2 else (1,)):
                arme.append([s, f"haupt_k{c}_{typ}_d8_s{s}", c, typ, 8])
    for c in range(2):
        for typ in ("kand", "eltern"):
            for d in (1, 64): arme.append([1, f"erg_k{c}_{typ}_d{d}_s1", c, typ, d])
    st_("einlauf_s2" if mit_s2 else "arme", test=te, sek16=t16, hochrechnung_h=round(proj, 2), mit_seed2=mit_s2, n_arme=len(arme))
    if mit_s2: run(["einlauf", B, "2"], 16, "einlauf_s2.log").wait()
    offen = list(arme); laufend = []; fertig = 0; W = 4; TH = 4
    while offen or laufend:
        while offen and len(laufend) < W:
            s, name, c, typ, d = offen.pop(0)
            laufend.append(run(["arm", B, str(s), name, str(c), typ, str(d), str(TH)], TH, "log_" + name + ".txt"))
        time.sleep(30)
        still = [p for p in laufend if p.poll() is None]; fertig += len(laufend) - len(still); laufend = still
        st_("arme", test=te, sek16=t16, hochrechnung_h=round(proj, 2), mit_seed2=mit_s2, fertig=fertig, von=len(arme))
    st_("fertig", test=te, sek16=t16, hochrechnung_h=round(proj, 2), mit_seed2=mit_s2, n_arme=len(arme))
    open(os.path.join(O, "ALLES_FERTIG"), "w").write("ok")
