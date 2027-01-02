"""Threshold tests and an independent parity computation for the interval rows."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")
tables = run_path(str(Path(__file__).with_name("occupation.py")))
stats = Counter()


def parity_rows(t):
    out = defaultdict(set)
    for a in range(2**t):
        y = 3*a-1
        first = t
        last = -1
        weight = 0
        for i in range(t):
            if y % 2:
                first = min(first, i)
                last = i
                weight += 1
                y = 3*y+1
            y //= 2
        if first <= 1 and (t-1-last) % 2 == 0:
            out[weight].add(a)
    return out


def row(t, b, r):
    # Solve the congruence directly for the lift a, then move to the
    # unique integer in its class for which 0 <= h < 3**b.
    m = 3**b
    q = 2**t
    inverse = pow(3*m, -1, q)
    for cuts in combinations(range(1, t), b-1):
        cs = (0,)+cuts+(t,)
        v = [j-i for i, j in zip(cs, cs[1:])]
        d = 1-v[0] % 2
        v[0] -= d
        numerator = sum(3**i << (t-d-sum(v[:i+1])) for i in range(b))
        A = (numerator << d)-m
        a = -A*inverse % q
        h, rem = divmod(3*m*a+A-q*(3*r-1), 3*q)
        assert not rem
        a -= (h//m)*q
        assert 0 <= 3*m*a+A-q*(3*r-1) < 3*q*m
        yield a


def binary():
    for t in range(1, 16):
        parity = parity_rows(t)
        for b in range(1, t+1):
            for r in (0, 3**b-1):
                z = list(row(t, b, r))
                assert max(z)-min(z) < 2**(t+1)
                assert {a % 2**t for a in z} == parity[b]
                assert len(z) == len(parity[b]) == comb(t-1, b-1)
                stats["row offsets"] += len(z)


def profile(B, H):
    # Return exactly the numbers of threshold exceedances on entire intervals.
    out = {}
    M = len(B)
    for s in range(min(B)-1, max(B)+1):
        g = [i for i, y in enumerate(B) if y <= s]
        if g:
            out[s] = sum(max(0, j-i-H) for i, j in zip(g, g[1:]+[g[0]+M]))
        else:
            out[s] = M
    return out


def cyclic(B, A):
    N = len(B)
    return [min(B[(u+a) % N] for a in A) for u in range(N)]


def local():
    costs = tables["histograms"](12)
    maxima = {}
    for n in range(1, 13):
        M = 3**(n-1)
        s, _ = tables["thresholds"](n)
        B = [costs[n][3*u-1]-s for u in range(M)]
        assert B[0] == n-s
        p = profile(B, 1)
        # Indicators generate all integer layers by addition.
        for k, shift in [(30, 0), (810, 2)]:
            delta = Counter()
            for u, x in enumerate(B):
                y = B[(u+shift if shift else 2*u) % M]
                delta[min(x, y)] += 1
                delta[max(x, y)] -= 1
            err = 0
            for t, val in p.items():
                err += delta[t]
                assert err <= k*(val-p.get(t+(15 if shift else 5), 0))
                stats["permutation layers"] += 1

        for H in (2, 4, 16, 64, 256, 1024):
            q = profile(B, H)
            if n <= 8:
                vals = Counter(cyclic(B, range(min(M, H))))
                assert all(q[t] == sum(m for x, m in vals.items() if x > t) for t in p)
            # Sharp constant on this table for the integral divided by p(l).
            cost = 0
            for t in reversed(p):
                cost += p[t]-q[t]
                if p[t]:
                    score = Fraction(cost, p[t])
                    maxima[H] = max(maxima.get(H, (0,)), (score, n, t))
                    stats["layer starts"] += 1
            if n == 12:
                print("length", H, "largest finite ratio", *maxima[H],
                      "tail at zero", q.get(0, 0), "of", M)
        if n <= 10:
            for b in range(1, 6):
                offsets = list(row(2*b, b, 0))
                Z = cyclic(B, offsets)
                q = profile(B, max(offsets)-min(offsets)+1)
                for t in p:
                    assert q[t] <= sum(y > t for y in Z) <= p[t]
                    stats["middle row layers"] += 1
                if n == 10:
                    print("row", b, "offsets", len(offsets), "diameter",
                          max(offsets)-min(offsets), "excess sum", sum(max(0, i) for i in Z))


if __name__ == "__main__":
    binary()
    local()
    print(dict(sorted(stats.items())))
