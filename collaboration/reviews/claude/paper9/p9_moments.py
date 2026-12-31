"""Independent recomputation of the second-moment increments E_{k+1}-E_k of
Paper 9, (6), through depth 18, and of both numerical bounds in (1).
Claude, Paper 9 review.  Shares no code with the supplement.

Records: a cylinder y mod 3^k is a record if its best depth-k gain beats every
shorter word.  Stripping the letter next to the endpoint maps a record to a
record at depth k-1, so records are found by pushing each depth-(k-1) record z
forward to y = (3z+1)/2^l mod 3^k.  The increment at depth k is
sum over records of 3^-k (new^2 - old^2), old = gain of the deepest ancestor
record (1 at the root).  Gains are stored as halving counts s (gain 3^k/2^s).

Logarithms: Mercator series -log(1-1/x) = sum 1/(n x^n) with an explicit
geometric tail, so log 2, log(3/2), log(6/5) are enclosed by rationals.
"""
from fractions import Fraction as F
from math import log2

KAPPA = log2(3)


def log_frac(x, terms=60):
    """Rational lo < log(x/(x-1)) < hi for integer x >= 2."""
    lo = sum(F(1, n * x ** n) for n in range(1, terms + 1))
    tail = F(1, (terms + 1) * x ** (terms + 1)) / (1 - F(1, x))
    return lo, lo + tail


LOG2 = log_frac(2, 200)          # log 2
LOG32 = log_frac(3)              # log(3/2)
LOG65 = log_frac(6)              # log(6/5)


def increments(K=18):
    rec = {0: {0: 0}}            # depth -> {residue: s}
    out = []
    for k in range(1, K + 1):
        mod, prev = 3 ** k, 3 ** (k - 1)
        smax = int(KAPPA * k)    # gain 3^k/2^s > 1  <=>  s <= smax
        cand = {}
        for z, sz in rec[k - 1].items():
            base = (3 * z + 1) % mod
            l = 1
            while sz + l <= smax:
                y = base * pow(2, -l, mod) % mod
                s = sz + l
                if y not in cand or s < cand[y]:
                    cand[y] = s
                l += 1
        new = {}
        S = smax
        num = 0
        for y, s in cand.items():
            j = k - 1
            while j >= 1 and (y % 3 ** j) not in rec[j]:
                j -= 1
            sj = rec[j][y % 3 ** j] if j >= 1 else 0
            # new gain 3^k/2^s beats old 3^j/2^sj  <=>  3^(k-j) 2^sj > 2^s
            if 3 ** (k - j) * (1 << sj) > (1 << s):
                new[y] = s
                num += 3 ** (2 * k) * 4 ** (S - s) - 3 ** (2 * j) * 4 ** (S - sj)
        rec[k] = new
        out.append((k, len(new), F(num, 3 ** k * 4 ** S)))
        del cand
    return out


def main():
    rows = increments()
    lo729 = 6 * LOG32[0] - 2 * LOG2[1]          # log(729/256) = 6 log(3/2) - 2 log 2
    for k, n, inc in rows:
        ub = inc * 3 / lo729
        print(k, n, inc, "C upper bound <", f"{float(ub):.9f}")
    k, n, inc = rows[-1]
    upper = inc * 3 / lo729
    assert inc == F(2668348588805515156746385, 13958294159168762755940352)
    assert upper < F(54802, 100000)
    # increments must decrease (they decrease to v log 4 C)
    assert all(a[2] > b[2] for a, b in zip(rows, rows[1:]))
    # Lower bound in (1): D_* from the two table caps.
    l36_hi = 2 * LOG65[1]                       # log(36/25) upper
    l36_lo = 2 * LOG65[0]
    l32_lo, l32_hi = LOG32
    R1 = F(36, 25)
    f1 = 2 * l36_hi / (1 - 1 / R1 ** 2)
    f2 = F(18, 5) * l32_hi
    D = max(F(33, 20) * f1, F(1593, 1000) * f2)
    print("1/(33/20 * f(36/25)) >", f"{float(1 / (F(33, 20) * f1)):.10f}")
    print("1/(1593/1000 * f(3/2)) >", f"{float(1 / (F(1593, 1000) * f2)):.10f}")
    print("C > 1/D_* >", f"{float(1 / D):.10f}")
    assert 1 / D > F(43005, 100000)
    # parameter ranges: s(R) = (R^2-1)/(6 log R)
    s36 = (R1 ** 2 - 1) / (6 * l36_hi)          # lower bound for s(36/25)
    s32 = (F(9, 4) - 1) / (6 * l32_lo)          # upper bound for s(3/2)
    print("s(36/25) >", f"{float(s36):.6f}", "> 49/100:", s36 > F(49, 100))
    print("s(3/2)  <", f"{float(s32):.6f}", "< 103/200:", s32 < F(103, 200))
    assert s36 > F(49, 100) and s32 < F(103, 200)
    # monotonicity of s(R) and f(R) = 2 log R/(1-R^-2) on a grid (analytic in the text)
    import math
    grid = [1 + i / 1000 for i in range(1, 501)]
    sv = [(r * r - 1) / (6 * math.log(r)) for r in grid]
    fv = [2 * math.log(r) / (1 - r ** -2) for r in grid]
    assert all(a < b for a, b in zip(sv, sv[1:])) and all(a < b for a, b in zip(fv, fv[1:]))
    print("s(R), f(R) increasing on (1, 3/2] grid: True")
    print("PASS")


if __name__ == "__main__":
    main()
