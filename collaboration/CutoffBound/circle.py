"""Finite checks for circle.md. No fitted constants or simulation."""
from collections import Counter
from fractions import Fraction as F

R, beta = F(7, 6), F(5, 26)
a, b = (R/2, F(1)), (F(1, 3), R/3)


def mass(r, band):
    # Push uniform U on (1/3,1] to [rU]_3 by interval preimages.
    lo, hi = band
    return F(3, 2)*sum(max(0, min(1, hi*f/r)-max(F(1, 3), lo*f/r))
                       for f in (F(1, 3), F(1), F(3)))


def phase_checks():
    for k in range(513):
        r = 1+(R-1)*k/512
        A, B = (mass(r, band)-mass(r/2, band) for band in (a, b))
        assert A == (1-R/2)/(2*r) and B == 1-(R+1)/(2*r)
        assert A+beta*B == beta
        v = (F(1, 3), r/3, r/2, F(1))
        dif = [mass(r, band)-mass(r/2, band) for band in zip(v, v[1:])]
        assert sum(dif) == 0 and sum(map(abs, dif)) == F(1, 2)
    print('Exact band scores and unaveraged distances at 513 rational multipliers passed.')


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def push(h):
    out = Counter()
    for x, v in h.items():
        out[step(x)] += v
    return out


def diff(x, y, a=1, b=1):
    return {k: a*x.get(k, 0)-b*y.get(k, 0) for k in x.keys() | y.keys()}


def tv(x):
    assert sum(x.values()) == 0
    return F(sum(map(abs, x.values())), 2)


def weight(y, t, n):
    z = y << t
    while z > n:
        n *= 3
    while 3*z <= n:
        z *= 3
    return 26*(12*z > 7*n) + 5*(18*z <= 7*n)


def compare(m):
    n = 2**m
    k = (8*n)//9
    full = Counter(range(1, n+1))
    top = Counter(range(k+1, n+1))
    old = F(1)
    for t in range(5*m+1):
        after = push(full)
        delta = diff(full, after)
        d = tv(delta)/n
        assert d <= old
        old = d
        if t == 0:
            assert abs(d-F(1, 3)) <= F(1, n)
        if t in (m, 3*m, 5*m):
            f3, g3 = push(push(push(full))), push(push(push(top)))
            filt = diff(diff(f3, push(f3)), delta, 9, 8)
            B = tv(filt)/n
            score = F(sum(weight(y, t, n)*c for y, c in delta.items()), 5*n)
            # Directly compare the filtered law to the top ninth at t+3.
            err = tv(diff(diff(f3, full, 9, 8), g3, n-k, n))/(n*(n-k))
            err1 = tv(diff(diff(push(f3), after, 9, 8), push(g3), n-k, n))/(n*(n-k))
            narrow = tv(diff(g3, push(g3)))/(n-k)
            assert abs(B-narrow) <= err+err1 and err1 <= err
            assert B <= 17*d and abs(score)*beta <= d
            print(f'{m:2} {t:3}', *(f'{float(v):.6f}' for v in (d, score, B, narrow, err)))
        full, top = after, push(top)


if __name__ == '__main__':
    phase_checks()
    print(' m   t     D       score      B      top D    filter error')
    for m in (6, 9, 12, 15, 17):
        compare(m)
