"""Run the comparison-fixed Rust copy (review/rsfix) on the surviving points, 2 threads."""
import sys, time, math, subprocess, json
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import rsrun
BIN = os.path.join(HERE, "rs/target/release/wall")
ORIG = rsrun.BIN
surv = json.load(open(os.path.join(HERE, "review/surv.json")))
which = sys.argv[1:]
for n in which:
    for K, p in surv[n]:
        t0 = time.time()
        if p * rsrun.dfs.LN2 - K * rsrun.dfs.LN3 <= 0:
            print(f"n={n} K={K}: Lam <= 0", flush=True); continue
        S, par = rsrun.params(K, p, int(n))
        if par is None:
            print(f"n={n} K={K}: budget alone", flush=True); continue
        res = subprocess.run([BIN, "3", "2"], input=par, capture_output=True, text=True)
        print(f"n={n} K={K:.4e}: s1 in 2^[{math.log2(S.S1LO):.2f},{math.log2(S.S1HI):.2f}] FIXED: {res.stdout.strip() or res.stderr[-300:]} [{time.time()-t0:.1f}s]", flush=True)
