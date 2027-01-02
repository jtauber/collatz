"""Small exact checks for least-bin.md. No logarithms are used."""
from collections import Counter
from functools import lru_cache


def T(y):
    return (3*y+1)//2 if y % 2 else y//2


def odd(y):
    z = 3*y+1
    return z//(z & -z)


def repeat(x, step):
    seen = set()
    while x not in seen:
        seen.add(x)
        x = step(x)
    return len(seen)


@lru_cache(None)
def lifetime(x):
    return repeat(x, T)


def phase(x, k):
    base = 1
    while 3*base <= x:
        base *= 3
    return sum(x**k >= base**k*3**i for i in range(1, k))


def push(mu, ell=0):
    out = Counter()
    for x, n in mu.items():
        if lifetime(T(x)) > ell:
            out[T(x)] += n
    return out


def check(r, t, h, ell):
    mu = Counter()
    starts = range(1, 2**r+1)
    count = survivors = 0
    for x in starts:
        good = x % 6 in (1, 5) and repeat(x, odd) > t+h+ell
        count += good
        y = x
        for j in range(t+h):
            if j >= t:
                mu[y] += 1
                if good:
                    assert lifetime(y) > ell
                    survivors += 1
            y = T(y)
    assert survivors == h*count
    assert sum(mu.values()) == h*len(starts)
    defect = sum((mu-push(mu)).values())
    assert defect <= len(starts)
    lam = Counter({x:n for x,n in mu.items() if lifetime(x) > ell})
    assert push(lam, ell) == push(mu, ell)
    sig = lam-push(lam, ell)
    assert sum(sig.values()) <= defect
    upper, walk, source = Counter(), lam.copy(), sig.copy()
    for i in range(ell):
        upper.update(walk)
        upper.update({x:(ell-1-i)*n for x,n in source.items()})
        walk, source = push(walk, ell), push(source, ell)
    assert all(upper[x] >= ell*n for x,n in lam.items())
    bins = Counter()
    for x, n in mu.items():
        bins[phase(x, 12)] += n
    print(r, t, h, ell, sum(mu.values()), defect, sum(lam.values()), survivors,
          12*min(bins[i] for i in range(12)))


if __name__ == "__main__":
    for i in range(20):
        for k in (3, 5, 12):
            assert phase(3**i, k) == 0
            assert phase(2*3**i, k) == phase(2, k)
    print("r t h ell mass defect simple D_times_h 12_times_min")
    for args in [(9, 6, 9, 2), (10, 4, 17, 7), (12, 12, 16, 8),
                 (12, 55, 16, 12), (12, 100, 25, 16), (12, 180, 25, 16)]:
        check(*args)
