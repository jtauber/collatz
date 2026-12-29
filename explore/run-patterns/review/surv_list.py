import sys, math, time, json
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
from cycles import lean_hcert as H
from decimal import Decimal as D, getcontext
getcontext().prec = 120
out = {}
for n in map(int, sys.argv[1:]):
    t0 = time.time()
    g = H.generate(n, 71, 45, 0, quads=True)
    surv = g["survivors"]
    out[n] = surv
    print(n, len(surv), len(g["points"]), f"{time.time()-t0:.1f}s", flush=True)
    for K, p in surv:
        lam = p * D(2).ln() - K * D(3).ln()
        print("   K=%d p=%d lam=%s log2lam=%s" % (K, p, f"{lam:.4e}", (f"{float(lam.ln()/D(2).ln()):.3f}" if lam > 0 else "NONPOS")))
json.dump({str(k): v for k, v in out.items()}, open(os.path.join(HERE, "review/surv.json"), "w"))
