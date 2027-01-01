"""Finite controls for boundary.md and delays.md. No imports of project code.

Enumerate complete small octaves. All comparisons use integers or fractions.
No test of a convergence rate, the limiting prediction law or an external input.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from functools import cache


def step(x):
    n = 3*x+1
    e = (n & -n).bit_length()-1
    return n >> e, e


@cache
def clocks(x):
    if x == 1:
        return 0, 0
    y, e = step(x)
    k, s = clocks(y)
    return 1+k, s+e


@cache
def long(k, cap):
    # k > log_2(cap)/(2-log_2(3)).
    return 4**k > cap*3**k


def octave(Y):
    return range(Y//2 + 1, Y, 2)


def boundaries():
    # Exhaust all integer thresholds on one octave, including those at the
    # entry value and one below. Also stop at an earlier record to exercise
    # the convention for missing entries in a finite prefix.
    Y = 512
    actual = missing = 0
    for x in octave(Y):
        path = [(x, 0)]
        while path[-1][0] != 1:
            y, s = path[-1]
            z, e = step(y)
            path.append((z, s+e))
        for stop in {len(path)-1, next(j for j, (z, _) in enumerate(path) if z < x)}:
            for H in range(1, Y+1):
                i = next((j for j in range(stop+1) if path[j][0] <= H), None)
                j = stop if i is None else i
                y, s = path[j]
                assert y*2**s >= x*3**j
                k1, s1 = 0, 0
                if i is not None:
                    if j:
                        assert H < path[j-1][0] and H < y * 2**(s-path[j-1][1])
                    else:
                        assert y == x <= H
                    while y != path[stop][0]:
                        y, e = step(y)
                        k1 += 1
                        s1 += e
                    if stop == len(path)-1:
                        assert (k1, s1) == clocks(path[j][0])
                        actual += 1
                else:
                    missing += 1
                assert (j+k1, s+s1) == (stop, path[stop][1])
    assert missing > 0
    print('full path threshold checks / missing in truncated paths', actual, missing)


def predictors():
    print('sqrt cap prediction, L / starts / long / majority / remaining rule / best given entry')
    for L in (8, 12, 16, 18):
        Y, H = 1 << L, 1 << (L//2)
        groups = defaultdict(Counter)
        right = total = positives = 0
        for x in octave(Y):
            y, j, s = x, 0, 0
            while y > H:
                y, e = step(y)
                j += 1
                s += e
            k, t = clocks(y)
            assert clocks(x) == (j+k, s+t)
            truth = long(j+k, Y)
            groups[y][truth] += 1
            right += truth == long(k, H)
            total += 1
            positives += truth
        best = sum(max(counts.values()) for counts in groups.values())
        majority = max(positives, total-positives)
        assert max(majority, right) <= best <= total
        print(L, total, positives, majority, right, best)


def route(x, Y, M, a):
    """Stop at a landing, exit or repeat. M=0 requests exit."""
    y, k, s, seen = x, 0, 0, set()
    while M < y <= Y and y not in seen:
        seen.add(y)
        y, e = step(y)
        k += 1
        s += e
    if y == a or (M == 0 and y > Y):
        return y, k, s
    return None


def split(x, Y, H, M, a):
    y, k, s = x, 0, 0
    ratio = Q(1)
    while y > H:
        if y > Y:
            return None, 'early'
        ratio *= Q(3*y+1, 3*y)
        y, e = step(y)
        s += e
        k += 1
    assert ratio == Q((1 << s)*y, 3**k*x)
    end = route(y, Y, M, a)
    if not end:
        return None, 'failed'
    z, j, t = end
    assert ratio*Q((1 << t)*z, 3**j*y) == Q((1 << (s+t))*z, 3**(k+j)*x)
    return (z, k+j, s+t), 'ok'


def labels():
    # Non-asymptotic H here to see exits after entry and filtered landings.
    Y, H = 1 << 16, 1 << 12
    print('M a / accepted v4 v6 / early v4 v6 / pairs / window pairs')
    for M, a in [(1, 1), (13, 5), (21, 7), (0, 0)]:
        counts = {4: Counter(), 6: Counter()}
        early = Counter()
        for x in octave(Y):
            _, v = step(x)
            if v not in counts:
                continue
            observed = route(x, Y, M, a)
            parts, kind = split(x, Y, H, M, a)
            if kind == 'early':
                early[v] += 1
                assert (M == 0) == bool(observed)
            else:
                assert parts == observed
                if parts:
                    counts[v][parts] += 1
        f, g = counts.values()
        pairs = sum(n*g[label] for label, n in f.items())
        # Averaging g over the shift window versus testing the pair difference.
        # Here delta=1/2, L=16. Check the strip by squaring, without logs.
        def allowed(p, q):
            return abs(p) <= 2 and Q(1, 2) <= (Q(2)**q / Q(3)**p)**2 <= 2
        shifts = {(p, q) for p in range(-2, 3) for q in range(-5, 6) if allowed(p, q)}
        assert len(shifts) == 5
        windows = sum(n*g[y, k+p, s+q] for (y, k, s), n in f.items()
                      for p, q in shifts)
        direct = sum(n*m for (y, k, s), n in f.items() for (z, j, t), m in g.items()
                     if y == z and allowed(j-k, t-s))
        assert direct == windows >= pairs
        print(M, a, f.total(), g.total(), early[4], early[6], pairs, windows)


def gains(v, J=11, maximum=20):
    # Finite letter law with a total cutoff. Each word accepts U in (1/2, hi].
    mass = Counter()
    for w in range(v+J-1, maximum+1):
        for inner in combinations(range(v+1, w), J-2):
            dates = (v, *inner, w)
            hi = min([Q(1)] + [Q(2**d, 3**j) for j, d in enumerate(dates, 1)])
            if hi > Q(1, 2):
                mass[hi] += Q(1, 2**(w-v))
    return mass


def overlap():
    # Integrate in U=2^t, dividing the answer by 2 log(2). Compare a sum
    # over pairs of accepted intervals with integration over disjoint cells.
    masks = gains(4), gains(6)
    assert all(len(mask) > 1 for mask in masks)
    def value(r, s):
        left, right = [{factor*h: m for h, m in mask.items()}
                       for factor, mask in zip((r, s), masks)]
        bottom = max(r, s)/2
        pairs = sum(m*n*max(0, min(a, b)**2-bottom**2)
                    for a, m in left.items() for b, n in right.items())/(r*s)
        cuts = sorted({bottom} | {u for u in (*left, *right) if u > bottom})
        integral = Q(0)
        for a, b in zip(cuts, cuts[1:]):
            lmass, rmass = [sum(n for h, n in mask.items() if h >= b)
                            for mask in (left, right)]
            integral += (b*b-a*a)*lmass*rmass/(r*s)
        assert pairs == integral
        return integral
    factors = [Q(1), Q(4, 3), Q(7, 5), Q(2), Q(3)]
    for r, s in product(factors, repeat=2):
        v = value(r, s)
        assert (v > 0) == (max(r, s) < 2*min(r, s))
        assert v == value(3*r, 3*s)
    print('overlap shift pairs / truncated A(0,0) divided by 2 log(2)',
          len(factors)**2, value(Q(1), Q(1)))


def outgoing():
    # First exits from a smaller octave, deliberately near enough to the cap
    # to obtain multiple examples of distinct routes with a shared exit.
    Y = 1 << 15
    routes = defaultdict(list)
    for z in octave(Y//4):
        answer = route(z, Y, 0, 0)
        if answer:
            y, k, s = answer
            assert (Y+1)*2**k < (z+1)*3**k
            assert Y < y and 2*(y+1) <= 3*(Y+1)
            routes[y].append(k)
    unequal = checks = 0
    for dates in routes.values():
        for d, e in product(dates, repeat=2):
            unequal += d != e
            for u in (-2, 0, 1, 23):
                # The product exponent in odd dates, clearing denominators.
                assert 2*((u-d)**2+(u-e)**2) == (2*u-d-e)**2+(d-e)**2
                checks += 1
    assert unequal
    print('shared exit, unequal date pairs / square completions', unequal, checks)


if __name__ == '__main__':
    boundaries()
    predictors()
    labels()
    overlap()
    outgoing()
