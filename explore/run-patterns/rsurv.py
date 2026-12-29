"""Run the Rust search on every point Hercher's route (with quads) leaves at 2^71."""
import sys, time
import os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rsrun import run
from cycles import lean_hcert as H
for n in map(int, sys.argv[1:]):
    g = H.generate(n, 71, 45, 0, quads=True)
    surv = g["survivors"]
    print(f"n = {n}: {len(surv)} points survive Hercher's route", flush=True)
    for K, p in surv:
        t0 = time.time()
        print(f"  K = {K:.4e}: {run(K, p, n)} [{time.time() - t0:.1f} s]", flush=True)
