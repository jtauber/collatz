"""Rows above 2.4e8.  Group 0 (a=1) can never pass the mask test (4u = u+1 mod 2^D for u = 3^-1), so it must be
skipped by the growth bound: H >= B + 1 + ceil(485*b0/306).  Take H = max(that, base + 40) where base + w makes the
smallest w over groups equal w; verify with one chain call (raise H by 2 on failure).  Time chain; ref if B <= REFMAX.
usage: big_rows2.py MAXB REFMAX"""
import json, subprocess, sys, math
from pairs_ref import table71, rho, loss
maxB, refmax = int(float(sys.argv[1])), int(float(sys.argv[2]))
rows, x = table71()
known = [json.loads(l) for l in open("ext_g32.jsonl")] + [json.loads(l) for l in open("ext_c_g32.jsonl")]
for r in known:
    x += (rho-1)*(r['H']-1) - 2*loss
def run(*a):
    return json.loads(subprocess.run(["./rowgmp", *map(str, a)], capture_output=True, text=True).stdout)
while True:
    B = int(-(-x//1))
    if B > maxB: break
    g = 32
    dmax = max((j+1)*B//g - j*B//g - 1 for j in range(g))
    base = B + 1 + math.floor(dmax*math.log2(3))
    b0 = B//g
    Hskip0 = B + 1 + -(-485*b0 // 306)
    H = max(Hskip0, base + 40)
    while True:
        r = run("chain", B, H, g)
        if r["pass"]: break
        H += 2
    rec = dict(B=B, H=H, E=H-B, EoverB=(H-1-B)/B, w_at_H=H-base, Hskip0=Hskip0, chain=r)
    if B <= refmax:
        rec["ref"] = run("ref", B, H, g)
    print(json.dumps(rec), flush=True)
    x += (rho-1)*(H-1) - 2*loss
