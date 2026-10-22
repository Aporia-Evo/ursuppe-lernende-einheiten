import sys, json, numpy as np
sys.path.insert(0, sys.argv[1])
import soup3 as S
K = S.KIND; res = {}
# V1
AB = {0:(1,0), 1:(1,1), 2:(2,0), 3:(3,1), 4:(5,3), 8:(3,0), 9:(2,1), 10:(4,1)}
buf = np.zeros(S.N2, np.uint8); v1 = {}
for lv,(a,b) in AB.items():
    src = ">" + "+"*b + "<[->" + "+"*a + "<]"
    prog = np.zeros(S.T, np.uint8); prog[:len(src)] = np.frombuffer(src.encode(), np.uint8)
    ok = 0; mx = 0
    for x in range(16):
        o, m, c = S.out_row(prog, x, 4096, K, buf, False)
        ok += int(o == (S.target(lv, x) & 255)); mx = max(mx, c)
    bits, mask, c = S.score_bits16(prog, lv, 4096, K, buf, 0, False)
    v1[lv] = dict(prog=src, richtig=ok, bits=int(bits), max_schritte=int(mx))
res["V1"] = v1
res["V1_bestanden"] = all(d["richtig"] == 16 and d["bits"] == 128 and d["max_schritte"] < 4096 for d in v1.values())
# V4
ns = 16; n = 32; rng = np.random.default_rng(5)
soup = rng.integers(0, 256, (n, S.T), dtype=np.uint8)
src = "><[->++a<]"; soup[0] = 0; soup[0, :len(src)] = np.frombuffer(src.encode(), np.uint8)
prev = soup.copy(); prev[:, 0] ^= 1
pheno = soup.copy(); pscore = np.zeros(n, np.int32); pmask = np.zeros(n, np.uint64); passed = np.zeros(n, np.bool_)
births = np.zeros(n, np.int64); acc = np.zeros(n, np.int64); skp = np.zeros(n, np.int64); tst = np.zeros(n, np.int64)
S.task_step_learn(soup, prev, pheno, pscore, pmask, passed, ns, 7, 0, 4096, K, 256, True, births, acc, skp, np.array([2, 0]), np.zeros(2, np.uint8), tst)
v4 = dict(ep0_pscore=int(pscore[0]), ep0_births=int(births[0]))
st = [x.copy() for x in (soup, prev, pheno, pscore, pmask, passed, births, acc, skp, tst)]
def lauf(L, resc):
    so, pr, ph, ps, pm, pa, bi, ac, sk, ts = [x.copy() for x in st]; ac[:] = 0
    S.task_step_learn(so, pr, ph, ps, pm, pa, ns, 7, 1, 4096, K, L, True, bi, ac, sk, np.array([8, 0]), np.array(resc, np.uint8), ts)
    return so, pr, ph, ps, pm, bi, ac
eb, em, _ = S.score_bits16(st[2][0], 8, 4096, K, buf, 0, True)
so, pr, ph, ps, pm, bi, ac = lauf(0, [1, 0])
v4["unabh_bits_3x"] = int(eb)
v4["neu_bewertet_bits"] = int(ps[0]); v4["neu_bewertet_maske_gleich"] = bool(pm[0] == em)
so, pr, ph, ps, pm, bi, ac = lauf(256, [1, 0])
v4["mit_L256_pscore"] = int(ps[0]); v4["mit_L256_annahmen"] = int(ac[0])
v4["erbgut_gleich"] = bool((so[0] == st[0][0]).all()); v4["prev_gleich"] = bool((pr[0] == st[1][0]).all()); v4["births_gleich"] = int(bi[0]) == int(st[6][0])
v4["andere_nische_unberuehrt_pscore"] = bool((ps[ns:] == lauf(256, [0, 0])[3][ns:]).all())
v4["gelernt_3x_beobachtung"] = int(ps[0]) == 128
so, pr, ph, ps, pm, bi, ac = lauf(256, [0, 0])
v4["gegenprobe_pscore"] = int(ps[0]); v4["gegenprobe_annahmen"] = int(ac[0])
res["V4"] = v4
res["V4_bestanden"] = (v4["ep0_pscore"] == 128 and v4["neu_bewertet_bits"] == v4["unabh_bits_3x"] < 128 and v4["neu_bewertet_maske_gleich"]
    and v4["mit_L256_annahmen"] > 0 and v4["mit_L256_pscore"] >= v4["neu_bewertet_bits"] and v4["erbgut_gleich"] and v4["prev_gleich"] and v4["births_gleich"]
    and v4["gegenprobe_pscore"] == 128 and v4["gegenprobe_annahmen"] == 0)
json.dump(res, open(sys.argv[2], "w"), indent=1)
print(json.dumps({k: res[k] for k in ("V1_bestanden", "V4_bestanden")}), json.dumps(v4))
