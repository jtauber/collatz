"""Finite diagnostics for the quotient prediction note. Standard library only."""
from collections import Counter, defaultdict
from math import (ceil, comb, erfc, exp, floor, gcd, hypot, log, log2,
                  pi, sqrt)
from itertools import product

alpha = log2(3)
mu = 2 - alpha
gamma = mu / alpha
K = mu * log(2) / sqrt(2*pi)


def entrances(N, R):
    ans = defaultdict(Counter)
    for x in range(1, N+1):
        t = j = 0
        y = x
        while y > R:
            assert t < 2000
            j += y % 2
            y = (3*y+1)//2 if y % 2 else y//2
            t += 1
        ans[y][t, j] += 1
    assert sum(map(lambda a: sum(a.values()), ans.values())) == N
    return ans


def key(kind, t, j):
    if kind == 'pair':
        return t, j
    if kind == 'torus':
        return (t+j) % 4, (t-j) % 5
    a, b = kind
    assert gcd(a, b) == 1
    return a*t+b*j


def grid(N, y, L):
    # Truncated at |v|<=10 and x<=42. At x=0 test the boundary by integers.
    T = sqrt(L)
    p = log2(N/y)
    for t in range(ceil(L-10*T/gamma), floor(L+10*T/gamma)+1):
        v = gamma*(t-L)/T
        for j in range(floor((t-p)/alpha)-1, ceil((t-p+42)/alpha)+1):
            x = p-t+alpha*j
            if abs(x) < 1e-8:
                a = N * 2**max(0, -t) * 3**max(0, j)
                b = y * 2**max(t, 0) * 3**max(-j, 0)
                if a < b:
                    continue
                x = max(x, 0)
            if 0 <= x <= 42:
                yield t, j, K*2**(-x)*exp(-v*v/2)


def brute(counts, kind):
    groups = Counter()
    for (t, j), n in counts.items():
        groups[key(kind, t, j)] += n
    return groups


def policy():
    N, R = 2**17, 64
    L = 2*log2(N/R)/mu
    laws = entrances(N, R)
    kinds = ['pair', (1, 0), (1, -2), (2, -3), (3, -5), 'torus']
    totals = {k: Counter() for k in kinds}
    points = 0
    for y, law in sorted(laws.items()):
        scores = {k: Counter() for k in kinds}
        for t, j, s in grid(N, y, L):
            points += 1
            for k in kinds:
                scores[k][key(k, t, j)] += s
        for k in kinds:
            true = brute(law, k)
            sg = scores[k]
            assert abs(sum(sg.values())-sum(scores['pair'].values())) < 1e-10
            order = sorted(sg, key=lambda a: (-sg[a], a))
            for length in (1, 3):
                caught = sum(true[n] for n in order[:length])
                opt = sum(sorted(true.values(), reverse=True)[:length])
                assert 0 <= caught <= opt <= sum(law.values())
                totals[k][length, 'grid'] += caught
                totals[k][length, 'best'] += opt
    print('starts R sites grid-pairs', N, R, len(laws), points)
    print('reading : one grid/opt three grid/opt')
    for k in kinds:
        print(k, *(totals[k][ell, name] for ell in (1, 3)
                   for name in ('grid', 'best')))


def shifts():
    # Test the binomial sign argument and count preimages at both signs.
    comparisons = overlaps = 0
    for T in (16, 25, 36, 49, 64, 81):
        k = floor(T*T-(T*T)**(2/3))
        ds = [(d, e) for d in range(-T, T+1) if abs(d)*2 >= T
              for e in [ceil(d/alpha)] if 0 <= alpha*e-d < 1]
        assert all(any(d*s > 0 for d, e in ds) for s in (-1, 1))
        for i in range(k//2-2*T, k//2+2*T+1):
            base = comb(k, i)
            for d, e in ds:
                if d*(2*i-k) > 0:
                    continue
                shifted = comb(k+d, i+e)
                # A finite check with a deliberately loose constant.
                assert 2*shifted*2**max(0, -d) >= base*2**max(0, d)
                comparisons += 1
        for t, j in product(range(-5, 6), repeat=2):
            boxes = {(floor(-(t-d)+alpha*(j-e)), floor(gamma*(t-d)/T))
                     for d, e in ds}
            assert len(boxes) <= 4
            overlaps += 1
    print('shift comparisons and overlap tests', comparisons, overlaps)


def lines():
    # Probe the line quadrature underlying (S10) at x=0.
    probes = 0
    print('T shortest a b length T^0.5*length')
    for T in (20, 200, 2000, 20000, 200000):
        # The initial competitor has length <1/2, forcing nearest b.
        # A shorter one needs |b|<=h*T/gamma and alpha*a<=h+|b|.
        h = hypot(alpha-2, 2*gamma/T)
        a0, b0 = 1, -2
        a = 1
        while alpha*a <= h + h*T/gamma:
            b = -round(alpha*a)
            length = hypot(alpha*a+b, gamma*b/T)
            if length < h:
                h, a0, b0 = length, a, b
            a += 1
        assert h < 0.5 and gcd(a0, b0) == 1
        print(T, a0, b0, '%.8f %.8f' % (h, sqrt(T)*h))
        q, d = abs(alpha*a0+b0), abs(gamma*b0/T)
        c = q*log(2)/d
        assert c < 25
        for m in range(-24, 13):
            v = m/4
            integral = K*sqrt(pi/2)/d*exp(c*v+c*c/2)*erfc((v+c)/sqrt(2))
            n = ceil(min(60/q, (12-v)/d))
            total = K*sum(2**(-q*i)*exp(-(v+d*i)**2/2) for i in range(n+1))
            assert abs(integral-total) < 2*K
            probes += 1
    print('line comparisons', probes)


if __name__ == '__main__':
    policy()
    shifts()
    lines()
