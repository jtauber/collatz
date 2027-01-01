"""Check the deduction in rises-421.md from the four *universal* piece caps.
Python 3 standard library only. Does not verify the imported searches.
"""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run without -O")

N = 28*10**18
S = 148
A = F(317,200)
# (height, maximum number of rises, bound on number of odd inputs)
D1 = (191, 146, 127332079089113630849)
D2 = (80, 146, 812889847168844958)
D3 = (80, 142, 128799635244565502)
D4 = (80, 73, 4587292)


def append(block, count):
    h, r, d = block
    assert count >= r
    while r < count:
        d += h-r+(117*d+199)//200
        r += 1
    return d


def log_bounds(n):
    x = F(n-1,n+1)
    lo = 2*sum(x**j/j for j in range(1,400,2))
    return lo, lo + 2*x**401/(401*(1-x*x))


l2, u2 = log_bounds(2)
l3, u3 = log_bounds(3)


def compare(label, D, scale, threshold):
    p,q,P,Q = 1,1,2,1
    while q+Q <= D:
        if (p+P)*u2 < (q+Q)*l3:
            p,q = p+P, q+Q
        else:
            assert (p+P)*l2 > (q+Q)*u3
            P,Q = p+P, q+Q
    assert 1 <= q <= D and 1 <= Q <= D < q+Q
    assert P*q-p*Q == 1 and p*u2 < q*l3 and P*l2 > Q*u3
    lower = scale*(P*l2 - Q*u3)
    assert lower > threshold, label
    print(label, D, P, Q, int(1000*lower))


if __name__ == '__main__':
    assert S < 2**8
    assert 3**200*(N+1)**200 < 2**317*N**200
    assert (8+F(133,10)*152)*sum(A**i for i in range(S)) < 2**150
    print('step D P Q floor_of_1000_times_lower_bound')
    compare('initial', 2**150, 2**191-1, S)
    compare('81bits', append(D1,S), 2**81-1, 215)
    assert 81*A < 191
    compare('80bits', 81+append(D1,S-1), 2**80-1, 4115)
    assert 4+F(S*N,2**80-1) < F(401,100)
    compare('five', append(D2,S), N, F(424,100))
    assert S-4 == 144 and S//2 == 74
    compare('seven', append(D3,S-4)+4*append(D4,S//2), N, 50)
    assert S-6 == D3[1]
    compare('finish', D3[2]+6*append(D4,S//2), N, 196)
    # At 149, the corresponding five-piece comparison retains the same
    # upper approximant as the five-low-start test at 148.
    p, q, P, Q = 423372672964960618, 267118416222671843, 630118245525664765, 397560349370386783
    assert P*q-p*Q == 1 and p*u2 < q*l3 and P*l2 > Q*u3
    assert Q <= append(D3,145)+4*append(D4,74) < q+Q
    assert F(4247,1000) < N*(P*l2-Q*u3) < N*(P*u2-Q*l3) < F(4248,1000)
    print('PASS')
