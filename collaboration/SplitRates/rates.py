"""Small exact checks for split evidence. Python 3.11+, standard library."""
from fractions import Fraction as F
from math import prod, log2, fsum


def apply(a, power):
    """Direct sum over one full exponent period and its geometric repeats."""
    n = 3*len(a)
    out = [F(0)]*n
    period = 2*len(a)
    repeat = F(1,1 << (power*period))
    for e in range(1,period+1):
        inv = pow(2,-e,n)
        scale = F(3,2**e)**power/(1-repeat)
        for z, mass in enumerate(a):
            out[(1+3*z)*inv % n] += mass*scale
    return out


def checks():
    t = [[F(1)]]
    f = [F(1)]
    rows = [[F(1)]]
    blocks = 0
    cuts = 0
    for h in range(1,6):
        n = 3**h
        t.append(apply(t[-1],2))
        assert sum(t[h]) == n and min(t[h]) == 0
        assert all(t[h][y] > 0 for y in range(n) if y%3)
        f = apply(f,1)
        shifted = [apply(row,2) for row in rows]
        G = [x*x-sum(v) for x,v in zip(f,zip(*shifted))]
        assert min(G) >= 0 and sum(G) > 0
        rows = [G]+shifted
        assert rows[-1] == t[h]
        for j in range(1,h):
            k = h-j
            ref = prod(t[k+1][y]/t[1][2] for y in range(2,3**(k+1),3))
            for z in range(3**j):
                if z%3 == 0:
                    continue
                ratios = [t[h][y]/t[j][z] for y in range(z,n,3**j)]
                assert sum(ratios) == len(ratios)
                assert prod(ratios) >= ref
                if j == 1:
                    assert prod(ratios) == ref
                blocks += 1
        for depth in range(1,h+1):
            m = 3**depth
            obs = [[sum(row[y::m])/(n//m) for y in range(m)] for row in rows]
            early = [sum(v) for v in zip(*obs[:depth])]
            late = [sum(v) for v in zip(*obs[depth:])]
            M = sum(late)/m
            assert late == [M*x for x in t[depth]]
            for i,row in enumerate(obs[:depth]):
                b = sum(row)/m
                Q = [x/b for x in row]
                assert all(x <= F(273,4)**(depth-i-1)*y for x,y in zip(Q,t[depth]))
                if i == depth-1:
                    assert Q == t[depth]
            # Sum the early-row soft terms after including within-early weights.
            # Multiplying the arguments cancels the normalising denominators.
            for y,A in enumerate(early):
                if not A:
                    continue
                for row in obs[:depth]:
                    u = row[y]
                    if u:
                        assert (1+M*t[depth][y]/u)*u/A <= 1+late[y]/A <= 1+M*t[depth][y]/u
            cuts += 1
    print("Conditional products:", blocks, "projected cuts:", cuts)


def lower_certificate():
    # q=271/200.  Check 2^q-1 > 3^(q-1) 2^(q*c/2) for c=.11366.
    # Enclose each positive factor separately. No floating-point decisions.
    def bracket(base,num,den):
        scale = 1 << 56
        target = (base**num)*scale**den
        lo,hi = scale,4*scale
        while hi-lo>1:
            mid = (lo+hi)//2
            if mid**den <= target:
                lo = mid
            else:
                hi = mid
        assert lo**den <= target < hi**den
        return F(lo,scale),F(hi,scale)

    # For 2^(q*c/2) avoid a huge integer power by taking c' just above c
    # after rounding the exponent up to a rational of smaller denominator.
    e = F(271,200)*F(11366,100000)/2
    d = 10000
    small = None
    for den in range(1,d+1):
        x = F(-(-e*den//1),den)
        if x-e < F(1,10**6):
            small = x
            break
    assert e <= small < e+F(1,10**6)
    a = bracket(2,271,200)[0]-1
    b = bracket(3,71,200)[1]
    c = bracket(2,small.numerator,small.denominator)[1]
    assert a>b*c
    assert 3**10000 > 2**15849
    print("Exact inequalities: alpha > 0.11366 and 2-log2(3) < 0.4151")


def illustrative():
    t = [1.]
    for h in range(1,12):
        n = 3*len(t)
        y,u = 1,0.
        row = [0.]*n
        for lap in range(2):
            for _ in range(2*len(t)):
                if y%3 == 1:
                    u += 9*t[y//3]
                u /= 4
                y = (y+(y%2)*n)//2
                row[y] = u
            assert y == 1
            if lap == 0:
                u /= 1-2.**(-4*len(t))
        t = row
        assert abs(fsum(t)-n)<1e-10*n
        if h>1:
            a = -fsum(log2(t[y]/2.4) for y in range(2,n,3))/(n//3)
            print(f"k={h-1:2d} a_k/k={a/(h-1):.7f} (illustration)")


if __name__ == "__main__":
    checks()
    lower_certificate()
    illustrative()
