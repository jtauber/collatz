"""One common target for two dates. Standard library, no floating point tests."""
from fractions import Fraction
from math import isqrt
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

WINDOWS = Path(__file__).resolve().parents[1] / 'CutoffBound' / 'first_windows.py'
optimiser = runpy.run_path(str(WINDOWS))
step, score, exact = (optimiser[k] for k in ('step', 'score', 'exact'))


def phase(y, m, end):
    """Fold 2^t y / (N end) into (1/3,1], for t=2m and N=2^m."""
    a, b = y << m, end
    while a > b:
        b *= 3
    assert b < 3*a and a != b   # m>=3, end=1 or 2/3: no upper endpoint
    return a / b


def preimage(B, d):
    for _ in range(d):
        B = {2*y for y in B} | {(2*y-1)//3 for y in B if y % 3 == 2}
    return B


def sweep(m, R, end, verify=False):
    """All lower cuts and common pullbacks, with each start charged at most once."""
    t, N = 2*m, 1 << m
    X, reward = range(1, N+1), [0]*(t-1)+[1, 1]
    D = isqrt(t)
    phases = {y: phase(y, m, end) for y in range((R >> 16)+1, R+1)}
    cuts = [Fraction(1, 3)] + sorted(set(phases.values()))
    ranks = {z: i for i, z in enumerate(cuts)}
    lookup = {y: ranks[z] for y, z in phases.items()}
    delta = [[[0]*len(cuts) for _ in range(2)] for _ in range(D+1)]
    for x in X:
        path = []
        for _ in range(t+D+1):
            path.append(lookup.get(x, 0))
            x = step(x)
        for d, (early, late) in enumerate(delta):
            # For a lower cut of rank k, first hit at i iff
            # max(path[d:d+i]) <= k < path[d+i].
            last = d+t
            prev = max(path[d:last-1])
            a, b = path[last-1], path[last]
            if a > prev:
                early[prev] += 1
                early[a] -= 1
                prev = a
            if b > prev:
                late[prev] += 1
                late[b] -= 1

    def replay(d, cut):
        target = preimage({y for y, z in phases.items() if z > cut}, d)
        total, by_day = score(X, reward, target)
        return total, *by_day[-2:]

    best = None
    checked = 0
    for d, (early, late) in enumerate(delta):
        a = b = 0
        for cut, da, db in zip(cuts, early, late):
            a += da
            b += db
            assert 0 <= a and 0 <= b and a+b <= N
            if verify:
                assert replay(d, cut) == (a+b, a, b)
                checked += 1
            if best is None or a+b > best[0]:
                best = (a+b, a, b, d, cut)
        assert a == b == 0
        if d == 0:
            baseline = best[0]
    total, a, b, d, cut = best
    assert replay(d, cut) == (total, a, b)
    return (baseline, d, cut, a, b, total), checked


def optimum(m):
    X, w = range(1, (1 << m)+1), [0]*(2*m-1)+[1, 1]
    total, target, _ = exact(X, w)
    assert total == score(X, w, target)[0]
    return total


def exhaustive(m):
    """Only vertices reached on the rewarded dates can improve a target."""
    X, w = range(1, (1 << m)+1), [0]*(2*m-1)+[1, 1]
    endpoints = sorted({optimiser['advance'](x, i) for x in X for i in (2*m-1, 2*m)})
    n = 1 << len(endpoints)
    best = 0
    for mask in range(n):
        B = {y for j, y in enumerate(endpoints) if mask & (1 << j)}
        best = max(best, score(X, w, B)[0])
    return best, n


def main():
    ends = (Fraction(1), Fraction(2, 3))
    checks = subsets = 0
    for m in range(3, 8):
        opt = optimum(m)
        if m <= 5:
            best, n = exhaustive(m)
            assert best == opt
            subsets += n
        for end in ends:
            row, n = sweep(m, 1 << m, end, verify=True)
            assert row[-1] <= opt
            checks += n
    print("All endpoint subsets tested for m=3..5:", subsets)
    print("All cut and pullback scores replayed for m=3..7:", checks)
    print("m t R end best_unshifted d cut hits_t-1 hits_t total unrestricted gap")
    for m in (9, 12, 15, 17):
        t, opt = 2*m, optimum(m)
        R = (3**m << isqrt(isqrt(t))) >> m
        for end in ends:
            row, _ = sweep(m, R, end)
            assert row[0] <= row[-1] <= opt
            print(m, t, R, end, *row, opt, opt-row[-1])


if __name__ == '__main__':
    main()
