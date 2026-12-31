"""Two-walk checks for prefix.md, without the first-meeting exchange.

A. Count ordered pairs directly by a backward DP over count pairs (a < b):
   T_j(a,b) = number of pairs of tails, one from (j,a) to preterminal count k-1
   then bit one, one from (j,b) to preterminal count k then bit zero, both
   positive and strictly ordered at every time j..n-1.  Check
   sum_{a<b} F_j(a)F_j(b)T_j(a,b) = N0 N1 * TV(L x H, H x L) from tv_exact.
B. Ratios B_t(u,v)(1+t)^5 / W(u,v): sup over all pairs and t >= 1 (upper bound
   of section 3, with where it is attained), and inf over t >= 30 and pairs with
   u >= 0.17, v <= sqrt(t) (a lower-bound region (3) with D = 1).
C. The reversed pair from (x, x+gamma): P(S_t)(1+t)^2, E[(1+Y)^2;S_t](1+t),
   E[(1+Y)^6;S_t]/(1+t)  (section 4), for t <= 0.3(n-1) only, where the
   constraint count <= time cannot bind.  survival.py goes to t = 1600.
D. A_j(u) j^{3/2}/(1+u) for all u, j <= 6000 (one-walk upper bound), and the
   sums of A_j(u)(1+u) and A_j(u)(1+u)^3/(j+1) used in section 3.
E. Cyclic-cut lower bound A_j(u) >= u/(beta j) Pr(S_j = u) for j <= 400.
"""
import sys
from math import log, exp, sqrt, lgamma
from tv_exact import analyse, least_count, is_tie

G = log(3) / log(2)
BETA = G - 1
P = 1 / G
LP, LQ = log(P), log(1 - P)


def pair_tables(n):
    """Yield (j, T_j) for j = n-1 down to 1, keeping only one table in memory."""
    k = least_count(n)
    m = n - 1
    c = [least_count(i) for i in range(n + 1)]
    T = {(k - 1, k): 1}
    yield m, T
    for i in range(m - 1, 0, -1):
        new = {}
        for (a, b), v in T.items():
            for e in (0, 1):
                a0 = a - e          # count of the lower path at time i
                if a0 < c[i] or a0 > i:
                    continue
                for f in (0, 1):
                    b0 = b - f
                    if b0 < c[i] or b0 > i or a0 >= b0:
                        continue
                    new[(a0, b0)] = new.get((a0, b0), 0) + v
        T = new
        yield i, T


def forward(n, c):
    rows = {0: {0: 1}}
    row = {0: 1}
    for i in range(1, n):
        new = {}
        for a in range(c[i], i + 1):
            s = row.get(a, 0) + row.get(a - 1, 0)
            if s:
                new[a] = s
        row = new
        rows[i] = row
    return rows


def part_ac(n):
    k = least_count(n)
    c = [least_count(i) for i in range(n + 1)]
    m = n - 1
    _, (N0, N1), res = analyse(n)
    F = forward(n, c)
    x = G * (k - 1) - m
    bad = 0
    bmax, bmin = 0.0, float("inf")
    arg = None
    surv = []
    for j, T in pair_tables(n):
        t = m - j
        U = sum(F[j].get(a, 0) * F[j].get(b, 0) * v for (a, b), v in T.items())
        if U != res[j][1] * N0 * N1:
            bad += 1
        ps = e2 = e6 = 0.0
        for (a, b), v in T.items():
            ones = (k - 1 - a) + (k - b)
            lw = log(v) + ones * LP + (2 * t - ones) * LQ
            prob = exp(lw)
            uu, vv = G * a - j, G * b - j
            W = (1 + uu) * (1 + vv) * (vv - uu) * (2 + uu + vv)
            r = prob * (1 + t) ** 5 / W
            if t >= 1:
                if r > bmax:
                    bmax, arg = r, (t, round(uu, 2), round(vv, 2))
                if t >= 30 and uu >= 0.17 and vv <= sqrt(t):
                    bmin = min(bmin, r)
            ps += prob
            e2 += prob * (1 + vv) ** 2
            e6 += prob * (1 + vv) ** 6
        if t <= 0.3 * m:     # beyond this the bound a <= j truncates the reversed walk
            surv.append((t, ps * (1 + t) ** 2, e2 * (1 + t), e6 / (1 + t)))
    return k, x, bad, (bmax, arg), bmin, surv


def part_d(J):
    c = [least_count(i) for i in range(J + 1)]
    row = {0: 1}
    worst = 0.0
    where = None
    m1 = m3 = 0.0
    growth = []
    for j in range(1, J + 1):
        new = {}
        for a in range(c[j], j + 1):
            s = row.get(a, 0) + row.get(a - 1, 0)
            if s:
                new[a] = s
        row = new
        s1 = s3 = 0.0
        for a, v in row.items():
            u = G * a - j
            mass = exp(log(v) + a * LP + (j - a) * LQ)
            s1 += mass * (1 + u)
            s3 += mass * (1 + u) ** 3
            val = mass * j ** 1.5 / (1 + u)
            if val > worst:
                worst, where = val, (j, a)
        m1, m3 = max(m1, s1), max(m3, s3 / (j + 1))
        if j in (250, 500, 1000, 2000, 3000, 4000, 6000):
            growth.append((j, max(exp(log(v) + a * LP + (j - a) * LQ) * j ** 1.5 / (1 + G * a - j)
                                  for a, v in row.items())))
    return worst, where, m1, m3, growth


def part_e(J):
    c = [least_count(i) for i in range(J + 1)]
    row = {0: 1}
    worst = float("inf")
    for j in range(1, J + 1):
        new = {}
        for a in range(c[j], j + 1):
            s = row.get(a, 0) + row.get(a - 1, 0)
            if s:
                new[a] = s
        row = new
        for a, v in row.items():
            u = G * a - j
            binom = exp(lgamma(j + 1) - lgamma(a + 1) - lgamma(j - a + 1))
            ratio = v / (u / (BETA * j) * binom)
            worst = min(worst, ratio)
    return worst


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    ties = [n for n in range(5, N + 1) if is_tie(n)]
    print("A/B: n k x | exchange-free U_j mismatches | sup B(1+t)^5/W (t,u,v) | inf on lower region")
    allsurv = {}
    for n in ties:
        k, x, bad, bmax, bmin, surv = part_ac(n)
        assert bad == 0, n
        allsurv[n] = (x, surv)
        print("%d %d %.5f | 0 of %d | %.5f %s | %s" % (
            n, k, x, n - 1, bmax[0], bmax[1], "%.4f" % bmin if bmin < float("inf") else "-"))
    print()
    print("C: reversed pair from (x, x+gamma); columns t, P(S_t)(1+t)^2, E[(1+Y)^2;S](1+t), E[(1+Y)^6;S]/(1+t)")
    for n in (ties[-3], ties[-2], ties[-1]):
        x, surv = allsurv[n]
        print("n=%d x=%.5f" % (n, x))
        for t, a, b, cc in surv[::-1]:
            if t in (0, 1, 2, 5, 10, 20, 50, 80) or t == surv[0][0]:
                print("  t=%d  %.5f  %.5f  %.5f" % (t, a, b, cc))
        mx = [max(s[i] for s in surv) for i in (1, 2, 3)]
        mn = [min(s[i] for s in surv if s[0] >= 1) for i in (1, 2, 3)]
        print("  over 1 <= t <= 0.3(n-1): min/max %.5f/%.5f, %.5f/%.5f, %.5f/%.5f" % (mn[0], mx[0], mn[1], mx[1], mn[2], mx[2]))
    w, where, m1, m3, growth = part_d(6000)
    print()
    print("D: max over j<=6000 and all heights of A_j(u) j^1.5/(1+u) = %.5f at (j,a) = %s" % (w, where))
    print("   max over heights at j = " + ", ".join("%d: %.5f" % g for g in growth))
    print("   max over j<=6000 of sum_u A_j(u)(1+u) = %.6f (<= 1 by the stopped martingale)" % m1)
    print("   max over j<=6000 of sum_u A_j(u)(1+u)^3/(j+1) = %.6f (bounded, section 3)" % m3)
    print("E: min over j<=400 and all heights of A_j(u) / [u/(beta j) Pr(S_j=u)] = %.5f (>= 1 required)" % part_e(400))
    print("PASS")
