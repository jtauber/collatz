"""Exact population counts used in controls.md section 2, and the parity split of ties.

Written for the second review; shares no code with controls.py.
Run: python3 -B growth_check.py
"""
from math import comb


def barriers(N):
    """c_i = least a with 3^a >= 2^i, i = 0..N (exact integers)."""
    c, a, p3 = [], 0, 1
    for i in range(N + 1):
        p2 = 1 << i
        while p3 < p2:
            a += 1
            p3 *= 3
        c.append(a)
    return c


def check(cond, name):
    if not cond:
        raise SystemExit("FAIL: " + name)


NMAX = 420
c = barriers(4000)
# exact table P[s][u], positive words of length s and weight u
P = [{0: 1}]
for s in range(1, NMAX + 1):
    prev, cur = P[-1], {}
    for a, v in prev.items():
        for b in (0, 1):
            if a + b >= c[s]:
                cur[a + b] = cur.get(a + b, 0) + v
    P.append(cur)

# (m-u) P_{m,u} <= (u+1) P_{m,u+1} for c_m <= u < m, and the rotation bound
worst_rot = None
for m in range(1, NMAX + 1):
    for u in range(c[m], m):
        check((m - u) * P[m].get(u, 0) <= (u + 1) * P[m].get(u + 1, 0), "flip inequality m=%d u=%d" % (m, u))
    for u in range(c[m], m + 1):
        check(m * P[m][u] >= comb(m, u), "rotation bound m=%d u=%d" % (m, u))
        r = P[m][u] * m / comb(m, u)
        if worst_rot is None or r < worst_rot[0]:
            worst_rot = (r, m, u)
print("flip inequality and rotation bound hold for 1 <= m <= %d; min m*P/binom = %.4f at m=%d u=%d"
      % ((NMAX,) + worst_rot))


def tied(n):
    k = c[n]
    return 2 ** (n + 1) < 3 ** k and 3 ** (k + 1) < 2 ** (n + 3)


# ties: c_{n-1} = k-1, both weights possible at length m = n-L, ratio bound
ties = [n for n in range(2, NMAX + 1) if tied(n)]
check(all(c[n - 1] == c[n] - 1 for n in ties), "c_{n-1} = k-1 at ties")
print("ties up to %d: %d, first few %s" % (NMAX, len(ties), ties[:12]))
for L in range(1, 7):
    worst = 0.0
    for n in ties:
        k, m = c[n], n - L
        if m < k or k - L < 0:
            continue
        check(P[m].get(k - 1, 0) > 0 and P[m].get(k, 0) > 0, "both weights at length m")
        for b in (0, 1):
            Nb = P[m][k - b]
            for u in range(max(c[m], k - L), k - b + 1):
                worst = max(worst, P[m].get(u, 0) / Nb)
    print("L=%d: max over ties n<=%d of P_{m,u}/N_b over contributing weights = %.4f" % (L, NMAX, worst))

# eligible suffix sets depend only on the weight u (positivity of the completion)
for n in ties[:40]:
    k = c[n]
    for L in (1, 2, 3, 4):
        m = n - L
        if m < k:
            continue
        for u in range(max(c[m], k - L), k + 1):
            el = []
            for s in range(2 ** L):
                bits = [(s >> (L - 1 - r)) & 1 for r in range(L)]
                A, okp = u, True
                for r in range(L):
                    A += bits[r]
                    if A < c[m + r + 1]:
                        okp = False
                if okp and A == k:
                    el.append(bits)
            ones = [s for s in el if sum(s) == 1]
            if u == k - 1:
                check(len(ones) == L, "all weight-one suffixes admissible at weight k-1")
                check([s for s in el if s[-1] == 1] == [[0] * (L - 1) + [1]], "only 0^{L-1}1 ends in one")
            if u == k:
                check(el == [[0] * L], "only 0^L at weight k")

# parity classes of the two populations at ties, by a mod-2 recursion
NP = 3000
row = {0: 1}
par = {}
for s in range(1, NP + 1):
    new = {}
    for a, v in row.items():
        for b in (0, 1):
            if a + b >= c[s]:
                new[a + b] = (new.get(a + b, 0) + v) & 1
    row = new
    if tied(s + 1):
        k = c[s + 1]
        par[s + 1] = (row.get(k, 0), row.get(k - 1, 0))
classes = {"both odd": 0, "bit0 odd only": 0, "bit1 odd only": 0, "both even": 0}
for n, (p0, p1) in sorted(par.items()):
    if p0 and p1:
        classes["both odd"] += 1
    elif p0:
        classes["bit0 odd only"] += 1
    elif p1:
        classes["bit1 odd only"] += 1
    else:
        classes["both even"] += 1
print("ties 2..%d by population parity:" % NP, classes)
last = [n for n, (p0, p1) in sorted(par.items()) if not (p0 and p1)][-5:]
print("largest ties <= %d with an even population: %s" % (NP, last))
print("PASS")
