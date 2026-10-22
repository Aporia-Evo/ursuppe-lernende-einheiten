import json, numpy as np
p2=json.load(open(r"kombi\phase2.json")); rng=np.random.default_rng(1); seen=set()
for r in p2:
    key=(r["C"]["p256"], r["C"]["hits2x"], r["RC"]["hits2x"])
    if key in seen: continue
    seen.add(key)
    c,n,rc=r["C"],r["N"],r["RC"]
    se=np.sqrt(c["p256"]*(1-c["p256"])/2048 + n["p256"]*(1-n["p256"])/2048)
    d=c["p256"]-n["p256"]
    a=rng.beta(rc["hits2x"]+.5,4096-rc["hits2x"]+.5,20000)/rng.beta(c["hits2x"]+.5,4096-c["hits2x"]+.5,20000)
    print(r["idx"], "C-N p256 %.4f untere Grenze %.4f" % (d, d-1.96*se), "| RC/C 2x %.2f [%.2f, %.2f]" % (rc["hits2x"]/max(c["hits2x"],1), np.percentile(a,2.5), np.percentile(a,97.5)),
          "| RC p0 %.3f p256 %.3f, C p0 %.3f p256 %.3f" % (rc["p0"], rc["p256"], c["p0"], c["p256"]))
