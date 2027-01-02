"""Independent finite tests for the two-budget and signed-clock calculations."""
from collections import Counter, defaultdict
from itertools import product
from math import erfc, exp, fsum, gcd, pi, sqrt


def finite():
    # Exhaust all allowed subsets on small actual first-entry tables.
    tables = defaultdict(Counter)
    n, threshold = 512, 256
    for start in range(1, n+1):
        y, t, j = start, 0, 0
        while y > threshold:
            assert t < 1000
            j += y % 2
            y = (3*y+1)//2 if y % 2 else y//2
            t += 1
        tables[y][t, j] += 1
    assert sum(sum(row.values()) for row in tables.values()) == n
    probes = subsets = 0
    for row in tables.values():
        assert len(row) <= 16
        pairs = list(row)
        for key in (lambda t,j:t, lambda t,j:j, lambda t,j:5*t-8*j,
                    lambda t,j:(t%3, j%2), lambda t,j:0, lambda t,j:(t,j)):
            groups = defaultdict(list)
            for pair in pairs:
                groups[key(*pair)].append(row[pair])
            opt = Counter()
            for flags in product((False, True), repeat=len(row)):
                chosen = [p for p, flag in zip(pairs, flags) if flag]
                freq = Counter(key(*p) for p in chosen)
                score = sum(row[p] for p in chosen)
                index = len(freq), max(freq.values(), default=0)
                opt[index] = max(opt[index], score)
                subsets += 1
            for ell, k in product((1, 2, n), repeat=2):
                direct = max(v for (a,b), v in opt.items() if a<=ell and b<=k)
                values = [sum(sorted(v, reverse=True)[:k]) for v in groups.values()]
                assert direct == sum(sorted(values, reverse=True)[:ell])
                probes += 1
    print('starts, sites, subsets, two-budget comparisons', n, len(tables), subsets, probes)


def shifts():
    # Truncate convex superlevels to a square. Use integer weights.
    probes = 0
    for a,b in product(range(-4, 5), repeat=2):
        if gcd(a,b) != 1:
            continue
        scores = {(t,j): max(0, 200-4*(5*t+8*j)-t*t)
                  for t,j in product(range(-15,16), repeat=2) if 5*t+8*j >= 0}
        groups = defaultdict(list)
        for (t,j), value in scores.items():
            groups[a*t+b*j].append(value)
        for k in range(1,10):
            actual = sum(sum(sorted(terms, reverse=True)[:k]) for terms in groups.values())
            shift = sum(max(0,value-scores.get((t-k*b,j+k*a),0))
                        for (t,j),value in scores.items())
            assert actual == shift
            probes += 1
    print('integer shift comparisons', probes)


def phi(x):
    return exp(-x*x/2)/sqrt(2*pi)


def Phi(x):
    return erfc(-x/sqrt(2))/2


def numerical():
    # Integrate the positive part without dividing by the original density.
    for u,s in product((0,.01,.3,1,3), repeat=2):
        answer = 1-exp(-u)*Phi(u/s-s/2)-Phi(-u/s-s/2) if s else 1-exp(-u)
        positive = lambda z:max(0,phi(z)-exp(-u)*phi(z+s))
        integral = fsum(positive((i+.5)/1000) for i in range(-10000,10000))/1000
        assert abs(answer-integral)<1e-7
    lo, hi = .2, 1
    for _ in range(60):
        r = (lo+hi)/2
        g = Phi(r)/(phi(r)+r*Phi(r))
        if phi(g-r) > r*Phi(g-r):
            lo = r
        else:
            hi = r
    factor = exp(-g*g/2)*(phi(r)/r+Phi(r))
    print('normal shift integrals', 25)
    print('numerical minimum r, product %.9f %.9f' % (r, factor))
    for b in (g-.01, g, g+.01):
        area = fsum(exp(-r*t-(t-b)**2/2) for t in
                    ((i+.5)/5000 for i in range(60000)))/5000
        assert abs(area*(phi(r)+r*Phi(r))-factor)<1e-8 if b==g else (
            area*(phi(r)+r*Phi(r))<factor-1e-6)


if __name__ == '__main__':
    finite()
    shifts()
    numerical()
