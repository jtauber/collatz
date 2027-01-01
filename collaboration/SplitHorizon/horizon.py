"""Exact finite checks for extending and projecting histories."""

from fractions import Fraction as Q


def transfer(row, p):
    n = 3 * len(row)
    result = [Q(0)] * n
    period = 2 * len(row)
    for e in range(1, period + 1):
        a = Q(3, 2**e) ** p / (1 - Q(1, 2 ** (period * p)))
        inv = pow(2, -e, n)
        for z, v in enumerate(row):
            result[(1 + 3 * z) * inv % n] += a * v
    return result


def lift(row, k):
    for _ in range(k):
        row = transfer(row, 2)
    return row


def loss(a, d):
    return sum(sorted(a)[: max(0, len(a) - d)])


def checks(N):
    f = [[Q(1)]]
    G = [[Q(1)]]
    M = [Q(1)]
    for n in range(1, N + 1):
        v = transfer(f[-1], 1)
        w = transfer([x * x for x in f[-1]], 2)
        f.append(v)
        G.append([x * x - y for x, y in zip(v, w)])
        M.append(sum(x * x for x in v) / len(v))
    family = [[lift(G[n - i], i) for i in range(n + 1)] for n in range(N + 1)]
    assert all(
        [sum(a) for a in zip(*family[n])] == [v * v for v in f[n]] for n in range(N + 1)
    )
    u = min(v for row in f for k, v in enumerate(row) if k % 3)
    v = min(g for row in G for k, g in enumerate(row) if k % 3)
    a = min(Q(1), u / max(f[1]))
    b = min(Q(1), a * a, v / max(G[1]), v)
    check1 = check2 = check3 = 0
    for h in range(1, N + 1):
        size = 3**h
        terminal = family[h][h]
        good = lift([Q(0), Q(1), Q(1)], h)
        for n in range(h, N + 1):
            t = 3 ** (n - h)
            for x in range(size):
                w = G[h][x]
                values = G[n][x::size]
                assert min(values) >= b * w
                assert sum(values) <= t * M[n - h] * w
                check1 += 1
                if terminal[x]:
                    assert sum(good[x::size]) == 2 * terminal[x]
                    assert max(good[x::size]) <= terminal[x]
                for i in range(h + 1):
                    assert sum(family[n][i][x::size]) <= t * M[n - h] * family[h][i][x]
                    check2 += 1
                for d in range(1, h + 1):
                    small = loss([col[x] for col in family[h]], d)
                    large = sum(
                        loss([col[y] for col in family[n][: h + 1]], d)
                        for y in range(x, 3**n, size)
                    )
                    assert large >= Q(2, 3) * t * b * small
                    check3 += 1
    print(
        "depth pairs and cells",
        check1,
        "projected rows",
        check2,
        "integrated loss inequalities",
        check3,
    )


def windows():
    count = 0
    for L in range(5, 35):
        m = L // 5
        for n in range(L, 3 * L + 1):
            starts = {min(n - L, max(0, j // m * m - 2 * m)) for j in range(n + 1)}
            assert len(starts) <= n // m + 2
            for i in range(n + 1):
                for j in range(max(0, i - m + 1), min(n, i + m) + 1):
                    b = min(n - L, max(0, j // m * m - 2 * m))
                    assert b == 0 or i >= b + m
                    assert b <= i <= b + L
                    count += 1
    print("localisation cases", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    checks(5)
    windows()
