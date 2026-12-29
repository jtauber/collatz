"""Run the m-cycle exclusion search over a range of m.

    python3 -m cycles.run_mcycles --x0 695*2**60 --mmax 100
    python3 -m cycles.run_mcycles --x0 2**71-1 --mmax 110 --json results/barina.json
    python3 -m cycles.run_mcycles --x0 2**71-1 --mmax 92 --measure leangap
    python3 -m cycles.run_mcycles --thresholds 19-102 --measure leangap

--measure picks the lower bound for Lambda behind K1 and K2: Rhin's (the default,
as in Simons-de Weger) or one proved in Lean (see cycles.sdw.MEASURES).

--thresholds A-B prints, for each m, the least multiple t of 0.01 such that every member at
least 2^t (X0 = floor(2^t) - 1) leaves no candidate at m, and the running maximum: the
verification "no m-cycles with m <= n" needs by the full search (site/diagrams/climbs.svgn,
next to the Lean route of `python3 -m cycles.lean_hcert --thresholds A-B --from 20 --quads`).
"""

from __future__ import annotations

import argparse
import json
import math
import time
from fractions import Fraction
from math import gcd

from . import sdw
from .mcycles import TESTS_ALL, TESTS_SDW, search
from .numbers import set_precision, sci


def passes(m: int, t: float, tests=TESTS_ALL, measure: str = "rhin") -> bool:
    """No candidate survives at m with every member at least floor(2^t)."""
    X0 = int(Fraction(2) ** int(t) * Fraction(2 ** (t - int(t)))) - 1
    return not search(m, X0, tests, measure=measure).survivors


def threshold(m: int, start: float, tests=TESTS_ALL, measure: str = "rhin",
              tol: float = 0.01) -> float:
    """The least multiple of tol (in bits) at which m has no survivors. Bracketed in steps of
    two bits from start, never trying far below the answer, where the strip is large."""
    lo = hi = start
    if passes(m, start, tests, measure):
        while passes(m, lo, tests, measure):
            hi, lo = lo, lo - 2
    else:
        while not passes(m, hi, tests, measure):
            lo, hi = hi, hi + 2
    while hi - lo > tol:
        mid = (lo + hi) / 2
        if passes(m, mid, tests, measure):
            hi = mid
        else:
            lo = mid
    k = math.ceil(hi / tol - 1e-9)
    while passes(m, (k - 1) * tol, tests, measure):
        k -= 1
    while not passes(m, k * tol, tests, measure):
        k += 1
    return round(k * tol, 10)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--x0", help="verification bound: every cycle member > X0 (python expr)")
    ap.add_argument("--thresholds", metavar="A-B",
                    help="instead: the verification each m = A..B needs (see the docstring)")
    ap.add_argument("--mmin", type=int, default=1)
    ap.add_argument("--mmax", type=int)
    ap.add_argument("--tests", default="all", choices=["all", "sdw"])
    ap.add_argument("--measure", default="rhin", choices=sdw.MEASURES,
                    help="lower bound for Lambda behind K1: Rhin's, or a Lean-proved one")
    ap.add_argument("--prec", type=int, default=300)
    ap.add_argument("--json", default=None)
    ap.add_argument("--stop", action="store_true", help="stop at the first m with survivors")
    args = ap.parse_args(argv)
    tests = TESTS_ALL if args.tests == "all" else TESTS_SDW
    set_precision(args.prec)
    if args.thresholds:
        a, b = map(int, args.thresholds.split("-"))
        t, run = 71.0, 0.0
        for m in range(a, b + 1):
            t = threshold(m, t, tests, args.measure)
            run = max(run, t)
            print(f"m = {m}: 2^{t:.2f}; no m-cycles with m <= {m}: every member >= 2^{run:.2f}",
                  flush=True)
        return
    if args.x0 is None or args.mmax is None:
        ap.error("--x0 and --mmax are required without --thresholds")
    X0 = int(eval(args.x0, {"__builtins__": {}}))
    rows = []
    print(f"X0 = {X0} = {X0 / 2**60:.6g} * 2^60,  tests = {','.join(tests)},  measure = {args.measure}")
    print(f"{'m':>4} {'K2(m) (upper)':>13} {'cands':>8} {'surv':>6} {'killed by (first test)':>40} {'sec':>7}")
    for m in range(args.mmin, args.mmax + 1):
        t = time.time()
        r = search(m, X0, tests, measure=args.measure)
        dt = time.time() - t
        kills: dict[str, int] = {}
        for c in r.candidates:
            if c.killed_by:
                k = "+".join(c.killed_by)
                kills[k] = kills.get(k, 0) + 1
        surv = r.survivors
        kill_str = ", ".join(f"{k}:{v}" for k, v in sorted(kills.items(), key=lambda kv: -kv[1])[:3])
        print(f"{m:>4} {sci(r.Kmax, 4):>13} {len(r.candidates):>8} {len(surv):>6} {kill_str:>40} {dt:>7.1f}", flush=True)
        row = {
            "m": m,
            "K1": str(sdw.K1(m, X0, args.measure)),
            "K2": str(r.Kmax),
            "candidates": len(r.candidates),
            "survivors": [
                {"K": str(c.K), "L": str(c.L), "Lambda": sci(c.Lam, 8), "gcd": gcd(c.K, c.K + c.L), "m2": c.m2}
                for c in surv
            ],
            "kills": kills,
        }
        rows.append(row)
        if surv and args.stop:
            break
    if args.json:
        with open(args.json, "w") as f:
            json.dump({"X0": str(X0), "tests": tests, "measure": args.measure, "rows": rows}, f, indent=1)


if __name__ == "__main__":
    main()
