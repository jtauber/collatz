"""Exact finite controls for triples.md. No imports of project code."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod


def step(x, d=1):
    y = 3*x+d
    e = (y & -y).bit_length()-1
    return y >> e, e


def shifts(clocks):
    k, s = clocks[0]
    return tuple((j-k, t-s) for j, t in clocks[1:])


def clock_test():
    Y = 4096
    samples = {4: [], 6: []}
    for x in range(Y//2+1, Y, 2):
        _, v = step(x)
        if v not in samples:
            continue
        y, k, s = x, 0, 0
        while 1 < y <= Y:
            y, e = step(y)
            k += 1
            s += e
        if y == 1:
            samples[v].append((k, s))
    data = [samples[v] for v in (4, 6, 4)]
    raw = Counter(shifts(t) for t in product(*data))
    cells = [Counter(row) for row in data]
    grouped = Counter()
    for t in product(*cells):
        grouped[shifts(t)] += prod(c[x] for c, x in zip(cells, t))
    assert raw == grouped
    # Sum of ordinary shift differences after a shared translation.
    common = [Counter((j-10, s+4) for j, s in row) for row in data]
    translated = Counter()
    for t in product(*common):
        translated[shifts(t)] += prod(c[x] for c, x in zip(common, t))
    assert raw == translated
    print('landing triples / nonempty shift cells / central cell',
          raw.total(), len(raw), raw[((0, 0), (0, 0))])


def inverse_test():
    checks = 0
    for d in (1, 5, 7, 11, 23):
        for a in range(1, 80, 2):
            if gcd(a, 3*d) != 1:
                continue
            for H in (100, 1000, 100000):
                e = 1
                while (a << e) <= 3*H+d or (a << e) % 9 != (d+3) % 9:
                    e += 1
                v = ((a << e)-d)//3
                assert H < v < 70*H and gcd(v, 6*d) == 1
                assert step(v, d) == (a, e)
                assert (v*3-a*pow(2, e, d)) % d == 0
                checks += 1
    print('one-step anchors, d=1,5,7,11,23', checks)


def diffs(measure, r):
    # Repeated entries encode integer weights.
    return Counter(tuple(x-t[0] for x in t[1:]) for t in product(measure, repeat=r))


def laplace(measure, s):
    # Transform at s * log(2).
    return sum(Q(2)**(x*s) for x in measure)


def triple(measure, s, t):
    return prod(laplace(measure, j) for j in (s, t, -s-t))


def convolution(h, measure):
    return [x+y for x, y in product(h, measure)]


def transform_test():
    a, b = [0, 1, 3], [0, 2, 3]
    assert diffs(a, 2) == diffs(b, 2)
    assert diffs(a, 3) != diffs(b, 3)
    left, right = diffs(a, 3), diffs(b, 3)
    print('reflection, pair cells / unequal triple cells',
          len(diffs(a, 2)), sum(left[t] != right[t] for t in left.keys() | right.keys()))
    h = [[-1, 0], [-2, 0, 0], [-3, -1]]
    tests = dyadic = 0
    for measure in (a, b, [0, 0, 2, 5]):
        rows = [convolution(row, measure) for row in h]
        d = Counter((y-x, z-x) for x, y, z in product(*rows))
        for s, t in product(range(-3, 4), repeat=2):
            actual = sum(n*Q(2)**(s*y+t*z) for (y, z), n in d.items())
            factors = prod(laplace(row, j) for row, j in zip(h, (-s-t, s, t)))
            assert actual == factors*triple(measure, s, t)
            tests += 1
        for s, n in product((-1, -3, -7), range(1, 7)):
            # Exponentiate (5) with exact remainder after multiplying by 2^n.
            m = len(measure)
            rhs = laplace(measure, s << n)/m
            for j in range(n):
                y = s << j
                ratio = triple(measure, y, y)/triple(measure, 2*y, 0)
                rhs *= ratio**(1 << (n-j-1))
            assert rhs == (laplace(measure, s)/m)**(1 << n)
            dyadic += 1
    print('transformed correlations / finite dyadic identities', tests, dyadic)


def mixed_moments():
    # Keep one common component across the nine samples, including two
    # copies of the same law, and normalise each point by the same 10.
    laws = [[0, 1, 3], [0, 2, 3], [0, 1, 3]]
    frequencies = [0, 0, 0, -1, -1, 2, -4, 0, 4]
    sums = Counter()
    for law in laws:
        for t in product(law, repeat=9):
            sums[sum((x-t[0])*s for x, s in zip(t, frequencies))] += 1
    observed = sum(w*Q(2)**j for j, w in sums.items()) / 10**9
    measure = Counter()
    for law in laws:
        weight = Q(len(law), 10)**3
        measure[weight, triple(law, -1, -1)/1000, triple(law, -4, 0)/1000] += weight
    assert observed == sum(w*p*q for (_, p, q), w in measure.items())
    copies = sorted(w/a for (a, _, _), w in measure.items())
    assert copies == [1, 2]
    print('nine samples, tuples / distinct laws / multiplicities',
          sums.total(), len(measure), [int(c) for c in copies])


if __name__ == '__main__':
    clock_test()
    inverse_test()
    transform_test()
    mixed_moments()
