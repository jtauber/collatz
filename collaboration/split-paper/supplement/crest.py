"""Exact numerical inequalities, block tests and finite collision comparisons."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import fsum, log2


def logs(x):
    z = (x - 1) / (x + 1)
    main = sum(2 * z ** (2 * i + 1) / (2 * i + 1) for i in range(45))
    err = 2 * abs(z) ** 91 / (91 * (1 - z * z))
    return main - err, main + err


def bits(x):
    a, b = logs(x)
    c, d = logs(Q(2))
    bounds = [u / v for u in (a, b) for v in (c, d)]
    return min(bounds), max(bounds)


def entropy_lower(x):
    return x * bits(x)[0] - (x - 1) * bits(x - 1)[1]


def rate():
    x, y = Q(148431, 100000), Q(164179413, 100000000)
    l, u = bits(Q(3))
    assert x < l < u < y
    assert entropy_lower(y) > u
    # The prefix fraction decreases with kappa.
    frac = 2 * (y - l) / (2 * (y - l) + (l - x))
    cost = frac * (x - entropy_lower(x))
    assert cost < Q(6999319648, 10**11) < -bits(Q(95264249, 10**8))[1]
    assert cost * Q(142871, 10000) < 1
    print("H(y) - kappa exceeds", int((entropy_lower(y) - u) * 10**12), "times 10^-12")
    print("prefix fraction below", int(frac * 10**10 + 1), "times 10^-10")
    print("rate in bits below", int(cost * 10**11 + 1), "times 10^-11")
    print("base > 0.95264249, guesses per bit > 14.2871")


def blocks(k, s):
    for cut in combinations(range(1, s), k - 1):
        a = (0,) + cut + (s,)
        yield tuple(b - c for b, c in zip(a[1:], a))


def offset(w):
    # Numerator in F_w(0), with denominator 2^sum(w).
    t = n = 0
    for e in w[::-1]:
        n = 3 * n + (1 << t)
        t += e
    return n


def block_test(k, s, N):
    W = list(blocks(k, s))
    Q0 = 3**k
    B = 2**s
    c = [offset(w) for w in W]
    assert len(set(c)) == len(W)
    nums = [0]
    prev = 0
    last = 0
    for j in range(1, N + 1):
        nums = [x * B + Q0 ** (j - 1) * d for x in nums for d in c]
        assert len(set(nums)) == len(W) ** j
        if j <= 2:
            direct = [offset(sum(ws, ())) for ws in product(W, repeat=j)]
            assert nums == direct
        fine = Q0 ** (4 * j)
        assert max(nums) < fine
        cells = Counter(x % Q0**j for x in nums)
        H = log2(len(nums)) - fsum(v * log2(v) for v in cells.values()) / len(nums)
        inc = H - prev
        assert inc >= last - 1e-10
        assert inc <= min(log2(Q0), log2(len(W))) + 1e-10
        prev, last = H, inc
    print(
        "k,s,blocks,words,cells",
        k,
        s,
        N,
        len(nums),
        len(cells),
        "last entropy increment %.8f" % inc,
    )


def transfer(g, p):
    N = 3 * len(g)
    out = [Q(0)] * N
    P = 2 * len(g)
    for e in range(1, P + 1):
        factor = Q(3, 2**e) ** p / (1 - Q(1, 2 ** (p * P)))
        inv = pow(2, -e, N)
        for z, v in enumerate(g):
            out[(1 + 3 * z) * inv % N] += factor * v
    return out


def rows(N):
    f = [[Q(1)]]
    G = [[Q(1)]]
    for i in range(1, N + 1):
        u = transfer(f[-1], 1)
        v = transfer([x * x for x in f[-1]], 2)
        f.append(u)
        G.append([x * x - y for x, y in zip(u, v)])
    # Uniform floor for this finite check only. Forbid a single first
    # exponent by removing the largest possible individual contribution.
    c = Q(1)
    for j in range(1, N + 1):
        mod = 3**j
        for y in range(mod):
            if y % 3:
                largest = max(
                    Q(3, 2**e) * f[j - 1][((2**e * y - 1) % mod) // 3]
                    for e in range(1, 2 * mod // 3 + 1)
                    if (2**e * y - 1) % 3 == 0
                )
                c = min(c, f[j][y] - largest, G[j][y])
    assert c > 0
    count = 0
    for n in range(1, N + 1):
        p = []
        for i in range(n + 1):
            v = G[n - i]
            for _ in range(i):
                v = transfer(v, 2)
            p.append(v)
        assert [sum(t) for t in zip(*p)] == [v * v for v in f[n]]
        for d in range(1, n + 1):
            for w in product(range(1, 4), repeat=d):
                g = [Q(1)]
                for e in w:
                    g.append(g[-1] * Q(3, 2**e))
                root = offset(w) * pow(2, -sum(w), 3**n)
                for z in range(3 ** (n - d)):
                    if n > d and z % 3 == 0:
                        continue
                    y = (
                        root + g[d].numerator * pow(g[d].denominator, -1, 3**n) * z
                    ) % 3**n
                    for a in range(1, d + 1):
                        for i in range(d + 1):
                            v = c * c * g[i] * g[a] if i < a else c * g[i] ** 2
                            assert p[i][y] >= v
                            count += 1
    print("finite row checks", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    rate()
    for k, s, N in [(2, 3, 7), (2, 5, 6), (2, 10, 5), (2, 11, 5), (3, 6, 5)]:
        block_test(k, s, N)
    rows(4)
