"""Run the cycle bounds and the stopping-time analysis on 3n+1, 3n-1, 5n+1, 5n-1.

    python3 -m cycles.run_variants --json results/variants.json --txt results/variants.txt
    python3 -m cycles.run_variants --x0-3 10**6 --x0-5 10**5     # quick run
"""

from __future__ import annotations

import argparse
import json
import time
from fractions import Fraction
from math import exp, gcd, log, sqrt

from .numbers import set_precision
from .variants import (MAPS, approximation_kind, census, eliahou_bound, one_circuit_range,
                       product_formula_holds, stopping_stats, stopping_time_histogram)


def _f(x: Fraction, digits: int = 15) -> str:
    return f"{float(x):.{digits}g}"


def run(x0_3: int, x0_5: int, workers: int, kmax: int, window_bits: int, scan_bits: int,
        cap: int, log_fn=print) -> dict:
    out = {"maps": {}, "stopping": {}}
    stats = {}
    for a in (3, 5, 7):
        t = time.time()
        s = stopping_stats(a, kmax)
        stats[a] = s
        out["stopping"][str(a)] = {
            "kmax": kmax,
            "P_finite": [_f(x, 17) for x in s.p_finite],
            "mean_given_finite": [_f(x, 17) for x in s.mean],
            "first_counts": s.first[:41],
            "seconds": round(time.time() - t, 1),
        }
        log_fn(f"a={a}: P(sigma<inf) in [{_f(s.p_finite[0])}, {_f(s.p_finite[1])}], "
               f"E[sigma|finite] in [{_f(s.mean[0])}, {_f(s.mean[1])}]")
    for name, m in MAPS.items():
        r = {}
        X0 = x0_3 if m.a == 3 else x0_5
        t = time.time()
        cen = census(m, X0, workers=workers)
        r["census"] = {
            "X0": X0,
            "seconds": round(time.time() - t, 1),
            "K_target": cen.K_target,
            "excluded": len(cen.excluded),
            "max_steps_excluded": max((s for _, s, _ in cen.excluded), default=0),
            "K_eliahou": cen.K_eliahou,
            "N_eliahou": cen.N_eliahou,
            "K_excluded": cen.K_excluded,
            "K_bound": cen.K_bound,
        }
        cyc = []
        for c in cen.cycles:
            g = gcd(c.N, c.K)
            entry = {
                "min": c.min, "max": c.max, "K": c.K, "L": c.L, "N": c.N, "circuits": c.circuits,
                "parity": c.parity, "members": list(c.members) if c.N <= 20 else None,
                "product_formula": product_formula_holds(m, c),
                "N/K": f"{c.N // g}/{c.K // g}",
                "approximation": approximation_kind(m, c.N // g, c.K // g),
            }
            if c.min > 1:
                f = eliahou_bound(m, c.min - 1)  # all members of c exceed min - 1
                entry["eliahou_at_min_minus_1"] = {"K": f.denominator, "N": f.numerator,
                                                   "attained": (f.denominator, f.numerator) == (c.K, c.N)}
            cyc.append(entry)
        r["cycles"] = cyc
        log_fn(f"{name}: census X0={X0} ({r['census']['seconds']}s): cycles at "
               f"{[c.min for c in cen.cycles]}, {len(cen.excluded)} excluded; "
               f"any other cycle has K >= {cen.K_bound}")
        cr = one_circuit_range(m, 10**40)
        r["one_circuits"] = {
            "exhaustive_K_up_to": cr.K_searched, "no_others_below_K": cr.Q,
            "gap": f"{float(cr.gap):.6e}",
            "found": [{"min": c.min, "K": c.K, "L": c.L} for c in cr.circuits],
        }
        s = stats[m.a]
        t = time.time()
        h = stopping_time_histogram(m, 1 << window_bits, 1 << (window_bits + 1), cap)
        exact = all(h["hist"][j] == s.first[j] << (window_bits - j) for j in range(1, window_bits + 1))
        # a = 3: every n < 2^22 drops within a few hundred steps, so a long cap decides all
        # of them; a = 5: most non-dropping orbits never drop, so the cap stays short
        scan_cap = 5000 if m.a == 3 else cap
        scan = stopping_time_histogram(m, 2, 1 << scan_bits, scan_cap)
        r["stopping"] = {
            "window": [1 << window_bits, 1 << (window_bits + 1)],
            "cap": cap,
            "hist_first_30": h["hist"][:31],
            "exact_match_j_le_window_bits": exact,
            "P_le_cap_empirical": _f(Fraction(sum(h["hist"]), 1 << window_bits), 9),
            "P_le_cap_theory": _f(s.p_le(cap), 9),
            "mean_empirical_given_dropped": _f(Fraction(sum(j * c for j, c in enumerate(h["hist"])), sum(h["hist"])), 9),
            "sigma_ne_tau_scan": [2, 1 << scan_bits],
            "sigma_ne_tau_cap": scan_cap,
            "sigma_tau_undecided": scan["undecided"],
            "sigma_ne_tau": scan["mismatch"],
            "seconds": round(time.time() - t, 1),
        }
        log_fn(f"{name}: stopping times exact for j <= {window_bits}: {exact}; "
               f"sigma != tau below 2^{scan_bits}: {scan['mismatch']}")
        out["maps"][name] = r
    # the Lean proof's weight sqrt(3) versus the optimal Chernoff weight
    b = log(2) / log(3)
    out["weights"] = {
        "rho_sqrt3": (1 + sqrt(3)) / (2 * sqrt(2)),
        "rate_sqrt3": -log((1 + sqrt(3)) / (2 * sqrt(2))),
        "optimal_weight": b / (1 - b),
        "optimal_rate": b * log(2 * b) + (1 - b) * log(2 * (1 - b)),
        "rho_a_below_1_iff_a_below": (2 * sqrt(2) - 1) ** 2,
    }
    return out


def to_text(out: dict) -> str:
    lines = ["Collatz variants T(n) = n/2, (a n + d)/2", "=" * 41, ""]
    lines.append("Census + Eliahou (rigorous): every cycle not listed below has K >= bound")
    lines.append(f"{'map':6} {'X0':>8} {'excluded n':>11} {'Eliahou K, N at X0':>20} {'excluded n: K >=':>17} {'bound K >=':>11}")
    for name, r in out["maps"].items():
        c = r["census"]
        ke = "-" if c["K_excluded"] is None else str(c["K_excluded"])
        lines.append(f"{name:6} {c['X0']:>8.0e} {c['excluded']:>11} {str(c['K_eliahou']) + ', ' + str(c['N_eliahou']):>20} "
                     f"{ke:>17} {c['K_bound']:>11}")
    lines.append("")
    lines.append("Cycles found")
    lines.append(f"{'map':6} {'min':>4} {'max':>5} {'K':>3} {'L':>3} {'m':>2} {'N/K':>5}  {'N/K vs log2 a':15} parity")
    for name, r in out["maps"].items():
        for e in r["cycles"]:
            lines.append(f"{name:6} {e['min']:>4} {e['max']:>5} {e['K']:>3} {e['L']:>3} {e['circuits']:>2} "
                         f"{e['N/K']:>5}  {e['approximation']:15} {e['parity']}")
    lines.append("")
    lines.append("Eliahou bound at X0 = min - 1 versus the actual cycle")
    for name, r in out["maps"].items():
        for e in r["cycles"]:
            if "eliahou_at_min_minus_1" in e:
                b = e["eliahou_at_min_minus_1"]
                lines.append(f"  {name} cycle at {e['min']}: bound K >= {b['K']}, N >= {b['N']}; "
                             f"actual K = {e['K']}, N = {e['N']}{' (attained)' if b['attained'] else ''}")
    lines.append("")
    lines.append("1-circuits (exhaustive up to K0, then ruled out by the continued fraction)")
    for name, r in out["maps"].items():
        oc = r["one_circuits"]
        lines.append(f"  {name}: {[(f['min'], f['K'], f['L']) for f in oc['found']]}  "
                     f"(none other with K < {oc['no_others_below_K']:.3e})")
    lines.append("")
    lines.append("Stopping times (exact counts, Terras's bijection)")
    for a, s in out["stopping"].items():
        lines.append(f"  a={a}: P(sigma < inf) in [{s['P_finite'][0]}, {s['P_finite'][1]}], "
                     f"E[sigma | sigma < inf] in [{s['mean_given_finite'][0]}, {s['mean_given_finite'][1]}]")
    for name, r in out["maps"].items():
        s = r["stopping"]
        lines.append(f"  {name}: n in [2^{s['window'][0].bit_length() - 1}, 2^{s['window'][1].bit_length() - 1}): "
                     f"counts exact for j <= {s['window'][0].bit_length() - 1}: {s['exact_match_j_le_window_bits']}; "
                     f"P(sigma <= {s['cap']}) {s['P_le_cap_empirical']} vs {s['P_le_cap_theory']}; "
                     f"sigma != tau for n < 2^{s['sigma_ne_tau_scan'][1].bit_length() - 1}: {s['sigma_ne_tau']}")
    w = out["weights"]
    lines.append("")
    lines.append(f"Lean proof weight sqrt 3: rate {w['rate_sqrt3']:.6f}; optimal weight "
                 f"{w['optimal_weight']:.4f}, rate {w['optimal_rate']:.6f}; "
                 f"(1 + sqrt a)/(2 sqrt 2) < 1 iff a < {w['rho_a_below_1_iff_a_below']:.4f}")
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--x0-3", default="10**9", help="census bound for 3n+-1 (python expr)")
    ap.add_argument("--x0-5", default="10**7", help="census bound for 5n+-1 (python expr)")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--kmax", type=int, default=4000)
    ap.add_argument("--window-bits", type=int, default=20)
    ap.add_argument("--scan-bits", type=int, default=22)
    ap.add_argument("--cap", type=int, default=200)
    ap.add_argument("--prec", type=int, default=120)
    ap.add_argument("--json")
    ap.add_argument("--txt")
    args = ap.parse_args(argv)
    set_precision(args.prec)
    t = time.time()
    out = run(int(eval(args.x0_3)), int(eval(args.x0_5)), args.workers, args.kmax,
              args.window_bits, args.scan_bits, args.cap, log_fn=lambda s: print(s, flush=True))
    out["seconds"] = round(time.time() - t, 1)
    text = to_text(out)
    print(text)
    if args.json:
        with open(args.json, "w") as f:
            json.dump(out, f, indent=1)
    if args.txt:
        with open(args.txt, "w") as f:
            f.write(text)


if __name__ == "__main__":
    main()
