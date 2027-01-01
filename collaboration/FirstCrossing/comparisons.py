"""Exact comparisons in rises.md. No trajectory hypotheses beyond the cited caps."""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run without -O")

N = 28*10**18
A = F(317,200)
D1 = (191,146,127332079089113630849)
D3 = (80,142,128799635244565502)
D4 = (80,73,4587292)


def extend(cap,r):
    h,j,d = cap
    while j<r:
        d += h-j+(117*d+199)//200
        j += 1
    return d


def bracket(x):
    z = F(x-1,x+1)
    lo = 2*sum(z**j/j for j in range(1,400,2))
    return lo,lo+2*z**401/(401*(1-z*z))


l2,h2 = bracket(2)
l3,h3 = bracket(3)


def check(name,D,scale,threshold):
    p,q,P,Q = 1,1,2,1
    while q+Q <= D:
        if (p+P)*h2 < (q+Q)*l3:
            p,q = p+P,q+Q
        else:
            assert (p+P)*l2 > (q+Q)*h3
            P,Q = p+P,q+Q
    assert P*q-Q*p==1 and p*h2 < q*l3 and P*l2 > Q*h3
    assert 1 <= q <= D and 1 <= Q <= D < q+Q
    lower = scale*(P*l2-Q*h3)
    assert lower>threshold
    print(name,D,p,q,P,Q,int(1000*lower))


if __name__=="__main__":
    assert 3**200*(N+1)**200 < 2**317*N**200
    assert 150 < 2**8
    assert (8+F(133*152,10))*sum(A**i for i in range(149))<2**150
    print("bound D p q P Q floor(1000 times lower bound)")
    check("initial",2**150,2**191-1,149)
    check("high",extend(D1,149),2**80-1,107)
    assert F(149*2**81,2**90-1)<1
    assert 107*90*sum(A**i for i in range(43))<D1[2]
    check("short",D1[2],2**80-1,149)
    assert extend(D3,146)==812889847168844958
    check("low",extend(D3,149),N,F(4247,1000))
    check("cut",extend(D3,144)+5*extend(D4,74),N,50)
    check("last",D3[2]+7*extend(D4,74),N,196)
    assert F(149*N,2**80-1)<F(4,1000)
    assert 5+F(4,1000)<F(6,5)*F(4247,1000)
    assert 5+F(6,5)*F(4,1000)-F(4247,1000)<F(4,5)<F(N,N+1)
    assert F(4247,1000)-F(4,1000)>F(106,25)>4+F(1,5)
    check("barrier150",extend(D3,150),N,F(755,1000))
    print("PASS")
