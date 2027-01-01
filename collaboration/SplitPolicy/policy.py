"""Independent finite sandwiches from exact Bellman and transfer residuals."""
from fractions import Fraction as F
from math import log2, prod


def compare(r):
    M = 3**r
    U = [i for i in range(M) if i%3]
    # Precompute both X -> successors and columns of T by forward images.
    rows = {y:{} for y in range(3*M) if y%3}
    D = 4**(2*M)-1
    for e in range(1,2*M+1):
        inv = pow(2,-e,3*M)
        for x in U:
            y = (inv*(1+3*x))%(3*M)
            assert x not in rows[y]
            rows[y][x] = e
    assert all(len(a)==len(U) for a in rows.values())
    actions = {y:list(a.items()) for y,a in rows.items()}
    T = {y:[(x,9*4**(2*M-e)) for x,e in act] for y,act in actions.items()}
    grouped = {x:[x,x+M,x+2*M] for x in U}

    # Supply candidates only. Laziness damps periodic modes.
    bias = dict.fromkeys(U,0.)
    h = dict.fromkeys(U,1.)
    for _ in range(110):
        B = {y:min(e+bias[z] for z,e in a) for y,a in actions.items()}
        A = {y:sum((c/D)*h[z] for z,c in a) for y,a in T.items()}
        b = {x:sum(B[y] for y in grouped[x])/3 for x in U}
        v = {x:prod(A[y] for y in grouped[x])**(1/3) for x in U}
        bias = {x:(b[x]-b[1]+bias[x])/2 for x in U}
        h = {x:(v[x]/v[1]+h[x])/2 for x in U}

    scale = 10**10
    f = {x:round(bias[x]*scale) for x in U}
    H = {x:round(h[x]*scale) for x in U}
    assert min(H.values())>0
    B = {y:min(e*scale+f[z] for z,e in a) for y,a in actions.items()}
    A = {y:sum(c*H[z] for z,c in a) for y,a in T.items()}
    costs = [F(sum(B[y] for y in grouped[x])-3*f[x],3*scale) for x in U]
    gains = [F(prod(A[y] for y in grouped[x]),(D*H[x])**3) for x in U]
    # Outward rounding to 1/1000 for both quantities, verified by integers.
    m0 = min(costs)*1000
    m1 = max(costs)*1000
    lo = m0.numerator//m0.denominator
    hi = -((-m1.numerator)//m1.denominator)
    u = int(-1000*log2(float(max(gains)))/3)
    v = int(-1000*log2(float(min(gains)))/3)+1
    x,y=max(gains),min(gains)
    assert (x.numerator**1000 << (3*u)) < x.denominator**1000
    assert (y.numerator**1000 << (3*v)) > y.denominator**1000
    # Generous bounds from SplitMeans and elementary logarithms.
    assert F(u,1000)-F('0.113664') > F('0.645')*(F(hi,1000)-F('1.641794'))
    assert F(v,1000)-F('0.113663') < 2*(F(lo,1000)-F('1.641795'))
    print('r',r,'W',r+1,'mean x1000',lo,hi,'lambda x1000',u,v)


if __name__ == '__main__':
    for r in range(1,5):
        compare(r)
