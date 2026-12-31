"""Exact total variation between the two last-bit prefix laws (review of prefix.md).

Written for the review; shares no code with prefix.py or check.py.

A word b_1..b_n is positive if 3^(ones in b_1..b_i) > 2^i for every i >= 1.
At a tied date n (2^(n+1) < 3^k < 2^(n+3)/3, k least with 3^k > 2^n) take the
positive words of weight k.  pi_b^j is the law of the first j bits given last
bit b.  Everything below is exact integer arithmetic; floats appear only when a
finished rational is printed.

For each tie we compute, for every 1 <= j < n:
  TV_j    = ||pi_0^j - pi_1^j||_TV  (over prefixes, via counts per weight; the
            per-weight reduction is checked separately in literal.py),
  R_j     = TV_j * n(n-j)/j, the quantity that (1) says is bounded above and below,
  P_j     = TV(L x H, H x L) = sum_{a<b} [x1(a)x0(b) - x0(a)x1(b)] / (N0 N1),
  and the sign pattern of pi_0 - pi_1 across the weight a.
"""
import sys
from fractions import Fraction
from math import log2, log, exp


def least_count(i):
    """Smallest a with 3^a > 2^i (a = 0 for i = 0)."""
    if i == 0:
        return 0
    a, p, q = 0, 1, 1 << i
    while p <= q:
        a += 1
        p *= 3
    return a


def is_tie(n):
    k = least_count(n)
    return 2 ** (n + 1) < 3 ** k and 3 ** (k + 1) < 2 ** (n + 3)


def forward_rows(n, c):
    """Yield (i, lo, row) with row[a-lo] = #positive length-i words of weight a."""
    lo, row = 0, [1]
    yield 0, lo, row
    for i in range(1, n + 1):
        nlo = c[i]
        new = []
        for a in range(nlo, i + 1):
            s = 0
            if lo <= a <= lo + len(row) - 1:
                s += row[a - lo]
            if lo <= a - 1 <= lo + len(row) - 1:
                s += row[a - 1 - lo]
            new.append(s)
        lo, row = nlo, new
        yield i, lo, row


def backward_tables(n, k, c):
    """G[b][i] = (lo, row): completions from (i, a) to a positive weight-k word
    of length n whose last bit is b.  Only reachable a are stored."""
    G = [dict(), dict()]
    for b in (0, 1):
        # time n-1: need a + b = k, and time-n validity 3^k > 2^n holds by choice of k
        a = k - b
        G[b][n - 1] = (a, [1]) if a >= c[n - 1] else (a, [0])
        for i in range(n - 2, -1, -1):
            nlo, nrow = G[b][i + 1]
            lo = max(c[i], nlo - 1)
            hi = min(i, nlo + len(nrow) - 1)
            row = []
            for a in range(lo, hi + 1):
                s = 0
                for e in (0, 1):
                    t = a + e
                    if nlo <= t <= nlo + len(nrow) - 1 and t >= c[i + 1]:
                        s += nrow[t - nlo]
                row.append(s)
            G[b][i] = (lo, row)
    return G


def analyse(n):
    k = least_count(n)
    c = [least_count(i) for i in range(n + 1)]
    G = backward_tables(n, k, c)
    out = {}
    Nb = None
    for i, flo, frow in forward_rows(n, c):
        if i >= n:
            break
        x = [dict(), dict()]
        for b in (0, 1):
            glo, grow = G[b][i]
            for a in range(glo, glo + len(grow)):
                if flo <= a < flo + len(frow):
                    v = frow[a - flo] * grow[a - glo]
                    if v:
                        x[b][a] = v
        N = (sum(x[0].values()), sum(x[1].values()))
        if Nb is None:
            Nb = N
        assert N == Nb, "population changes with j"
        if i == 0:
            continue
        N0, N1 = Nb
        support = sorted(set(x[0]) | set(x[1]))
        diffs = [x[0].get(a, 0) * N1 - x[1].get(a, 0) * N0 for a in support]
        tv = Fraction(sum(abs(d) for d in diffs), 2 * N0 * N1)
        signs = [d > 0 for d in diffs if d]
        single = signs == sorted(signs)          # all negatives before positives
        # product-law distance by running sums
        s0 = s1 = 0
        num = 0
        for a in support:
            x0, x1 = x[0].get(a, 0), x[1].get(a, 0)
            num += x0 * s1 - x1 * s0
            s0 += x0
            s1 += x1
        prod = Fraction(num, N0 * N1)
        out[i] = (tv, prod, single)
    return k, Nb, out


def heights(n, k):
    g = log2(3)
    return g * (k - 1) - (n - 1), g * k - (n - 1)


def main(limit, extra):
    ties = [n for n in range(5, limit + 1) if is_tie(n)] + extra
    print("n k x | TV_3 | minR (j) | maxR (j) | R at j=n-1,n-2,n-3 | min,max P/TV"
          " | m^1.5 A_m(x), m^1.5 A_m(x+g) | Z t^5/j over j<=t | Z j^3 (1+t) over j>t"
          " | min,max of TV(LxH,HxL) n(n-j)/j")
    worst_lo, worst_hi = (9, None), (0, None)
    late_lo, late_hi = 9.0, 0.0
    plo, phi = 9.0, 0.0
    summary = []
    for n in ties:
        assert is_tie(n)
        k, (N0, N1), res = analyse(n)
        for j in (1, 2):
            assert res[j][0] == 0, (n, j)
        assert res[n - 1][0] == 1 and res[n - 1][1] == 1, n
        R = {j: float(res[j][0] * n * (n - j) / j) for j in range(3, n)}
        assert all(res[j][0] > 0 for j in range(3, n))
        ratio = [float(res[j][1] / res[j][0]) for j in range(3, n)]
        assert all(1 <= r <= 2 for r in ratio)
        assert all(res[j][2] for j in range(1, n))
        jl = min(R, key=R.get)
        jh = max(R, key=R.get)
        if R[jl] < worst_lo[0]:
            worst_lo = (R[jl], (n, jl))
        if R[jh] > worst_hi[0]:
            worst_hi = (R[jh], (n, jh))
        if n >= 100:
            late_lo, late_hi = min(late_lo, R[jl]), max(late_hi, R[jh])
        x, _ = heights(n, k)
        tail = " ".join("%.5f" % R[j] for j in (n - 1, n - 2, n - 3) if j >= 3)
        # bridge masses: A_m(x) = N1 p^(k-1) q^(m-k+1), A_m(x+g) = N0 p^k q^(m-k)
        m = n - 1
        p = 1 / log2(3)
        lp, lq = log(p), log(1 - p)
        A1 = exp(log(N1) + (k - 1) * lp + (m - k + 1) * lq)
        A0 = exp(log(N0) + k * lp + (m - k) * lq)
        zl, zh = [], []
        for j in range(3, n):
            t = m - j
            Z = float(res[j][1]) * A0 * A1
            if j <= t:
                zl.append(Z * t ** 5 / j)
            else:
                zh.append(Z * j ** 3 * (1 + t))
        zs = lambda v: "%.4f %.4f" % (min(v), max(v)) if v else "-"
        Rp = [float(res[j][1] * n * (n - j) / j) for j in range(3, n)]
        if n >= 100:
            plo, phi = min(plo, min(Rp)), max(phi, max(Rp))
        print("%d %d %.5f | %.10g | %.8f (%d) | %.8f (%d) | %s | %.5f %.5f | %.4f %.4f | %s | %s | %s" % (
            n, k, x, float(res[3][0]), R[jl], jl, R[jh], jh, tail, min(ratio), max(ratio),
            m ** 1.5 * A1, m ** 1.5 * A0, zs(zl), zs(zh), zs(Rp)))
        summary.append((n, res))
    print()
    print("overall min R = %.8f at (n,j) = %s" % worst_lo)
    print("overall max R = %.8f at (n,j) = %s" % worst_hi)
    print("over ties n >= 100: R in [%.8f, %.8f]" % (late_lo, late_hi))
    print("over ties n >= 100: product-law TV * n(n-j)/j (= Pr(R>L) nL/j in meeting.md) in [%.5f, %.5f]" % (plo, phi))
    return summary


if __name__ == "__main__":
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    extra = [int(v) for v in sys.argv[2:]]
    main(limit, extra)
    print("PASS")
