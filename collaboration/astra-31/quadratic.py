"""Exact rational checks for quadratic.md. No third-party dependencies."""
from fractions import Fraction as F
from math import isqrt


def Q(x):
    return x*(x-1)


def bound(s):
    # For 0<=d<8/9 choose n consecutive offsets in the third class.
    # Maximise over the whole real axis, relaxing d.
    best = []
    for n in range(1,5):
        def branch(d):
            return (F(5,4)+F(n,16)-s*(Q(d)+Q(2*d)/16+
                    sum(Q(4*d+2*i) for i in range(n))/256))
        c = branch(F(0))
        b = (branch(F(1))-branch(F(-1)))/2
        a = branch(F(1))-b-c
        assert a<0
        vertex = -b/(2*a)
        best.append((branch(vertex), n, vertex))
    case1,n,vertex = max(best)
    if s==F(1,3):
        assert (case1,n)==(F(6817,4608),4)
    else:
        assert (case1,n)==(F(66161,44160),3)
    case2 = 1-s*Q(F(8,9))+F(1,4)-s*Q(F(16,9))/16+F(1,4)-11*s/64
    case3 = 1-s*Q(F(4,3))+F(1,2)-s/8+F(1,4)-11*s/64
    # j>=3: upper bound on sqrt(s) and lower bound in the denominator.
    scale = 10**10
    k = isqrt(s.numerator*scale**2//s.denominator)
    assert F(k,scale)**2<=s<F(k+1,scale)**2
    tail = F(1,64)+F(scale,12*k)+F(k+1,1344*scale)
    result = max(case1,case2,case3)+tail
    line = F(179,100)-F(3,10)*s
    assert result < line
    print(s, "first",case1,"n",n,"vertex",vertex,"next",case2,case3,
          "tail <=",float(tail),"total <=",float(result),"line",line)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    mean = lambda k: F(3**(k+1),2**(k+2)-1)
    assert F(7,3)*mean(1)==3 and F(10,9)*mean(2)==2
    for s in [F(1,3),F(8,15)]:
        bound(s)
    # ln(3/2) = 2 atanh(1/5), bracket the remaining geometric series.
    u = F(1,5)
    low = sum(2*u**j/j for j in range(1,19,2))
    high = low+2*u**19/(19*(1-u*u))
    eta = F(64,75)
    assert eta*low > F(1,3) and eta*F(5,8)==F(8,15)
    assert F(179,100)>2*F(3,10)*eta*high*F(9,4)
    factor = F(18,5)*(F(179,100)-F(3,10)*F(8,15))
    assert factor==F(1467,250)
    assert F(4202971135,10**10)<1/(factor*high)<1/(factor*low)<F(4202971136,10**10)
    print("C >=",float(1/(factor*high)))
    print("PASS")
