"""Direct adjacent-date band of (21). Only rational comparisons are used."""
from fractions import Fraction
from math import isqrt
from pathlib import Path
import runpy

model = runpy.run_path(str(Path(__file__).with_name("compare_targets.py")))
phase, step, score, exact = (model[k] for k in ("phase", "step", "score", "exact"))
end = Fraction(2, 3)


def gap_factor(b):
    """Two to the largest gap between -j mod log2(3), 0 <= j < b."""
    points = []
    for j in range(b):
        z = Fraction(1, 2**j)
        while 3*z <= 1:
            z *= 3
        assert Fraction(1, 3) < z <= 1
        points.append(z)
    points.sort()
    points.append(3*points[0])
    ratios = [v/u for u, v in zip(points, points[1:])]
    assert all(r > 1 for r in ratios)
    return max(ratios)


def direct_band(m):
    t, N = 2*m, 1 << m
    b = max(8, isqrt(isqrt(isqrt(t))))
    R = (3**m << isqrt(isqrt(t))) // N
    lo = R >> (2*b+3)
    threshold = gap_factor(b)**-4
    B = {y for y in range(lo+1, R+1) if phase(y, m, end) > threshold}
    # Independent check of both strict arc ends without sorting phases.
    intervals = set()
    a = end / N
    while threshold*a < R:
        intervals.update(range(max(lo, int(a*threshold))+1, min(R, -(-a//1)-1)+1))
        a *= 3
    assert intervals == B
    X, reward = range(1, N+1), [0]*(t-1)+[1, 1]
    direct, counts = score(X, reward, B)
    # First enter the height interval, then use a common deterministic delay.
    delays = {}
    for y in range(1, R+1):
        z = y
        for g in range(t+1):
            if z in B:
                delays[y] = g
                break
            z = step(z)
    split = [0]*(t+1)
    for x in X:
        y = x
        for s in range(t+1):
            if y <= R:
                r = s+delays.get(y, t+1)
                if r <= t:
                    split[r] += 1
                break
            y = step(y)
    assert split == counts
    best, target, _ = exact(X, reward)
    assert direct <= best == score(X, reward, target)[0]
    print(m, t, b, R, threshold, len(B), *counts[-2:], direct, best, best-direct)


if __name__ == "__main__":
    print("m t b R lower_cut sites t-1 t direct unrestricted gap")
    for exponent in (6, 9, 12, 15, 17):
        direct_band(exponent)
