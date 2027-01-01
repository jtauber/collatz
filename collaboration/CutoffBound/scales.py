"""Exact finite checks for scales.md, plus descriptive floating-point ratios."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import comb, isqrt, log2, sqrt


def step(x):
    return x//2 if x%2 == 0 else (3*x+1)//2


def norm(v):
    return sum(map(abs, v.values()))


def signed(v):
    # Return a plain linear measure, preserving negative weights.
    return Counter({i:x for i,x in v.items() if x})


def linear(*terms):
    out = Counter()
    for a, v in terms:
        for i, x in v.items():
            out[i] += a*x
    return signed(out)


def push(v):
    out = Counter()
    for i, x in v.items():
        out[step(i)] += x
    return signed(out)


@lru_cache(maxsize=60)
def V(n, t):
    hist = Counter(range(1, n+1))
    for _ in range(t):
        hist = push(hist)
    return {i:F(v,n) for i,v in hist.items()}


def residue(n, t):
    assert n%3 == 0
    hist = Counter(range(2, n+1, 3))
    for _ in range(t):
        hist = push(hist)
    return linear((F(3,n),hist), (-1,V(n,t)))


def error(n,t):
    v = linear((2,V(2*n//3,t+1)), (-1,V(n,t)), (-1,V(n//3,t)))
    assert v == residue(n,t)
    return v


def checks():
    count = 0
    for n in [9,27,81,243,729]:
        for t in (0,1,2,5,10,19,32):
            left = linear((4,V(4*n//3,t+2)), (-1,V(3*n,t)),
                          (-2,V(n,t)), (-1,V(n//3,t)))
            right = linear((2,error(2*n,t+1)), (1,error(3*n,t)), (1,error(n,t)))
            assert left == right
            count += 1
    print('two-step residual identities',count,'one-step splits',3*count)


def binomial(k):
    # Expanding V by k fair steps places relative size 3^j at j heads.
    line = {0:1}
    for _ in range(k):
        line = linear((1,line),(1,{i+1:v for i,v in line.items()}))
    assert sum(line.values()) == 1<<k
    assert sum((k-2*j)*v for j,v in line.items()) == 0
    assert sum((k-2*j)**2*v for j,v in line.items()) == k*(1<<k)
    first, second = 0, 0
    for j in range(-1,k+2):
        a,b,c = (line[i] for i in [j-1,j,j+1])
        if 0 <= j <= k:
            assert b == comb(k,j) and (j+1)*c == b*(k-j)
            assert (k+1-j)*a == b*j
        first += abs(c-b)
        second += abs(a+c-2*b)
    assert first == 2*comb(k,k//2)
    print(k,format(sqrt(k)*(first/(2<<k)),'.7f'),
          format(k*(second/(8<<k)),'.7f'))


def profiles():
    print('m t starts smallerTV compensatedTV')
    for j in (5,7,9):
        n = 3**j
        m = log2(n)
        for t in [round(m/2),round(4.819*m),round(10*m)]:
            v = V(n,t)
            dist = norm(linear((1,V(n//3,t)), (-1,v)))/2
            comp = norm(linear((1,V(4*n//3,t+2)), (-1,v)))/2
            print(f'{m:.4f}', t,n,dist,comp)
        V.cache_clear()


def width(alpha):
    # Rebuild the second phase moment from the conditional two-point law.
    # Integrate |a_2| exactly by endpoints on the wrap intervals.
    def moment(v):
        u = v % 1
        return u*u*u+(1-u)*(1+u)**2
    g = (2-alpha)/alpha
    def coefficient(v):
        return g*g+2*(moment(v)-2*moment(v-1/alpha)+moment(v-2/alpha))
    endpoints = sorted({F(0),F(1), (1/alpha)%1, (2/alpha)%1})
    area = signed_area = F(0)
    for l,r in zip(endpoints, endpoints[1:]):
        x, y = coefficient(l), coefficient(r)
        assert coefficient((l+r)/2) == (x+y)/2
        signed_area += (r-l)*(x+y)/2
        if x*y < 0:
            area += (r-l)*(x*x+y*y)/(2*abs(x-y))
        else:
            area += (r-l)*abs(x+y)/2
    assert signed_area == g*g and area == F(1,2)-g*g
    return area


def grids():
    # beta=5 or 10, using a fine rational enclosure of log2(3).
    lo = F(1584962500721156181,10**18)
    hi = lo+F(1,10**18)
    def logs(y):
        z = F(y-1,y+1)
        a = 2*sum(z**i/i for i in range(1,81,2))
        return a,a+2*z**81/(1-z*z)
    a,b = logs(3)
    c,d = logs(2)
    assert lo < a/d < b/c < hi
    low, high = width(lo), width(hi)
    assert low < high and high-low < F(1,10**18)
    print('triangle absolute coefficient before A2', format(float(low),'.12f'))
    count = 0
    for beta in (5,10):
        dates = {}
        for j in range(10,501):
            small = isqrt(j)
            def t(i):
                if i in dates:
                    return dates[i]
                a = int(beta*(2-hi)*i)
                assert a == int(beta*(2-lo)*i)
                dates[i] = a
                return a
            assert t(j)-2*(j-small) >= t(small)
            for i in range(small,j):
                assert t(j)-2*(j-i) >= t(i)
                count += 1
    print('deadline comparisons',count)


if __name__ == '__main__':
    checks()
    print('k sqrt(k)*TV1 k*TV2 (binomial model)')
    for k in (10,50,100,400,1000):
        binomial(k)
    profiles()
    grids()
