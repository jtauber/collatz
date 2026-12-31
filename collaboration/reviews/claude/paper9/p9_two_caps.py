"""Independent finite checks of Paper 9, Section 8 (Claude, Paper 9 review).
Shares no code with the supplement.

1. Forward first exits at cap Y: e_Y, the short part a_Y (at most
   n = floor(log_3 Y) odd steps, each cap with its own n) and the eligible part
   d_Y.  Worked example: E_11, E_22, Delta_2(11).
2. The same 507 pairs (Y, m) as the supplement.  For each: Delta_m(Y) by ranks
   and by the level-count integral (25); the short-list bound
   ||a_{mY} - P_m a_Y|| <= r_Y + r_{mY} implied by (26); the finite comparison
   (27); and the finite overlap bound behind (29).
3. beta_k from the formula sum_{s<=floor(k log2 3)} C(s-1,k-1) 2^-s and the
   bound beta_k <= 3^(-delta k).
4. (26) itself at several caps: F^(n) is computed residue by residue modulo 3^n
   from the upper envelope max_w min(c_w, G_w/t), and the exact L1 distance
   ||F_Y - F^(n)|| (piecewise alpha + beta/t, logs in floating point at the end)
   is compared with (2/Y) sum_k 3^k beta_k.  Also integral F^(n) = B_n, and the
   pointwise per-word bound at every breakpoint.
"""
from fractions import Fraction as F
from math import comb, log, log2
from itertools import zip_longest
import time

KAPPA = log2(3)


def depth_of(Y):
    n = 0
    while 3 ** (n + 1) <= Y:
        n += 1
    return n


def eligible(x):
    L = x.bit_length() - 1             # floor(log2 x)
    v, odd = x, 0
    for j in range(1, L + 1):
        if v % 2:
            v, odd = (3 * v + 1) // 2, odd + 1
        else:
            v //= 2
        if not 3 ** odd > 2 ** j:
            return False
    return True


_elig = {}


def is_eligible(x):
    if x not in _elig:
        _elig[x] = eligible(x)
    return _elig[x]


def exits(Y):
    """Return dicts e, a, d : exit y -> weight (Fractions)."""
    n = depth_of(Y)
    e, a, d = {}, {}, {}
    for x in range(1, Y + 1, 2):
        v, k, s, seen = x, 0, 0, set()
        while v <= Y and v not in seen:
            seen.add(v)
            w = 3 * v + 1
            t = (w & -w).bit_length() - 1
            v, k, s = w >> t, k + 1, s + t
        if v <= Y:
            continue
        wt = F(3 ** k, (1 << s) * v)
        e[v] = max(e.get(v, 0), wt)
        if k <= n:
            a[v] = max(a.get(v, 0), wt)
        if is_eligible(x):
            d[v] = max(d.get(v, 0), wt)
    return e, a, d


def sorted_desc(dct):
    return sorted(dct.values(), reverse=True)


def split(lst, m):
    return [x / m for x in lst for _ in range(m)]


def l1(u, v):
    return sum((abs(x - y) for x, y in zip_longest(u, v, fillvalue=F(0))), F(0))


def l1_levels(u, v):
    """integral over t of |N_u(t) - N_v(t)| using level counts only."""
    pts = sorted(set(u) | set(v) | {F(0)}, reverse=True)
    tot = F(0)
    for hi, lo in zip(pts, pts[1:]):
        # on (lo, hi): N(t) = number of entries >= hi
        nu = sum(1 for x in u if x >= hi)
        nv = sum(1 for x in v if x >= hi)
        tot += abs(nu - nv) * (hi - lo)
    return tot


def beta(k):
    return sum((F(comb(s - 1, k - 1), 1 << s) for s in range(k, int(KAPPA * k) + 1)), F(0))


def r_of(Y):
    n = depth_of(Y)
    return F(2, Y) * sum((3 ** k * beta(k) for k in range(1, n + 1)), F(0)) + beta(n) / 4


_cache = {}


def lists(Y):
    if Y not in _cache:
        e, a, d = exits(Y)
        omega = sum((min(a[y], d[y]) for y in a if y in d), F(0))
        assert sum(e.values()) == sum(a.values()) + sum(d.values()) - omega
        assert all(e[y] == max(a.get(y, 0), d.get(y, 0)) for y in e)      # (20)
        _cache[Y] = (sorted_desc(e), sorted_desc(a), sorted_desc(d), omega, r_of(Y))
    return _cache[Y]


def pair(Y, m, slow=False):
    E, A, Dl, om, r = lists(Y)
    E2, A2, D2, om2, r2 = lists(m * Y)
    delta = l1(E2, split(E, m))
    if slow:
        assert delta == l1_levels(E2, split(E, m))
    bulk = l1(A2, split(A, m))
    assert bulk <= r + r2, (Y, m)
    elig = l1(D2, split(Dl, m))
    eps = r + om + r2 + om2
    assert abs(delta - elig) <= eps, (Y, m)                                   # (27)
    common = sum((min(F(1, x), F(1, m)) for x in range(1, m * Y + 1, 2) if is_eligible(x)), F(0))
    gap = sum(Dl) + sum(D2) - elig
    assert 0 <= gap <= 2 * common, (Y, m)                                     # behind (29)
    return delta, bulk, r + r2, abs(delta - elig), eps


# ---------- the Haar profile F^(n) by residues ----------

def eligible_words(n):
    """Inverse words of depth <= n with every prefix gain > 1: (k, residue mod 3^k, c, G)."""
    out = []

    def rec(k, s, num, cmin, G):
        # num/2^s = b_k
        if k:
            mod = 3 ** k
            out.append((k, num * pow(2, -s, mod) % mod, cmin, G))
        if k == n:
            return
        l = 1
        while True:
            G2 = G * 3 / (1 << l)
            if not G2 > 1:
                break
            rec(k + 1, s + l, num * (1 << l) + 3 ** k, min(cmin, G2), G2)
            l += 1
    rec(0, 0, 0, F(10), F(1))
    return out


def haar_profile(n):
    """Return (breakpoints, alpha, beta) with F^(n)(t) = alpha_j + beta_j / t on
    (bp[j], bp[j+1]) and the last piece zero, plus the list of words."""
    ws = eligible_words(n)
    mod = 3 ** n
    groups = {}
    for z in range(mod):
        key = tuple(idx for idx, (k, r, c, G) in enumerate(ws) if z % 3 ** k == r)
        if key:
            groups[key] = groups.get(key, 0) + 1
    events = {}

    def add(t, da, db):
        a0, b0 = events.get(t, (F(0), F(0)))
        events[t] = (a0 + da, b0 + db)
    for key, cnt in groups.items():
        W = [(ws[i][2], ws[i][3]) for i in key]
        bps = sorted({G / c for c, _ in W for _, G in W} | {G for _, G in W})
        prev = F(0)
        pieces = []
        for t1 in bps + [None]:
            lo = prev
            hi = t1
            mid = (lo + hi) / 2 if hi is not None else lo + 1
            best = max(W, key=lambda cg: min(cg[0], cg[1] / mid))
            c, G = best
            if c <= G / mid:                # constant branch
                val = (c - 1, F(0))
            else:
                val = (F(-1), G)            # G/t - 1
            if (val[0] + val[1] / mid) <= 0:
                val = (F(0), F(0))
            pieces.append((lo, hi, val))
            if hi is None:
                break
            prev = hi
        for lo, hi, (al, be) in pieces:
            add(lo, cnt * al, cnt * be)
            if hi is not None:
                add(hi, -cnt * al, -cnt * be)
    bp = sorted(events)
    alpha, beta_, A, Bv = [], [], F(0), F(0)
    scale = F(1, 2 * mod)
    for t in bp:
        da, db = events[t]
        A += da
        Bv += db
        alpha.append(A * scale)
        beta_.append(Bv * scale)
    return bp, alpha, beta_, ws


def integral_abs(bp, alpha, beta_, steps):
    """integral over (0, inf) of |S(t) - (alpha + beta/t)| where S is a
    right-continuous step function given as sorted list of (t, value) changes."""
    pts = sorted(set(bp) | {t for t, _ in steps} | {F(0)})
    from bisect import bisect_right
    tot = 0.0
    sp = [t for t, _ in steps]
    for lo, hi in zip(pts, pts[1:]):
        j = bisect_right(bp, lo) - 1
        al, be = (alpha[j], beta_[j]) if j >= 0 else (F(0), F(0))
        k = bisect_right(sp, lo) - 1
        S = steps[k][1] if k >= 0 else steps[0][1]
        a0 = al - S
        # integrate |a0 + be/t| on (lo, hi), lo may be 0 only when be == 0
        if lo == 0:
            assert be == 0
            tot += abs(float(a0)) * float(hi)
            continue
        roots = []
        if a0 != 0:
            t0 = -be / a0
            if lo < t0 < hi:
                roots.append(t0)
        cuts = [lo] + roots + [hi]
        for u, v in zip(cuts, cuts[1:]):
            val = float(a0) * float(v - u) + float(be) * log(float(v) / float(u))
            tot += abs(val)
    return tot


def check_profile(Y):
    n = depth_of(Y)
    bp, alpha, beta_, ws = haar_profile(n)
    _, a, _ = exits(Y)
    # F_Y(t) = #{y : Y a_Y(y) > t}/Y : step function, value on [t_j, t_{j+1})
    scores = sorted(Y * w for w in a.values())
    levels = sorted(set(scores))
    steps = [(F(0), F(len(scores), Y))]
    for t in levels:
        steps.append((t, F(sum(1 for x in scores if x > t), Y)))
    dist = integral_abs(bp, alpha, beta_, steps)
    bound = F(2, Y) * sum((3 ** k * beta(k) for k in range(1, n + 1)), F(0))
    # integral of F^(n) = B_n
    Bn = 0.0
    for j in range(len(bp) - 1):
        lo, hi = bp[j], bp[j + 1]
        if lo == 0:
            Bn += float(alpha[j]) * float(hi)
        else:
            Bn += float(alpha[j]) * float(hi - lo) + float(beta_[j]) * log(float(hi) / float(lo))
    assert alpha[-1] == 0 and beta_[-1] == 0
    # pointwise per-word bound at all breakpoints and score levels, and just after them
    from bisect import bisect_right
    gw = sorted(((G, (1 + F(1, 2 ** k)) / Y) for (k, r, c, G) in all_words_gain_gt1(n)))
    gs = [g for g, _ in gw]
    suffix = [F(0)] * (len(gw) + 1)
    for i in range(len(gw) - 1, -1, -1):
        suffix[i] = suffix[i + 1] + gw[i][1]
    worst = 0.0
    tests = sorted(set(bp) | set(levels))
    tests = tests + [(u + v) / 2 for u, v in zip(tests, tests[1:])]
    for t in tests:
        if t == 0:
            continue
        j = bisect_right(bp, t) - 1
        Fn = alpha[j] + beta_[j] / t
        FY = F(len(scores) - bisect_right(scores, t), Y)
        allowed = suffix[bisect_right(gs, t)]          # words with G > t
        assert abs(FY - Fn) <= allowed, (Y, t)
        if allowed:
            worst = max(worst, float(abs(FY - Fn) / allowed))
    return n, len(ws), dist, float(bound), Bn, worst


_wcache = {}


def all_words_gain_gt1(n):
    """All inverse words of depth <= n with final gain > 1 (any intermediate gains)."""
    if n in _wcache:
        return _wcache[n]
    out = []

    def rec(k, s):
        if k:
            if 3 ** k > 2 ** s:
                out.append((k, None, None, F(3 ** k, 1 << s)))
        if k == n:
            return
        l = 1
        while s + l < KAPPA * n + 1:
            rec(k + 1, s + l)
            l += 1
    rec(0, 0)
    _wcache[n] = out
    return out


def main():
    t0 = time.time()
    out = []
    # 1. worked example
    e11, _, _ = exits(11)
    e22, _, _ = exits(22)
    assert sorted_desc(e11) == [F(9, 68)] and e11 == {17: F(9, 68)}
    assert sorted_desc(e22) == [F(3, 46), F(3, 58)]
    d11 = l1(sorted_desc(e22), split(sorted_desc(e11), 2))
    assert d11 == F(699, 45356) == l1_levels(sorted_desc(e22), split(sorted_desc(e11), 2))
    out.append(f"E_11 = {sorted_desc(e11)}, E_22 = {sorted_desc(e22)}, Delta_2(11) = {d11}")
    # 3. beta_k
    for k in range(1, 41):
        bk = beta(k)
        # binomial-tail form as a cross-check
        N = int(KAPPA * k)
        assert bk == F(sum(comb(N, j) for j in range(k, N + 1)), 2 ** N)
        assert log(float(bk)) <= -(1 - 0.9499555) * k * log(3) + 1e-9
    out.append("beta_k: two formulas agree and beta_k <= 3^(-delta k) for k = 1..40")
    # 2. pairs
    pairs = {(Y, m) for Y in range(3, 161) for m in (2, 3, 7)}
    pairs |= {(Y, Y) for Y in list(range(3, 33)) + [40, 64, 81, 100, 128]}
    worst_bulk = worst_27 = 0.0
    for Y, m in sorted(pairs):
        delta, bulk, rr, dev, eps = pair(Y, m, slow=(Y <= 40))
        worst_bulk = max(worst_bulk, float(bulk / rr))
        if eps:
            worst_27 = max(worst_27, float(dev / eps))
    out.append(f"pairs checked: {len(pairs)} ({sum(Y == m for Y, m in pairs)} with m = Y); "
               f"max bulk/(r_Y+r_mY) = {worst_bulk:.4f}; max |Delta - eligible|/(eps_Y+eps_mY) = {worst_27:.4f}")
    # sample values
    for Y, m in [(11, 2), (100, 2), (160, 2), (160, 7), (128, 128)]:
        E, A, Dl, om, r = lists(Y)
        E2, A2, D2, om2, r2 = lists(m * Y)
        dl = l1(E2, split(E, m))
        out.append(f"  Y={Y} m={m}: Delta={float(dl):.6f}, D_Y+D_mY={float(sum(Dl) + sum(D2)):.6f}, "
                   f"eps_Y+eps_mY={float(r + om + r2 + om2):.6f}")
    # 4. (26) at several caps
    for Y in (9, 26, 27, 80, 81, 100, 242, 243, 500, 728, 729, 1000, 2186, 2187):
        n, nw, dist, bound, Bn, worst = check_profile(Y)
        assert dist <= bound
        out.append(f"cap {Y}: n={n}, eligible words {nw}, ||F_Y - F^(n)||_1 = {dist:.6f} <= "
                   f"(2/Y) sum 3^k beta_k = {bound:.6f}; integral F^(n) = B_n = {Bn:.12f}; "
                   f"worst pointwise ratio {worst:.3f}")
    out.append(f"elapsed {time.time() - t0:.0f} s")
    out.append("PASS")
    print("\n".join(out))


if __name__ == "__main__":
    main()
