"""Exact class-3 and class-4 bound in quadratic.md §5."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
from quadratic import Q


def maximum(s, left, right, offsets):
    """Grid j starts at 2**j*d-2*offsets[j]. Optimise the count in each grid."""
    best = None
    caps = (1,1,4,8,16)
    for counts in product(*[([1] if j<2 else range(cap+1))
                             for j,cap in enumerate(caps[:len(offsets)])]):
        # sum Q(2**j*d + 2*(i-r)), i=0,...,count-1
        A = B = C = F(0)
        for j,(r,n) in enumerate(zip(offsets,counts)):
            h = F(1,2**j)
            sumq = n*(n-1)-2*r*n
            sumq2 = 4*(n*(n-1)*(2*n-1)//6-r*n*(n-1)+n*r*r)
            A -= s*h**2*n
            B -= s*h**3*(2*sumq-n)
            C += h**2*n-s*h**4*(sumq2-sumq)
        assert A<0
        d = min(right,max(left,-B/(2*A)))
        val = A*d*d+B*d+C
        if best is None or val>best[0]:
            best = val,d,counts
    return best


def tail(s,j):
    # All classes from j. Sum (3/4)h² + h/(3 sqrt s) + h³ sqrt s/3.
    h = F(1,2**j)
    scale = 10**12
    k = isqrt(s.numerator*scale**2//s.denominator)
    assert F(k,scale)**2<=s<F(k+1,scale)**2
    return h*h+2*h*scale/(3*k)+F(8,21)*h**3*(k+1)/scale


def verify(s):
    rows = []
    for left,right,offsets in [(F(0),F(4,9),[0,0,0,0,1]),
                               (F(4,9),F(1,2),[0,0,0,1,2]),
                               (F(1,2),F(8,9),[0,0,0,1])]:
        v,d,counts = maximum(s,left,right,offsets)
        total = v+tail(s,len(offsets))
        print(s,"range",left,right,"counts",counts,"at",d,"value",v,"total <=",float(total))
        rows.append(total)
    rows.extend([F(3,2)+s*(F(1,81)-F(11,64))+tail(s,3),
                 F(7,4)-s*(F(4,9)+F(1,8)+F(11,64))+tail(s,3)])
    line = F(441,250)-F(3,10)*s
    rounded = [1622625,1612546,1608030,1607216,1663286] if s==F(1,3) else [
               1602971,1601605,1593581,1545195,1484907]
    assert all(x < F(cap,10**6) < line for x,cap in zip(rows,rounded))
    print("worst",float(max(rows)),"line",line)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    for s in [F(1,3),F(8,15)]:
        verify(s)
    u = F(1,5)
    low = sum(2*u**j/j for j in range(1,19,2))
    high = low+2*u**19/(19*(1-u*u))
    assert F(441,250)>2*F(3,10)*F(64,75)*high*F(9,4)
    factor = F(18,5)*(F(441,250)-F(3,10)*F(8,15))
    assert factor==F(3609,625)
    assert F(4271099096,10**10)<1/(factor*high)<1/(factor*low)<F(4271099097,10**10)
    print("C >=",float(1/(factor*high)))
    print("PASS")
