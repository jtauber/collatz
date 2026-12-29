"""rsurv for any floor 2^e: python3 rsurv2.py e threads n1 n2 ..."""
import sys, time, subprocess, math
import os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rsrun
from cycles import lean_hcert as H
e, threads = int(sys.argv[1]), sys.argv[2]
def run(K, P, m):
    if P * rsrun.dfs.LN2 - K * rsrun.dfs.LN3 <= 0:
        return "Lam <= 0"
    S, p = rsrun.params(K, P, m)
    if p is None:
        return "budget alone"
    res = subprocess.run([rsrun.BIN, "3", threads], input=p, capture_output=True, text=True)
    return f"s1 in 2^[{math.log2(S.S1LO):.2f}, {math.log2(S.S1HI):.2f}]: " + res.stdout.strip()
for n in map(int, sys.argv[3:]):
    g = H.generate(n, e, 45, 0, quads=True)
    surv = g["survivors"]
    print(f"e = {e}, n = {n}: {len(surv)} points survive Hercher's route (quads)", flush=True)
    for K, p in surv:
        t0 = time.time()
        print(f"  K = {K}, p = {p}: {run(K, p, n)} [{time.time() - t0:.1f} s]", flush=True)
