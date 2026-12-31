"""Extend the e=71 table upward: B = ceil(x), H = smallest passing H (bisection on verbatim `pairs`),
x += (rho-1)(H-1) - 2*305/306.  Prints one line per row with the CPU time of the verbatim check at the
found H and its phase breakdown.

usage: python3 -B extend_table.py MAXB [g]
"""
import sys, time, math, json
from fractions import Fraction as F
from pairs_ref import pairs, passes, pairs_timed, table71, rho, loss

LOG23 = math.log2(3)


def hmin_w1(B, g):
    dmax = max((j+1)*B//g - j*B//g - 1 for j in range(g))
    return B + 2 + math.floor(dmax*LOG23), dmax


def bisect_H(B, g, passfn=passes):
    lo, dmax = hmin_w1(B, g)   # w >= 1 for every group from here on
    if passfn(B, lo, g):
        return lo, 1
    calls = 1
    step = 32
    hi = lo + step
    while not passfn(B, hi, g):
        calls += 1
        lo, step = hi, step*2
        hi = lo + step
    calls += 1
    while hi - lo > 1:
        mid = (lo+hi)//2
        calls += 1
        if passfn(B, mid, g):
            hi = mid
        else:
            lo = mid
    return hi, calls


if __name__ == "__main__":
    maxB = int(float(sys.argv[1]))
    g = int(sys.argv[2]) if len(sys.argv) > 2 else 32
    rows, x = table71()
    out = []
    while True:
        B = int(-(-x//1))
        if B > maxB:
            break
        t0 = time.process_time()
        H, calls = bisect_H(B, g)
        tb = time.process_time()-t0
        w0 = time.perf_counter(); c0 = time.process_time()
        r = pairs(B, H, g)            # verbatim check, timed
        cpu = time.process_time()-c0; wall = time.perf_counter()-w0
        ok, ph, st = pairs_timed(B, H, g)
        assert ok
        _, dmax = hmin_w1(B, g)
        rec = dict(B=B, H=H, E=H-B, EoverB=(H-1-B)/B, g=g, cpu=cpu, wall=wall, bisect_cpu=tb, calls=calls,
                   phases={k: round(v, 4) for k, v in ph.items()}, groups_full=st['groups_full'],
                   groups_skipped=st['groups_skipped'], wmin=min(st['ws']), wmax=max(st['ws']))
        print(json.dumps(rec), flush=True)
        x += (rho-1)*(H-1) - 2*loss
