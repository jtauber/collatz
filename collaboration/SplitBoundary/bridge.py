"""Prediction errors of the Q5 bridge. Exhaustive finite quotient checks."""
from fractions import Fraction
from functools import lru_cache
from math import floor, fsum, log, log1p


def budgets(nmax):
    lo, hi = 1.6, 1.7
    for _ in range(60):
        a = (lo + hi) / 2
        if a * log(a) - (a-1) * log(a-1) < log(3):
            lo = a
        else:
            hi = a
    beta = 1.5 / log(a/(a-1))
    return [floor(a*n + beta*log1p(n)) for n in range(nmax+1)]


def lookup(levels, layer, x):
    if layer < 0:
        return 0
    return levels[min(layer, len(levels)-1)][x]


def advance(old, prev_cost, d, one):
    """Mass at each integer floor by a circuit of divisions by 2."""
    size = 3 * len(prev_cost)
    half = (size+1)//2
    length = 2*size//3
    cap = len(old)-1 + d-1
    levels = [[0]*size for _ in range(cap+1)]
    cost = [float('inf')]*size
    y = 1
    value = 0
    best = float('inf')
    quarter = one / 4
    factor = 4**(d-1)
    for turn in range(2):
        for _ in range(length):
            value *= quarter
            best += 1
            if y % 3 == 1:
                value += factor * old[-1][y//3]
                best = min(best, 1 + prev_cost[y//3])
            y = y * half % size
            levels[-1][y] = value
            cost[y] = best
        assert y == 1
        if turn == 0:
            value /= 1 - quarter**length
            initial = value, best
    assert (value, best) == initial
    for l in reversed(range(cap)):
        row = levels[l]
        for y in range(size):
            if y % 3 == 0:
                continue
            value = quarter * levels[l+1][y]
            if y % 3 == 1:
                value += factor * lookup(old, l+1-d, y//3)
            row[y * half % size] = value
    return levels, cost


def mix(levels, one):
    cap = len(levels)-1
    result = levels[cap].copy()
    for l in reversed(range(cap)):
        result = [(15*a+b) * (one/16) for a, b in zip(levels[l], result)]
    return result


def direct(n, s, rows):
    """Independent prefix sum with periodic infinite tails, including (6)."""
    means = [[sum(layer)/3**k for layer in levels]
             for k, levels in enumerate(rows)]

    @lru_cache(None)
    def prefix(k, j, l, x):
        if l < 0:
            return 0
        if j == 0:
            return means[k][l]
        size = 3**j
        period = 2*size//3
        d = s[k]-s[k-1]
        cap = s[k-1] - (k-1)
        first = max(1, cap+d-l)
        total = 0
        for e in range(1, first+period):
            y = pow(2, e, size)*x % size
            if y % 3 != 1:
                continue
            val = prefix(k-1, j-1, min(cap, l+e-d), y//3)
            term = Fraction(4)**(d-e)*val
            if e >= first:
                term /= 1-Fraction(1, 4)**period
            total += term
        return total

    checks = 0
    for j in range(1, n+1):
        for x in range(3**j):
            if not x % 3:
                continue
            for l, row in enumerate(rows[n]):
                assert prefix(n, j, l, x) == sum(row[x::3**j])/3**(n-j)
                checks += 1
    return checks


def predictions(n, mass, cost, s):
    size = 3**n
    units = [x for x in range(size) if x % 3]
    assert all(4.0**(s[n]-cost[x])*16.0**(n-s[n]) <= mass[x] * (1+1e-12)
               for x in units)
    layers = [mass]
    for j in reversed(range(1, n)):
        width = 3**j
        levels = layers[-1]
        layers.append([sum(levels[x::width]) / 3 for x in range(width)])
    layers.append([(layers[-1][1]+layers[-1][2])/2])
    layers.reverse()
    mean = layers[0][0]
    energy = [0.0]
    initial = 0.0
    minimum = 1.0
    for j in range(n):
        width = 3**j
        new = [0.0]*(3*width)
        for x, val in enumerate(layers[j]):
            if j and x % 3 == 0:
                continue
            children = range(x, 3*width, width) if j else (1, 2)
            ratios = [layers[j+1][z]/val for z in children]
            assert min(ratios) >= 4**-4 and abs(sum(ratios)-len(ratios)) < 1e-12
            minimum = min(minimum, *ratios)
            bias = sum((r-1)**2 for r in ratios)/len(ratios)
            for z in children:
                new[z] = energy[x]+bias
        energy = new
        if j+1 == n//2:
            initial = fsum(energy)/(2*width)
    full = fsum(energy)/len(units)
    divergence = fsum(log(mean/mass[x]) for x in units)/len(units)
    assert abs(mean - fsum(mass)/len(units)) < 1e-10
    print(f"{n:2d} {s[n]:3d} {mean:10.6f} {initial:10.6f} {full-initial:10.6f}"
          f" {full:10.6f} {max(energy):10.6f} {divergence:10.6f} {minimum:10.6f}")


def main():
    s = budgets(10)
    rows = [[[Fraction(1)]]]
    cost = [0]
    checks = 0
    for n in range(1, 5):
        row, cost = advance(rows[-1], cost, s[n]-s[n-1], Fraction(1))
        rows.append(row)
        checks += direct(n, s, rows)
    print(f"exact conditional floor means through depth 4: {checks} passed")
    print(" n s_n    mean(Y)      first       late     E_U(A)     max(A)   KL(U||Y)  min ratio")
    row, cost = [[1.0]], [0]
    for n in range(1, len(s)):
        row, cost = advance(row, cost, s[n]-s[n-1], 1.0)
        mass = mix(row, 1.0)
        if n <= 4:
            assert max(abs(x-y) for x, y in zip(mass, mix(rows[n], Fraction(1)))) < 1e-12
        predictions(n, mass, cost, s)


if __name__ == "__main__":
    main()
