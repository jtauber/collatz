"""Exact checks for the positive-drift multiplicity argument."""
from collections import Counter
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")

# For binary q>=5, rho(1/4) <= 2^(1/4)*(1+5^(-1/4))/2 < 1.
assert 119**4 > 2*100**4 and 5*67**4 > 100**4 and 119*167 < 20000


def check(l, q, n):
    assert gcd(l,q) == 1 and q**(l-1)>l**l
    M = l**n
    data = []
    histories = set()
    for x in range(M):
        y = x
        k = d = a = 0
        # After j transitions l^j y=q^k x + a.
        f = 1
        for _ in range(n):
            t = y % l
            d = d*l+t
            k += bool(t)
            p = q if t else 1
            r = -p*y % l
            y = (p*y+r)//l
            a = p*a + f*r
            f *= l
            assert f*y == q**k*x+a and a>=0
        histories.add(d)
        assert bool(x) == bool(y)
        data.append((x,y,k,a))
    assert len(histories)==M
    worst = checks = 0
    for L in range(n+1):
        m = l**L
        counts = Counter((x//m,y) for x,y,k,a in data)
        worst = max(worst,max(counts.values()))
        assert sum(counts.values())==M
        for t in (2,3,7):
            good = Counter()
            ks = {}
            small = bad = 0
            for x,y,k,a in data:
                j = x//m
                end = (j+1)*m
                if x == 0:
                    continue
                if x*t < end:
                    small += 1
                    assert j==0
                if x*t < end or a>t*q**k:
                    bad += 1
                    continue
                z = (j,y)
                assert end*q**k <= y*M*t and y*M<=end*(1+t)*q**k
                good[z,k] += 1
                ks.setdefault(z,set()).add(k)
            assert t*small <= M
            assert max(good.values(),default=0)<=t+1
            r = 0
            while q**(r+1)<=t*(1+t):
                r += 1
            assert all(max(a)-min(a)<=r and len(a)<=r+1 for a in ks.values())
            large = sum(v for v in counts.values() if v>2*(r+1)*(t+1))
            assert large<=2*bad
            checks += M
    print(l,q,n,len(histories),checks,worst)


print("radix multiplier N histories label_tests max_intercept_fibre")
for args in ((2,5,12),(2,7,10),(3,7,7),(4,7,6),(5,8,5)):
    check(*args)
