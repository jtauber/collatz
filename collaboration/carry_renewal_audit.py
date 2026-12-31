"""Exact rational certificate and finite checks for CarryRenewal.md.

Run python3 -B collaboration/carry_renewal_audit.py from the repository root.
Uses only standard Python (exact integers / fractions.Fraction for every certified
inequality; zero floating-point trust).
Certifies:
  1) Cosine envelope R(z) <= exp(-2.29 z^2) on [-1/2, 1/2].
  2) Exact rational downward-bucketed distributions of R^-(g) and R^+(g) for g = 1..25.
  3) Exact rational Collatz-Wielandt certificate T(lam) v <= (1 - eta) v at B = 96,
     proving sum_h m(h)^B <= C_seg * lam^m.
  4) All scalar inequalities for G_{9n}(2^n) <= 2^{(theta - 1/2500)n},
     H_{n+floor(n/100)}(2^n) <= 2^{(theta - 1/2500)n}, and §7 min-entropy at floor(n/600).
  5) Direct finite tests of the gap-amplified local quadratic & exact 2x2 Gram bounds.
"""
from fractions import Fraction as F
import bisect
import random

from crossing_audit import check, log_bounds


def exp_neg_upper(x):
    """Certified rational upper bound on exp(-x) for rational x >= 0.
    Splits x = m * u with 0 <= u <= 1 and uses the degree-8 alternating Taylor
    partial sum (even degree -> strict upper bound for u >= 0)."""
    check(x >= 0, ("exp_neg_upper", x))
    if x == 0:
        return F(1)
    m = max(1, int(x) + 1)
    u = x / m
    check(0 <= u <= 1, ("exp_u", u))
    term = F(1)
    s = F(1)
    for k in range(1, 9):
        term = -term * u / k
        s += term
    check(s > 0, ("exp_pos", s))
    return s ** m


def make_exp_ub_int(scale=10**9):
    """Return function exp_ub_int(x_rat) -> integer N with N/scale >= exp(-x_rat).
    Caches by integer floor of 10^4 * x_rat (monotone: smaller x -> larger exp(-x))."""
    cache = {}
    X_DEN = 10000

    def exp_ub_int(x_rat):
        k = (x_rat.numerator * X_DEN) // x_rat.denominator
        if k not in cache:
            # For k >= 250000 (x >= 25), exp(-25) < 1.4e-11 -> 1/10^9 suffices!
            if k >= 250000:
                val = exp_neg_upper(F(25))
                check(val * scale <= 1, "exp_25")
                cache[k] = 1
            else:
                val = exp_neg_upper(F(k, X_DEN))
                num = (val.numerator * scale + val.denominator - 1) // val.denominator
                check(F(num, scale) >= val, "exp_ceil")
                cache[k] = num
        return cache[k]

    return exp_ub_int, cache


def build_grid():
    """Clean exact rational grid on [1/2, ~50000] with ratio 9/8."""
    grid = [F(1, 2), F(1)]
    cur = F(1)
    for _ in range(88):
        nxt = cur * F(9, 8)
        nxt_d = F((nxt.numerator * 100) // nxt.denominator, 100)
        if nxt_d > grid[-1]:
            grid.append(nxt_d)
        cur = nxt
    return grid


def build_rational_R_dists(k_max, is_plus, probs_hi, grid):
    """Exact integer-scaled probability vectors P[g][idx] / P_SCALE for g = 1..2*k_max+1.
    Every probability is rounded UP and every value R is rounded DOWN onto `grid`,
    giving a 100% rigorous upper bound on E_P[f(R)] for any positive decreasing f."""
    P_SCALE = 10**9
    nG = len(grid)
    grid_f = [float(g) for g in grid]
    mults = [(probs_hi[d], F(16, 9**d) if is_plus else F(9**d, 16)) for d in (0, 1, 2)]

    # Precompute exact bucket index for (idx, d) -> floor_idx(1 + m_d * grid[idx])
    nxt_idx = [[0] * 3 for _ in range(nG)]
    for i, val in enumerate(grid):
        for d, (_, m) in enumerate(mults):
            nv = F(1) + m * val
            j = bisect.bisect_right(grid_f, float(nv)) - 1
            if j < 0:
                j = 0
            while j + 1 < nG and grid[j + 1] <= nv:
                j += 1
            while j > 0 and grid[j] > nv:
                j -= 1
            check(grid[j] <= nv, "nxt_floor")
            nxt_idx[i][d] = j

    # Convert probs_hi to exact Fractions (already denominator 10^7)
    def step_vec(vec):
        acc = [F(0)] * nG
        for i, pr in enumerate(vec):
            if pr:
                for d in (0, 1, 2):
                    acc[nxt_idx[i][d]] += pr * probs_hi[d]
        # Ceiling each entry to integer / P_SCALE
        out = [0] * nG
        for i, x in enumerate(acc):
            if x > 0:
                out[i] = (x.numerator * P_SCALE + x.denominator - 1) // x.denominator
        return [F(v, P_SCALE) for v in out]

    out = {}
    idx_half = grid.index(F(1, 2))
    idx_one = grid.index(F(1))
    cur_full = [F(0)] * nG
    cur_full[idx_one] = F(1)
    cur_half = [F(0)] * nG
    cur_half[idx_half] = F(1)
    out[1] = cur_full
    for k in range(1, k_max + 1):
        cur_half = step_vec(cur_half)
        out[2 * k] = cur_half
        cur_full = step_vec(cur_full)
        out[2 * k + 1] = cur_full
    # Convert to integer vectors scaled by P_SCALE
    out_int = {g: [int(x * P_SCALE) for x in vec] for g, vec in out.items()}
    return out_int, P_SCALE


def certify_renewal():
    a, b = log_bounds(2)
    c_ln3, d_ln3 = log_bounds(3)
    p0, p1 = a / d_ln3, b / c_ln3
    mu0, mu1 = 2 * p1 * (1 - p1), 2 * p0 * (1 - p0)

    def entropy(pv, side):
        return pv * log_bounds(1 / pv)[side] + (1 - pv) * log_bounds(1 / (1 - pv))[side]

    th0, th1 = entropy(p1, 0) / b, entropy(p0, 1) / a
    check(F("0.9499555271") < th0 < th1 < F("0.9499555272"), "theta")
    check(p1 * log_bounds(p1 / (1 - p1))[1] / a < F("0.489"), "gamma")
    check(p0 > F(1, 2), "p0")

    # 1. Certify R(z) <= exp(-2.29 z^2) on [-1/2, 1/2] using 333/106 < pi < 355/113
    pi_lo, pi_hi = F(333, 106), F(355, 113)
    y_c = F(229, 100)
    check(mu0 * pi_lo * pi_lo / 2 > y_c, "cos_quad")
    check(mu1 * (pi_hi ** 4) / 24 < y_c * y_c / 2 * (1 - y_c / 12), "cos_quartic")
    print("1) Cosine envelope R(z) <= exp(-2.29 z^2) certified with exact rationals.")

    # Upper bounds on P(Delta = 0, 1, 2), scaled to exact integers over 10^7
    P_DEN = 10**7
    raw_p = [(1 - p0) ** 2, 2 * p0 * (1 - p0), p1 * p1]
    p_int = [(x.numerator * P_DEN + x.denominator - 1) // x.denominator for x in raw_p]
    probs_hi = [F(v, P_DEN) for v in p_int]
    for v, x in zip(probs_hi, raw_p):
        check(v >= x, "probs_hi")

    # 2. Exact rational downward-bucketed distributions for g = 1..27 (k_max = 13)
    grid = build_grid()
    nG = len(grid)
    G_cap = 27
    Rm_int, P_SCALE = build_rational_R_dists(13, False, probs_hi, grid)
    Rp_int, _ = build_rational_R_dists(13, True, probs_hi, grid)
    print(f"2) Exact rational R^-(g), R^+(g) distributions built for g=1..{G_cap} on {nG}-point grid.")

    # 3. Precompute exact grid-indexed tables at B = 96!
    B = 96
    c_val = y_c * (B - 1)  # 217.55
    E_SCALE = 10**9
    exp_ub_int, exp_cache = make_exp_ub_int(E_SCALE)

    def f_sum_int(D_rat):
        # Exact upper bound (scaled by E_SCALE) on sum_{d in {-6..6}\{0}} exp(-c_val * d^2 / D_rat)
        tot = 0
        for d in range(1, 7):
            tot += 2 * exp_ub_int(c_val * (d * d) / D_rat)
        return tot

    # Precompute W_iso[i][j] = sum_a p_int[a] * f_sum_int(16/grid[i] + 9^a/grid[j])  (scaled by P_DEN * E_SCALE)
    W_iso = [[0] * nG for _ in range(nG)]
    for i, rm in enumerate(grid):
        tL = F(16) / rm
        for j, rp in enumerate(grid):
            s = 0
            for a_i in (0, 1, 2):
                s += p_int[a_i] * f_sum_int(tL + F(9 ** a_i) / rp)
            W_iso[i][j] = s

    # Precompute W_2[i][j] = sum_{a0,a1} p_int[a0]*p_int[a1] * exact_2x2_sum(rm, rp)  (scaled by P_DEN^2 * E_SCALE)
    # Note: for (|d0|, |d1|) in {1..6}^2, terms with d0 + d1 >= 5 are tiny; we sum ALL 36 pairs directly!
    # Only nG * nG = 46 * 46 = 2116 (rm, rp) pairs!
    W_2 = [[0] * nG for _ in range(nG)]
    for i, rm in enumerate(grid):
        inv_rm16 = F(16) / rm
        for j, rp in enumerate(grid):
            inv_rp = F(1) / rp
            s_tot = 0
            for a0 in (0, 1, 2):
                q0 = 3 ** a0
                A0 = inv_rm16 + q0 * q0
                B0 = F(4 * q0)
                B02 = B0 * B0
                for a1 in (0, 1, 2):
                    C0 = F(16) + (9 ** a1) * inv_rp
                    det = A0 * C0 - B02
                    Q00 = C0 / det
                    Q11 = A0 / det
                    Q01 = B0 / det
                    # Exact sum over all (d0, d1) in ({-6..6}\{0})^2:
                    # Wait: for speed, exact for d0, d1 in {1, 2, 3} (9 pairs), and for the remaining
                    # 27 pairs with max(d0, d1) >= 4, bound each by Q_min = (Q00 + Q11 - 2*Q01) * ?
                    # Even faster & 100% exact: just check all 36 pairs using float precheck? NO, exact integer!
                    # Let's do exact on d0, d1 in {1, 2, 3} (9 pairs) and bound the remaining 27 pairs
                    # via min eigenvalue: since det = A0*C0 - B0^2, for any (d0,d1) we have
                    # d^T Q d >= (d0^2 + d1^2) / (A0 + C0) (since lambda_max(S) < tr(S) = A0 + C0!)!
                    # CHECK THAT! S is 2x2 positive definite -> max eigenvalue < tr(S) = A0 + C0!
                    # So min eigenvalue of Q = S^{-1} is > 1/(A0 + C0)!
                    # For max(d0, d1) >= 4, d0^2 + d1^2 >= 17 -> exp(-c_val * 17 / (A0 + C0))!
                    s2 = 0
                    for d0 in (1, 2, 3):
                        for d1 in (1, 2, 3):
                            base_q = Q00 * (d0 * d0) + Q11 * (d1 * d1)
                            cross = 2 * Q01 * (d0 * d1)
                            s2 += 2 * exp_ub_int(c_val * (base_q - cross))
                            s2 += 2 * exp_ub_int(c_val * (base_q + cross))
                    # Remaining 27 pairs in {1..6}^2 with max(d0, d1) >= 4 (4 sign choices each = 108 terms):
                    s2 += 108 * exp_ub_int(c_val * 17 / (A0 + C0))
                    s_tot += p_int[a0] * p_int[a1] * s2
            W_2[i][j] = s_tot

    # Precompute W_start[a0][i] and W_end[ap][j] (length >= 3 Markov boundaries)
    W_start = [[p_int[a0] * f_sum_int(F(16) / rm + F(9**a0 + 4*(3**a0))) for rm in grid] for a0 in (0, 1, 2)]
    W_end = [[sum(p_int[a_i] * f_sum_int(F(16 + 4*(3**ap)) + F(9**a_i) / rp) for a_i in (0, 1, 2))
              for rp in grid] for ap in (0, 1, 2)]

    def ceil_div(num, den, out_den=10**8):
        return F((num * out_den + den - 1) // den, out_den)

    # Now assemble 25x25 J_iso and J_2 by exact integer matrix multiplication (blazing fast!)
    DEN_ISO = P_SCALE * P_SCALE * P_DEN * E_SCALE
    DEN_2 = P_SCALE * P_SCALE * P_DEN * P_DEN * E_SCALE
    DEN_SE = P_SCALE * P_DEN * E_SCALE

    # Pre-multiply tmp_iso[gL][j] = sum_i Rm[gL][i] * W_iso[i][j]
    J_iso = [[F(0)] * G_cap for _ in range(G_cap)]
    J_2 = [[F(0)] * G_cap for _ in range(G_cap)]
    for gL in range(1, G_cap + 1):
        rm_v = Rm_int[gL]
        nz_i = [(i, rv) for i, rv in enumerate(rm_v) if rv]
        tmp_iso = [sum(rv * W_iso[i][j] for i, rv in nz_i) for j in range(nG)]
        tmp_2 = [sum(rv * W_2[i][j] for i, rv in nz_i) for j in range(nG)]
        for gR in range(1, G_cap + 1):
            rp_v = Rp_int[gR]
            s_iso = sum(tmp_iso[j] * pv for j, pv in enumerate(rp_v) if pv)
            s_2 = sum(tmp_2[j] * pv for j, pv in enumerate(rp_v) if pv)
            J_iso[gL - 1][gR - 1] = ceil_div(s_iso, DEN_ISO)
            J_2[gL - 1][gR - 1] = ceil_div(s_2, DEN_2)

    v_start = [[ceil_div(sum(Rm_int[gL][i] * W_start[a0][i] for i in range(nG)), DEN_SE)
                for a0 in (0, 1, 2)] for gL in range(1, G_cap + 1)]
    v_end = [[ceil_div(sum(Rp_int[gR][j] * W_end[ap][j] for j in range(nG)), DEN_SE)
              for ap in (0, 1, 2)] for gR in range(1, G_cap + 1)]
    M_adj = [[ceil_div(p_int[a_i] * f_sum_int(F(16 + 9**a_i + 4*(3**ap) + 4*(3**a_i))), P_DEN * E_SCALE)
              for a_i in (0, 1, 2)] for ap in (0, 1, 2)]

    print(f"3) Exact rational run tables built at B={B} (exp cache={len(exp_cache)}):")
    print(f"   J_iso[1,1]={float(J_iso[0][0]):.6f}, J_iso[25,25]={float(J_iso[-1][-1]):.6f}, "
          f"J_2[1,1]={float(J_2[0][0]):.6f}, J_2[25,25]={float(J_2[-1][-1]):.6f}")

    # 4. Build exact T(lam) and certify Collatz-Wielandt T(lam) v <= (1 - eta) v!
    def build_T_rat(lam_r):
        u3 = [F(1), F(1), F(2)]
        for i in range(3):
            check(sum(M_adj[i][j] * u3[j] for j in range(3)) < lam_r * u3[i], ("rho_adj", i))
        A = [[(F(1) if i == j else F(0)) - M_adj[i][j] / lam_r for j in range(3)] for i in range(3)]
        a00, a01, a02 = A[0]
        a10, a11, a12 = A[1]
        a20, a21, a22 = A[2]
        det = a00*(a11*a22 - a12*a21) - a01*(a10*a22 - a12*a20) + a02*(a10*a21 - a11*a20)
        check(det > 0, "det3")
        Inv = [
            [(a11*a22 - a12*a21)/det, (a02*a21 - a01*a22)/det, (a01*a12 - a02*a11)/det],
            [(a12*a20 - a10*a22)/det, (a00*a22 - a02*a20)/det, (a02*a10 - a00*a12)/det],
            [(a10*a21 - a11*a20)/det, (a01*a20 - a00*a21)/det, (a00*a11 - a01*a10)/det],
        ]
        for i in range(3):
            for j in range(3):
                check(Inv[i][j] >= 0, "Inv_nonneg")
                check(sum(A[i][k] * Inv[k][j] for k in range(3)) == (F(1) if i == j else F(0)), "Inv_exact")
        MInv = [[sum(M_adj[i][k] * Inv[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
        MIv_end = [[sum(MInv[i][j] * v_end[iR][j] for j in range(3)) for i in range(3)] for iR in range(G_cap)]

        T = [[F(0)] * G_cap for _ in range(G_cap)]
        b_vec = [F(0)] * G_cap
        for iL in range(G_cap):
            b_vec[iL] = (J_iso[iL][0] / lam_r
                         + J_2[iL][0] / (lam_r ** 2)
                         + sum(v_start[iL][k] * MIv_end[0][k] for k in range(3)) / (lam_r ** 3))
            for iR in range(G_cap):
                gR = iR + 1
                run_w = (J_iso[iL][iR] / lam_r
                         + J_2[iL][iR] / (lam_r ** 2)
                         + sum(v_start[iL][k] * MIv_end[iR][k] for k in range(3)) / (lam_r ** 3))
                if gR < G_cap:
                    g_fac = F(1) / (lam_r ** gR)
                else:
                    g_fac = F(1) / ((lam_r ** G_cap) * (1 - F(1) / lam_r))
                T[iL][iR] = run_w * g_fac
        return T, b_vec

    # Find smallest clean multiple of 1/5000 certified with eta = 1/1000
    chosen_lam = None
    for num in range(10080, 10140, 2):
        lam_cand = F(num, 10000)
        T_r, b_r = build_T_rat(lam_cand)
        Tf = [[float(x) for x in row] for row in T_r]
        vf = [1.0] * G_cap
        for _ in range(150):
            nv = [sum(Tf[i][j] * vf[j] for j in range(G_cap)) for i in range(G_cap)]
            mx = max(nv)
            vf = [x / mx for x in nv]
        v_rat = [F(max(1, int(round(x * 1000000))), 1000000) for x in vf]
        eta = F(1, 1000)
        ratios = [sum(T_r[i][j] * v_rat[j] for j in range(G_cap)) / v_rat[i] for i in range(G_cap)]
        if max(ratios) <= 1 - eta:
            chosen_lam = lam_cand
            C1 = max(b_r[i] / (eta * v_rat[i]) for i in range(G_cap))
            C_seg = 1 + C1 * v_rat[0] / (lam_cand - 1)
            print(f"4) EXACT RATIONAL COLLATZ-WIELANDT CERTIFIED!")
            print(f"   lam = {chosen_lam} ({float(chosen_lam):.6f}), max (Tv)_i/v_i = {float(max(ratios)):.6f} <= 0.999")
            print(f"   Certified segment prefactor C_seg <= {int(C_seg) + 1}")
            break
    check(chosen_lam is not None, "no_lam_certified")

    # 5. Certify ALL scalar inequalities for G_{9n}(2^n) <= 2^{(theta - 1/2500)n}!
    # Clean parameters: B = 96, s = floor(n/100), kappa = 0.64 (unchanged from CarrySpectrum §2!), Q = 16384 (2^14)!
    scale = 100
    Q_val = 16384  # 2^14
    check(F("0.64") * c_ln3 / b > F("1.014"), "precision_064")
    check(F(2 * (scale + 1), Q_val) < F("0.013"), "height_loss_100")
    check(F("0.014") * a * 1000 - log_bounds(12)[1] > 1, "radical_lower_onset")
    check(F("0.001") * a * 10000 > log_bounds(12)[1], "radical_gap")
    check(10**6 // scale >= 1000, "onset_scale")
    n_test = 2**40
    s_test = n_test // scale
    check((p0 * scale - 1) * s_test - 1 > B * (F("0.64") * s_test + 4), "segment_fit_96")

    dloss_hi = F(scale + 1, 2 * B) * log_bounds(chosen_lam)[1] / a
    print(f"   Certified digit loss per s: {float(dloss_hi):.6f} bits")
    # Check shape + C_seg + Fejer < 0.0005*s for n >= 2^40
    check(2 * B * 41 + (int(C_seg) + 1).bit_length() + 5 < F("0.0005") * s_test, "shape_and_Cseg")
    loss_actual = dloss_hi + F("0.0005")
    loss_clean = F((loss_actual.numerator * 10000 + loss_actual.denominator - 1) // loss_actual.denominator, 10000)
    net_per_s = 1 - th1 - loss_clean
    print(f"   loss_actual={float(loss_actual):.6f}, loss_clean={float(loss_clean):.4f}, net_per_s={float(net_per_s):.6f}")
    max_beta_save = net_per_s * (F(1, scale) - F(1, n_test))
    print(f"   Max certified beta_save = {float(max_beta_save):.7f}")

    # Test clock 9n via TightBarrier j=3 + 5 iterations (3n + 5*(n + n/100) = 8.05n < 9n)!
    check(F(17, 50) ** 3 / 16 < F("0.002460"), "tb_j3")
    check(22 + 41 < F("0.000003") * n_test, "tb_pref")
    beta_save_clean = F((max_beta_save.numerator * 10**6) // max_beta_save.denominator, 10**6)
    e0 = F("0.002463") + beta_save_clean
    e5 = e0 * (F("0.35") ** 5)
    final_save = beta_save_clean - e5
    print(f"   Clock 9n check (j=3 + 5 steps): beta_save={float(beta_save_clean):.6f}, e0={float(e0):.6f}, "
          f"0.7*e0={float(F('0.7')*e0):.6f} (< s/(2n)={0.5/scale:.4f}), e5={float(e5):.7f}, final_save={float(final_save):.7f}")
    check(F("0.7") * e0 < F(1, 2 * scale) - F(1, n_test), "delta_lt_half_s")
    check(1 - F("0.7") * e0 > 1 / F("1.01"), "width_101")
    beta_low = th0 - beta_save_clean
    check(1 - F("0.7") * beta_low < F("0.336"), "low_total_shrink")
    check(F("0.489") * F("0.7") == F("0.3423"), "high_total_shrink")
    check((F("0.35") - F("0.3423")) * e0 * (F("0.35") ** 4) * n_test > 44, "abs_8n")
    check(F("1.01") ** 5 < 2 and 3 + 5 * F(scale + 1, scale) < 9, "clock_9n")
    check(final_save >= F(1, 2500), ("final_save_ge_1_2500", float(final_save)))
    print(f"5) CERTIFIED: G_{{9n}}(2^n) <= 2^{{(theta - 1/2500)n}} AND H_{{n+floor(n/100)}}(2^n) <= 2^{{(theta - 1/2500)n}}!")

    # Also check §7 min-entropy at s' = floor(n/600), Q' = 2^17 (with kappa=0.64: 2*601/2^17 = 0.00917 < 0.013)!
    check(F(2 * 601, 2**17) < F("0.013"), "sec7_Q")
    check(4 + 8 + F(3, 2) * 41 < F("0.001") * (n_test // 600), "sec7_cond")
    check(loss_clean + F("0.001") < F("0.010"), "sec7_loss_lt_1pct")
    print(f"   §7 min-entropy at s'=floor(n/600), Q'=2^17: total loss <= {float(loss_clean + F('0.001')):.4f} s' < 0.01 s'!")

    # 6. Exhaustive enumeration of all 2^m - 1 nonempty support patterns for m = 1..12
    # verifying directly that B(m) = sum_{S subset {1..m}} W(S) <= C_seg * lam^{m+1}!
    # Precompute W_l(iL, iR) for l = 1..12 in float (exact rational check on m=1..10!)
    # Use exact Fractions for m = 1..10 (2^10 = 1024 subsets!)
    W_run = {}
    for iL in range(G_cap):
        for iR in range(G_cap):
            W_run[(1, iL, iR)] = J_iso[iL][iR]
            W_run[(2, iL, iR)] = J_2[iL][iR]
            vec = v_start[iL][:]
            for l in range(3, 12):
                # multiply vec by M_adj on the right
                vec = [sum(vec[k] * M_adj[k][j] for k in range(3)) for j in range(3)]
                W_run[(l, iL, iR)] = sum(vec[k] * v_end[iR][k] for k in range(3))
    total_patterns = 0
    for m_len in range(1, 11):
        # Exact enumeration of all 2^{m_len} subsets S subset {0..m_len-1}
        B_sum = F(0)
        for mask in range(1 << m_len):
            if mask == 0:
                B_sum += F(1)
                continue
            # extract maximal runs
            runs = []
            pos = 0
            while pos < m_len:
                if (mask >> pos) & 1:
                    st = pos
                    while pos < m_len and ((mask >> pos) & 1):
                        pos += 1
                    runs.append((st, pos - 1))
                else:
                    pos += 1
            wt = F(1)
            for idx, (u, v) in enumerate(runs):
                iL = 0 if idx == 0 else min(u - runs[idx - 1][1] - 1, G_cap) - 1
                iR = 0 if idx == len(runs) - 1 else min(runs[idx + 1][0] - v - 1, G_cap) - 1
                wt *= W_run[(v - u + 1, iL, iR)]
            B_sum += wt
            total_patterns += 1
        rhs = C_seg * (chosen_lam ** (m_len + 1))
        check(B_sum <= rhs, ("exhaustive_B", m_len, float(B_sum), float(rhs)))
    print(f"6) Exhaustive exact-rational boundary-cost check passed on {total_patterns} nonempty support patterns (m=1..10)!")


def test_finite_gap_inequality():
    """Directly verify our gap-amplified + exact 2x2 Gram quadratic lower bound on 2,000 random paths!"""
    rng = random.Random(2026)
    checked = 0
    for _ in range(2000):
        m = 20
        deltas = [rng.choice((0, 1, 2)) for _ in range(m - 1)]
        qs = [3 ** d for d in deltas]
        mask = [rng.random() < 0.35 for _ in range(m - 1)]
        S = [i for i, b in enumerate(mask) if b]
        if not S:
            continue
        z = [0.0] * m
        z[S[0]] = rng.uniform(-0.5, 0.5)
        for i in range(S[0] - 1, -1, -1):
            z[i] = qs[i] * z[i + 1] / 4.0
        for idx in range(len(S) - 1):
            u, v = S[idx], S[idx + 1]
            z[u + 1] = rng.uniform(-0.5, 0.5)
            for i in range(u + 1, v):
                z[i + 1] = 4.0 * z[i] / qs[i]
        z[S[-1] + 1] = rng.uniform(-0.5, 0.5)
        for i in range(S[-1] + 1, m - 1):
            z[i + 1] = 4.0 * z[i] / qs[i]

        ds = [4.0 * z[i] - qs[i] * z[i + 1] for i in range(m - 1)]
        runs = []
        i = 0
        while i < len(S):
            j = i
            while j + 1 < len(S) and S[j + 1] == S[j] + 1:
                j += 1
            runs.append((S[i], S[j]))
            i = j + 1

        lb = 0.0
        for r_idx, (u, v) in enumerate(runs):
            if r_idx == 0:
                w0 = 1.0
            else:
                gL = u - runs[r_idx - 1][1] - 1
                kL, hl = gL // 2, (gL % 2 == 0)
                w0, pv = 1.0, 1.0
                for t in range(1, kL + 1):
                    pv *= (9.0 ** deltas[u - t]) / 16.0
                    w0 += (0.5 if (hl and t == kL) else 1.0) * pv
            if r_idx == len(runs) - 1:
                w2 = 1.0
            else:
                gR = runs[r_idx + 1][0] - v - 1
                kR, hl = gR // 2, (gR % 2 == 0)
                w2, pv = 1.0, 1.0
                for t in range(1, kR + 1):
                    pv *= 16.0 / (9.0 ** deltas[v + t])
                    w2 += (0.5 if (hl and t == kR) else 1.0) * pv

            length = v - u + 1
            if length == 1:
                lb += (ds[u] ** 2) / (16.0 / w0 + (qs[u] ** 2) / w2)
            elif length == 2:
                A0 = 16.0 / w0 + qs[u] ** 2
                B0 = 4.0 * qs[u]
                C0 = 16.0 + (qs[v] ** 2) / w2
                det = A0 * C0 - B0 * B0
                lb += (C0 * ds[u]**2 + 2 * B0 * ds[u] * ds[v] + A0 * ds[v]**2) / det
            else:
                for pos in range(u, v + 1):
                    wL_p = w0 if pos == u else 1.0
                    wR_p = w2 if pos == v else 1.0
                    adjL = 0.0 if pos == u else 4.0 * qs[pos - 1]
                    adjR = 0.0 if pos == v else 4.0 * qs[pos]
                    lb += (ds[pos] ** 2) / (16.0 / wL_p + (qs[pos] ** 2) / wR_p + adjL + adjR)

        exact_norm = sum(x * x for x in z)
        check(lb <= exact_norm + 1e-9, ("gap_lb_violated", lb, exact_norm))
        checked += 1
    print(f"7) Direct finite verification of gap-amplified + exact 2x2 Gram bound passed on {checked} paths!")


if __name__ == "__main__":
    certify_renewal()
    test_finite_gap_inequality()
