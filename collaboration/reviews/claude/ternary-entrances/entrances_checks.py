"""Claude's independent checks for ternary-entrances/entrances.md (body d60d2a030e44).

Standard library only, exact integer and rational arithmetic. Written without reading
Astra's check.py beyond its transcript. Run: python3 -I -B entrances_checks.py
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import ceil, cos, floor, log, log2, pi, sqrt
import sys


def S(x, d):
    y = 3 * x + d
    v = (y & -y).bit_length() - 1
    return y >> v, v


def compositions(n, total):
    for cuts in combinations(range(1, total), n - 1):
        t = (0,) + cuts + (total,)
        yield tuple(b - a for a, b in zip(t, t[1:]))


def beta_rev(rev):
    """beta_t = sum_j 3^(j-1) 2^(-D_j) for a backward word e_1..e_t, as a Fraction."""
    b, D = Fraction(0), 0
    for j, e in enumerate(rev, 1):
        D += e
        b += Fraction(3 ** (j - 1), 2 ** D)
    return b


# ---------------------------------------------------------------- §2.1, (4)
def endpoint_formula():
    """z = G_t x + d beta_t for every start, and the endpoints of a word are exactly the odd z in
    G_t I + d beta_t with z = G_t A + d beta_t mod 3^t D (checked as sets, by brute force)."""
    checked = 0
    for d, D, t, lo in [(1, 5, 3, 0), (5, 9, 3, 1000), (7, 15, 2, 77), (23, 1, 4, 500), (1, 27, 3, 10)]:
        hi = lo + 6000
        by_word = defaultdict(set)
        for x in range(lo + 1 + (lo % 2 == 1), hi + 1, 2):
            if x % 2 == 0:
                continue
            z, fw = x, []
            for _ in range(t):
                z, e = S(z, d)
                fw.append(e)
            rev = tuple(reversed(fw))
            G = Fraction(3 ** t, 2 ** sum(fw))
            assert z == G * x + d * beta_rev(rev)
            by_word[(x % D, rev)].add(z)
            checked += 1
        M = 3 ** t * D
        for (A, rev), zs in by_word.items():
            s = sum(rev)
            if s > 14:
                continue
            G = Fraction(3 ** t, 2 ** s)
            b = beta_rev(rev)
            inv2 = pow(2, -s, M)
            target = (3 ** t * A * inv2 + d * b.numerator * pow(b.denominator, -1, M)) % M
            zlo, zhi = G * lo + d * b, G * hi + d * b
            pred = {z for z in range(ceil(zlo), floor(zhi) + 1)
                    if z % 2 and z % M == target and zlo < z <= zhi}
            assert pred == zs, (d, D, t, A, rev)
    return checked


# ---------------------------------------------------------------- §2.2 bijection and fiber average
def fiber_average():
    """At total s the child endpoint residues are GA + d(beta + G j) mod dW, and over the q children
    the translates G j run exactly over the fiber of reduction mod 3^t in Z/W, even when (m, d) > 1."""
    n = 0
    for d, t, h, m in [(5, 3, 1, 5), (7, 2, 2, 7), (35, 2, 1, 5), (1, 4, 2, 11), (25, 3, 0, 5)]:
        q, W = 3 ** h * m, 3 ** (t + h) * m
        for s in range(t, 3 * t + 1):
            G = 3 ** t * pow(2, -s, W) % W
            trans = sorted(G * j % W for j in range(q))
            assert trans == list(range(0, W, 3 ** t)), (d, t, h, m, s)
            for A in range(d):
                imgs = {(G * A + d * u) % (d * W) for u in range(W)}
                assert len(imgs) == W and len({v % d for v in imgs}) == 1
            n += 1
    return n


# ---------------------------------------------------------------- §3, (8) and (9)
def formula8():
    """beta_n = 3^n 2^(-s) C with C = sum_{i<s} p_i 2^i 3^(-q_i - 1) in forward parity order."""
    k = 0
    for n in range(1, 6):
        for s in range(n, n + 6):
            for fw in compositions(n, s):
                rev = tuple(reversed(fw))
                p = [0] * s
                pos = 0
                for e in fw[:-1]:
                    pos += e
                    p[pos] = 1
                p[0] = 1
                C, qi = Fraction(0), 0
                for i in range(s):
                    if p[i]:
                        C += Fraction(2 ** i, 3 ** (qi + 1))
                    qi += p[i]
                assert beta_rev(rev) == Fraction(3 ** n, 2 ** s) * C
                k += 1
    return k


def centered(x, m):
    x %= m
    return x - m if x > m // 2 else x


def block_codes():
    """§3.1. For every m prime to 6 up to 125, b = ceil(log_4 m), every block of totals and every
    nonzero initial representative: (i) |u_j| <= 6 (the note says <= 7); (ii) small-small gives
    u = 0; (iii) the count of large inputs is at least 1; (iv) the u-vector with the totals determines
    the initial representative; (v) the number of initial representatives with count k is at most
    (15 b)^(2k+1).  Returns the largest ratio seen against the weaker bound 13^(2k+1) C(b, 2k+1)."""
    worst_u, blocks, worst = 0, 0, 0.0
    for m in range(5, 126):
        if m % 2 == 0 or m % 3 == 0:
            continue
        b = 1
        while 4 ** b < m:
            b += 1
        inv3 = pow(3, -1, m)
        for tot in product((0, 1, 2), repeat=b):
            seen = {}
            per_k = Counter()
            for r0 in range(-(m // 2), m // 2 + 1):
                if r0 == 0:
                    continue
                r = [r0]
                for a in tot:
                    r.append(centered(4 * r[-1] * pow(inv3, a, m), m))
                u = []
                for j, a in enumerate(tot):
                    num = 4 * r[j] - 3 ** a * r[j + 1]
                    assert num % m == 0
                    u.append(num // m)
                    if 16 * abs(r[j]) < m and 16 * abs(r[j + 1]) < m:
                        assert u[-1] == 0
                worst_u = max(worst_u, max(abs(x) for x in u))
                k = sum(16 * abs(x) >= m for x in r[:b])
                assert k >= 1, (m, tot, r0)
                assert sum(x != 0 for x in u) <= 2 * k + 1
                key = (tuple(u),)
                assert key not in seen, (m, tot, r0, seen.get(key))
                seen[key] = r0
                per_k[k] += 1
            for k, c in per_k.items():
                assert c <= (15 * b) ** (2 * k + 1)
                from math import comb
                bound = sum(comb(b, i) * 13 ** i for i in range(0, min(b, 2 * k + 1) + 1))
                worst = max(worst, c / bound)
            blocks += 1
    assert worst_u <= 6
    return worst_u, blocks, worst


def martingale():
    """§3.2: E[Z e^{cD*}] = 1 exactly for D* = 1 with P(a=0,1,2) = 1/4, 1/2, 1/4."""
    kappa = cos(pi / 16)
    c = -log((1 + kappa) / 2)
    val = (0.25 + 0.5 * kappa + 0.25) * (1 / ((1 + kappa) / 2))
    assert abs(val - 1) < 1e-15 and c > 0
    return c


def mixing7(n, m):
    """Exact sum_s || P(D_n = s, beta_n mod m) - pi_n(s) Unif_m ||_1 over all words with s <= 3n,
    plus the discarded mass s > 3n, by dynamic programming over (total, beta mod m)."""
    # beta_n = sum_j 3^(j-1) 2^(-D_j): build backward letters, state (D, beta mod m)
    inv2 = pow(2, -1, m)
    smax = 3 * n
    dist = {(0, 0): 1.0}
    for j in range(1, n + 1):
        new = defaultdict(float)
        for (D, b), p in dist.items():
            for e in range(1, smax - D + 1):
                D2 = D + e
                b2 = (b + pow(3, j - 1, m) * pow(inv2, D2, m)) % m
                new[(D2, b2)] += p * 0.5 ** e
        dist = new
    err = 0.0
    for s in range(n, smax + 1):
        row = [dist.get((s, z), 0.0) for z in range(m)]
        tot = sum(row)
        err += sum(abs(x - tot / m) for x in row)
    kept = sum(dist.values())
    return float(err), float(1 - kept)


# ---------------------------------------------------------------- §4.1 triangles
def triangles():
    """Black points of the original strip (j <= J0 = floor(Q/2)) for the phase
    xi 2^(1-l) / (3^(Q-2j+2) m); each black point's data (r0, b) and earliest column a; the points of
    (12) inside the strip are exactly the black points with that data; points of different triangles
    within lattice distance c are never both black (separation); and the right edge of each completed
    triangle lies before J1 = floor((Q + ceil(log_3 m))/2) by at least log_3(1/eps)/2 - 2 columns."""
    out = []
    for Q, m, eps in [(14, 5, Fraction(1, 60)), (16, 7, Fraction(1, 80)), (13, 25, Fraction(1, 50)),
                      (12, 1, Fraction(1, 60)), (15, 11, Fraction(1, 100))]:
        J0 = Q // 2
        lm = 0
        while 3 ** lm < m:
            lm += 1
        J1 = (Q + lm) // 2
        lrange = range(-40, 60)
        for xi in (1, 2, 5, 7, 10, 13, 22):
            if xi % 3 == 0:
                continue
            black = {}
            for j in range(1, J0 + 1):
                den = 3 ** (Q - 2 * j + 2) * m
                for l in lrange:
                    r = centered(xi * pow(2, 1 - l, den) if l <= 1 else xi * pow(pow(2, l - 1, den), -1, den), den)
                    assert r != 0 and r % 3 != 0
                    if abs(r) <= eps * den:
                        v = (r & -r).bit_length() - 1
                        black[(j, l)] = (r >> v, l + v)
            datas = set(black.values())
            for (r0, b) in datas:
                if not (lrange.start <= b < lrange.stop):
                    continue
                a = next(j for j in range(1, J0 + 1)
                         if (r0 - xi * pow(pow(2, b - 1, 3 ** (Q - 2 * j + 2) * m), -1, 3 ** (Q - 2 * j + 2) * m)
                             if b >= 1 else r0 - xi * 2 ** (1 - b)) % (3 ** (Q - 2 * j + 2) * m) == 0)
                sigma = log(float(eps * 3 ** (Q - 2 * a + 2) * m / abs(r0)))
                tri = {(j, l) for j in range(a, J0 + 1) for l in lrange
                       if l <= b and (j - a) * log(9) + (b - l) * log(2) <= sigma + 1e-12}
                have = {p for p, dt in black.items() if dt == (r0, b)}
                assert tri == have, (Q, m, xi, r0, b)
                # right edge of the completed triangle, and its margin before J1
                right = a + sigma / log(9)
                assert J1 - right >= log(1 / float(eps), 3) / 2 - 2
            # separation as proved: move both points to (larger column, lower height); if both
            # multipliers 9^(dj) 2^(dl) keep eps times them below 1/2, the data must agree.
            pts = list(black.items())
            closest = 99.0
            for (p, dp), (q, dq) in combinations(pts, 2):
                J, Lo = max(p[0], q[0]), min(p[1], q[1])
                f = max(9 ** (J - p[0]) * 2 ** (p[1] - Lo), 9 ** (J - q[0]) * 2 ** (q[1] - Lo))
                if eps * f < Fraction(1, 2):
                    assert dp == dq, (Q, m, xi, p, q)
                elif dp != dq:
                    closest = min(closest, log(f))
            assert closest >= log(1 / (2 * float(eps)))
            out.append((Q, m, xi, len(black), len(datas), closest, log(1 / (2 * float(eps)))))
    return out


# ---------------------------------------------------------------- §4.2, (13)
def collisions13():
    """At fixed length r and total u the integers 2^u beta_r are distinct (valuation peeling recovers
    the word), and W sum_{u >= log2 W, z} f_u(z)^2 <= 1 + 2r/3."""
    rows = []
    for r in range(1, 8):
        for W in (5, 7, 27, 45, 81, 35):
            lw = ceil(log2(W))
            tot = Fraction(0)
            for u in range(max(r, lw), r + 12):
                nums = {}
                for fw in compositions(r, u):
                    rev = tuple(reversed(fw))
                    N = beta_rev(rev) * 2 ** u
                    assert N.denominator == 1
                    N = N.numerator
                    # peel: recover the backward word from N
                    rest, Ds = N - 3 ** (r - 1), [u]
                    for i in range(r - 1, 0, -1):
                        v = (rest & -rest).bit_length() - 1
                        assert rest % 3 ** 0 == 0 and (rest >> v) % 2 == 1
                        Ds.append(u - v)
                        rest -= 3 ** (i - 1) * 2 ** v
                    assert rest == 0
                    Ds = Ds[::-1]
                    peeled = tuple(b - a for a, b in zip([0] + Ds[:-1], Ds))
                    assert peeled == rev, (peeled, rev)
                    assert N not in nums
                    nums[N] = rev
                cnt = Counter(N % W for N in nums)
                tot += W * sum(Fraction(c, 2 ** u) ** 2 for c in cnt.values())
            assert tot <= 1 + Fraction(2 * r, 3), (r, W, tot)
            rows.append((r, W, float(tot)))
    return max(x[2] - (1 + 2 * x[0] / 3) for x in rows)


# ---------------------------------------------------------------- §5 constants
def section5():
    mu = 2 - log2(3)
    out = {}
    # (16)-(17): 48's blocks b_{i+1} = b_i + floor(b_i/100), k_i = floor(b_i/4), d_i = sum_{h<i} b_h,
    # j = last index with d_j + k_j <= N, free tail t_j = N - d_j.  Check (78) as used: t_j < 2 b_j,
    # b_j <= b_0 + N/100, the selected part covers indices up to at least 0.9 N; and for the worst
    # word of the family (each block's excess 2 b_l + ceil(b_l^(3/5)) put on its first letter) the
    # largest value of D_i - 2i for i <= 0.9 N, as a fraction of N.
    for b0 in (100, 1000):
        b, d = [b0], [0]
        while d[-1] < 2 * 10 ** 7:
            d.append(d[-1] + b[-1])
            b.append(b[-1] + b[-1] // 100)
        worst_excess = 0.0
        for N in list(range(20 * b0, 10 ** 7, 99991)) + [10 ** 7]:
            j = max(i for i in range(len(b)) if d[i] + b[i] // 4 <= N)
            t = N - d[j]
            assert b[j] // 4 <= t < 2 * b[j] and b[j] <= b0 + N / 100 and d[j] >= 0.9 * N
            excess, top = 0, 0.0
            for l in range(j):
                e = ceil(b[l] ** 0.6)
                top = max(top, excess + b[l] + e - 1)   # after the heavy first letter of block l
                excess += e
            worst_excess = top / N   # ends at N = 10^7
        out["excess/N at N=1e7, b0=%d" % b0] = round(worst_excess, 4)
    assert mu / 10 > 1 / 100 and abs(mu / 10 - 0.0415) < 1e-3
    assert mu > 0.41 and 0.3 < mu
    # §5.3 probabilities: maximal inequality 1/4, Chebyshev 2(b'-1)/(4 sqrt b' - c)^2 -> 1/8 < 1/3
    cheb = max(2 * (bp - 1) / (4 * sqrt(bp) - 6) ** 2 for bp in range(400, 10 ** 6, 997))
    assert cheb < 1 / 3
    # §5.3: |U - 2N| <= (mu/2 + 1 + 4 sqrt rho) sqrt L + O(1) < 2 sqrt N with N >= L (1/mu - 2 rho)
    for rho in (0.001, 0.01, 0.02):
        assert mu / 2 + 1 + 4 * sqrt(rho) < 2 * sqrt(1 / mu - 2 * rho)
    # §1 branch data: eta < lam w- < lam w+ < xi and R lam w+ <= theta
    assert Fraction(1, 2) < Fraction(2, 3) < Fraction(9, 10) < 1 and Fraction(3, 8) * Fraction(9, 10) <= Fraction(3, 8)
    assert 3 * Fraction(1, 16) <= Fraction(3, 8) and 3 * Fraction(1, 64) <= Fraction(3, 8)
    out["cheb"] = cheb
    return out


# ---------------------------------------------------------------- §6 table, forward only
def table_row(d, Y, k, s, A, q, M=1, a=1):
    """Forward enumeration: odd x in (Y/2, Y] with x = A mod d, first odd visit to [1, M] equal to a
    after exactly k odd steps and s halvings, all proper intermediate odd vertices in (M, 3Y/8].
    Returns the count and, for first valuations 4 and 6, the least count over residues mod q."""
    cap = 3 * Y // 8
    got = []
    for x in range(Y // 2 + 1, Y + 1):
        if x % 2 == 0 or x % d != A % d:
            continue
        z, ss, ok, first = x, 0, True, None
        for i in range(1, k + 1):
            z, e = S(z, d)
            ss += e
            if first is None:
                first = e
            if ss > s:
                ok = False
                break
            if i < k and not (M < z <= cap):
                ok = False
                break
        if ok and z == a and ss == s:
            got.append((x, first))
    res = {}
    for v in (4, 6):
        cnt = Counter(x % q for x, f in got if f == v)
        res[v] = min(cnt.get(r, 0) for r in range(q))
    small9 = {v: min((x for x, f in got if f == v and x % 9 == 0), default=None) for v in (4, 6)}
    return (len(got), sum(f in (4, 6) for _, f in got)), res, small9


def main():
    print("(4) endpoint formula and exact endpoint sets: starts", endpoint_formula())
    print("§2.2 bijection and fiber translates: cases", fiber_average())
    print("(8) parity form of beta: words", formula8())
    wu, nb, worst = block_codes()
    print("§3.1 block codes: max |u_j|", wu, "blocks", nb, "max count / C(b,<=2k+1) 13^i", round(worst, 3))
    print("§3.2 compensator c = %.6f" % martingale())
    for n, m in [(8, 5), (12, 5), (16, 5), (20, 5), (12, 7), (16, 7), (20, 7), (16, 11), (20, 11), (20, 25)]:
        e, tail = mixing7(n, m)
        print("(7) n %2d m %2d  sum_s l1 error %.3e  mass s>3n %.2e" % (n, m, e, tail))
    for row in triangles():
        print("§4.1 Q %2d m %2d xi %2d black %4d triangles %3d  closest different data log f %.2f >= log(1/2eps) %.2f" % row)
    print("(13) max of W sum f^2 - (1 + 2r/3): %.3f (must be <= 0)" % collisions13())
    print("§5 constants:", section5())
    for row in [(1, 2 ** 23, 36, 80, 0, 135), (7, 2 ** 21, 35, 77, 5, 9), (23, 2 ** 21, 29, 67, 1, 9), (5, 2 ** 21, 21, 54, 3, 9)]:
        n, res, s9 = table_row(*row)
        print("§6 d %2d Y 2^%d k %d s %d A %d q %3d: starts (all, v=4 or 6) %s, minima v=4 %d v=6 %d, least x=0 mod 9 %s"
              % (row[0], row[1].bit_length() - 1, row[2], row[3], row[4], row[5], n, res[4], res[6], s9))
    print("PASS")


if __name__ == "__main__":
    main()
