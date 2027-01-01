"""Exact rational certificate for the Appell martingale family and C > 0.44102274.

Run from the repository root with:
    python3 -I -B collaboration/AppellCert/appell.py | diff -u collaboration/AppellCert/appell.txt -

No third-party imports, no randomness, and no floating-point arithmetic anywhere
in the certified proof of Theorem 2 (exact Python int / Fraction only).
"""

from collections import defaultdict
from fractions import Fraction
import math


D_GRID = 1 << 16
M = 2 * D_GRID
M2 = M * M
M3 = M2 * M
S_BOX = 100000


def eu_moment(m):
    """Exact E_*[u^m] = 3^(m+1) / (2^(m+2) - 1) for u = 3 / 2^l, P_*(l) = 3 * 4^-l."""
    return Fraction(3 ** (m + 1), (1 << (m + 2)) - 1)


def verify_theorem1_algebra():
    """Verify exact Appell martingales P_1..P_6, P_k' = k P_{k-1}, and |P_k(0)| <= (2/3)^k."""
    # Exact Taylor coefficients a_k of Phi(z) = sum a_k z^k from Phi(z) = E_*[e^{uz/3} Phi(uz)]
    n_max = 40
    a = [Fraction(1)]
    fact = [1]
    for k in range(1, n_max + 1):
        fact.append(fact[-1] * k)
    for k in range(1, n_max + 1):
        rhs = sum(a[r] / (fact[k - r] * (3 ** (k - r))) for r in range(k))
        euk = eu_moment(k)
        a.append(euk * rhs / (1 - euk))

    # P_k(0) = k! * [z^k] (e^z Phi(z))
    p0 = [
        fact[k] * sum(a[r] / fact[k - r] for r in range(k + 1))
        for k in range(n_max + 1)
    ]

    # Check |P_k(0)| <= (2/3)^k for k = 0..40, and inductive step inequality E_*[u^k] - 1 > (1/4)(3/2)^k for k >= 2
    for k in range(n_max + 1):
        assert abs(p0[k]) <= Fraction(2, 3) ** k
        if k >= 2:
            assert eu_moment(k) - 1 > Fraction(1, 4) * (Fraction(3, 2) ** k)

    # Check exact Appell polynomials P_k(q) = sum_{j=0}^k C(k,j) P_{k-j}(0) q^j for k = 1..6
    # Verify BOTH direct martingale property T(G^k P_k(q)) = G^k P_k(q) AND P_k'(q) = k P_{k-1}(q).
    polys = {}
    for k in range(0, 7):
        polys[k] = [math.comb(k, j) * p0[k - j] for j in range(k + 1)]
        # Convert G^k P_k(A/G - 1) to homogeneous coords sum_{i=0}^k c_i A^i G^{k-i}
        c = [Fraction(0)] * (k + 1)
        for j in range(k + 1):
            for i in range(j + 1):
                sign = -1 if ((j - i) & 1) else 1
                c[i] += polys[k][j] * math.comb(j, i) * sign
        assert c[k] == 1
        # Verify T(sum c_i A^i G^{k-i}) == sum c_i A^i G^{k-i}
        for r in range(k + 1):
            lhs = sum(
                c[i] * math.comb(i, r) * Fraction(1, 3 ** (i - r)) * eu_moment(k - r)
                for i in range(r, k + 1)
            )
            assert lhs == c[r]
        if k >= 1:
            for j in range(k):
                assert (j + 1) * polys[k][j + 1] == k * polys[k - 1][j]

    # Exact closed forms for P_1..P_4
    assert polys[1] == [Fraction(-1, 2), Fraction(1)]
    assert polys[2] == [Fraction(0), Fraction(-1), Fraction(1)]
    assert polys[3] == [Fraction(1, 100), Fraction(0), Fraction(-3, 2), Fraction(1)]
    assert polys[4] == [Fraction(2, 375), Fraction(1, 25), Fraction(0), Fraction(-2), Fraction(1)]

    print("theorem1_exact_polys_verified k=1..6 p0_bound_verified k=0..40")
    print("P1 =", [str(x) for x in polys[1]])
    print("P2 =", [str(x) for x in polys[2]])
    print("P3 =", [str(x) for x in polys[3]])
    print("P4 =", [str(x) for x in polys[4]])
    return p0


def log_bounds(r, terms=14):
    """Certified exact rational enclosure lo <= log(r) <= hi for rational r > 1."""
    assert r > 1
    x = (r - 1) / (r + 1)
    lo = Fraction(0)
    xp = x
    for m in range(terms):
        lo += 2 * xp / (2 * m + 1)
        xp *= x * x
    hi = lo + 2 * xp / ((2 * terms + 1) * (1 - x * x))
    return lo, hi


def rbar_enclosure(k, r_lo, r_hi):
    """Exact enclosure of rbar_k(R) = (R^k - 1)/(k log R) for R in [r_lo, r_hi]."""
    if r_lo == 1:
        lo = Fraction(1)
    else:
        _, log_lo_hi = log_bounds(r_lo)
        lo = (r_lo ** k - 1) / (k * log_lo_hi)
    log_hi_lo, _ = log_bounds(r_hi)
    hi = (r_hi ** k - 1) / (k * log_hi_lo)
    assert lo <= hi
    return lo, hi


def round_out(lo, hi, scale=S_BOX):
    """Outward rounding of [lo, hi] to multiples of 1/scale."""
    n_lo = (lo.numerator * scale) // lo.denominator
    n_hi = (hi.numerator * scale + hi.denominator - 1) // hi.denominator
    r_lo = Fraction(n_lo, scale)
    r_hi = Fraction(n_hi, scale)
    assert r_lo <= lo and hi <= r_hi
    return r_lo, r_hi


def suffix_check_q(q_res, bits, j, r0):
    """Suffix restriction test via q -> (3q + 2)/2^l - 1. Returns exact Fraction lb or None."""
    r = bits
    q_cur = q_res & ((1 << r) - 1)
    m = 0
    c = 0
    t = 0
    q_lb = Fraction(0)
    h = 1 << j
    while r > 0:
        val = 3 * q_cur + 2
        l = (val & -val).bit_length() - 1 if val != 0 else r
        if l > r:
            l = r
        c = 3 * c + (2 - (1 << l)) * (1 << m)
        m += l
        t += 1
        cand = Fraction(-c, 3 ** t)
        if cand > q_lb:
            q_lb = cand
        if (1 << m) * r0 > (3 ** t) * h:
            return None
        if l == r:
            break
        r -= l
        q_cur = ((val >> l) - 1) & ((1 << r) - 1)
    return q_lb


def suffix_check_z(q_res, bits, j, r0):
    """Independent cross-check of suffix restrictions via Z = q + 1, Z -> (3Z - 1)/2^l."""
    mask = (1 << bits) - 1
    z_res = (q_res + 1) & mask
    h = 1 << j
    a_off = 0
    m = 0
    t = 0
    q_lb = Fraction(0)
    p3 = 1
    while m < bits:
        # Next numerator: 3^{t+1} Z - (3*a_off + 2^m) mod 2^bits
        p3_next = p3 * 3
        a_next = 3 * a_off + (1 << m)
        num_mod = (p3_next * z_res - a_next) & mask
        m_next = (num_mod & -num_mod).bit_length() - 1 if num_mod != 0 else bits
        if m_next > bits:
            m_next = bits
        assert m_next > m
        t += 1
        p3 = p3_next
        a_off = a_next
        m = m_next
        # Nonnegativity: (3^t Z - a_off)/2^m >= 1 <=> Z >= (a_off + 2^m)/3^t <=> q >= (a_off + 2^m - 3^t)/3^t
        cand = Fraction(a_off + (1 << m) - p3, p3)
        if cand > q_lb:
            q_lb = cand
        if (1 << m) * r0 > p3 * h:
            return None
    return q_lb


def floor_grid(frac):
    """Return integer n such that n / D_GRID <= frac < (n + 1) / D_GRID."""
    return (frac.numerator * D_GRID) // frac.denominator


def build_suffix_table(r0, b, j_lim):
    """Build suffix-feasible table and cross-check every candidate against suffix_check_z."""
    tbl = []
    checked = 0
    for d_res in range(0, 1 << b, 4):
        lb0 = suffix_check_q(d_res, b, 0, r0)
        lb0_z = suffix_check_z(d_res, b, 0, r0)
        assert lb0 == lb0_z
        checked += 1
        if lb0 is None or lb0 > 3:
            continue
        lb0_g = max(0, floor_grid(lb0))
        items = []
        for j in range(1, j_lim):
            h = 1 << j
            for i in range(-(3 * h) // 2, h + 1):
                q_res = (h * d_res + 2 * i) & ((1 << (b + j)) - 1)
                qlb = suffix_check_q(q_res, b + j, j, r0)
                qlb_z = suffix_check_z(q_res, b + j, j, r0)
                assert qlb == qlb_z
                checked += 1
                if qlb is None:
                    continue
                dlb = (qlb - 2 * i) / h
                if dlb <= 3:
                    items.append((j, h, 2 * i * D_GRID, max(lb0_g, floor_grid(dlb))))
        tbl.append((d_res, lb0_g, items))
    return tbl, checked


def verify_zero_false_rejections_depth7():
    """Sanity check: every actual word in every depth-7 record cylinder passes suffix_check_q."""
    k = 7
    states = [(0, Fraction(1), Fraction(0), 0)]
    max_g = [{0: Fraction(1)}]
    for depth in range(1, k + 1):
        mod = 3 ** depth
        nxt = []
        cm = defaultdict(lambda: Fraction(0))
        for _, g, b_off, s in states:
            for l in range(1, 9):
                s_new = s + l
                if s_new > 14:
                    continue
                g_new = g * Fraction(3, 1 << l)
                b_new = b_off + g_new / 3
                y_new = (b_new.numerator * pow(b_new.denominator, -1, mod)) % mod
                if g_new > cm[y_new]:
                    cm[y_new] = g_new
                nxt.append((y_new, g_new, b_new, s_new))
        states = nxt
        max_g.append(cm)

    by_y = defaultdict(list)
    for y, g, b_off, s in states:
        by_y[y].append((g, (1 + b_off) / g - 1, s))

    cyl_cnt = 0
    word_cnt = 0
    for y, lst in by_y.items():
        lst.sort(key=lambda x: (-x[0], x[1]))
        g0, d0, s0 = lst[0]
        h0 = max(max_g[d].get(y % (3 ** d), Fraction(0)) for d in range(k))
        if g0 <= h0:
            continue
        cyl_cnt += 1
        r_ratio = g0 / h0
        b_bits = 4
        d0_mod = (d0.numerator * pow(d0.denominator, -1, 1 << b_bits)) % (1 << b_bits)
        lb0 = suffix_check_q(d0_mod, b_bits, 0, r_ratio)
        assert lb0 is not None and d0 >= lb0
        for _, q, s in lst[1:]:
            j = s - s0
            if j <= 0 or b_bits + j > k:
                continue
            h = 1 << j
            diff = q - h * d0
            assert diff.denominator == 1 and (diff.numerator & 1) == 0
            i = diff.numerator // 2
            q_mod = (h * d0_mod + 2 * i) & ((1 << (b_bits + j)) - 1)
            qlb = suffix_check_q(q_mod, b_bits + j, j, r_ratio)
            assert qlb is not None and q >= qlb
            word_cnt += 1
    print(f"depth7_sanity_check record_cylinders={cyl_cnt} words_tested={word_cnt} false_rejections=0")


def tail_exact(a1, a2, a3, j_lim):
    """Exact rational upper bound on sum_{j >= j_lim} h^{-2} sum_{w in class j} (1 - sum a_k h^{-k} P_k(q_w))_+."""
    h_min = 1 << j_lim
    b1 = a1 - a2 / h_min
    b2 = a2 - Fraction(3, 2) * a3 / h_min
    b3 = a3
    assert b1 > 0 and b2 > 0 and b3 > 0
    m_val = 1 + a1 / (2 * h_min)
    lo, hi = Fraction(0), Fraction(4)
    assert b1 * hi + b2 * hi * hi + b3 * hi * hi * hi >= m_val
    for _ in range(24):
        mid = (lo + hi) / 2
        if b1 * mid + b2 * mid * mid + b3 * mid * mid * mid <= m_val:
            lo = mid
        else:
            hi = mid
    rem = m_val - (b1 * lo + b2 * lo * lo + b3 * lo * lo * lo)
    assert rem >= 0
    i_ub = (
        m_val * lo
        - b1 * lo * lo / 2
        - b2 * (lo ** 3) / 3
        - b3 * (lo ** 4) / 4
        + (hi - lo) * rem
    )
    a_tail = Fraction(1, h_min)
    return Fraction(4, 3) * a_tail * a_tail + Fraction(4, 7) * a1 * (a_tail ** 3) + a_tail * i_ub


def check_side_conditions(a1, a2, a3, l_cap):
    """Exact rational checks for extra top words (q>=4), tail i>h (q>=2h), and d>=3."""
    assert a1 > 0 and a2 > 0 and a3 > 0
    # 1. Extra top words (j=0, q >= 4): P_k strictly increasing on q >= 2, and sum a_k P_k(4) > 1
    assert a1 * Fraction(7, 2) + a2 * 12 + a3 * Fraction(4001, 100) > 1
    # 2. Indices i > h for j >= 1 (q >= 2h >= 4): h^-1 P1 >= 7/4, h^-2 P2 >= 3, h^-3 P3 > 5
    assert a1 * Fraction(7, 4) + a2 * 3 + a3 * 5 > 1
    # 3. d >= 3: mandatory <= 1 - (a1*5/2 + a2*6 + a3*1351/100);
    #    for j >= 1: n=0 gives <= 1 + a1/(2h) + a2/(4h^2) + 49*a3/(100h^3),
    #    and n>=1 has q >= 2n >= 2 => P1 >= 3q/4, P2 >= q^2/2, P3 >= q^3/4.
    mand3 = 1 - (a1 * Fraction(5, 2) + a2 * 6 + a3 * Fraction(1351, 100))
    n0_sum = (
        Fraction(1, 3)
        + a1 * Fraction(1, 14)
        + a2 * Fraction(1, 60)
        + a3 * Fraction(49, 3100)
    )
    b1 = Fraction(3, 4) * a1
    b2 = Fraction(1, 2) * a2
    b3 = Fraction(1, 4) * a3
    lo, hi = Fraction(0), Fraction(5)
    assert b1 * hi + b2 * hi * hi + b3 * hi * hi * hi >= 1
    for _ in range(22):
        mid = (lo + hi) / 2
        if b1 * mid + b2 * mid * mid + b3 * mid * mid * mid <= 1:
            lo = mid
        else:
            hi = mid
    rem = 1 - (b1 * lo + b2 * lo * lo + b3 * lo * lo * lo)
    i_ub = lo - b1 * lo * lo / 2 - b2 * (lo ** 3) / 3 - b3 * (lo ** 4) / 4 + (hi - lo) * rem
    d3_ub = mand3 + n0_sum + Fraction(1, 2) * i_ub
    assert d3_ub < 0 < l_cap
    return d3_ub


def make_min_g(a1_num, a2_num, a3_num, j_lim):
    """Exact integer lower bound on g(q) * (200 * S_BOX * h^3 * M^3) over [QL/D_GRID, QR/D_GRID]."""
    params = []
    for j in range(j_lim):
        h = 1 << j
        h2 = h * h
        c1 = 200 * a1_num * h2 * M2
        c2 = 200 * a2_num * h * M
        d1 = a1_num * h2 * M2
        d2 = a2_num * h * M
        ma2h = M * a2_num * h
        bq = 2 * d2 - 3 * a3_num * M
        cq = d1 - d2 * M
        no_roots = bq * bq <= 12 * a3_num * cq
        params.append((c1, c2, d1, d2, ma2h, no_roots))

    def min_g(ql, qr, j):
        c1, c2, d1, d2, ma2h, no_roots = params[j]
        xl = ql << 1
        xr = qr << 1
        g1l = d1 + d2 * (xl + xl - M) + 3 * a3_num * (xl * (xl - M))
        g1r = d1 + d2 * (xr + xr - M) + 3 * a3_num * (xr * (xr - M))
        if g1l <= 0 and g1r <= 0:
            x = xr
            return c1 * (x - D_GRID) + c2 * (x * (x - M)) + a3_num * (200 * x * x * x - 300 * M * x * x + 2 * M3)
        if (
            no_roots
            or (3 * a3_num * (xl - D_GRID) + ma2h >= 0 and g1l >= 0)
            or (3 * a3_num * (xr - D_GRID) + ma2h <= 0 and g1r >= 0)
        ):
            x = xl
            return c1 * (x - D_GRID) + c2 * (x * (x - M)) + a3_num * (200 * x * x * x - 300 * M * x * x + 2 * M3)
        x0 = ql + qr
        del_x = qr - ql
        g0 = c1 * (x0 - D_GRID) + c2 * (x0 * (x0 - M)) + a3_num * (200 * x0 * x0 * x0 - 300 * M * x0 * x0 + 2 * M3)
        g10 = d1 + d2 * (x0 + x0 - M) + 3 * a3_num * (x0 * (x0 - M))
        # The derivative with respect to x = M*q is 200*g10.
        t1 = 200 * abs(g10) * del_x
        g2_num = 2 * d2 + 3 * a3_num * (x0 + x0 - M)
        t2 = 100 * g2_num * del_x * del_x if g2_num < 0 else 0
        return g0 - t1 + t2 - 200 * a3_num * del_x * del_x * del_x

    return min_g


def verify_corner(tbl, a1, a2, a3, j_lim, target_l):
    """Exact integer bisection proving L_{B_0}(a1, a2, a3) < target_l on all admissible d in [0, 3]."""
    a1_num = int(a1 * S_BOX)
    a2_num = int(a2 * S_BOX)
    a3_num = int(a3 * S_BOX)
    assert Fraction(a1_num, S_BOX) == a1
    assert Fraction(a2_num, S_BOX) == a2
    assert Fraction(a3_num, S_BOX) == a3

    min_g = make_min_g(a1_num, a2_num, a3_num, j_lim)
    t_ub = tail_exact(a1, a2, a3, j_lim)

    den0 = 200 * S_BOX * M3
    shift_max = 5 * (j_lim - 1)
    den_all = den0 << shift_max
    t_num = (t_ub.numerator * den_all + t_ub.denominator - 1) // t_ub.denominator
    # Strict upper bound: est / den_all < target_l <=> est <= (target_l.num * den_all - 1) // target_l.den
    lim_num = (target_l.numerator * den_all - 1) // target_l.denominator
    assert Fraction(lim_num, den_all) < target_l

    den_j = [den0 << (3 * j) for j in range(j_lim)]
    sh_j = [shift_max - 5 * j for j in range(j_lim)]

    cells = 0
    max_num = 0
    for _, lb0_g, items in tbl:
        # Half-open cells [lo, hi). The d >= 3 estimate includes the right endpoint.
        stack = [(lb0_g, 3 * D_GRID)]
        while stack:
            lo, hi = stack.pop()
            if lo >= hi:
                continue
            est = ((den0 - min_g(lo, hi, 0)) << shift_max) + t_num
            for j, h, off, dlb_g in items:
                if hi <= dlb_g:
                    continue
                qr = h * hi + off
                if qr <= 0:
                    continue
                ql = h * lo + off
                if ql < 0:
                    ql = 0
                w_num = den_j[j] - min_g(ql, qr, j)
                if w_num > 0:
                    est += w_num << sh_j[j]
            if est <= lim_num:
                cells += 1
                if est > max_num:
                    max_num = est
            else:
                assert hi - lo > 1, f"Bisection hit grid limit: est={float(Fraction(est, den_all))}"
                mid = (lo + hi) >> 1
                stack.append((mid, hi))
                stack.append((lo, mid))
    return cells, Fraction(max_num, den_all)


def decimal_bound(x, places, *, upper):
    """Round a rational outwards. Keep the final comparison in Fraction arithmetic."""
    scale = 10 ** places
    n = x.numerator * scale
    d = x.denominator
    m = -((-n) // d) if upper else n // d
    assert (x <= Fraction(m, scale) if upper else x >= Fraction(m, scale))
    whole, part = divmod(abs(m), scale)
    return ("-" if m < 0 else "") + f"{whole}.{part:0{places}d}"


def verify_positivity_constants():
    # Theorem 1, (8a) and (8b). Bound exp(-x) by 1/(1+x+x^2/2).
    def upper(x):
        return 1 / (1 + x + x*x/2)

    rem = Fraction(3, 2)**3 / 600 + Fraction(5, 96)
    q = upper(Fraction(9, 16))
    total = upper(Fraction(1, 2)) + upper(Fraction(3, 4)) + upper(Fraction(9, 8)) / (1 - q)
    assert rem < Fraction(1, 16) and total < 2
    assert Fraction(5, 4) - Fraction(29, 48)*total > Fraction(1, 24)
    print(f"positivity remainder<={rem} series<={total} h>1/24")


def verify_theorem2_certificate():
    """Certify C > 0.44102274 via exact Fraction / integer arithmetic over 6 subintervals of (1, 3/2]."""
    c1 = Fraction(27, 1000)
    c2 = Fraction(21, 200)
    c3 = Fraction(163, 1000)
    intervals = [
        ("I1 (1, 6/5]",         Fraction(1),        Fraction(6, 5),     Fraction(1),      2,  7, Fraction(185, 100)),
        ("I2 [6/5, 7/5]",       Fraction(6, 5),     Fraction(7, 5),     Fraction(1),      4,  8, Fraction(164, 100)),
        ("I3 [7/5, 36/25]",     Fraction(7, 5),     Fraction(36, 25),   Fraction(7, 5),   8,  8, Fraction(160, 100)),
        ("I4 [36/25, 37/25]",   Fraction(36, 25),   Fraction(37, 25),   Fraction(36, 25), 10, 9, Fraction(1568, 1000)),
        ("I5 [37/25, 599/400]", Fraction(37, 25),   Fraction(599, 400), Fraction(36, 25), 10, 9, Fraction(1555, 1000)),
        ("I6 [599/400, 3/2]",   Fraction(599, 400), Fraction(3, 2),     Fraction(36, 25), 10, 10, Fraction(1553399, 1000000)),
    ]

    # Verify exact partition of (1, 3/2] and valid lower endpoints R0 <= R_lo, depth b + J - 1 <= 19
    assert intervals[0][1] == 1 and intervals[-1][2] == Fraction(3, 2)
    for idx in range(len(intervals)):
        _, r_lo, r_hi, r0, b, j_lim, _ = intervals[idx]
        assert r0 <= r_lo < r_hi
        assert b + j_lim - 1 <= 19
        if idx > 0:
            assert intervals[idx - 1][2] == r_lo

    tbl_cache = {}
    total_z_checked = 0
    max_d = Fraction(0)
    print(f"certificate_weights c1={c1} c2={c2} c3={c3} depth_threshold=19")

    for name, r_lo, r_hi, r0, b, j_lim, l_cap in intervals:
        key = (r0, b, j_lim)
        if key not in tbl_cache:
            tbl, z_cnt = build_suffix_table(r0, b, j_lim)
            tbl_cache[key] = tbl
            total_z_checked += z_cnt
        tbl = tbl_cache[key]

        # Outward-rounded rational enclosing box [a1-, a1+] x [a2-, a2+] x [a3-, a3+]
        e1 = rbar_enclosure(1, r_lo, r_hi)
        e2 = rbar_enclosure(2, r_lo, r_hi)
        e3 = rbar_enclosure(3, r_lo, r_hi)
        a1_box = round_out(c1 * e1[0], c1 * e1[1])
        a2_box = round_out(c2 * e2[0], c2 * e2[1])
        a3_box = round_out(c3 * e3[0], c3 * e3[1])

        corners = [
            (x1, x2, x3)
            for x1 in a1_box
            for x2 in a2_box
            for x3 in a3_box
        ]
        tot_cells = 0
        worst_est = Fraction(0)
        worst_d3 = Fraction(-100)
        for pt in corners:
            d3_ub = check_side_conditions(*pt, l_cap)
            if d3_ub > worst_d3:
                worst_d3 = d3_ub
            cells, mest = verify_corner(tbl, *pt, j_lim, l_cap)
            assert mest < l_cap
            tot_cells += cells
            if mest > worst_est:
                worst_est = mest

        _, log_hi_ub = log_bounds(r_hi)
        fac_ub = 2 * log_hi_ub / (1 - Fraction(1) / (r_hi * r_hi))
        d_ub = fac_ub * l_cap
        if d_ub > max_d:
            max_d = d_ub
        c_lb = Fraction(1) / d_ub
        print(
            f"{name:20s} b={b:2d} J={j_lim:2d} res={len(tbl):2d} cells={tot_cells:5d} "
            f"max_est<={decimal_bound(worst_est, 9, upper=True)} cap={decimal_bound(l_cap, 6, upper=True)} "
            f"d3_ub={decimal_bound(worst_d3, 4, upper=True)} C_lb={decimal_bound(c_lb, 9, upper=False)}"
        )

    c_final = Fraction(1) / max_d
    assert max_d < Fraction(2267457, 1000000)
    assert c_final > Fraction(44102274, 100000000)
    print(f"z_crosscheck_candidates={total_z_checked} mismatches=0")
    print(f"certified_exact_bound D_star < {decimal_bound(max_d, 10, upper=True)}"
          f"  =>  C > {decimal_bound(c_final, 10, upper=False)} > 0.44102274")


def diagnostic_pantograph_asymptotics(p0):
    """Diagnostic numerical check of contracting pantograph equation & Psi(-y)/y^gamma (not used in Theorem 2)."""
    fact = [1]
    for k in range(1, len(p0)):
        fact.append(fact[-1] * k)
    b_flt = [float(p0[k]) / fact[k] for k in range(len(p0))]

    def psi_taylor(z):
        v = 0.0
        for coeff in reversed(b_flt):
            v = v * z + coeff
        return v

    def psi_neg(y):
        if y <= 6.0:
            return psi_taylor(-y)
        val = (4.0 / 3.0) * psi_neg((2.0 / 3.0) * y)
        for l in range(2, 45):
            w = (2.0 ** (1 - l)) * y
            ex = -(2.0 / 3.0) * (1.0 - 2.0 ** (1 - l)) * y
            if ex < -700.0:
                continue
            term = (4.0 ** (1 - l)) * math.exp(ex) * psi_neg(w)
            val -= term
            if abs(term) < 1e-16 * abs(val):
                break
        return val

    max_diff = 0.0
    for y in (1.0, 2.0, 4.0, 6.0):
        lhs = psi_taylor(-y)
        rhs = (4.0 / 3.0) * psi_taylor(-(2.0 / 3.0) * y) - sum(
            (4.0 ** (1 - l)) * math.exp(-(2.0 / 3.0) * (1.0 - 2.0 ** (1 - l)) * y) * psi_taylor(-(2.0 ** (1 - l)) * y)
            for l in range(2, 45)
        )
        max_diff = max(max_diff, abs(lhs - rhs))
    assert max_diff < 1e-14

    gamma = math.log(4.0 / 3.0) / math.log(3.0 / 2.0)
    r1000 = psi_neg(1000.0) / (1000.0 ** gamma)
    r1500 = psi_neg(1500.0) / (1500.0 ** gamma)
    print(f"diagnostic_pantograph max_diff={max_diff:.2e} gamma={gamma:.10f} Pi(1000)={r1000:.10f} Pi(1500)={r1500:.10f}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so all assertions execute.")
    p0_seq = verify_theorem1_algebra()
    verify_positivity_constants()
    verify_zero_false_rejections_depth7()
    verify_theorem2_certificate()
    diagnostic_pantograph_asymptotics(p0_seq)
    print("PASS")
