"""Rational bounds and a conditional checkpoint replay for syracuse-split.md."""
from fractions import Fraction as F
from syracuse545 import lg, step


def certificate():
    lam, q = F(201, 500), F(1261, 2000)
    p0, p1 = (F(n, 10**12) for n in (557243374714, 557243374715))
    f0, f1 = (F(n, 10**12) for n in (683341329733, 683341329740))
    assert (2*(1-p1))**500 < (2*(1-q))**201 < (2*(1-p0))**500
    odds = lambda x: x/(1-x)
    assert odds(f0)**299 < odds(p0)**1000 < odds(p1)**1000 < odds(f1)**299
    u = lambda x: lg(odds(x))
    def v(x):
        a,b = lg(1/(2*(1-x)))
        return -b,-a
    s0,s1 = lg(F(3,2))
    r0,r1 = s0/(1+s0),s1/(1+s1)
    assert r1 < 1-s1
    # c = (1-r)u(p)+r*lam*u(q)+lam*v(q)+(1-lam)*s*v(f)/2.
    a = (1-r1)*u(p0)[0]+r0*lam*u(q)[0]+lam*v(q)[0]+(1-lam)*s1*v(f1)[0]/2
    b = (1-r0)*u(p1)[1]+r1*lam*u(q)[1]+lam*v(q)[1]+(1-lam)*s0*v(f0)[1]/2
    assert F(330415824,10**10) < a < b < F(330415825,10**10)
    assert (1+lam)/4 == F(701,2000)
    print("0.0330415824 < c < 0.0330415825, polynomial power 701/2000")


def check(L):
    d = (3**L).bit_length()-1-L
    R = 1
    while 3**R < 2**d:
        R += 1
    m = 3**R
    assert L-d >= R
    visits = [0]*(2**d)
    for y in range(m):
        visits[y % 2**d] += 1
    assert max(visits)*2**d <= 2*m
    pop = []
    for y in range(2**d):
        k = 0
        for _ in range(d):
            k += y % 2
            y = step(y)
        pop.append(k)
    total = hit = 0
    for n in range(1,2**L,2):
        x = n
        positions = []
        for t in range(L):
            if x % 2:
                positions.append(t)
            x = step(x)
        j = len(positions)
        if j < L-d:
            continue
        total += 1
        h = j-R
        D = [L-t for t in reversed(positions)]
        b = D[h-1] if h else 0
        M = 3**j
        z = sum(3**i * pow(2,-a,M) for i,a in enumerate(D[:h]))
        inner = sum(3**i * pow(2,b-a,m) for i,a in enumerate(D[h:])) % m
        assert D[-1] == L and x == (z+3**h*pow(2,-b,m)*inner) % M
        z0 = z % 3**h
        offset = (z-z0)//3**h
        y = (offset+pow(2,-b,m)*inner) % m
        assert x == z0+3**h*y
        residue = (z0+3**h*y) % 2**d
        k = 0
        for _ in range(d):
            k += x % 2
            x = step(x)
        assert k == pop[residue]
        hit += k >= L-j
    print(L,d,R,total,hit)


if __name__ == "__main__":
    certificate()
    print("L d R feasible suffix_pass")
    for L in range(3,18):
        check(L)
