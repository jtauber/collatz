"""Finite cylinder tests for absorption.md. Run with python3 absorption.py."""
from collections import Counter
from math import comb


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def check(n, k, a, b):
    # p=a^2/(a^2+b^2), rho=2ab/(a^2+b^2). Use D=2(a^2+b^2).
    t, u = a*a+b*b, 2*a*b
    D = 2*t
    size = D**n
    sums = Counter()
    masses = Counter()
    for x0 in range(1 << n):
        x, y = x0, x0+k
        p = q = 1
        m = r = d = 0
        starts = []
        for i in range(n):
            A, B = x % 2, y % 2
            w = 2*(a*a if A else b*b)
            p *= w
            q *= t if A != B else w
            if A != B:
                if r == 0:
                    starts.append(m)
                    d += 1
                m += 1
                r += B-A
            x, y = step(x), step(y)
        met = int(x == y and r == 0)
        sums["Q"] += q
        sums["P"] += p
        sums["Qabs"] += q*abs(r)
        sums["Qstarts"] += q*d
        sums["Qsquare"] += q*r*r
        sums["Qmoves"] += q*m
        sums["Pmet"] += p*met
        sums["Qmet"] += q*met
        masses[m,r] += q
        # The following use additional denominator t^n max(a,b)^n.
        g, l = max(a,b), min(a,b)
        assert p*t**m*b**max(-r,0)*a**max(r,0) == q*u**m*a**max(-r,0)*b**max(r,0)
        sums["harm"] += q*u**m*t**(n-m)*l**abs(r)*g**(n-abs(r))
        sums["flux"] += q*abs(a*a-b*b)*sum(u**s*t**(n-s-1) for s in starts)*g**n
        sums["tilt"] += q*met*u**m*t**(n-m)
    assert sums["Q"] == sums["P"] == size
    assert sums["Qabs"] == sums["Qstarts"]
    assert sums["Qsquare"] == sums["Qmoves"]
    assert sums["Pmet"]*t**n == sums["tilt"]
    norm = size*t**n*max(a,b)**n
    assert sums["flux"]+sums["harm"] == norm
    assert sums["Pmet"]*norm <= sums["harm"]*size
    if n > 8:
        print(f"{n:2d} {k:4d} {a*a:2d}/{t:2d} {sums['Qstarts']/size:.7f} "
              f"{sums['Pmet']/size:.7f} {sums['harm']/norm:.7f}")
    return masses


def lifts(n, a, b):
    c = Counter()
    for k in range(1, 2**n+1):
        c.update(check(n, k, a, b))
    t = a*a+b*b
    for (m,r), mass in c.items():
        assert mass*2**m == (2*t)**n*comb(n,m)*comb(m,(m+r)//2)
    assert sum(abs(r)*w for (m,r),w in c.items())*4**n == sum(c.values())*n*comb(2*n,n)


if __name__ == "__main__":
    print(" n    k   p    E_Q starts  P(met)   P(ever) upper")
    for a,b in [(1,1),(5,4),(4,5)]:
        for k in [1,-1,2,-11,32]:
            check(14,k,a,b)
        for n in range(1,9):
            lifts(n,a,b)
    print("Likelihood, local time, flux and all lift averages n=1..8 PASS")
