#!/usr/bin/env python3
"""Claude's independent check of the counting argument for (2) in two-scale.md §2.

Shares no code with Astra's verify_exits.py.  Exact arithmetic throughout.

For a cap X in {Y, 2Y} and the common depth n = floor(log_3 Y):
  * brute force: a_X(y) = max weight over first-exit paths with at most n odd
    steps (forward iteration from every odd x <= X);
  * inverse words w = (l_1..l_k), k <= n, 2^s < 3^k, processed in a fixed
    order (depth, then lexicographic).  Each gives one odd class mod 2*3^k and
    the integer upper end E_X(w,u) of {X < y <= X G_i + b_i (all i), y < X G_k/u}.
    The new portion of w is its class in (max(X, earlier containing E), E].
Checks:
  W1  integrality of the last inverse vertex forces every inverse vertex to be
      a positive odd integer with the prescribed valuations (exhaustive, small);
  W2  b_i <= (3/2)^i - 1 and 0 <= U_Y(w) - U_2Y(w)/2 <= (3/2)^k/2;
  W3  sum of new portions == brute-force #{y : X a_X(y) > u} at every sampled u;
      for small Y the new portions are also checked against explicit sets;
  W4  per word, |new_2Y - 2 new_Y| <= C0 at every sampled u, and both vanish
      for u >= G_k; prints the largest C0 seen;
  W5  exact layer-cake identity: (1/2Y) * integral |N_2Y(u) - 2 N_Y(u)| du
      == || a_2Y^dn - P a_Y^dn ||_1, and the integral is compared with
      sum_w G_k (the bound used in the note).

Run from the repository root:
  python3 -I -B collaboration/reviews/claude/two-scale/ts_levelcount.py
"""
from fractions import Fraction as Fr
from itertools import zip_longest
import math


def S(x):
    t = 3 * x + 1
    v = 0
    while t % 2 == 0:
        t //= 2
        v += 1
    return t, v


def depth(Y):
    n = 0
    while 3 ** (n + 1) <= Y:
        n += 1
    return n


def short_max(X, n):
    """a_X(y) by forward iteration, restricted to k <= n odd steps."""
    a = {}
    for x in range(1, X + 1, 2):
        z, k, s = x, 0, 0
        seen = set()
        while z <= X and k <= n:
            if z in seen:
                break
            seen.add(z)
            z, v = S(z)
            k += 1
            s += v
        if z > X and k <= n:
            w = Fr(3 ** k, 2 ** s * z)
            if w > a.get(z, 0):
                a[z] = w
    return a


def words(n):
    """All compositions with k <= n parts and 2^s < 3^k; depth then lex order."""
    out = []
    for k in range(1, n + 1):
        def rec(prefix, s):
            if len(prefix) == k:
                if 2 ** s < 3 ** k:
                    out.append(tuple(prefix))
                return
            # remaining parts at least 1 each; prune when 2^s already too big
            rem = k - len(prefix)
            l = 1
            while 2 ** (s + l + rem - 1) < 3 ** k:
                rec(prefix + [l], s + l)
                l += 1
        rec([], 0)
    return out


class Word:
    def __init__(self, ls):
        self.ls = ls
        self.k = len(ls)
        G, b, s = [], [], 0
        bsum = Fr(0)
        for i, l in enumerate(ls, 1):
            s += l
            g = Fr(3 ** i, 2 ** s)
            bsum += g / 3
            G.append(g)
            b.append(bsum)
        self.G, self.b, self.s = G, b, s
        self.Gk = G[-1]
        m3 = 3 ** self.k
        # y such that (y - b_k)/G_k is an integer: 2^s y == 2^s b_k (mod 3^k)
        B = b[-1] * 2 ** s
        assert B.denominator == 1
        r = (int(B) * pow(2, -s, m3)) % m3
        if r % 2 == 0:
            r += m3
        self.mod = 2 * m3
        self.res = r % self.mod

    def U(self, X):
        return min(X * g + bb for g, bb in zip(self.G, self.b))

    def E(self, X, u):
        """Largest admissible integer y (inclusive) at level u."""
        hiB = math.floor(self.U(X))
        C = X * self.Gk / u
        hiC = math.ceil(C) - 1
        return min(hiB, hiC)


def count_class(res, mod, lo, hi):
    """# y == res (mod mod) with lo <= y <= hi."""
    if hi < lo:
        return 0
    return (hi - res) // mod - (lo - 1 - res) // mod


def new_portions(W, contain, X, u):
    Es = [w.E(X, u) for w in W]
    out = []
    for i, w in enumerate(W):
        lower = X
        for j in contain[i]:
            if Es[j] > lower:
                lower = Es[j]
        out.append(count_class(w.res, w.mod, lower + 1, Es[i]))
    return out, Es


def explicit_sets(W, X, u):
    """Set version: each word's admissible y by direct inverse computation."""
    sets = []
    for w in W:
        st = set()
        for y in range(X + 1 + (X % 2), (3 * X + 1) // 2 + 1, 2):
            ok = True
            for g, bb in zip(w.G, w.b):
                if (y - bb) / g > X:
                    ok = False
                    break
            if not ok:
                continue
            if not (X * w.Gk / y > u):
                continue
            uk = (y - w.b[-1]) / w.Gk
            if uk.denominator == 1:
                st.add(y)
        sets.append(st)
    return sets


def check_W1(maxk=6, maxl=5, ymax=400):
    tested = 0
    from itertools import product
    for k in range(1, maxk + 1):
        for ls in product(range(1, maxl + 1), repeat=k):
            w = Word.__new__(Word)
            G, b, s, bsum = [], [], 0, Fr(0)
            for i, l in enumerate(ls, 1):
                s += l
                g = Fr(3 ** i, 2 ** s)
                bsum += g / 3
                G.append(g)
                b.append(bsum)
            for y in range(1, ymax, 2):
                uk = (y - b[-1]) / G[-1]
                if uk.denominator != 1:
                    continue
                tested += 1
                prev = y
                for i in range(k):
                    ui = (y - b[i]) / G[i]
                    assert ui.denominator == 1 and ui > 0 and ui % 2 == 1, (ls, y)
                    t = 3 * int(ui) + 1
                    v = (t & -t).bit_length() - 1
                    assert t >> v == prev and v == ls[i], (ls, y)
                    prev = int(ui)
            for i, bb in enumerate(b, 1):
                assert bb <= Fr(3, 2) ** i - 1
    return tested


def l1_sorted(p, q):
    a = sorted(p, reverse=True)
    b = sorted(q, reverse=True)
    return sum((abs(x - y) for x, y in zip_longest(a, b, fillvalue=Fr(0))), Fr(0))


def layer_integral(scY, sc2Y):
    """Exact integral over u>0 of |N_2Y(u) - 2 N_Y(u)|, N_X(u)=#{score > u}."""
    pts = sorted(set(scY) | set(sc2Y) | {Fr(0)})
    total = Fr(0)
    sY = sorted(scY)
    s2 = sorted(sc2Y)
    import bisect
    for lo, hi in zip(pts, pts[1:]):
        mid = (lo + hi) / 2
        nY = len(sY) - bisect.bisect_right(sY, mid)
        n2 = len(s2) - bisect.bisect_right(s2, mid)
        total += (hi - lo) * abs(n2 - 2 * nY)
    return total


def run(Y, explicit, max_u=160):
    n = depth(Y)
    W = [Word(ls) for ls in words(n)]
    contain = []
    for i, w in enumerate(W):
        c = []
        for j in range(i):
            v = W[j]
            if v.k <= w.k and w.res % v.mod == v.res:
                c.append(j)
        contain.append(c)
    # W2 scaling of upper ends (u-free part; the u-part scales exactly)
    for w in W:
        d = w.U(Y) - w.U(2 * Y) / 2
        assert 0 <= d <= Fr(3, 2) ** w.k / 2
    a = {X: short_max(X, n) for X in (Y, 2 * Y)}
    sc = {X: [X * v for v in a[X].values()] for X in (Y, 2 * Y)}
    # sample levels: breakpoints, midpoints, word thresholds
    bp = sorted(set(sc[Y]) | set(sc[2 * Y]))
    us = set()
    step = max(1, len(bp) // max_u)
    for i in range(0, len(bp), step):
        us.add(bp[i])
        if i + 1 < len(bp):
            us.add((bp[i] + bp[i + 1]) / 2)
    for w in W:
        us.add(w.Gk)
        us.add(w.Gk * Fr(999, 1000))
    us.add(Fr(1, 1000))
    us = sorted(u for u in us if u > 0)
    worst = 0
    for u in us:
        news = {}
        for X in (Y, 2 * Y):
            nw, Es = new_portions(W, contain, X, u)
            brute = sum(1 for v in sc[X] if v > u)
            assert sum(nw) == brute, (Y, X, u, sum(nw), brute)
            if explicit:
                sets = explicit_sets(W, X, u)
                covered = set()
                for i, st in enumerate(sets):
                    # upper end E agrees with the explicit set
                    assert all(y <= Es[i] for y in st)
                    assert nw[i] == len(st - covered), (Y, X, u, i)
                    covered |= st
            news[X] = nw
        for i, w in enumerate(W):
            diff = abs(news[2 * Y][i] - 2 * news[Y][i])
            worst = max(worst, diff)
            if u >= w.Gk:
                assert news[Y][i] == 0 and news[2 * Y][i] == 0
    I = layer_integral(sc[Y], sc[2 * Y])
    dist = l1_sorted(list(a[2 * Y].values()),
                     [v / 2 for v in a[Y].values() for _ in (0, 1)])
    assert I / (2 * Y) == dist
    sumG = sum((w.Gk for w in W), Fr(0))
    delta = 1 - (-(1 / math.log2(3)) * math.log2(1 / math.log2(3))
                 - (1 - 1 / math.log2(3)) * math.log2(1 - 1 / math.log2(3)))
    print(f"{Y:6d} {n:2d} {len(W):5d} {len(us):5d} {worst:3d}  "
          f"{float(dist):.3e} {float(I):10.3f} {float(sumG):10.3f} "
          f"{float(I / sumG):.4f} {float(dist) * Y ** delta:.3e}")
    return worst


def main():
    print("python3 -I -B collaboration/reviews/claude/two-scale/ts_levelcount.py")
    t = check_W1()
    print(f"W1/W2: integrality at the last step implies all inverse vertices "
          f"positive odd with the right valuations; b_i <= (3/2)^i-1 ({t} cases)")
    print("     Y  n words  #u  C0  ||a2Y-PaY||   integral    sum G_k  int/sumG  dist*Y^delta")
    worst = 0
    for Y in (3, 5, 9, 10, 27, 28, 50, 81, 82, 100, 243):
        worst = max(worst, run(Y, explicit=True, max_u=60))
    for Y in (500, 728, 729, 730, 1000, 2186, 2187, 2188, 6561, 19683):
        worst = max(worst, run(Y, explicit=False))
    print(f"W3 holds at every sampled level; W4 largest |new_2Y - 2 new_Y| per word = {worst}")
    print("W5 layer-cake identity holds exactly at every cap")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    main()
