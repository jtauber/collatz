"""Exact rational & scale-sweep checks for MultiPathCrossing.md.

Run python3 -B collaboration/multipath_audit.py from the repository root.
Uses only standard Python (exact fractions.Fraction enclosures; no sampling).
"""
from fractions import Fraction as F
from math import floor, ceil

from crossing_audit import check, log_bounds


def ceil_rat(x, den=10**7):
    res = F((x.numerator * den + x.denominator - 1) // x.denominator, den)
    check(res >= x, "ceil_rat")
    return res


def eval_T_star_rat(L, x1, x2, x3, k=12):
    """Exact rational lower bound on T_*(L) for a fixed 2-level proportional triple (x1, x2, x3)
    with universal B = 2 * ceil(100 * (L + 2)^2), k-path pigeonhole, and disjoint carry cost 1/43.
    Returns (T_lo, t_lo, n_outer, W_lo)."""
    B = 2 * ceil(100 * (L + 2) ** 2)
    lnB_hi = ceil_rat(log_bounds(B)[1])
    W_lo = F(L) / lnB_hi
    # Inner blocks start at R_in0 = 2 * ceil(50 * L^7) >= 100 * L^7 (so q >= 100*L^7)
    eps_in_hi = ceil_rat(log_bounds(200 * (L ** 7))[1] / L)
    # Number of seeds m = 250 * L (supports K_R up to 10*L with 2*k*K_R < m)
    m = 250 * L
    seed_slack_hi = ceil_rat(log_bounds(4000 * L)[1] / L)
    sep_slack_hi = ceil_rat(log_bounds(20)[1] / L)
    ub_hi = ceil_rat(log_bounds(10**8 * (L ** 3))[1] / L)

    d_a_hi = ceil_rat(lnB_hi / L)
    a = F(1) - ceil_rat(log_bounds(12)[1] / L) - d_a_hi
    c_carry = F(1, 43)
    k_frac = F((k - 1) ** 2, k ** 2)  # 121/144 for k=12

    total_T = F(0)
    n_outer = 0
    while a > F(1, 20):
        # Conservative integer lower bounds on N_in and N_mid inside outer block R = n^a:
        # Subtract 2 blocks for rounding endpoints to even powers of B + 2-bit gaps
        N_in = int((x1 * a - eps_in_hi) * L / lnB_hi) - 2
        N_mid = int((x3 - x2) * a * L / lnB_hi) - 2
        if N_in >= 2 and N_mid >= 2:
            g_mid = (x2 * a - seed_slack_hi) / 2 - (x1 * a + sep_slack_hi) - ub_hi
            g_out = (a - seed_slack_hi) / 2 - (x3 * a + sep_slack_hi) - ub_hi
            g = g_mid if g_mid < g_out else g_out
            if g > 0:
                K_struct = int(k_frac * N_mid * N_in)
                # Also cap K_R <= 10*L (overshoot budget!) and K_R <= g*L / c_carry
                K_prob = int(g * L / c_carry)
                K_R = min(K_struct, K_prob, 10 * L)
                if K_R >= 1:
                    # Each outer block has E <= exp(-g*L) + exp(-K_R/43) <= 2*exp(-min(g*L, K_R/43))
                    # Subtract ln(2) < 1 (actually 0.70) from the exponent per block!
                    contrib = min(g * L, K_R * c_carry) - F(7, 10)
                    if contrib > 0:
                        total_T += contrib
                        n_outer += 1
        a -= d_a_hi

    t_lo = max(0, int(total_T - 2 * L))
    return total_T, t_lo, n_outer, W_lo


def certify_constants():
    a, b = log_bounds(2)
    c, d = log_bounds(3)
    p0, p1 = a / d, b / c
    lam0, lam1 = c / b, d / a
    mu0, mu1 = 2 * p1 * (1 - p1), 2 * p0 * (1 - p0)

    def ent(pv, side):
        return pv * log_bounds(1 / pv)[side] + (1 - pv) * log_bounds(1 / (1 - pv))[side]

    th0, th1 = ent(p1, 0) / b, ent(p0, 1) / a
    r0, r1 = (1 - p1) / p1, (1 - p0) / p0
    g1 = p1 * log_bounds(p1 / (1 - p1))[1] / a
    check(F("0.94995") < th0 < th1 < F("0.95"), "theta")
    check(F("0.584") < r0 < r1 < F("0.585"), "rho")
    check(g1 < F("0.4881"), "gamma0")

    # 1. Exact disjoint carry cost: -ln R(z) >= 2.29 * z^2 -> for 4x + 9y >= 1, x^2 + y^2 >= 1/97,
    #    and 2.29 / 97 = 0.023608 > 1/43 = 0.023256!
    #    Also for total carries >= 2*K_*: 2.29 * (2*K_* - 1) / 169 = 0.02710*K_* - 0.0136 > K_* / 43 for K_* >= 4!
    pi_lo, pi_hi = F(333, 106), F(355, 113)
    y_c = F(229, 100)
    check(mu0 * pi_lo * pi_lo / 2 > y_c and mu1 * (pi_hi ** 4) / 24 < y_c * y_c / 2 * (1 - y_c / 12), "R_env")
    check(y_c / 97 > F(1, 43), "disjoint_1_43")
    check(y_c * 7 / 169 > F(4, 43), "total_2K_for_K4")  # check 2*K - 1 >= 7 at K = 4!
    print("1) Disjoint carry cost 2.29/97 > 1/43 (and 2K_* total carry fallback) certified.")

    # 2. Bugeaud-Laurent exact constant, Overshoot Lemma (M_c <= 10*L), and B = 2*ceil(100*(L+2)^2)!
    check(72 / (c * c) < F("59.7"), "BL_597")
    # For E >= 11: 59.7*E^2*m + m <= 60*E^2*m
    check(F("59.7") + F(1, 121) < 60, "BL_60")
    # Two-sided regularity (dev 1/(32*L) on ell >= 1024*L^4):
    #   lam / (32*L) < 1/(20*L)
    check(lam1 / 32 < F(1, 20), "reg_drift")
    #   (1 + 1/(10*L))^{20*L} < e^2 < 8; overshoot <= (20*L+1)*(1040*L^4+2)*8 < L^7 - 2 for L >= 1000!
    check((20 * 1000 + 1) * (1040 * 1000**4 + 2) * 8 < 1000**7 - 2, "overshoot_L7")
    # For q >= 100*L^7 and L >= 15000:
    #   j_{tau+q} - J <= 2 + (p1 + 1/(32*15000))*q < 0.6315*q
    #   p1*(1 + 1/100) < 0.6375 -> 0.5*3^{0.6315 q} + 3^{0.6375 q} < 3^{0.64 q}
    check(p1 + F(1, 32 * 15000) < F("0.6315"), "upper_j")
    check(p1 * F(101, 100) < F("0.6375"), "upper_prop")
    check(60 * F("0.641") < 39, "two_crossing_39")
    # Crossing by B*R/2 with B >= 200*(L+2)^2 and seeds in [R, 1.2*R]:
    #   Outer: j_u <= (p1 + 1/(32*15000))*1.2*R + 1 < 0.76*R -> J_u <= 60*0.76*(L+2)^2*R = 45.6*(L+2)^2*R
    #   Middle: J'_l - J_u <= 39*1.2*(L+2)^2*R' = 46.8*(L+2)^2*R'
    #   Count gain from 1.2*R to B*R/2 = 100*(L+2)^2*R: >= 0.63*(100 - 1.2)*(L+2)^2*R = 62.24*(L+2)^2*R > 47*(L+2)^2*R!
    check(F("0.6315") * F(6, 5) < F("0.76"), "outer_ju")
    check(60 * F("0.76") < 46 and 39 * F(6, 5) < 47, "cross_ceil")
    check(F("0.63") * (100 - F("1.2")) > 62, "cross_gain")
    print("2) Two-sided regularity, O(L^7) overshoot (up to 20L carries), (4') <= 39(L+2)^2 q, and B=200(L+2)^2 certified.")

    # 3. Optimal §5.1 compression: s = floor(5*t/2), delta = s/29 -> saving 2^{-t/13} (at prefactor 2^38 with TightBarrier)!
    # Check main term: (1 - th1 - g1/29) > 1/32 + 1/530!
    check(1 - th1 - g1 / 29 - F(1, 32) > F(1, 530), "sec51_main")
    # Polynomial factor sup (1+s)^2 2^{-s/530} = 2^{1/530} * (1060 / (e*ln2))^2 < 2^19!
    check(F(1002, 1000) ** 530 > 2 and F(1002, 1000) * (1060 / (F("2.71") * a)) ** 2 < 2 ** 19, "sec51_poly")
    # Failures / low totals: th0 / 29 > 1/32!
    check(th0 / 29 > F(1, 32), "sec51_fail")
    # Discrepancy: p0*(28/29)*ln(r1) + 0.5*ln(1 + r0^{-2}) < 0.36!
    disc_hi = p0 * F(28, 29) * log_bounds(r1)[1] + log_bounds(1 + r0 ** (-2))[1] / 2
    check(disc_hi < F("0.36"), "sec51_disc")
    # -t + 0.36*(5t/2) = -0.10*t = -0.04*(5t/2) <= -(ln2/32)*s!
    check(1 - F("0.36") * F(5, 2) >= F(1, 10) and F(1, 10) > b * F(5, 2) / 32, "sec51_disc_vs_save")
    # Saving comparison: floor(5t/2) / 32 >= t/13 for all t >= 32!
    # Check: (5t/2 - 1)/32 >= t/13 <-> 13*(5t - 2) >= 64*t <-> t >= 26!
    check(13 * (5 * 32 - 2) >= 64 * 32, "sec51_t13")
    # Combined prefactor with TightBarrier (2^18 * 2^19 = 2^37 main, + 1 disc, + (3/16 + 24)*2^22 low/fail < 2^38):
    check(2**37 + 1 + 25 * (2**22) < 2**38, "sec51_pref_2_38")
    # Check transfer bound 100*(1+T_*)*(s+4)*(1+n)^{3/2} <= e^{2L} when T_* <= L^2 and L >= 15000!
    check(log_bounds(1600 * 1024 * (1 + 15000**2) * (3 * 15000**2 + 4) * 3)[1] < 15000 // 2, "transfer_15k")
    print(f"3) §5.1 optimal compression (s=floor(5t/2), delta=s/29 -> 2^{{-t/13}}, pref 2^38, disc={float(disc_hi):.5f}<0.36) certified.")

    # 4. Certify concrete scale table for TWO clean fixed triples:
    #    - Triple I  (Low-onset):  (x1, x2, x3) = (1/10, 1/4, 23/50) = (0.10, 0.25, 0.46)
    #    - Triple II (Balanced):   (x1, x2, x3) = (3/50, 7/25, 41/100) = (0.06, 0.28, 0.41)
    #    - Triple III (Asymptotic):(x1, x2, x3) = (3/100, 33/100, 37/100) = (0.03, 0.33, 0.37)
    #    Wait: since (C) holds for ANY valid triple, taking T_*(L) = max over the three triples is 100% rigorous!
    triples = [
        ("Low-onset  (0.10,0.25,0.46)", F(1, 10), F(1, 4), F(23, 50)),
        ("Balanced   (0.06,0.28,0.41)", F(3, 50), F(7, 25), F(41, 100)),
        ("Asymptotic (0.03,0.33,0.37)", F(3, 100), F(33, 100), F(37, 100)),
    ]
    print("\n4) Exact rational scale table (B = 2*ceil(100*(L+2)^2), k = 12, disjoint carry 1/43, saving t/13):")
    print(f"{'log n':>8} | {'best T_*':>12} | {'t = T_*-2L':>12} | {'bits t/13':>10} | {'L^2/(T*lnL)':>11} | best triple")
    print("-" * 88)
    for L in (15000, 17500, 20000, 30000, 50000, 100000, 150000, 500000, 1000000):
        best = (-1, 0, "")
        for name, x1, x2, x3 in triples:
            T_lo, t_lo, no, W_lo = eval_T_star_rat(L, x1, x2, x3, k=12)
            if T_lo > best[0]:
                best = (T_lo, t_lo, name)
        T_lo, t_lo, bname = best
        lnL = float(log_bounds(L)[0])
        div = (L * L / lnL) / float(T_lo) if T_lo > 0 else float("inf")
        print(f"{L:>8} | {int(T_lo):>12} | {t_lo:>12} | {t_lo // 13:>10} | {div:>11.1f} | {bname}")
        if L >= 17500:
            check(t_lo > 0, ("onset_pos", L))
        if L == 150000:
            check(t_lo // 13 > 500000, ("bits_150k", t_lo // 13))
        if L == 1000000:
            check(t_lo // 13 > 80000000, ("bits_1M", t_lo // 13))


if __name__ == "__main__":
    certify_constants()
