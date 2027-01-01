"""Checks of lags (2), (5) and (7), not of the analytic mixing input."""
from math import erf, exp, floor, lgamma, log, log2, pi, sqrt
from fractions import Fraction as F

alpha = log2(3)
gamma = (2-alpha)/alpha


def Phi(x):
    return (1+erf(x/sqrt(2)))/2


def J(b, rho, w):
    if not w:
        return min(1, rho)*Phi(b)
    h = min(b, w/2-log(rho)/w)
    return rho*Phi(h-w)+Phi(b)-Phi(h)


def arcs(q):
    # For a = 1/3 the folded start is a single copy. Work in V.
    power = 1
    k = 0
    while power*3 <= 2**q:
        k += 1
        power *= 3
    r = F(2**q, power)
    assert 1 <= r < 3
    rows = [(k, F(3, 2)*(1/r-F(1, 3)), r),
            (k+1, F(3, 2)*(1-1/r), r/3)]
    assert sum(m for _, m, _ in rows) == sum(m*t for _, m, t in rows) == 1
    for p, mass, mult in rows:
        # Exact dilation matches the real endpoint for a whole arc.
        assert 3**p*mult == 2**q
    return rows


def theory(b, w, q):
    return sum(float(m)*J(b, float(t), w) for _, m, t in arcs(q))


def check():
    for q in range(129):
        r = arcs(q)[0][2]
        dist = F(3, 2)*(1-1/r)*(1-r/3)
        assert abs(1-theory(10, 0, q)-float(dist)) < 1e-13
        if q == 1:
            assert dist == F(1, 4)
    print('Exact endpoint alignment and zero-clock-shift profile: q = 0..128.')
    # Compare J with direct midpoint integration on the two density curves.
    error = 0
    for b in (-1.5, 0, 1, 9):
        for w in (0, 0.1, 1, 3):
            for rho in (1/3, 0.5, 1, 2, 3):
                step = (b+10)/25000
                def integrand(x):
                    return min(exp(-x*x/2), rho*exp(-(x-w)**2/2))
                val = step/sqrt(2*pi)*sum(integrand(-10+step*(i+0.5))
                                         for i in range(25000))
                error = max(error, abs(val-J(b, rho, w)))
    assert error < 1e-7
    print('80 scalar integrals, maximum absolute error below 0.0000001.')


def occupation(n, u):
    # P(n positive geometric letters have total u).
    if u < n:
        return 0
    return exp(lgamma(u)-lgamma(n)-lgamma(u-n+1)-u*log(2))


def projected(L, b, q):
    # One induced block total per copy. Take odd starts on (N/3,N].
    # Condition the common low letters to sum to twice their number.
    root = sqrt(L)
    n = floor((L-L**(2/3))/2)
    h = floor(root/10)
    w = gamma*q/root
    matched = 0
    for p, mass, mult in arcs(q):
        if not mass:
            continue
        overlap = 0
        for u in range(floor(2*n-10*root), floor(2*n+10*root)+1):
            if (u-2*n)/root >= b or (u+q-2*(n+p))/root >= b-w:
                continue
            overlap += min(occupation(n-h, u-2*h),
                           float(mult)*occupation(n+p-h, u+q-2*h))
        matched += float(mass)*overlap
    return matched, theory(b, w, q)


if __name__ == '__main__':
    check()
    print('Projected index overlap for one fold, conditioned central low-letter total.')
    print('L       b     q  lattice  normal')
    for s in (32, 96, 256, 640):
        for b, q in ((0, 1), (1, 2*s), (9, 3*s)):
            obs, model = projected(s*s, b, q)
            print(f'{s*s:6} {b:2} {q:5} {obs:.6f} {model:.6f}')
            if s == 640:
                assert abs(obs-model) < 0.01


def prefix_test():
    from collections import defaultdict
    tested = 0
    N = 2**13
    for length in range(1, 8):
        by = defaultdict(list)
        for start in range(N//5+1, N+1):
            x, rule, scale, d, k = start, 0, 1, 0, 0
            for i in range(length):
                if x % 2:
                    rule += 2**i
                    k += 1
                    d = 3*d+2**i
                    scale *= 3
                    x = (3*x+1)//2
                else:
                    x //= 2
            assert x*2**length == scale*start+d and scale == 3**k
            assert 0 <= F(d, 2**length) <= F(3, 2)**k - 1
            by[rule, start % 15].append(x)
        assert len(by) == 2**length*15
        for (rule, res), xs in by.items():
            step = 15*3**rule.bit_count()
            assert xs == list(range(xs[0], xs[-1]+1, step))
            tested += 1
    print('Prescribed parity prefixes and classes modulo 15:', tested, 'progressions.')


def finite(m):
    from collections import Counter
    n = 2**m
    c = 2/(2-alpha)
    scale = sqrt(c*m)/gamma
    hist = Counter(range(1, n+1))
    start = floor(c*m)-12
    raw = nominal = shifted = 0
    for t in range(start+24):
        new = Counter()
        for x, v in hist.items():
            new[(3*x+1)//2 if x % 2 else x//2] += v
        if t >= start:
            raw += sum((hist-new).values())/n
            nominal += Phi((c*m-t)/scale)/4
            shifted += Phi((c*(m-1/log(2))-t)/scale)/4
        hist = new
    print(m, *(f'{x/24:.5f}' for x in (raw, nominal, shifted)))


if __name__ == '__main__':
    prefix_test()
    print('24-date means: m, observed D, nominal profile, mean-height profile')
    for m in (12, 15, 17):
        finite(m)
