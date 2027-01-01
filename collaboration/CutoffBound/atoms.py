"""Finite controls for atoms.md and correction.md. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from math import ceil, exp, lgamma, log, log2, pi, sqrt

alpha = log2(3)
mu = 2-alpha
gamma = mu/alpha
P = 1.5*log(2)
phi0 = 1/sqrt(2*pi)


def step(x):
    return (3*x+1)//2 if x & 1 else x//2


def product(x, n):
    value = F(1)
    k = 0
    for _ in range(n):
        if x % 2:
            value *= F(3*x+1, 3*x)
            k += 1
        x = step(x)
    return x, k, value


def correction():
    # Recover the intermediate integer using the terminal site, both clocks
    # and the full exact correction with the two exterior factors removed.
    checked = 0
    for x in range(1, 1025):
        y, _, before = product(x, 6)
        for s in (1, 4, 9, 17):
            v, k, segment = product(y, s)
            end, _, after = product(v, 7)
            w, _, whole = product(x, 6+s+7)
            assert w == end and whole == before*segment*after
            assert v*2**s*before*after/(3**k*whole) == y
            checked += 1
    print('Exact recovery of intermediate integers:', checked)


def nb(d, w):
    if w < d:
        return 0
    return exp(lgamma(w)-lgamma(d)-lgamma(w-d+1)-w*log(2))


def kernel():
    # Check the summed ratio in (6)-(7) using geometric sums directly.
    # Work with one copy and no conditioned low letters.
    print('L    max absolute error of scaled index ratio from gamma*phi')
    for L in (4096, 65536, 1048576):
        n = int((L-L**(2/3))/2)
        q = ceil(11*sqrt(L)/gamma)
        worst = 0
        for z in (-1.5, -0.75, -0.001):
            for x in (-2, 0, 2):
                u = 2*n+int(x*sqrt(L))
                total = sum(nb(n+ceil((s+z)/alpha), u+s) for s in range(-q, q+1))
                model = gamma*phi0*exp(-x*x/2)
                worst = max(worst, abs(sqrt(L)*nb(n, u)/total-model))
        print(f'{L:7} {worst:.7f}')
    assert worst < 0.002


def band(m, t, height, num, den):
    # Test the arc (num/den,1] in the multiplicative phase and a finite band.
    # Height is specified in bits, width is 16 bits. Endpoints are integers.
    outside = 2**m
    target = set()
    for y in range(1, 2**height+1):
        if y << 16 <= 2**height:
            continue
        a, b = y << t, outside
        while a > b:
            b *= 3
        while 3*a <= b:
            a *= 3
        if den*a > num*b:
            target.add(y)
    return target


def arrival(m, t, target):
    # Forward propagation discards earlier arrivals.
    cur = Counter(range(1, 2**m+1))
    for _ in range(t):
        nxt = Counter()
        for x, v in cur.items():
            if x not in target:
                nxt[step(x)] += v
        cur = nxt
    mass = sum(v for x, v in cur.items() if x in target)
    # Compare directly on large samples to avoid forming a large inverse tree.
    if m > 12:
        def direct(x):
            for i in range(t+1):
                if x in target:
                    return i
                x = (x + (2*x+1)*(x & 1)) >> 1
        assert mass == sum(direct(x) == t for x in range(1, 2**m+1))
        return mass
    # Independent first-hit test by backwards preimages of the whole target.
    # No upper size bound on the intermediate integers.
    active = target
    for _ in range(t):
        old = {2*y for y in active}
        old.update((2*y-1)//3 for y in active if y % 3 == 2)
        active = old - target
    assert mass == sum(x <= 2**m for x in active)
    return mass


def data():
    print('Early sharp asymptotic constant for uniform starts:', f'{mu*P*phi0:.7f}')
    print('m  t height phase_floor    hits  sqrt(t)*probability')
    for m in (9, 12, 15, 17):
        t = 2*m
        height = round(m-mu*t/2)
        for q in (F(1, 3), F(2, 3), F(4, 5)):
            target = band(m, t, height, q.numerator, q.denominator)
            mass = arrival(m, t, target)
            print(f'{m:2} {t:2} {height:4} {str(q):>9} {mass:9} {sqrt(t)*mass/2**m:.7f}')


if __name__ == '__main__':
    correction()
    kernel()
    data()
