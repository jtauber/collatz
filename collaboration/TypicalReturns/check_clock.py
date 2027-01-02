"""Rational check of the return regression interval. No floating-point inputs."""
from fractions import Fraction as F
from pathlib import Path


def check():
    # Crude rational comparisons covering q in [0.499,0.501].
    q0, q1 = F(499,1000), F(501,1000)
    assert 512*1000 > 499*1026 and 512*1000 < 501*1022
    assert F(1414,1000)**2 < 2 and F(1733,1000)**2 > 3
    assert F(1681,1000)**4 < 8 and F(2280,1000)**4 > 27
    assert F(1733,1000)*q1 / (F(1414,1000)-1+q1) < F(95,100)
    assert q1 / (F(1414,1000)-1+q1) < 12*F(5,100)
    assert 0 < q1 < 16*(F(1681,1000)-1+q1-F(2280,1000)*q1)
    r = F(61,100)
    assert 4*F(95,100)**40 < r
    assert (q0*F(3,2)/(1-(1-q0)*F(3,2)))/F(3,2)**4 < r

    n = 2048
    m = (n-1)//40
    err = 64*r**m
    # E[|e-2| 1_{mismatch}] at lag j is bounded by H(floor((j-1)/40)).
    # Each positive term in H decreases by a factor at most 2/3 for m>=51.
    assert r*F(2*m+4,2*m+2) < F(2,3) and F(2*m+6,4*(2*m+4)) < F(2,3)
    H = (2*m+2)*err + F(2*m+4, 2**(2*m+2))
    lag_loss = F(n+40*3,2)*H
    assert lag_loss < F(82,10**6)

    # Symmetric difference with the cubic term removed. Compute the norm
    # of the error using the *exact* geometric likelihood inner products.
    weights = {j: F(a*512,12) for j,a in [(-2,1),(-1,-8),(1,8),(2,-1)]}
    assert sum(weights.values())==0 and sum(w*F(j,512) for j,w in weights.items())==1
    norm2 = sum(v*w * F(2*512**2, 2*512**2-i*j)**n
                for i,v in weights.items() for j,w in weights.items()) - F(n,2)
    assert 0 <= norm2 < F(18,100000)**2
    stencil_loss = F(9,100000)
    end_loss = err * sum(map(abs, weights.values()))
    assert end_loss < F(1,10**6)

    probs = {}
    for line in Path(__file__).with_name("clock_cdf.txt").read_text().splitlines():
        j,Q,a,b,d,e = map(int,line.split())
        assert j in weights and j not in probs and Q == 1 << 46 and 0<=a<=b<d<=e<=Q
        q = F(512,1024+j)
        probs[j] = q*F(d-b,Q), q*F(e-a,Q)
    low = sum(w*probs[j][w<0] for j,w in weights.items())
    high = sum(w*probs[j][w>0] for j,w in weights.items())
    print("stationary four-point difference:",low,high)
    assert F("0.1426374") < low <= high < F("0.1442862")
    loss = lag_loss + stencil_loss + end_loss
    assert loss < F(173,10**6)
    b0, b1 = F("0.14246"), F("0.14446")
    assert b0 < low-loss and high+loss < b1
    assert 2**50508 < 3**31867 and 3**79335 < 2**125743
    u0,u1 = 2-F(125743,79335), 2-F(50508,31867)
    c0,c1 = F("0.2244879"), F("0.2244908")  # typical-535 (2)
    assert F(".03321") < u0*(c0-b1) <= u1*(c1-b0) < F(".03405")
    assert F(".03086") < 2*(c0-b1)**2/u1 <= 2*(c1-b0)**2/u0 < F(".03243")
    print("0.14246 < beta < 0.14446")
    print("0.03321 < p - mu beta < 0.03405")
    print("0.03086 < 2 (c - beta)^2 / mu < 0.03243")


if __name__ == "__main__":
    check()
