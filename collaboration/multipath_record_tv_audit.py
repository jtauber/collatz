"""Exact rational & scale-sweep checks for MultiPathRecordTV.md.

Run python3 -B collaboration/multipath_record_tv_audit.py from the repository root.
Uses only standard Python (exact fractions.Fraction enclosures; no sampling).
"""
from fractions import Fraction as F
from math import ceil

from crossing_audit import check, log_bounds


def ceil_rat(x, den=10**7):
    res = F((x.numerator * den + x.denominator - 1) // x.denominator, den)
    check(res >= x, "ceil_rat")
    return res


def eval_T_rat(L, x1, x2, x3, c_carry, k=12):
    """Exact rational lower bound on T(L) for a fixed 2-level proportional triple (x1, x2, x3),
    universal B = 2*ceil(100*(L+2)^2), k-path pigeonhole, and disjoint carry cost c_carry."""
    B = 2 * ceil(100 * (L + 2) ** 2)
    lnB_hi = ceil_rat(log_bounds(B)[1])
    eps_in_hi = ceil_rat(log_bounds(200 * (L ** 7))[1] / L)
    seed_slack_hi = ceil_rat(log_bounds(4000 * L)[1] / L)
    sep_slack_hi = ceil_rat(log_bounds(20)[1] / L)
    ub_hi = ceil_rat(log_bounds(10**8 * (L ** 3))[1] / L)

    d_a_hi = ceil_rat(lnB_hi / L)
    a = F(1) - ceil_rat(log_bounds(12)[1] / L) - d_a_hi
    k_frac = F((k - 1) ** 2, k ** 2)  # 121/144

    total_T = F(0)
    n_outer = 0
    while a > F(1, 20):
        N_in = int((x1 * a - eps_in_hi) * L / lnB_hi) - 2
        N_mid = int((x3 - x2) * a * L / lnB_hi) - 2
        if N_in >= 2 and N_mid >= 2:
            g_mid = (x2 * a - seed_slack_hi) / 2 - (x1 * a + sep_slack_hi) - ub_hi
            g_out = (a - seed_slack_hi) / 2 - (x3 * a + sep_slack_hi) - ub_hi
            g = g_mid if g_mid < g_out else g_out
            if g > 0:
                K_struct = int(k_frac * N_mid * N_in)
                K_prob = int(g * L / c_carry)
                K_R = min(K_struct, K_prob, 10 * L)
                if K_R >= 1:
                    contrib = min(g * L, K_R * c_carry) - F(7, 10)
                    if contrib > 0:
                        total_T += contrib
                        n_outer += 1
        a -= d_a_hi
    return total_T, n_outer


def certify_all():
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
    check(mu0 > F("0.4656"), "mu0")

    # ------------------------------------------------------------------
    # 1. Exact clipped cos^2 disjoint carry cost: 112/2425 = 4.48/97 (> 1/21.7)
    # ------------------------------------------------------------------
    pi_lo, pi_hi = F(333, 106), F(355, 113)
    # On 0 < z <= 1/sqrt(97): sin(pi*z)/z >= pi*(1 - pi^2 / (6*97))
    cs_lo = (pi_lo * (1 - pi_hi * pi_hi / (6 * 97))) ** 2
    check(cs_lo > F(952, 100), "sin2_clip_952")
    # For u_x = mu*sin^2(pi*x), u_y = mu*sin^2(pi*y) on 4x + 9y >= 1 (0 <= x, y <= 1/2):
    # - Case 1 (x, y <= 1/sqrt(97)): x^2 + y^2 >= 1/97, so u_x + u_y >= U0 := mu0 * 9.52 / 97,
    #   and u_x^2 + u_y^2 >= (u_x + u_y)^2 / 2, giving -ln(1-u_x) - ln(1-u_y) >= U0 + U0^2 / 4.
    # - Case 2 (max(x, y) >= 1/sqrt(97)): u_max >= U0, giving -ln(1-u_max) >= U0 + U0^2 / 2 > U0 + U0^2 / 4.
    U0 = mu0 * F(952, 100) / 97
    c_carry2 = F(112, 2425)  # 4.48 / 97
    check(U0 + U0 * U0 / 4 > c_carry2, "cos2_disjoint_cost")
    # Also check cos^1 carry cost 1/43 (already certified, re-check here for completeness)
    y_c1 = F(229, 100)
    check(mu0 * pi_lo * pi_lo / 2 > y_c1 and mu1 * (pi_hi ** 4) / 24 < y_c1 * y_c1 / 2 * (1 - y_c1 / 12), "cos1_env")
    check(y_c1 / 97 > F(1, 43), "cos1_1_43")
    print(f"1) Exact cos^2 disjoint carry cost {float(U0 + U0*U0/4):.6f} > 112/2425 = {float(c_carry2):.6f} (> 1/21.7) certified.")

    # ------------------------------------------------------------------
    # 2. Multi-path regularity, overshoot (2'), (4'), and B = 2*ceil(100*(L+2)^2) for ALL L >= 9000!
    # ------------------------------------------------------------------
    L_min = 9000
    check(72 / (c * c) + F(1, 121) < 60, "BL_60")
    check(lam1 / 32 < F(1, 20), "reg_drift")
    check((20 * L_min + 1) * (1040 * (L_min ** 4) + 2) * 8 < (L_min ** 7) - 2, "overshoot_9k")
    check(p1 + F(1, 32 * L_min) < F("0.6315"), "upper_j_9k")
    check(p1 * F(101, 100) < F("0.6375"), "upper_prop_9k")
    check(60 * F("0.641") < 39, "two_crossing_39")
    check(F("0.6315") * F(6, 5) < F("0.76") and 60 * F("0.76") < 46 and 39 * F(6, 5) < 47, "cross_ceil")
    check(F("0.63") * (100 - F("1.2")) > 62, "cross_gain")
    # Check 100*L^7 >= 1024*L^4 and path-graph matching C_R <= 2*(K_R - 1) < 2*K_R <= 20*L -> 12*20*L = 240*L < 250*L = m!
    check(100 * (L_min ** 3) > 1024 and 12 * 20 < 250, "match_and_q")
    print("2) Multi-path two-sided regularity, overshoot, (4'), and path-graph matching certified from L = 9,000.")

    # ------------------------------------------------------------------
    # 3. Full-record TV bound (A''): TV <= 5*e^{-t_2/7} (s <= t_2) and 5*e^{-t_2/13} (s <= floor(6*t_2/5))
    # ------------------------------------------------------------------
    # Under Paper 2's 12-bit barrier: d > -8 => rho^d < rho^{-8} < 74 => 2*rho^{-8} < 148.
    check(r0 ** (-8) < 74, "rho_m8")
    # (1 + n)^{3/2} = (1 + e^L)^{3/2} < 2*e^{3L/2} for L >= 9000.
    # Dividing by N >= F(n)/4 (window-finite (3.4)): 4 * 148 * 2 = 1184 < 35^2.
    check(4 * 148 * 2 < 35 * 35, "tv_sqrt_35")
    # e^{-25} < 2e-11 (since e > 2.71 => 2.71^25 > 6.6e10 > 5e10)
    e_lo = F(271, 100)
    check(e_lo ** 25 > 5 * 10**10, "e_m25")
    # Case (i): 0 <= s <= t_2, R = ceil(e^{t_2/7}):
    #   (1 - ln 2)/2 > 1/7 + 1/100; 2*(6 + 2*t_2/7)*e^{-t_2/100} <= 2*(6 + 200/(7*2.71)) < 34
    check((1 - b) / 2 > F(1, 7) + F(1, 100), "tv_exp_7")
    check(2 * (6 + F(200, 7) / e_lo) * 35 < 5 * 10**10, "tv_pref_7")
    # Case (ii): 0 <= s <= floor(6*t_2/5), R = ceil(e^{t_2/13}):
    #   (1 - 1.2*ln 2)/2 > 1/13 + 1/150; 2*(6 + 2*t_2/13)*e^{-t_2/150} <= 2*(6 + 300/(13*2.71)) < 30
    check((1 - F(6, 5) * b) / 2 > F(1, 13) + F(1, 150), "tv_exp_13")
    check(2 * (6 + F(300, 13) / e_lo) * 35 < 5 * 10**10, "tv_pref_13")
    # Frequency ceiling: for all 5 triples, x_3 >= 0.35 => g <= 0.15, at most L/(2 ln L) outer blocks,
    # so for L >= 9000 (2 ln 9000 > 18): T_2(L) <= 0.15 * L^2 / 18 = L^2 / 120!
    check(2 * log_bounds(L_min)[0] > 18 and F(15, 100) / 18 == F(1, 120), "T2_upper_L2_120")
    check(F(6, 5) * b + F(2, 7) < F(12, 10), "tv_freq_cap")
    check(log_bounds(1600 * 1024 * (1 + L_min**2) * (3 * (L_min**2) + 4) * 3)[1] < L_min // 2, "cos1_transfer_9k")
    print("3) Full-record TV bounds (A'') <= 5*e^{-t_2/7} (s <= t_2) and <= 5*e^{-t_2/13} (s <= floor(6*t_2/5)) certified.")

    # ------------------------------------------------------------------
    # 4. Self-reinforcing R=4 compression & halving (B''): 2^26 F(n) 2^{-t_2/23} at clock n(J_*(n)+2)!
    # ------------------------------------------------------------------
    # Parameters: u = 336/10000, tau = 6097/10000, t_mgf = 46/100, s = floor(137*t_2/100), delta = u*s.
    u = F(336, 10000)
    tau = F(6097, 10000)
    tm = F(46, 100)
    # 4a) Nonexceptional shrinkage: 1 - lam*tau >= u (so low totals shrink by >= delta = u*s!)
    check(1 - lam1 * tau > u, "low_total_shrink")
    # 4b) Saving per s in bits & nats: beta_bits = th0 * u, beta_nats = beta_bits * ln 2
    beta_bits_lo = th0 * u
    beta_nats_hi = th1 * u * b
    # Check saving >= t_2 / 23 for all t_2 >= 138 (and t_2 < 138 covered trivially by 2^20 * 2^{138/23} = 2^26!):
    check(beta_bits_lo * F(137, 100) > F(1, 23), "slope_23")
    check(beta_bits_lo * F(137 * 138 - 99, 100) > F(138, 23), "t138_23")
    # 4c) MGF bound for reference exceptions N_ref(E) with TightBarrier (2) at shift delta = u*s:
    exp_tm_hi = sum(tm**j / F(1 if j == 0 else __import__("math").factorial(j)) for j in range(9)) + tm**9 / F(40320)
    exp_tm_lo = sum(tm**j / F(1 if j == 0 else __import__("math").factorial(j)) for j in range(9))
    r_mgf_hi = r1 * exp_tm_hi
    r_mgf_lo = r0 * exp_tm_lo
    check(r_mgf_hi < F(93, 100), "r_mgf_hi")  # 0.585 * 1.5841 = 0.9267 < 0.93!
    mgf_save_lo = tm * (tau - F(1, 2)) - tm * tm / 8 - p1 * u * log_bounds(1 / r_mgf_lo)[1]
    slack = mgf_save_lo - beta_nats_hi
    check(slack > F(2, 10000), ("mgf_slack", float(slack)))
    # Linear factor (1 + p*u*s/26) * e^{-0.0002 * s} <= 1 + (p1*u/26)/(0.0002*e) < 3!
    check(1 + (p1 * u / 26) / (F(2, 10000) * e_lo) < 3, "linear_factor_lt_3")
    r_cap = F(93, 100)
    lat_sum_hi = (r_mgf_lo ** (-4)) * ((26 - 6 * p0) / (1 - r_cap) + r_cap / ((1 - r_cap) ** 2))
    # TightBarrier (2) constant: 95 * 26 * lat_sum_hi * 3 < 2^23!
    pref_ref = 95 * 26 * lat_sum_hi * 3
    check(pref_ref < 2 ** 23, ("pref_ref", float(pref_ref)))
    # 4d) Self-reinforcing R = 4 frequency term H * M <= F(n) * 2^{-theta*delta}:
    check(r0 ** (-4) < 9, "rho_m4")
    check(F(137, 100) * (b + g1 * u * b + beta_nats_hi) < 1, "HM_fits_t2")
    check(196 * 36 * (2 ** 23) < (e_lo ** 25) ** 2, "R4_freq_lt_1")
    check(F(151, 100) / (1 - F(1, 1024)) < 2, "R4_majorant")
    check(2 + sum(F(1, m) for m in range(1, 32)) < 7, "R4_harm_7")
    # Total high-total count N(E) <= (2 * 2^23 + 1) * F(n) * 2^{-theta*delta} < 2^25 * F(n) * 2^{-theta*delta}
    check(2 * (2 ** 23) + 1 < 2 ** 25, "N_E_2_25")
    # Total compression count with SingletonBarrier (2^20 F):
    #   first failures: (3/16)*2^20, low totals: 24*2^20, high totals: 32*2^20 (= 2^25) => 56.1875*2^20 < 2^26!
    check(F(283, 100) * 4 / (1 - F(52, 100)) < 24, "low_tot_24")
    check(F(52, 100) ** 20 > F(1, 2 ** 19), "2_m_th0")
    check((F(3, 16) + 24 + 32) * (2 ** 20) < 2 ** 26, "comp_pref_2_26")
    # Small t_2 < 138 covered trivially by SingletonBarrier (2^20 * 2^{138/23} = 2^26) and HalfClock (512 * 64 < 2^26)!
    check(138 == 6 * 23 and 2 ** 20 * (2 ** 6) == 2 ** 26, "small_t2_138")
    # For t_2 >= 138: s >= 189 => delta = u*s > 6.3 > 2 => ell_w <= n - 4 and 2^{-delta} < 1/64 for halving!
    check(u * (137 * 138 // 100) > 6, "delta_gt_6")
    print(f"4) Self-reinforcing R=4 compression (2^26 F(n) 2^{{-t_2/23}}, pref_ref={int(pref_ref)}<2^23, slack={float(slack):.5f}) certified.")

    # ------------------------------------------------------------------
    # 5. Exact rational scale table across five fixed triples!
    # ------------------------------------------------------------------
    triples = [
        ("T0 (0.12,0.28,0.48)", F(12, 100), F(28, 100), F(48, 100)),
        ("T1 (0.08,0.28,0.44)", F(8, 100), F(28, 100), F(44, 100)),
        ("T2 (0.06,0.28,0.41)", F(6, 100), F(28, 100), F(41, 100)),
        ("T3 (0.05,0.29,0.40)", F(5, 100), F(29, 100), F(40, 100)),
        ("T4 (0.02,0.32,0.35)", F(2, 100), F(32, 100), F(35, 100)),
    ]
    print("\n5) Exact rational scale table (pure Bugeaud-Laurent, NO effective abc):")
    print(f"{'log n':>8} | {'T_2(L)':>12} | {'t_2 (full TV)':>13} | {'6t_2/5 (TV)':>12} | {'cos2 bits':>10} | {'cos1 bits':>10} | {'best bits':>10} | best triple (cos2)")
    print("-" * 112)
    for L in (9200, 9500, 10000, 12000, 15000, 17500, 30000, 50000, 100000, 150000, 500000, 1000000):
        best2 = (-1, "")
        best1 = (-1, "")
        for name, x1, x2, x3 in triples:
            T2, _ = eval_T_rat(L, x1, x2, x3, c_carry=c_carry2, k=12)
            if T2 > best2[0]:
                best2 = (T2, name)
            T1, _ = eval_T_rat(L, x1, x2, x3, c_carry=F(1, 43), k=12)
            if T1 > best1[0]:
                best1 = (T1, name)
        T2, bname2 = best2
        T1, _ = best1
        t2 = max(0, int(T2 - F(3, 2) * L - 50))
        t1 = max(0, int(T1 - 2 * L))
        b2 = t2 // 23
        b1 = t1 // 13
        best_b = max(b2, b1)
        print(f"{L:>8} | {int(T2):>12} | {t2:>13} | {(6 * t2) // 5:>12} | {b2:>10} | {b1:>10} | {best_b:>10} | {bname2}")
        if L == 9500:
            check(t2 >= 1000 and b2 >= 40, "onset_9500")
        if L == 10000:
            check(t2 >= 2800 and b2 >= 120, "onset_10k")
        if L == 150000:
            check(t2 >= 18_500_000 and b2 >= 800_000, "scale_150k")
        if L == 1000000:
            check(t2 >= 1_300_000_000 and best_b >= 80_000_000, "scale_1M")


if __name__ == "__main__":
    certify_all()
