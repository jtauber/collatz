"""Independent checks for first-drop/onebit/population.md (Claude review).

Shares no code with population.py or check.py.  Every sign decision is exact:
a real height u + v*gamma (gamma = log2 3) is compared with zero by comparing
integer powers of 2 and 3.  mpmath is used only for the analytic constant
T^7 U(beta+), once at 60 digits and once in rigorous interval arithmetic.

Run:  nice -n 10 uv run --offline --with mpmath python -B pop_check.py
"""
from fractions import Fraction as Fr
from functools import lru_cache
from itertools import combinations
import math
import sys

import mpmath as mp

sys.setrecursionlimit(100000)
mp.mp.dps = 60
GAM = mp.log(3) / mp.log(2)
BET = GAM - 1
INF = None          # stands for +infinity in ratio arithmetic


def need(ok, msg):
    if not ok:
        raise SystemExit("FAIL: " + str(msg))


# ---------- exact real heights z = u + v*gamma ----------
def pos(u, v):
    """u + v*gamma > 0, decided exactly."""
    if u >= 0 and v >= 0:
        return u > 0 or v > 0
    if u <= 0 and v <= 0:
        return False
    if v > 0:                       # u < 0
        return 3**v > 2**(-u)
    return 2**u > 3**(-v)           # v < 0 < u


def nonneg(u, v):
    return (u == 0 and v == 0) or pos(u, v)


def val(u, v):
    return u + v * GAM


# ---------- f_s on real heights, straight from its definition ----------
@lru_cache(maxsize=None)
def f(s, u, v):
    if s == 0:                      # indicator of [0, gamma)
        return 1 if nonneg(u, v) and not nonneg(u, v - 1) else 0
    if not pos(u, v):
        return 0
    # z - beta = (u+1) + (v-1) gamma ;  z + 1 = (u+1) + v gamma
    return f(s - 1, u + 1, v - 1) + f(s - 1, u + 1, v)


def r(s, u, v):
    """r_s(z) with the note's conventions; INF is +infinity."""
    if not pos(u, v):
        if s == 0 and u == 0 and v == 0:
            return Fr(0)
        return INF
    d = f(s, u, v)
    if d == 0:
        return Fr(0)
    return Fr(f(s, u, v + 1), d)


def T_at(rs, u, v):
    """(T r)(z) for z = u + v gamma, given the function rs(u, v)."""
    if not pos(u, v):
        return INF
    right = rs(u + 1, v)            # r(z+1), finite for z > 0
    left = rs(u + 1, v - 1)         # r(z-beta)
    need(right is not INF, "right input infinite")
    if left is INF:
        return 1 + right
    if left == 0:
        return Fr(0)
    return (1 + right) / (1 + 1 / left)


def le(a, b):
    if b is INF:
        return True
    if a is INF:
        return False
    return a <= b


# ---------- independent forward populations ----------
def populations_upto(N):
    """rows[t][a] = number of positive words of length t, weight a."""
    rows = [{0: 1}]
    for t in range(1, N + 1):
        new = {}
        for a, c in rows[-1].items():
            for b in (0, 1):
                if 3**(a + b) > 2**t:
                    new[a + b] = new.get(a + b, 0) + c
        rows.append(new)
    return rows


def brute(m, a):
    """Count positive words of length m and weight a by listing them."""
    count = 0
    for ones in combinations(range(m), a):
        s, ok, j = 0, True, 0
        for t in range(1, m + 1):
            if j < a and ones[j] == t - 1:
                s += 1
                j += 1
            if 3**s <= 2**t:
                ok = False
                break
        count += ok
    return count


def part_a():
    print("== A. f_s on real heights, r_{s+1} = T r_s, monotonicity, support")
    rows = populations_upto(40)
    for m in range(1, 19):
        for a, c in rows[m].items():
            need(brute(m, a) == c, ("brute", m, a))
    print("forward populations agree with brute-force listing for lengths 1..18")
    lat = 0
    for s in range(0, 41):
        for a in range(0, s + 2):
            if pos(-s, a):
                need(f(s, -s, a) == rows[s].get(a, 0), ("lattice", s, a))
                lat += 1
    print("f_s(gamma a - s) = P_{s,a} at", lat, "lattice points, s <= 40")

    grid = [(u, v) for u in range(-14, 15) for v in range(-9, 10)
            if 0 < val(u, v) < 9]
    grid.sort(key=lambda p: val(*p))
    S = 34
    n_rec = n_mono_x = n_mono_s = n_sup = 0
    for s in range(0, S):
        rs = lambda u, v, s=s: r(s, u, v)
        prev = None
        for (u, v) in grid:
            got = r(s + 1, u, v)
            want = T_at(rs, u, v)
            need(got == want, ("recursion", s, u, v, got, want))
            n_rec += 1
            cur = r(s, u, v)
            need(le(cur, got), ("time monotone", s, u, v))
            n_mono_s += 1
            if prev is not None:
                need(le(cur, prev), ("height monotone", s, u, v))
                n_mono_x += 1
            prev = cur
            if s >= 1:
                inside = pos(u, v) and pos(-s - u, s + 1 - v)  # z < gamma + s beta
                need((f(s, u, v) > 0) == inside, ("support", s, u, v))
                n_sup += 1
    # the special points named in the note: z = beta at step one, z <= 0
    need(r(1, -1, 1) == 0 and r(0, 0, 0) == 0 and r(1, 0, 0) is INF, "edges")
    print("grid of", len(grid), "heights in (0,9), s = 0..%d:" % (S - 1))
    print("  r_{s+1} = T r_s exactly at", n_rec, "points (edge conventions included)")
    print("  r_s nonincreasing in height:", n_mono_x, "comparisons")
    print("  r_s <= r_{s+1}:", n_mono_s, "comparisons")
    print("  support of f_s is (0, gamma + s beta):", n_sup, "points")


def part_b():
    print("== B. Lower constant r_72(beta)")
    num, den = f(72, -1, 2), f(72, -1, 1)      # beta + gamma, beta
    print("f_72(beta+gamma) =", num)
    print("f_72(beta)       =", den)
    need(num == 4874117706936357804 and den == 2434594720656057469, "note's fraction")
    need(1000 * num > 2002 * den, "> 2.002")
    print("ratio =", mp.nstr(mp.mpf(num) / den, 12), "> 2.002 (exact integer test)")
    first = None
    last = Fr(0)
    for s in range(1, 121):
        q = r(s, -1, 1)
        need(q >= last, ("r_s(beta) nondecreasing", s))
        last = q
        if first is None and 1000 * q.numerator > 2002 * q.denominator:
            first = s
    print("r_s(beta) nondecreasing for s = 1..120; first s with r_s(beta) > 2.002:", first)
    print("r_120(beta) =", mp.nstr(mp.mpf(last.numerator) / last.denominator, 12))


# ---------- the upper constant ----------
def U_num(z):
    return mp.inf if z <= 0 else BET * (z + GAM) / z


def TjU(j, u, v, eps):
    """(T^j U)(u + v gamma + eps); eps > 0 means a right limit, sign decisions exact."""
    inside = nonneg(u, v) if eps > 0 else pos(u, v)
    if not inside:                  # z + eps <= 0
        return mp.inf
    if j == 0:
        return U_num(val(u, v) + eps)
    right = TjU(j - 1, u + 1, v, eps)
    left = TjU(j - 1, u + 1, v - 1, eps)
    return (1 + right) / (1 + 1 / left)


def g_plus(s, u, v, ctx):
    """Right limit g_s(z+) of the linear recurrence started at g_0(z)=z beta^(z/gamma)."""
    if not nonneg(u, v):
        return ctx.mpf(0)
    if s == 0:
        z = u + v * ctx.gam
        return z * ctx.bet ** (z / ctx.gam)
    return g_plus(s - 1, u + 1, v - 1, ctx) + g_plus(s - 1, u + 1, v, ctx)


def paths_plus(s, u, v):
    """Pascal lists of the right-limit backward paths, indexed by # of -beta moves."""
    out = {}

    def go(h, uu, vv, i):
        if not nonneg(uu, vv):
            return
        if h == s:
            out[i] = out.get(i, 0) + 1
            return
        go(h + 1, uu + 1, vv - 1, i + 1)
        go(h + 1, uu + 1, vv, i)
    go(0, u, v, 0)
    return [out.get(i, 0) for i in range(max(out) + 1)]


class Ctx:
    pass


def part_c():
    print("== C. Upper constant (T^7 U)(beta+)")
    # U is a fixed point above beta and a supersolution below
    for zz in [mp.mpf(k) / 37 for k in range(1, 200)]:
        tu = (1 + U_num(zz + 1)) / (1 + (0 if zz - BET <= 0 else 1 / U_num(zz - BET)))
        if zz > BET:
            need(abs(tu - U_num(zz)) < mp.mpf(10)**-50, "TU=U")
        else:
            need(tu <= U_num(zz), "TU<=U")
    print("TU = U above beta and TU <= U below, at 199 sample heights (60 digits)")
    A1 = paths_plus(7, -1, 2)
    A0 = paths_plus(7, -1, 1)
    print("right-limit path lists A0 =", A0, " A1 =", A1)
    need(A0 == [1, 7, 20, 28, 19] and A1 == [1, 7, 21, 35, 34, 18], "lists")
    c = Ctx()
    c.gam, c.bet, c.mpf = GAM, BET, mp.mpf
    closed = g_plus(7, -1, 2, c) / g_plus(7, -1, 1, c)
    sums = BET * sum(a * BET**(-i) * (7 + BET + (1 - i) * GAM) for i, a in enumerate(A1)) / \
        sum(a * BET**(-i) * (7 + BET - i * GAM) for i, a in enumerate(A0))
    need(abs(closed - sums) < mp.mpf(10)**-50, "note's displayed formula")
    print("closed form            =", mp.nstr(closed, 20))
    prev = None
    for e in (20, 30, 40, 50):
        direct = TjU(7, -1, 1, mp.mpf(10)**-e)
        print("direct T^7U(beta+1e-%d) =" % e, mp.nstr(direct, 20))
        if prev is not None:
            need(direct >= prev, "nonincreasing in height")
        prev = direct
    need(abs(prev - closed) < mp.mpf(10)**-40, "direct operator matches closed form")
    # rigorous enclosure in interval arithmetic
    iv = mp.iv
    iv.dps = 60
    ci = Ctx()
    ci.gam = iv.log(3) / iv.log(2)
    ci.bet = ci.gam - 1
    ci.mpf = iv.mpf
    enc = g_plus(7, -1, 2, ci) / g_plus(7, -1, 1, ci)
    print("interval enclosure     =", iv.nstr(enc, 25), " width < 1e-50:",
          bool(enc.delta < mp.mpf(10)**-50))
    need(enc.b < mp.mpf("1.49417") and enc.b < mp.mpf("1.495"), "upper bound")
    print("hence (T^7U)(beta+) < 1.49417 < 1.495 rigorously")
    # the note's rational bounds for beta
    need(3**665 > 2**1054 and 3**971 < 2**1539, "rational bounds")
    need(mp.mpf(389) / 665 < BET < mp.mpf(568) / 971, "rational bounds numeric")
    print("389/665 < beta < 568/971 confirmed (3^665 > 2^1054, 3^971 < 2^1539)")
    # every r_m is below T^7 U at real heights above beta (exact r, numeric bound)
    cnt = 0
    for s in range(0, 60):
        for (u, v) in [(u, v) for u in range(-8, 9) for v in range(-6, 7)
                       if BET < val(u, v) < 4]:
            rv = r(s, u, v)
            bound = TjU(7, u, v, mp.mpf(0))
            need(mp.mpf(rv.numerator) / rv.denominator <= bound + mp.mpf(10)**-40,
                 ("r_m <= T^7U", s, u, v))
            cnt += 1
    print("r_s <= T^7 U at", cnt, "(s, height) pairs with height in (beta, 4), s < 60")
    return closed


def part_d(N):
    print("== D. Exact populations at every tie through", N)
    row, lo = [1], 0        # row[i] = P_{t, lo+i} at time t
    p3lo = 1                # 3**lo
    ties = lower_exc = 0
    exc, upper_bad, window = [], [], []
    count1500 = 0
    best_low = best_up = None
    at67 = None
    for t in range(0, N):
        n = t + 1
        # new barrier at time n: least a with 3^a > 2^n
        lo_n, p3 = lo, p3lo
        while p3 <= 2**n:
            lo_n += 1
            p3 *= 3
        k = lo_n
        if n >= 5 and 2**(n + 1) < 3**k and 3**(k + 1) < 2**(n + 3):
            ties += 1
            if n <= 1500:
                count1500 += 1
            if 68 <= n <= 72:
                window.append(n)
            P0 = row[k - lo] if 0 <= k - lo < len(row) else 0     # last bit zero
            P1 = row[k - 1 - lo] if 0 <= k - 1 - lo < len(row) else 0
            need(P1 > 0 and P0 > 0, ("cells", n))
            lower = 3**(k - 2) < 2**(n - 2)                       # x < beta
            if lower:
                if 1000 * P0 <= 2002 * P1:
                    exc.append(n)
                if n > 67 and (best_low is None or P0 * best_low[2] < best_low[1] * P1):
                    best_low = (n, P0, P1)
                if n == 67:
                    at67 = (P0, P1)
            else:
                if 1000 * P0 >= 1495 * P1:
                    upper_bad.append(n)
                if best_up is None or P0 * best_up[2] > best_up[1] * P1:
                    best_up = (n, P0, P1)
        # advance to time n
        new = []
        for a in range(lo_n, n + 1):
            i = a - lo
            c = (row[i] if 0 <= i < len(row) else 0) + (row[i - 1] if 0 <= i - 1 < len(row) else 0)
            new.append(c)
        row, lo, p3lo = new, lo_n, p3
    print("ties from 5 through", N, ":", ties, "; through 1500:", count1500)
    print("ties with 68 <= n <= 72:", window)
    print("lower-phase ties with ratio <= 2.002:", exc)
    print("upper-phase ties with ratio >= 1.495:", upper_bad)
    print("n = 67 ratio:", at67[0], "/", at67[1], "=",
          mp.nstr(mp.mpf(at67[0]) / at67[1], 12))
    print("smallest lower-phase ratio after 67: n =", best_low[0], "ratio",
          mp.nstr(mp.mpf(best_low[1]) / best_low[2], 12))
    print("largest upper-phase ratio from 5:    n =", best_up[0], "ratio",
          mp.nstr(mp.mpf(best_up[1]) / best_up[2], 12))
    need(count1500 == 392 and window == [70] and exc == [10, 18, 29, 37, 48, 56, 67]
         and not upper_bad, "summary")
    need(at67 == (27396903118547104, 13759389839553008), "n=67 fraction")


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
    part_a()
    part_b()
    part_c()
    part_d(N)
    print("ALL CHECKS PASSED")
