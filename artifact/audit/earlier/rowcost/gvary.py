"""How the excess E = H-B and the cost change with the number of groups g.
For each B and g: smallest passing H (GMP bisection, chain mode), then CPU time of GMP ref and chain, and of the
verbatim Python `pairs` when B <= PYMAX.  usage: python3 -B gvary.py PYMAX B1 B2 ...  (g in 32,64,128,256)"""
import json, subprocess, sys, time
from pairs_ref import pairs

pymax = int(float(sys.argv[1]))
for Bs in sys.argv[2:]:
    B = int(float(Bs))
    for g in (32, 64, 128, 256):
        r = json.loads(subprocess.run(["./rowgmp", "bisect", str(B), str(g), "chain"], capture_output=True, text=True).stdout)
        H = r["H"]
        ref = json.loads(subprocess.run(["./rowgmp", "ref", str(B), str(H), str(g)], capture_output=True, text=True).stdout)
        ch = json.loads(subprocess.run(["./rowgmp", "chain", str(B), str(H), str(g)], capture_output=True, text=True).stdout)
        rec = dict(B=B, g=g, H=H, E=H-B, EoverB=(H-1-B)/B, pred=1.585/g, wmin=ref["wmin"], wmax=ref["wmax"],
                   gmp_ref_cpu=ref["cpu"], gmp_chain_cpu=ch["cpu"], gmp_ref_phases=ref["phases"], gmp_chain_phases=ch["phases"])
        if B <= pymax:
            c0 = time.process_time()
            pairs(B, H, g)
            rec["py_cpu"] = round(time.process_time()-c0, 3)
        print(json.dumps(rec), flush=True)
