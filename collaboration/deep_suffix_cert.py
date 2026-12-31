"""Exact-integer driver and verifier for DeepSuffixCertificate.md.

Compiles and runs collaboration/deep_suffix_cert.c (zero floating point:
192-bit complex DP at scale 2^56, 96-bit phase accumulators, 120-bit phase
tables rounded once to 56 bits, 256-bit weighted Selberg accumulators) and
checks all per-a error bounds, TV bounds, and omitted survivor masses using
exact Python Fractions.

Modes:
  python3 -B collaboration/deep_suffix_cert.py --verify-log <log_file>
      Instant (<1s) exact rational verification of a saved raw C scan log +
      spot-check of C vs Python finite_window.py at 10 frequencies + full
      120-bit table accuracy check + 6,656 lift checks.
  python3 -B collaboration/deep_suffix_cert.py --run --N 528 --D 4194304 --out <log_file>
      Full exact C scan from scratch (D=2^22 takes ~6.5 min single-threaded)
      and verifies all resulting bounds.
"""
import argparse
import os
import subprocess
import sys
import tempfile
import time
from fractions import Fraction as R
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from effective_audit import check, endpoints, passes
from finite_window import S as FW_S, data as fw_data
from suffix_certificate import check_lifts, column as py_column, survivor_masses

BITS = 56
S = 1 << BITS
CSCALE = 1 << 48
MASK12 = (1 << 12) - 1
# Proven strict per-word DP error bound (see verify_error_budget):
# e_86 < 2^{-37} < 2^{-36}, so ERR_C = S >> 36 = 2^20.
ERR_C = S >> 36


def build_exact_tables():
    """Build four 12-bit phase tables at 120-bit integer precision, rounded once to 56 bits."""
    ibits = 120
    is_val = 1 << ibits
    ia = is_val * is_val
    cos = 0  # depth 2: cos(pi/2) = 0
    out = []
    ref120 = []
    for depth in range(3, 49):
        sin = isqrt(ia * (ia - cos) // 2)
        cos = isqrt(ia * (ia + cos) // 2)
        if depth % 12 == 0:
            step = (cos // is_val, sin // is_val)
            row = [(is_val, 0)]
            for _ in range(MASK12):
                x, y = row[-1]
                a, b = step
                row.append(((x * a - y * b) >> ibits, (x * b + y * a) >> ibits))
            sh = ibits - BITS
            ref120.append(row)
            out.append([(x >> sh, y >> sh) for x, y in row])
    return out, ref120


def verify_error_budget(tabs, ref120, cut=86, D_max=1 << 24):
    """Verify exact rational error budget for phase tables and 86-step DP."""
    # 1. Verify every single one of 16,384 table entries is within 1 ulp of 120-bit ref
    #    and has norm^2 within (S + 2)^2.
    sh = 120 - BITS
    for t in range(4):
        for j in range(4096):
            rx, ry = tabs[t][j]
            fx, fy = ref120[t][j]
            check(0 <= fx - (rx << sh) < (1 << sh), ("tab re", t, j))
            check(0 <= fy - (ry << sh) < (1 << sh), ("tab im", t, j))
            check(rx * rx + ry * ry <= (S + 2) ** 2, ("tab norm", t, j))
    # 2. Exact rational induction for phase error and per-word DP error:
    # Base 120-bit half-angle + 4095 powers: err_120 <= 60000 / 2^120 < 2^-104.
    err_120 = R(60000, 1 << 120)
    check(err_120 < R(1, 1 << 104), "120-bit table")
    # Rounding each coordinate by < 1/S adds <= sqrt(2)/S < 3/(2S) Euclidean error.
    e_tab = R(3, 2 * S) + err_120
    # Two-pair mul64 (each trunc error < sqrt(2)/S < 3/(2S)):
    # |T0*T1 - exact| <= e_tab + e_tab*(1+e_tab) + 3/(2S)
    e_pair = e_tab + e_tab * (1 + e_tab) + R(3, 2 * S)
    # Combining pairs:
    e_prod = e_pair + e_pair * (1 + e_pair) + R(3, 2 * S)
    # 96-bit accumulator + 48-bit truncation: 2*pi*(2^-48 + D_max*2^-96), using pi < 22/7.
    e_ang = R(44, 7) * (R(1, 1 << 48) + R(D_max, 1 << 96))
    e_phase = e_prod + e_ang
    check(e_phase < R(1, 1 << 44), "phase error < 2^-44")
    # Per-word DP induction over `cut` steps:
    # Each complex multiply uses 4 i192_mul_trunc56 calls (2 per coordinate -> coord err < 2/S,
    # Euclidean err < 2*sqrt(2)/S < 3/S).
    e = R(0)
    for _ in range(cut):
        e = (1 + e_phase) * e + e_phase + R(3, S)
    check(e < R(ERR_C, S), ("dp error budget", float(e)))
    return e


def compile_c(bin_path):
    c_path = HERE / "deep_suffix_cert.c"
    subprocess.check_call(
        ["cc", "-O3", "-std=c99", "-Wall", "-Wextra", "-o", str(bin_path), str(c_path)]
    )


def write_table_file(tab_path, tabs, units, lower):
    cut = len(units)
    with open(tab_path, "w") as f:
        for row in tabs:
            for re, im in row:
                f.write(f"{re} {im}\n")
        f.write(f"{cut}\n")
        f.write(" ".join(str(x) for x in lower[: cut + 1]) + "\n")
        for i in range(cut):
            for k in range(i + 1):
                u, m = units[i][k]
                alpha = (u << 96) // m
                f.write(f"{alpha >> 64} {alpha & ((1 << 64) - 1)}\n")


def spot_check_c_vs_python(bin_path, tabs, N):
    """Run C at D=64 for N and compare exact weighted sums against Python column()."""
    n = 512
    s = N - n
    units, lower, P, _, _, _ = fw_data(n, s)
    D_small = 64
    with tempfile.TemporaryDirectory() as td:
        tab_path = Path(td) / "tabs.txt"
        write_table_file(tab_path, tabs, units, lower)
        out = subprocess.check_output(
            [str(bin_path), str(tab_path), str(D_small), str(s)], text=True
        )
    # Compute Python exact column sums over h = 1..63 using the exact same CSCALE=2^48 coeffs
    py_w = {a: R(0) for a in range(len(P)) if P[a] > 0}
    term2 = (2 * CSCALE) // D_small
    for h in range(1, D_small):
        col = py_column(h, units, lower, P)
        coeff = (2 * CSCALE + 3 * h - 1) // (3 * h) + term2
        for a in py_w:
            py_w[a] += R(col[a] * coeff, FW_S * CSCALE * P[a])
    csum = sum((2 * CSCALE + 3 * h - 1) // (3 * h) + term2 for h in range(1, D_small))
    max_diff = R(0)
    for line in out.strip().splitlines():
        if line.startswith("#"):
            continue
        parts = line.split()
        a = int(parts[0])
        c_val = R(int(parts[1], 16) + csum * ERR_C * P[a], CSCALE * S * P[a])
        diff = abs(c_val - py_w[a])
        if diff > max_diff:
            max_diff = diff
        # Both are strict upper bounds; difference must be <= rounding slack (1e-9)
        check(diff < R(1, 10**9), ("spot check", N, a, float(diff)))
    print(f"Spot-check C vs Python (N={N}, D=64, all 48 active counts): max diff = {float(max_diff):.3e}")


def exact_coeff_sums(D, s_list):
    """Exact integer sums of Selberg weights over h=1..D-1."""
    term2 = (2 * CSCALE) // D
    csum_std = sum((2 * CSCALE + 3 * h - 1) // (3 * h) for h in range(1, D)) + (D - 1) * term2
    csum_cap = {}
    for sv in s_list:
        lcap = (2 << (48 - sv)) + 1
        # c1(h) = ceil(2*CSCALE / (3h)) > lcap iff 2*CSCALE > 3*h*lcap
        h_cut = min(D - 1, (2 * CSCALE - 1) // (3 * lcap))
        # Verify monotonicity at boundary
        if h_cut >= 1:
            check((2 * CSCALE + 3 * h_cut - 1) // (3 * h_cut) > lcap, ("cut lo", sv))
        if h_cut + 1 < D:
            check((2 * CSCALE + 3 * (h_cut + 1) - 1) // (3 * (h_cut + 1)) <= lcap, ("cut hi", sv))
        excess = sum((2 * CSCALE + 3 * h - 1) // (3 * h) - lcap for h in range(1, h_cut + 1))
        csum_cap[sv] = csum_std - excess
    return csum_std, csum_cap


def verify_log(log_path, N=528):
    """Parse raw C output and compute exact Fraction bounds for all n in [504..516]."""
    lines = Path(log_path).read_text().strip().splitlines()
    header = lines[0]
    check(header.startswith("# "), "header")
    meta = dict(tok.split("=") for tok in header[2:].split())
    D = int(meta["D"])
    cut = int(meta["CUT"])
    check(cut == 86 and int(meta["S_BITS"]) == BITS and int(meta["CSCALE_BITS"]) == 48, "meta")
    s_list = [int(x) for x in meta["S_LIST"].split(",")] if meta["S_LIST"] else []

    # Prefix counts P[a] are identical for all n in [504..516]
    _, _, P, _, _, _ = fw_data(512, 5)
    check([a for a in range(len(P)) if P[a] > 0] == list(range(39, 87)), "active")

    # Compute exact integer sum of coeffs
    print(f"Verifying exact coefficient sums for D={D}, s_list={s_list} ...")
    csum_std, csum_cap = exact_coeff_sums(D, s_list)

    std_f = {}
    cap_f = {sv: {} for sv in s_list}
    peaks = {}
    seen = []
    for line in lines[1:]:
        parts = line.split()
        a = int(parts[0])
        seen.append(a)
        std_f[a] = R(int(parts[1], 16) + csum_std * ERR_C * P[a], CSCALE * S * P[a])
        peaks[a] = R(int(parts[2], 16) + ERR_C * P[a], S * P[a])
        for j, sv in enumerate(s_list):
            cap_f[sv][a] = R(int(parts[3 + j], 16) + csum_cap[sv] * ERR_C * P[a], CSCALE * S * P[a])
    check(seen == list(range(39, 87)), "complete a range")

    crt_pad = R(1, 1 << (N - cut))
    # Verify L_cap strictly covers 2*(2^-s + 2^-(N-cut))*2^48 for all s in s_list
    for sv in s_list:
        check(R(2, 1 << sv) + 2 * crt_pad < R((2 << (48 - sv)) + 1, CSCALE), ("L_cap", sv))

    print(f"\n=== EXACT VERIFIED BOUNDS: N={N}, D={D} (1/D = {1/D:.12f}, CRT pad = 2^-{N-cut}) ===")
    # Focus on n=512 (s = N - 512)
    s512 = N - 512
    masses512 = survivor_masses(512)
    E_std = {a: R(1, D) + crt_pad + std_f[a] for a in seen}
    E_cap512 = {a: R(1, D) + crt_pad + cap_f[s512][a] for a in seen} if s512 in cap_f else None

    mean_std = sum(masses512[a] * E_std[a] for a in seen)
    print(f"\n[n=512, s={s512} ({1 << s512:,} future parity words)]")
    print(f"  Standard Selberg (2/(3h)+2/D): mean E_a <= {float(mean_std):.12f}, mean TV <= {float(mean_std * (1 << (s512 - 1))):.12f}")
    if E_cap512:
        mean_cap = sum(masses512[a] * E_cap512[a] for a in seen)
        print(f"  Arc-capped Selberg:            mean E_a <= {float(mean_cap):.12f}, mean TV <= {float(mean_cap * (1 << (s512 - 1))):.12f}")

    print("\n  Pointwise bounds over 39 <= a <= a_max (every compatible 426-bit suffix, every translate):")
    print("  a_max | omitted_mass | std max E_a (1e-12) | std TV (<=) | cap max E_a (1e-12) | cap TV (<=) | peak |Y|/P")
    for stop in [69, 71, 73, 74, 75, 76, 78]:
        om = sum(v for a, v in masses512.items() if a > stop)
        ms = max(E_std[a] for a in range(39, stop + 1))
        pk = max(peaks[a] for a in range(39, stop + 1))
        tv_s = ms * (1 << (s512 - 1))
        if E_cap512:
            mc = max(E_cap512[a] for a in range(39, stop + 1))
            tv_c = mc * (1 << (s512 - 1))
            mc_u = -(-mc * 10**12 // 1)
            tv_c_str = f"{float(tv_c):.9f}"
        else:
            mc_u, tv_c_str = 0, "n/a"
        ms_u = -(-ms * 10**12 // 1)
        print(f"   {stop:2d}   | {float(om):.4e}   | {ms_u:19d} | {float(tv_s):.9f} | {mc_u:19d} | {tv_c_str:11s} | {float(pk):.3e}")

    print("\n  All 13 paired-barrier clocks 504 <= n <= 516 (s = N - n) from the same scan:")
    print("   n  | s  | words      | tail(a>73) | std TV(a<=73) | cap TV(a<=73) | std mean TV | cap mean TV")
    for n in range(504, 517):
        sv = N - n
        law = survivor_masses(n)
        tail73 = sum(v for a, v in law.items() if a > 73)
        ms73 = max(E_std[a] for a in range(39, 74)) * (1 << (sv - 1))
        m_std = sum(law[a] * E_std[a] for a in seen) * (1 << (sv - 1))
        if sv in cap_f:
            Ec = {a: R(1, D) + crt_pad + cap_f[sv][a] for a in seen}
            mc73 = max(Ec[a] for a in range(39, 74)) * (1 << (sv - 1))
            m_cap = sum(law[a] * Ec[a] for a in seen) * (1 << (sv - 1))
            c73_s, cm_s = f"{float(mc73):.9f}", f"{float(m_cap):.9f}"
        else:
            c73_s, cm_s = "n/a", "n/a"
        print(f"  {n} | {sv:2d} | {1<<sv:10,d} | {float(tail73):.3e}  | {float(ms73):.9f}   | {c73_s:13s} | {float(m_std):.9f} | {cm_s}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="store_true", help="Compile and run full C scan")
    ap.add_argument("--verify-log", type=str, help="Verify an existing raw C log")
    ap.add_argument("--N", type=int, default=528)
    ap.add_argument("--D", type=int, default=1 << 22)
    ap.add_argument("--out", type=str, default=str(HERE / "deep_suffix_528_D4194304.txt"))
    args = ap.parse_args()

    check_lifts()
    tabs, ref120 = build_exact_tables()
    e_dp = verify_error_budget(tabs, ref120, cut=86, D_max=1 << 24)
    print(f"Verified 16,384 phase table entries and 86-step DP error bound: e_86 = {float(e_dp):.3e} < 2^-36")

    with tempfile.TemporaryDirectory() as td:
        bin_path = Path(td) / "deep_suffix_cert"
        compile_c(bin_path)
        spot_check_c_vs_python(bin_path, tabs, args.N)
        if args.run:
            s_list = list(range(args.N - 516, args.N - 503))  # 13 values covering n=504..516
            units, lower, _, _, _, _ = fw_data(512, args.N - 512)
            tab_path = Path(td) / "tabs_run.txt"
            write_table_file(tab_path, tabs, units, lower)
            print(f"Launching exact C scan: N={args.N}, D={args.D}, s_list={s_list} -> {args.out}")
            t0 = time.time()
            with open(args.out, "w") as out_f:
                subprocess.check_call(
                    [str(bin_path), str(tab_path), str(args.D)] + [str(sv) for sv in s_list],
                    stdout=out_f,
                )
            print(f"Scan finished in {time.time() - t0:.2f}s.")
            verify_log(args.out, N=args.N)
        elif args.verify_log:
            verify_log(args.verify_log, N=args.N)


if __name__ == "__main__":
    main()
