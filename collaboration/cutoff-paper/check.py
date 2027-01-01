"""Exact finite checks for consecutive distributions. Run with Python 3."""
from collections import Counter
from fractions import Fraction


def step(x):
    return (3 * x + 1 if x % 2 else x) // 2


def band(n, t, y):
    """Test 4 N 3^j < 5 y 2^t <= 6 N 3^j for an integer j."""
    a, b = 5 * (y << t), n
    while a <= 4 * b:
        a *= 3
    while a > 6 * b:
        b *= 3
    return 4 * b < a <= 6 * b


def check(n, horizon):
    initial = range(4 * n // 5 + 1, n + 1)
    hist = Counter(initial)
    size = len(initial)
    prev = size
    mismatch = overlap = 0
    early = late = None
    for t in range(horizon + 1):
        after = Counter()
        for y, count in hist.items():
            after[step(y)] += count
        matched = hist & after
        distance = size - sum(matched.values())
        assert distance == sum(abs(hist[y] - after[y]) for y in hist.keys() | after.keys()) // 2
        assert 0 <= distance <= prev
        prev = distance
        common = sum(k for y, k in matched.items() if y not in (1, 2))
        overlap = max(overlap, common)
        contrast = 0
        for y in hist.keys() | after.keys():
            if band(n, t, y):
                assert not band(n, t + 1, y)
                contrast += hist[y] - after[y]
        assert abs(contrast) <= distance
        mismatch = max(mismatch, distance - contrast)
        if t == horizon - 1:
            early = (distance, contrast)
        if t == horizon:
            late = (distance, contrast)
        hist = after
    # Compare with direct orbits and the exact product identity at the last two dates.
    direct = [Counter(), Counter()]
    for x in initial:
        y, num, den, odd = x, 1, 1, 0
        for t in range(horizon + 1):
            if t >= horizon - 1:
                direct[t - horizon + 1][y] += 1
                assert (y << t) * den == x * 3**odd * num
            if y % 2:
                num *= 3 * y + 1
                den *= 3 * y
                odd += 1
            y = step(y)
        extra = 0
        while y not in (1, 2) and extra < 1000:
            y = step(y)
            extra += 1
        assert y in (1, 2)  # Justifies treating only 1 and 2 as periodic in this test.
    assert size - sum((direct[0] & direct[1]).values()) == early[0]
    assert sum(k for y, k in direct[1].items() if band(n, horizon, y)) - sum(
        k for y, k in hist.items() if band(n, horizon, y)
    ) == late[1]
    return size, *late, overlap, mismatch


if __name__ == "__main__":
    # Independent grid test, including negative j and both interval boundaries.
    for n in range(1, 36):
        for y in range(1, 51):
            for t in range(9):
                z = 5 * (y << t)
                expected = any(4 * n * 3**(j+4) < z * 81 <= 6 * n * 3**(j+4)
                               for j in range(-4, 12))
                assert band(n, t, y) == expected
    # exp(.165) <= 1/(1-.165) < 6/5 by the power series.
    assert 1 / (1 - Fraction(165, 1000)) < Fraction(6, 5)
    print("m starts unmatched_at_5m contrast_at_5m max_nonperiodic_overlap max_unmatched_minus_contrast")
    for m in (5, 8, 10, 12, 14, 16):
        print(m, *check(2**m, 5 * m))
