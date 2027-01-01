"""Checks of folded log moments, signed clock kernels, and weighted orbit counts."""
from collections import defaultdict
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from math import comb, factorial, fsum, log, log2, pi, sqrt

getcontext().prec = 46


def spline(p,u):
    """Density of minus the sum of p independent [0,1] variables."""
    if not -p < u <= 0:
        return 0
    return sum((-1)**i*comb(p,i)*(-u-i)**(p-1)
               for i in range(p+1) if -u>=i)/factorial(p-1)


def weights(p,z):
    return [(d,spline(p,z-d)) for d in range(int(z//1)-1,int(z//1)+p+2) if -p<z-d<=0]


def check():
    # The moment in (8) in log base three, with rational substitute for 1/alpha.
    checks = 0
    for p in range(1,8):
        for j in range(p):
            values = {sum(q*(z-d)**j for d,q in weights(p,z))
                      for z in (F(i,41) for i in range(-40,1))}
            assert len(values)==1 and (j!=0 or values=={1})
            checks += 41
    print('folded moment evaluations',checks)
    rows = 0
    for r in range(1,6):
        for beta in (F(12,19),F(53,84)):
            for z in (F(i,23) for i in range(-22,1)):
                for j in range(r+1):
                    v = sum((-1)**(r-l)*comb(r,l)*q*(2*d-l)**j
                            for l in range(r+1) for d,q in weights(r+1,z+l*beta))
                    target = factorial(r)*(2*beta-1)**r if j==r else 0
                    assert v==target
                    rows += 1
    print('signed moment identities',rows)


def hermite(r,x):
    a,b = 1,x
    for i in range(r):
        a,b = b,x*b-(i+1)*a
    return a


def clock(r,n):
    # Divide each exact NB mass by p_n(v) before subtracting near-equal terms.
    beta = D(2).ln()/D(3).ln()
    z = -D('0.37')
    v0 = 2*n
    scale = D(v0).sqrt()
    rows = [(l,d,q*comb(r,l)*(-1)**(r-l)) for l in range(r+1)
            for d,q in weights(r+1,z+l*beta)]
    start = int(v0-8*scale)
    p = D(comb(start-1,n-1))/D(2)**start
    ratios = [D(comb(start+l-1,n+d-1))/D(2)**(start+l) for l,d,q in rows]
    error = D(0)
    size = D(0)
    for v in range(start,2*v0-start+1):
        scaled = scale**r*sum(q*a for (_,_,q),a in zip(rows,ratios))
        approx = (2*beta-1)**r*hermite(r,D(v-v0)/scale)*p
        error += abs(scaled-approx)
        size += abs(scaled)
        ratios = [mass*(v+l)/(2*(v+l-n-d+1)) for (l,d,_),mass in zip(rows,ratios)]
        p = p*v/(2*(v-n+1))
    return size,error


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def orbits(m,p):
    N = 2**m
    weights = {x:spline(p,log2(x/N)/log2(3))/x for x in range(1+N//3**p,N+1)}
    total = fsum(weights.values())
    weights = {x:w/total for x,w in weights.items()}
    t = m//2
    hist = weights
    start = 0
    rows = {}
    for i in range(10*m+1):
        later = defaultdict(float)
        for x,v in hist.items():
            later[step(x)] += v
        if i in (t,5*m,10*m):
            delta = fsum(abs(hist.get(x,0)-later.get(x,0)) for x in hist.keys()|later.keys())/2
            assert abs(later.get(1,0)-hist.get(1,0))<=delta+1e-12
            rows[i] = delta
            if i==t:
                start = fsum(later.get(x,0)-hist.get(x,0) for x in later
                             if later[x]>hist.get(x,0))
        hist = later
    direct = [defaultdict(float),defaultdict(float)]
    for x,w in weights.items():
        for _ in range(t):
            x = step(x)
        direct[0][x] += w
        direct[1][step(x)] += w
    assert abs(start-rows[t])<1e-12
    assert abs(start-1+fsum(min(v,direct[1].get(x,0)) for x,v in direct[0].items()))<1e-12
    return sqrt(t)*start, rows[5*m], rows[10*m]


if __name__=='__main__':
    check()
    print('r n scaled_clock_L1 error_L1_in_eight_sd_window')
    for r in range(1,5):
        old = 100
        for n in (256,1024,4096,16384):
            size,error = clock(r,n)
            assert error<old
            old = error
            print(r,n,f'{size:.8f}',f'{error:.8f}')
    print('early limits box and triangle',*(f'{x/sqrt(2*pi):.8f}' for x in (1,2/log2(3)-1)))
    print('m spline_order sqrt(t)*D(t) at t=floor(m/2), D(5m), D(10m)')
    for m in (12,15,18):
        for p in (1,2):
            print(m,p,*(f'{x:.8f}' for x in orbits(m,p)))
