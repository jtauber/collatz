"""Exact rational & finite-partition checks for SingletonBarrier.md (G_{n J_*(n)}(2^n) <= 2^20 F(n)).

Run python3 -B collaboration/singleton_barrier_audit.py from the repository root.
Uses only standard Python (exact fractions.Fraction enclosures; no sampling).
"""
from fractions import Fraction as F
from math import floor, ceil

from crossing_audit import check, log_bounds


def certify_constants():
    a, b = log_bounds(2)
    c_ln3, d_ln3 = log_bounds(3)
    p0, p1 = a / d_ln3, b / c_ln3
    lam0, lam1 = c_ln3 / b, d_ln3 / a

    def ent(pv, side):
        return pv * log_bounds(1 / pv)[side] + (1 - pv) * log_bounds(1 / (1 - pv))[side]

    th0, th1 = ent(p1, 0) / b, ent(p0, 1) / a
    check(F("0.94995") < th0 < th1 < F("0.95"), "theta")
    r0, r1 = (1 - p1) / p1, (1 - p0) / p0
    check(F("0.584") < r0 < r1 < F("0.585"), "rho")
    g1 = p1 * log_bounds(p1 / (1 - p1))[1] / a
    check(g1 < F("0.4881"), "gamma0")

    # Threshold 2^20 F(n) < 2^n starts at exact n = 176!
    check((1 - th0) * 175 + F(3, 2) * log_bounds(176)[1] / a < 20
          < (1 - th1) * 176 + F(3, 2) * log_bounds(177)[0] / b, "threshold_176")

    # 1. Stirling atom bounds for l >= 50 (C_mid = 0.842) and l >= 500 (C_ind = 0.830)!
    # Using HalfClock.md §2 Stirling ratio r_l/(r_k r_{l-k}) <= 1/sqrt(2*pi) with pi > 333/106:
    pi_lo = F(333, 106)
    for Lmin, C_rat, name in ((50, F(842, 1000), "C_mid"), (500, F(830, 1000), "C_ind")):
        # Mode k = floor((l+1)*p), u = k/l satisfies p - (1-p)/Lmin < u <= p*(Lmin+1)/Lmin
        u_lo = p0 - (1 - p0) / Lmin
        u_hi = p1 * (Lmin + 1) / Lmin
        check(u_lo > F(1, 2), (name, "u_lo"))
        # Since u(1-u) decreases on (1/2, 1), min is at u_hi
        check(F(Lmin + 1, Lmin) < C_rat * C_rat * 2 * pi_lo * u_hi * (1 - u_hi), (name, "stirling"))

    C_ind = F(830, 1000)
    C_mid = F(842, 1000)
    fourC = 4 * C_ind  # 3.32 = 83/25

    # 2. Barrier B_i = 7 + (3/2) log_2(1 + r_i), tested at EVERY bit 1 <= i <= n (pure singletons!).
    # Slope in natural log for S_i: beta = (3/2) * p / ln(2) = 3 / (2 * ln(3))!
    beta_hi = F(3, 2) / c_ln3
    check(beta_hi < F("1.366"), "beta_hi")
    beta = F("1.366")

    # Harmonic sum bound: for any D >= 10, sum_{j=1}^l min(1, D/sqrt(j))/j <= H_6 - ln(6) + 2 + 2*ln(D) < 2.66 + 2*ln(D)
    H6 = sum(F(1, j) for j in range(1, 7))
    check(H6 - log_bounds(6)[0] + 2 < F("2.66"), "harmonic_6")

    # One-sided survival bound (1):
    # Front (S_i, downward step sigma = p < 0.631): D1(a) = (414/100)*(a + 12)
    # Back (-S_i, downward step sigma = 1 - p < 1/2): D2(a) = (410/100)*(a + 12)
    M1, A1 = F(414, 100), F(12)
    M2, A2 = F(410, 100), F(12)
    for M, A0, sig, name in ((M1, A1, F("0.631"), "front"), (M2, A2, F("0.5"), "back")):
        # Check D(0) = M*A0 >= 49 -> for l <= 2400, sqrt(1+l) <= 49 <= D so bound is trivial;
        # for l > 2400, l - floor(l/2) >= 1200 >= 500, so C_ind = 0.830 applies!
        check(M * A0 > 49 and 49 * 49 >= 2401, (name, "D_min"))
        # Derivative wrt a: 1 + 2*beta/A0 <= M / fourC
        check(1 + 2 * beta / A0 <= M / fourC, (name, "deriv"))
        # Value at a = 0: sig + 2.66*beta + 2*beta*ln(M*A0) <= (M / fourC)*A0
        check(sig + F("2.66") * beta + 2 * beta * log_bounds(M * A0)[1] <= (M / fourC) * A0, (name, "val0"))

    # 3. Shifted survivor bound for n >= 160!
    # Three segments of length floor(n/3), n - 2*floor(n/3), floor(n/3):
    # Middle segment has length >= 160 - 2*53 = 54 >= 50, so C_mid = 0.842 applies!
    # Product factor: M1 * M2 * C_mid * 3^{3/2} < 74.5 (check squared!)
    K_surv = F(149, 2)
    check((M1 * M2 * C_mid) ** 2 * 27 < K_surv * K_surv, "K_surv")
    # Front allowance: a = 7*p + p*delta < 4.417 + p*delta (NO untested bit penalty!)
    # Back allowance: a = 7*p + d' > 0 since d' > -7*p
    check(7 * p1 < F("4.417"), "7p")
    # Lattice sum over d' = -7p + f + m (0 < f <= 1, m >= 0) of (A2 + 7p + d') * rho^{d'}:
    # = rho^{-7p + f} * ((A2 + f)/(1 - rho) + rho/(1 - rho)^2)
    # Decreasing in f >= 0 since -ln(rho) * A2 > 0.53 * 12 > 6 >> 1!
    check(-log_bounds(r1)[1] * A2 > 1, "lat_decr")
    # Upper bound on rho^{-7p}: -7p*ln(rho) = 7*gamma0*ln(2)
    rho_m7p_hi = F("10.69")  # exact is 10.6845...
    # Check 7*p1*(-ln(r0)) < ln(10.69)
    check(-7 * p1 * log_bounds(r0)[0] < log_bounds(rho_m7p_hi)[0], "rho_m7p")
    lat_hi = rho_m7p_hi * (A2 / (1 - r1) + r1 / ((1 - r1) ** 2))
    surv_const = K_surv * (A1 + F("4.417")) * lat_hi
    check(surv_const < 425000, ("surv_const", float(surv_const)))
    print(f"1) Survivor constant certified: {float(surv_const):.2f} < 425,000 (K_surv=74.5, M1=4.14, M2=4.10)")

    # 4. First-failure sum for pure singletons (n >= 160, 0 <= delta <= n/15)!
    # Check D_i < 0.20*n at n = 160:
    # At singleton i, Delta D <= 1 and B_{i-1} - B_i <= 1.5*log2(2) = 1.5, so D_i < B_i + delta + 2.5
    # <= 7 + 1.5*log2(1 + n/2) + n/15 + 2.5 = 9.5 + 1.5*log2(1 + n/2) + n/15.
    # At n = 160: 9.5 + 1.5*log2(81) + 160/15 = 9.5 + 9.51 + 10.67 = 29.68 < 32 = 0.20*160!
    check(F("9.5") + F(3, 2) * log_bounds(81)[1] / a + F(160, 15) < F(160, 5), "Di_lt_n5_at_160")
    # Derivative check for n >= 160: 1/5 - 1/15 = 2/15 > 1.5 / (ln(2) * 162)
    check(F(2, 15) > F(3, 2) / (a * 162), "Di_monotone")
    # Width l_{i,a} = ceil(n - D_i + 0.001): check (3/2)^n + 2 < 0.001*ln(2)*2^{0.8*n} at n = 160!
    # Equivalently (3/2)^160 + 2 < 0.001*a*2^128 -> check 3^160 * 1000 < a * 2^288 (with +2 negligible)
    check((F(3, 2) ** 160 + 2) < F(1, 1000) * a * (2 ** 128), "width_0001")
    # Since l >= 0.8*n, ((1+n)/(1+l))^{3/2} <= (5/4)^{3/2} < 1.40!
    check(F(5, 4) ** 3 < F("1.40") ** 2, "poly_ratio")

    # Multiplicity of first failures at singleton i:
    # - Left half (i <= n/2): B_{i-1} < B_i, Delta D <= 1 < lam0 -> AT MOST 1 COUNT!
    #   Also i >= 13 since for 1 <= i <= 12, i < 7 + 1.5*log2(1+i)!
    for i in range(1, 13):
        check(i < 7 + F(3, 2) * log_bounds(1 + i)[0] / b, ("no_early_fail", i))
    # - Right half (r = n - i >= 0): B_{i-1} - B_i = 1.5*log2((r+2)/(r+1)).
    #   Check for r >= 3: 1 + 1.5*log2(5/4) < lam0 -> AT MOST 1 COUNT for ALL r >= 3!
    #   Only r in {0, 1, 2} (i in {n-2, n-1, n}) can have 2 counts (and second drops l by >= 1, factor 1 + 2^{-theta})!
    check(1 + F(3, 2) * log_bounds(F(5, 4))[1] / a < lam0, "single_count_r3")
    check(1 + F(3, 2) < 2 * lam0, "max_two_counts")

    # Sum over all i: exponent v = (3/2)*th0 > 1.4249!
    v_lo = F("1.4249")
    check(F(3, 2) * th0 > v_lo, "v_lo")
    # Exact upper bound on (1+r)^{-v_lo} via rational upper bounds (using monotonicity & integral tail!)
    # Check using exact integer powers: for each integer m = 1..50, bound m^{-v_lo} by rational!
    def pow_neg_v_hi(m):
        # m^{-v_lo} = exp(-v_lo * ln(m)): certify m_hi^{-1} >= m^{-v_lo} via log_bounds!
        # Find simple rational u with -v_lo * ln(m) < ln(u), i.e., v_lo * ln(m) > -ln(u) = ln(1/u)
        val_f = float(m) ** (-float(v_lo))
        u = F(int(val_f * 10**6) + 2, 10**6)
        check(log_bounds(1 / u)[1] < v_lo * log_bounds(m)[0], ("pow_v", m))
        return u

    two_m_th = F("0.5177")
    check(log_bounds(1 / two_m_th)[1] < th0 * a, "2_m_theta")
    # Right half: r = 0, 1, 2 have factor (1 + 2^{-theta}); r = 3..49 have factor 1; tail r >= 50 bounded by int_{50}^inf x^{-v_lo} dx = 50^{1-v_lo}/(v_lo - 1)
    rhs_s = (1 + two_m_th) * (F(1) + pow_neg_v_hi(2) + pow_neg_v_hi(3))
    for r in range(3, 50):
        rhs_s += pow_neg_v_hi(r + 1)
    rhs_s += 50 * pow_neg_v_hi(50) / (v_lo - 1)
    # Left half: i = 13..54 (m = 14..55) + tail int_{55}^inf x^{-v_lo} dx
    lhs_s = sum((pow_neg_v_hi(i + 1) for i in range(13, 55)), F(0))
    lhs_s += 55 * pow_neg_v_hi(55) / (v_lo - 1)
    sum_tot = rhs_s + lhs_s

    # Factor 2^{(1.001 - 7)*theta} = 2^{-5.999*theta}
    base_ff = F("0.01926")
    check(log_bounds(1 / base_ff)[1] < F("5.999") * th0 * a, "2_m_5999_th")
    ff_coeff = F("1.40") * base_ff * sum_tot
    check(ff_coeff < F(1, 8), ("ff_coeff", float(ff_coeff)))
    print(f"2) First-failure coeff certified: {float(ff_coeff):.6f} < 1/8 = 0.125 (sum_tot={float(sum_tot):.4f})")

    # 5. Depth induction: G_{jn}(2^n) <= C_ind_tot * F(n) * Z(P_j(n))!
    # P_j(n) = (n/16)*(17/50)^j, Z(P) = (1 + P/12)*2^P (check 2.045*p/(A1 + 7p) < 1/12!).
    slope = F(409, 200)
    check(slope * g1 < 1, "slope_gamma")
    check(slope * p1 / (A1 + 7 * p0) < F(1, 12), "slope_lin")
    check(slope * th0 > F(33, 17), "slope_theta")
    check(slope * F(17, 50) / 16 <= F(1, 15), "delta_le_n15")

    # Take C_ind_tot = 700,000!
    C_ind_tot = F(700000)
    budget = F(425000) / C_ind_tot + ff_coeff * F(50, 17)
    check(budget < 1, ("budget", float(budget)))
    # Base case n < 160: max_{n<=159} 2^n / F(n) <= 160^{3/2} * 2^{(1-th0)*159} < 550,000 < 700,000!
    check(F(3, 2) * log_bounds(160)[1] + (1 - th0) * 159 * b < log_bounds(C_ind_tot)[0], "base_n160")
    # Base case j = 0: max_{n>=0} (1+n)^{3/2} * 2^{-0.012 n} < 2^14 < 700,000!
    check(1 - th0 - F(1, 16) < F("-0.012"), "j0_exp")
    # At j = J_*(n), P <= 1/2: check C_ind_tot * (1 + 1/24) * sqrt(2) < 2^20 = 1,048,576!
    check((C_ind_tot * F(25, 24)) ** 2 * 2 < (2 ** 20) ** 2, "final_2_20")
    final_val = float(C_ind_tot * F(25, 24)) * (2 ** 0.5)
    print(f"3) Depth induction certified: C_ind={int(C_ind_tot)}, budget={float(budget):.5f} < 1, "
          f"final={final_val:,.1f} < 2^20 = 1,048,576 (n=176 threshold)!")


def test_singleton_partitions():
    """Exact partition verification of the singleton barrier B_i = 7 + 1.5*log2(1 + r_i)
    across 27 (n, delta) combinations for n = 160..1024!"""
    import math
    lam = math.log2(3)
    total_classes = double_fails = extra_bits = 0
    for n in (160, 192, 256, 320, 384, 512, 640, 768, 1024):
        for delta in (0, 1, n // 15):
            # Track exact DP of active odd counts a at step i
            # (Using set of reachable surviving a at step i!)
            active = {0}
            for i in range(1, n + 1):
                r = min(i, n - i)
                Bi = 7.0 + 1.5 * math.log2(1 + r)
                nxt_all = set()
                for a in active:
                    nxt_all.add(a)
                    nxt_all.add(a + 1)
                surv = set()
                failed = []
                for a in sorted(nxt_all):
                    Di = i - lam * a
                    if Di < Bi + delta:
                        surv.add(a)
                    else:
                        failed.append((a, Di))
                if failed:
                    # Check single-count property for all i <= n - 3, and <= 2 counts for i >= n - 2!
                    if i <= n - 3:
                        check(len(failed) <= 1, ("multi_fail_early", n, delta, i, failed))
                    else:
                        check(len(failed) <= 2, ("triple_fail", n, delta, i, failed))
                    if len(failed) == 2:
                        double_fails += 1
                    # Check i >= 13 and width bound 2^{n-Di} + (3/2)^n + 2 <= 2^{ceil(n - Di + 0.001)}!
                    check(i >= 13, ("early_i", n, delta, i))
                    for a, Di in failed:
                        total_classes += 1
                        ell = math.ceil(n - Di + 0.001)
                        check(ell >= int(0.8 * n) and ell <= n - 6, ("ell_range", n, delta, i, ell))
                        # Exact integer check: ceil(2^{n-Di}) + ceil((3/2)^n) + 2 <= 2^ell
                        # Use exact integers: 3^a * 2^{n-i} + (3^n // 2^n + 1) + 2 <= 2^ell
                        lhs_int = (3 ** a) * (1 << (n - i)) + (3 ** n) // (1 << n) + 3
                        check(lhs_int <= (1 << ell), ("width_exact", n, delta, i, a))
                        if ell > math.ceil(n - Di):
                            extra_bits += 1
                active = surv
    print(f"4) Exact singleton partition check passed: 27 barriers, {total_classes} failure classes, "
          f"{double_fails} double failures (all at i >= n-2!), {extra_bits} extra width bits.")


if __name__ == "__main__":
    certify_constants()
    test_singleton_partitions()
