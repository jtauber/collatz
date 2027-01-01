"""Reproduce the exact rank and phase checks. Python 3, standard library."""

from math import comb
from fractions import Fraction as Q
from itertools import product
from collections import Counter


def survival_cap(n, base, reverse):
    """Direct occupation counts by total exponent and number of successes."""
    barrier = [(3**k).bit_length() - 1 for k in range(n + 1)]
    cap = barrier[-1] + 1
    den = base ** (cap - 1)
    weights = [(base - 1) * base ** (cap - 1 - j) for j in range(1, cap)] + [1]
    assert sum(weights) == den
    pts = {(0, 0): 1}
    out = [[Q(1)]]
    for k in range(1, n + 1):
        more = Counter()
        for (total, count), mass in pts.items():
            for e, m in enumerate(weights, 1):
                s = min(cap, total + e)
                more[s, count + ((s <= barrier[k]) != reverse)] += mass * m
        pts = more
        row = [0] * (k + 1)
        for (_, j), mass in pts.items():
            row[j] += mass
        assert sum(row) == den**k
        out.append([Q(mass, den**k) for mass in row])
    return out


def overlap(k):
    s = (3**k).bit_length() - 1
    a = b = 0
    z = 1
    for j in range(k):
        a += z
        b += z * 3**j
        z = z * (s - j) // (j + 1)
    return 1 - Q(a, 2**s) + Q(b, 4**s)


def exp_series(a):
    s = [Q(1)]
    for k in range(1, len(a)):
        s.append(sum(s[j] * a[k - j] for j in range(k)) / k)
    return s


def exact(N):
    C = [0] + [overlap(k) for k in range(1, N + 1)]
    U = exp_series(C)
    V = exp_series([2 - c for c in C])
    past = survival_cap(N, 4, True)
    future = survival_cap(N, 2, False)
    hits = 0
    for n in range(N + 1):
        row = [Q(0)] * (n + 1)
        for i in range(n + 1):
            for j, u in enumerate(past[i]):
                for k, v in enumerate(future[n - i]):
                    row[j + k] += u * v
        assert sum(row) == n + 1
        assert row == [U[s] * V[n - s] for s in range(n + 1)]
        for d in range(1, n + 1):
            assert sum(row[d:]) == sum(U[s] * V[n - s] for s in range(d, n + 1))
            hits += 1
        if n in [2, 3, 5, 10, 20, 30]:
            print(
                "n",
                n,
                "risk(d=1,2,n)",
                *(float(sum(row[d:]) / (n + 1)) for d in (1, 2, n)),
            )
    print("full geometric laws, exact tests", hits)


def direct(n):
    # Finite letter restriction without renormalisation. Each e has mass 2^-e.
    L = 4
    a = sum(Q(1, 2**e) for e in range(1, L + 1))
    b = sum(Q(3, 4**e) for e in range(1, L + 1))
    small = 0
    rank = [0] * (n + 1)
    for w in product(range(1, L + 1), repeat=n):
        t = 0
        gains = [1 << (L * n)]
        for i, e in enumerate(w, 1):
            t += e
            gains.append(3**i << (L * n - t))
        wt = 1 << (L * n - t)
        small += min(gains[0], gains[-1]) * wt
        for j, g in enumerate(sorted(gains, reverse=True)):
            rank[j] += g * wt
    return (
        Q(small, 1 << (2 * L * n)),
        [Q(x, 1 << (2 * L * n)) for x in rank],
        a**n + b**n,
    )


def restricted(N):
    C = [0]
    D = [0]
    for n in range(1, N + 1):
        c, row, z = direct(n)
        C.append(c)
        D.append(z - c)
        U, V = exp_series(C), exp_series(D)
        assert row == [U[j] * V[n - j] for j in range(n + 1)]
    print("direct restricted word checks", sum(4**k for k in range(1, N + 1)))


def tails(N):
    # Scaled integer numerators for P(Bin(s,p)<k), s=floor(k log2(3)).
    s = 0
    f = g = 0
    C = [0]
    S = [0]
    P = 1
    for k in range(1, N + 1):
        a = comb(s, k - 1)
        f += a
        g += a * P
        goal = (3**k).bit_length() - 1
        while s < goal:
            f = 2 * f - a
            g = 4 * g - 3 * a * P
            s += 1
            a = a * s // (s - k + 1)
        P *= 3
        S.append(2 * s)
        C.append(((2**s - f) << s) + g)
        if k <= 50:
            assert Q(C[k], 1 << S[k]) == overlap(k)
    return S, C


def target(N):
    S, C = tails(N)
    U = [1]
    cum = [1 << S[N]]
    for k in range(1, N + 1):
        v = sum((U[j] * C[k - j]) << (S[k] - S[j] - S[k - j]) for j in range(k))
        x, r = divmod(v, k)
        assert not r
        U.append(x)
        cum.append(cum[-1] + (x << (S[N] - S[k])))
    lo = cum[-1]
    hi = lo + ((20 * 19 ** (N + 1) << S[N]) // 20 ** (N + 1)) + 1
    assert (hi - lo) * 10**34 < (1 << S[N])
    print(
        "U(1)",
        lo / 2 ** S[N],
        hi / 2 ** S[N],
        "bounds differ by",
        (hi - lo) / 2 ** S[N],
    )
    # Square the positive sides of 20*sqrt(3) < 19*(2*sqrt(2)-1).
    assert (
        20**2 * 3 < (19**2 * 9) and (19**2 * 9 - 20**2 * 3) ** 2 > (19**2 * 4) ** 2 * 2
    )
    for d in [1, 2, 3, 10, 20, 50, 100]:
        print("B_inf", d, (lo - cum[d - 1]) / lo, (hi - cum[d - 1]) / hi)
    print(
        "partial sum of mean excess rank",
        sum(x << (S[N] - S[j]) for j, x in enumerate(C)) / 2 ** S[N],
    )
    for m in [2, 10, 20, 100, 1000, 1024, 2**20, 2**32, 2**64, 2**100]:
        d = next((k + 1 for k, x in enumerate(cum) if m * (hi - x) <= hi), None)
        assert d is not None
        assert m * (lo - cum[d - 2]) > lo
        print(
            m,
            d,
            "risk before and at threshold in units of target",
            m * (lo - cum[d - 2]) / lo,
            m * (hi - cum[d - 1]) / hi,
        )


def oscillation():
    """Enclose the sum of absolute nonconstant Fourier coefficients / mean."""

    def logbounds(x):
        z = (x - 1) / (x + 1)
        w = sum(2 * z ** (2 * i + 1) / (2 * i + 1) for i in range(32))
        err = 2 * abs(z) ** 65 / (65 * (1 - z * z))
        return w - err, w + err

    scale = 10**15
    a = 1584962500721156
    lo, hi = Q(a, scale), Q(a + 1, scale)
    l2, u2 = logbounds(Q(2))
    l3, u3 = logbounds(Q(3))
    assert lo < l3 / u2 <= u3 / l2 < hi
    # h(x)=x log x-(x-1)log(x-1) increases on x>1.
    hmin = lo * logbounds(lo)[0] - (lo - 1) * logbounds(lo - 1)[1]
    hmax = hi * logbounds(hi)[1] - (hi - 1) * logbounds(hi - 1)[0]
    assert logbounds(Q(946, 1000))[1] < hmin - u3
    assert hmax - l3 < logbounds(Q(947, 1000))[0]
    assert u2 < Q(694, 1000)
    assert Q(694, 1000) ** 2 / (16 * Q(314, 100) ** 2) < Q(306, 100000)
    assert Q(54, 1000) ** 2 < 4 * Q(946, 1000) * Q(28, 1000) ** 2
    # Lower chord endpoints for sin(pi*x), x=0,1/8,...,1/2.
    assert 2 * Q(707, 1000) ** 2 < 1
    assert 2 - 4 * Q(382, 1000) ** 2 > 0 and (2 - 4 * Q(382, 1000) ** 2) ** 2 > 2
    assert (4 * Q(923, 1000) ** 2 - 2) ** 2 < 2
    levels = (0, 382, 707, 923, 1000)
    grid = 10**9

    def arc(m):
        v = (m * a) % scale
        dist = max(0, min(v, scale - v) - m)
        i, u = divmod(8 * dist, scale)
        return (levels[i] * (scale - u) + levels[i + 1] * u) * grid // (1000 * scale)

    K, J = 100, 500
    weights = [int(grid * overlap(k) * Q(1000, 947) ** k / k) for k in range(1, K + 1)]
    bound = Q(1, J)
    for j in range(1, J + 1):
        x = Q(
            sum(2 * w * arc(j * k) ** 2 for k, w in enumerate(weights, 1)) // grid**2,
            grid,
        )
        poly = term = Q(1)
        for i in range(1, 9):
            term *= x / i
            poly += term
        factor = min(Q(1), Q(28 * grid, 1000 * arc(j))) if arc(j) else Q(1)
        y = factor / (j * j * poly)
        bound += Q(int(grid * y) + 1, grid)
    bound *= 2 * Q(306, 100000)
    assert bound < Q(45404, 10**9) < Q(1, 20000)
    print(
        "relative Fourier bound, rounded up in parts per billion",
        int(bound * 10**9) + 1,
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    exact(30)
    restricted(7)
    target(1600)
    oscillation()
