"""Continue the e=71 table beyond the Python-extended rows using the GMP bisection (chain mode, which was
cross-checked against the verbatim Python `pairs`).  usage: python3 -B extend_c.py MAXB [g]"""
import json, subprocess, sys
from fractions import Fraction as F
from pairs_ref import table71, rho, loss

maxB = int(float(sys.argv[1]))
g = int(sys.argv[2]) if len(sys.argv) > 2 else 32
rows, x = table71()
for l in open("ext_g32.jsonl"):
    r = json.loads(l)
    assert r['B'] == -(-x//1)
    x += (rho-1)*(r['H']-1) - 2*loss
while True:
    B = int(-(-x//1))
    if B > maxB:
        break
    out = subprocess.run(["./rowgmp", "bisect", str(B), str(g), "chain"], capture_output=True, text=True).stdout
    r = json.loads(out)
    r["EoverB"] = (r["H"]-1-B)/B
    print(json.dumps(r), flush=True)
    x += (rho-1)*(r["H"]-1) - 2*loss
