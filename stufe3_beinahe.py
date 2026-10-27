import sys, os, json, time, subprocess, numpy as np, numba as nb
from numba import njit, prange
# Beinahe-Löser-Test Stufe 3, Treiber nach stufe3_nische3.py. Verwendet die njit-Funktionen aus soup3.py unverändert und bildet main() (learn > 0) nach.
MODUS = sys.argv[1]; B = sys.argv[2]; sys.path.insert(0, B)
import soup3 as S
K = S.KIND; T = S.T; N2 = S.N2; SK = 4242; STEPS = 4096
P = dict(niches=5, side=128, cnp=0.05, steps=4096, p_succ=1.0, p_base=0.3, learn=256, levels=[0, 1, 2, 8, 9])
NS = P["side"] ** 2; N = P["niches"] * NS; NI = 2; LO = NI * NS; HI = LO + NS
THR = int(round((1 / 4096) * 2 ** 30)); CNP = int(round(P["cnp"] * 2 ** 24)); NLEV = np.array(P["levels"], np.int64)
E0 = 768; EIN = 64; EP = E0 + EIN; DAUER = 1024; N4 = 4; LO4 = N4 * NS; HI4 = LO4 + NS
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


@njit(parallel=True, cache=True)
def voll_zeilen(A, idx, level, out):
    for q in prange(idx.shape[0]):
        buf = np.zeros(N2, np.uint8)
        out[q] = 1 if full16(A[idx[q]], level, buf) else 0

class Prot:
    def __init__(self, st, plaetze_lokal):
        self.full = np.zeros(NS, np.uint8)
        idx = np.arange(NS, dtype=np.int64); voll_zeilen(st["soup"][LO4:HI4], idx, 9, self.full)
        self.ms = {}
        for i in np.where(self.full == 1)[0]:
            h = st["soup"][LO4 + i].tobytes(); self.ms[h] = self.ms.get(h, 0) + 1
        self.lab = np.zeros(NS, np.uint8); self.lab[plaetze_lokal] = 1
        self.ev = []; self.hexneu = []; self.hexset = set()
    def phase(self, st, pre4, name, ep, pre_all=None, pairs=None, m=0):
        post = st["soup"][LO4:HI4]
        ch = np.where((pre4 != post).any(1))[0].astype(np.int64)
        if len(ch) == 0: return
        f = np.zeros(len(ch), np.uint8); voll_zeilen(st["soup"][LO4:HI4], ch, 9, f)
        if name == "interaktion":
            partner = np.full(N, -1, np.int64); pr = pairs[:m]; partner[pr[:, 0]] = pr[:, 1]; partner[pr[:, 1]] = pr[:, 0]
            lab_alt = self.lab.copy()
            for i in ch:
                p = partner[LO4 + i]
                if p < 0: continue
                hp = int((post[i] != pre_all[p]).sum()); hs = int((post[i] != pre4[i]).sum())
                if hp < hs: self.lab[i] = lab_alt[p - LO4] if LO4 <= p < HI4 else 0
        pre_ms = dict(self.ms)
        for k, i in enumerate(ch):
            if self.full[i]:
                h = pre4[i].tobytes(); self.ms[h] -= 1
                if self.ms[h] == 0: del self.ms[h]
        for k, i in enumerate(ch):
            if f[k]:
                h = post[i].tobytes(); self.ms[h] = self.ms.get(h, 0) + 1
                if not self.full[i]:
                    istneu = h not in pre_ms
                    sr = int(selfrep1(post[i].copy(), SK, 0)) if istneu else -1
                    self.ev.append([ep, name, int(i), int(self.lab[i]), sr, int(istneu)])
                    if istneu and len(self.hexneu) < 500 and h not in self.hexset:
                        self.hexset.add(h); self.hexneu.append([ep, name, int(i), sr, post[i].tobytes().hex()])
        self.full[ch] = f

def epoche_log(st, seed, ep, sk, learn, pr):
    soup = st["soup"]
    if learn > 0:
        S.task_step_learn(soup, st["prev"], st["pheno"], st["pscore"], st["pmask"], st["passed"], NS, seed, ep, P["steps"], K, learn, True,
                          sk["births"], sk["acc"], sk["skp"], NLEV, np.zeros(P["niches"], np.uint8), sk["tst"])
    else:
        S.task_step(soup, st["prev"], st["passed"], sk["sbits"], NS, seed, ep, P["steps"], K, False, sk["births"], NLEV, sk["tst"])
    m, cross = S.make_pairs(N, NS, P["side"], CNP, seed, ep, st["order"], st["used"], st["pairs"])
    pre4 = soup[LO4:HI4].copy(); S.mutate(soup, seed, ep, THR); pr.phase(st, pre4, "mutation", ep)
    pre_all = soup.copy(); pre4 = pre_all[LO4:HI4]
    S.interact(soup, st["pairs"], m, st["passed"], sk["sbits"], seed, ep, K, P["p_succ"], P["p_base"], False, sk["ist"])
    pr.phase(st, pre4, "interaktion", ep, pre_all, st["pairs"], m)

def messen(st, pr, progB, progV):
    g = np.ascontiguousarray(st["soup"][LO4:HI4]); ph = np.ascontiguousarray(st["pheno"][LO4:HI4])
    fg = np.zeros(NS, np.uint8); fp = np.zeros(NS, np.uint8); nl = np.array([9], np.int64)
    S.full_correct_arr(g, NS, P["steps"], K, fg, nl); S.full_correct_arr(ph, NS, P["steps"], K, fp, nl)
    idx = np.where(fg == 1)[0]
    if len(idx) > 256: idx = np.sort(np.random.default_rng(7).choice(idx, 256, replace=False))
    ko = np.zeros(len(idx), np.int64)
    if len(idx): kopie(g, idx.astype(np.int64), ko)
    g21 = int(fg.sum()); anteil = float((ko >= 5).mean()) if len(idx) else 0.0
    return dict(g21=g21, kopie_n=int(len(idx)), kopie_ok=int((ko >= 5).sum()), g21k=round(g21 * anteil, 1),
                markiert=int(pr.lab.sum()), markiert_loeser=int((pr.lab.astype(bool) & (fg == 1)).sum()),
                exakt_B=int((g == progB[None, :]).all(1).sum()), exakt_V=int((g == progV[None, :]).all(1).sum()),
                pass_frac=round(float(st["passed"][LO4:HI4].mean()), 6), pheno_voll=int(fp.sum()), abweichung_prot=int((fg != pr.full).sum()))

def speichern(st, pfad): np.savez(pfad, **st)
def laden(pfad):
    z = np.load(pfad); return {k: z[k].copy() for k in ["soup", "prev", "pheno", "pscore", "pmask", "passed", "order", "used", "pairs"]}
def progs():
    j = json.load(open(os.path.join(B, "beinahe_auswahl.json"), encoding="utf-8"))
    return np.frombuffer(bytes.fromhex(j["beinahe_hex"]), np.uint8).copy(), np.frombuffer(bytes.fromhex(j["voll_hex"]), np.uint8).copy()
PLAETZE = None
def plaetze():
    return np.load(os.path.join(B, "kandidaten.npz"))["plaetze"][:8].astype(np.int64)

if MODUS == "test":
    seed = int(sys.argv[3]); learn = int(sys.argv[4]); thr = int(sys.argv[5]); nb.set_num_threads(thr)
    ck = np.load(os.path.join(B, "ck_AF_768.npy")); st = neuer_zustand(ck); sk = schmier()
    for ep in range(E0, E0 + 4): epoche(st, seed, ep, sk, learn)
    ref = np.load(os.path.join(B, f"test_resume_L{learn}", "ck_000000771.npy"))
    json.dump(dict(gleich=bool(np.array_equal(ref, st["soup"])), abweichende_zeilen=int((ref != st["soup"]).any(1).sum())), open(os.path.join(B, f"test_ergebnis_L{learn}.json"), "w"))

elif MODUS == "testlog":
    seed = int(sys.argv[3]); thr = int(sys.argv[4]); nb.set_num_threads(thr); pB, pV = progs(); pl = plaetze(); out = {}
    for learn in (256, 0):
        a = laden(os.path.join(B, f"zustand_s{seed}.npz")); b = laden(os.path.join(B, f"zustand_s{seed}.npz"))
        a["soup"][LO4 + pl] = pB; b["soup"][LO4 + pl] = pB; ska = schmier(); skb = schmier(); pr = Prot(b, pl)
        for k in range(16): epoche(a, seed, EP + k, ska, learn); epoche_log(b, seed, EP + k, skb, learn, pr)
        out[str(learn)] = dict(gleich=bool(all(np.array_equal(a[x], b[x]) for x in ("soup", "pheno", "pscore", "passed"))), ereignisse=len(pr.ev))
    json.dump(out, open(os.path.join(B, "test_ergebnis_log.json"), "w"))

elif MODUS == "einlauf":
    seed = int(sys.argv[3]); thr = int(sys.argv[4]); nb.set_num_threads(thr)
    ck = np.load(os.path.join(B, "ck_AF_768.npy")); st = neuer_zustand(ck); sk = schmier()
    t0 = time.time()
    for ep in range(E0, EP): epoche(st, seed, ep, sk, 256)
    sek = (time.time() - t0) / EIN
    speichern(st, os.path.join(B, f"zustand_s{seed}.npz"))
    json.dump(dict(seed=seed, threads=thr, sek_je_epoche=sek, pass_n4=float(st["passed"][LO4:HI4].mean())), open(os.path.join(B, f"einlauf_s{seed}.json"), "w"))

elif MODUS == "arm":
    seed = int(sys.argv[3]); name = sys.argv[4]; typ = sys.argv[5]; learn = int(sys.argv[6]); thr = int(sys.argv[7]); nb.set_num_threads(thr)
    pB, pV = progs(); prog = pB if typ == "B" else pV; pl = plaetze()
    st = laden(os.path.join(B, f"zustand_s{seed}.npz")); sk = schmier()
    st["soup"][LO4 + pl] = prog; pr = Prot(st, pl)
    reihe = [dict(epochen=0, **messen(st, pr, pB, pV))]; schnapp = {}; t0 = time.time()
    def ablage(teil):
        json.dump(dict(name=name, seed=seed, typ=typ, learn=learn, sek=round(time.time() - t0, 1), reihe=reihe, ereignisse=pr.ev, neu_hex=pr.hexneu, teil=teil),
                  open(os.path.join(B, "arme", name + ".json"), "w"))
    for k in range(DAUER):
        epoche_log(st, seed, EP + k, sk, learn, pr)
        if (k + 1) % 8 == 0: reihe.append(dict(epochen=k + 1, **messen(st, pr, pB, pV)))
        if (k + 1) in (256, 512, 768, 1024):
            schnapp[f"n4_{k + 1}"] = st["soup"][LO4:HI4].copy(); schnapp[f"lab_{k + 1}"] = pr.lab.copy(); ablage(True)
    np.savez_compressed(os.path.join(B, "arme", name + ".npz"), **schnapp)
    ablage(False)

elif MODUS == "lauf":
    PY = sys.executable; env = dict(os.environ, NUMBA_CACHE_DIR=os.path.join(B, "nbc")); SKR = os.path.join(B, "stufe3_beinahe.py")
    os.makedirs(os.path.join(B, "arme"), exist_ok=True)
    def st_(msg, **kw): json.dump(dict(phase=msg, zeit_utc=time.strftime("%H:%M:%S"), **kw), open(os.path.join(B, "status.json"), "w"))
    def run(args, log): return subprocess.Popen([PY, SKR] + args, cwd=B, env=env, stdout=open(os.path.join(B, log), "w"), stderr=subprocess.STDOUT)
    import shutil
    tests = {}
    for L in (256, 0):
        st_("test_soup3_L%d" % L); d = os.path.join(B, f"test_resume_L{L}"); os.makedirs(d, exist_ok=True); shutil.copy(os.path.join(B, "ck_AF_768.npy"), os.path.join(d, "ck_000000768.npy"))
        subprocess.run([PY, os.path.join(B, "soup3.py"), "--out", d, "--seed", "21", "--epochs", "771", "--threads", "16", "--niches", "5", "--side", "128",
                        "--cnp", "0.05", "--steps", "4096", "--p_succ", "1.0", "--p_base", "0.3", "--select", "exact", "--log_every", "8", "--ck_every", "771",
                        "--selfrep_every", "512", "--selfrep_sample", "256", "--resume", "--learn", str(L), "--levels", "0,1,2,8,9"], cwd=B, env=env, stdout=open(os.path.join(B, f"test_soup3_L{L}.log"), "w"), stderr=subprocess.STDOUT)
        run(["test", B, "21", str(L), "16"], f"test_treiber_L{L}.log").wait()
        tests[L] = json.load(open(os.path.join(B, f"test_ergebnis_L{L}.json")))
    if not all(t["gleich"] for t in tests.values()): st_("FEHLER_test", tests=tests); open(os.path.join(B, "ALLES_FERTIG"), "w").write("fehler"); sys.exit()
    SEEDS = [21, 22, 23, 24]
    st_("einlauf_s21", tests=tests); run(["einlauf", B, "21", "16"], "einlauf_s21.log").wait()
    t16 = json.load(open(os.path.join(B, "einlauf_s21.json")))["sek_je_epoche"]
    st_("testlog", tests=tests); run(["testlog", B, "21", "16"], "testlog.log").wait()
    tl = json.load(open(os.path.join(B, "test_ergebnis_log.json")))
    if not all(v["gleich"] for v in tl.values()): st_("FEHLER_testlog", tests=tests, testlog=tl); open(os.path.join(B, "ALLES_FERTIG"), "w").write("fehler"); sys.exit()
    proj = (8 * DAUER * 1.15 + 4 * EIN) * t16 / 3600.0
    if proj > 12: SEEDS = SEEDS[:3]
    for s in SEEDS[1:]:
        st_("einlauf_s%d" % s, tests=tests, testlog=tl, sek16=t16, hochrechnung_h=round(proj, 2)); run(["einlauf", B, str(s), "16"], f"einlauf_s{s}.log").wait()
    arme = []
    for s in SEEDS:
        arme += [[s, f"B256_s{s}", "B", 256], [s, f"V256_s{s}", "V", 256], [s, f"B0_s{s}", "B", 0], [s, f"V0_s{s}", "V", 0]]
    offen = list(arme); laufend = []; fertig = 0; W = 4; TH = 4
    while offen or laufend:
        while offen and len(laufend) < W:
            s, name, typ, L = offen.pop(0)
            laufend.append(run(["arm", B, str(s), name, typ, str(L), str(TH)], "log_" + name + ".txt"))
        time.sleep(30)
        still = [p for p in laufend if p.poll() is None]; fertig += len(laufend) - len(still); laufend = still
        st_("arme", tests=tests, testlog=tl, sek16=t16, hochrechnung_h=round(proj, 2), seeds=SEEDS, fertig=fertig, von=len(arme))
    st_("fertig", tests=tests, testlog=tl, sek16=t16, hochrechnung_h=round(proj, 2), seeds=SEEDS, n_arme=len(arme))
    open(os.path.join(B, "ALLES_FERTIG"), "w").write("ok")
