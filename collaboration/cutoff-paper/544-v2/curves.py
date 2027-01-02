"""Inverse list curves from rStation 544 v1 §6. No external dependencies."""
from math import erf, exp, inf, log, log2, pi, sqrt

alpha = log2(3)
mu = 2-alpha
h = log(2)


def F(d):
    return erf(sqrt(d))-2*sqrt(d/pi)*exp(-d) if d>0 else 0.


def inverse(p,Q):
    # First invert the mass as a function of d. Then evaluate (16).
    lo, hi = 0., 12.
    for _ in range(60):
        d = (lo+hi)/2
        y = (F(d)-2**(-Q)*F(d-Q*h))/(1-2**(-Q))
        if y<p:
            lo=d
        else:
            hi=d
    x = 4*sqrt(2)*(d**1.5-max(0.,d-Q*h)**1.5)/(3*mu*h)
    # Independent quadrature with v=sqrt(2(d-hu)), including the Jacobian.
    a,b = sqrt(2*max(0.,d-Q*h)), sqrt(2*d)
    steps = 2048
    width = (b-a)/steps
    area = mass = 0.
    for i in range(steps+1):
        v = a+i*width
        factor = width*(1 if i in (0,steps) else 4 if i%2 else 2)/3
        area += factor * 2*v*v/(mu*h)
        mass += factor * v*exp(v*v/2-d)*erf(v/sqrt(2))/(1-2**(-Q))
    assert abs(mass-p)<1e-10 and abs(area-x)<1e-10
    return x


def chart():
    marks = [('J',1),('T',alpha),('P',inf)]
    ticks = ('0.5','1','2','4','8','16','32','64')
    print("Success   List size divided by the square root of L")
    for i in range(9,0,-1):
        line = [' ']*57
        for tick in range(0,57,8):
            line[tick] = '.'
        values = [inverse(i/10,q) for _,q in marks]
        if i==5:
            assert [round(x*100) for x in values]==[309,455,843]
        for (symbol,_),x in zip(marks,values):
            pos = 8*(1+log2(x))
            j = round(pos)
            assert 0<=j<57 and abs(j-pos)<0.499 and line[j] in '. '
            line[j] = symbol
        print(f"  {10*i}%     "+''.join(line))
    print("          "+''.join(t.ljust(8) for t in ticks).rstrip())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    chart()
