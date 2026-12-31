"""Rows above 1.5e8: continue x, pick H = smallest passing H found by scanning up from w_min=34 in steps of 1
(chain mode, cross-checked against Python), then time chain (and ref while affordable).
usage: big_rows.py MAXB REF_MAXB"""
import json, subprocess, sys, math
from fractions import Fraction as F
from pairs_ref import table71, rho, loss
maxB, refmax = int(float(sys.argv[1])), int(float(sys.argv[2]))
rows, x = table71()
known = [json.loads(l) for l in open("ext_g32.jsonl")] + [json.loads(l) for l in open("ext_c_g32.jsonl")]
for r in known:
    assert r['B'] == -(-x//1), (r['B'], x)
    x += (rho-1)*(r['H']-1) - 2*loss
def run(*a):
    return json.loads(subprocess.run(["./rowgmp", *map(str, a)], capture_output=True, text=True).stdout)
while True:
    B = int(-(-x//1))
    if B > maxB: break
    g = 32
    dmax = max((j+1)*B//g - j*B//g - 1 for j in range(g))
    base = B + 1 + math.floor(dmax*math.log2(3))     # H = base + w_min
    w = 34
    while True:
        r = run("chain", B, base + w, g)
        if r["pass"]: break
        w += 1
    H = base + w
    rec = dict(B=B, H=H, E=H-B, EoverB=(H-1-B)/B, wmin_target=w, chain=r)
    if B <= refmax:
        rec["ref"] = run("ref", B, H, g)
    print(json.dumps(rec), flush=True)
    x += (rho-1)*(H-1) - 2*loss
