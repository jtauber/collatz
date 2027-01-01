"""Independent exact checks for SplitChi. Python standard library."""
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
from math import prod


def apply(h):
    # Push whole input rows forward under individual exponents.
    m = len(h)
    out = [F()] * (3*m)
    for e in range(1,2*m+1):
        a = F(9 * 4**(2*m-e), 4**(2*m)-1)
        inv = pow(2,-e,3*m)
        for z,w in enumerate(h):
            out[(3*z+1)*inv % (3*m)] += a*w
    return out


def ratios(g,h):
    return [prod(g[i::len(h)]) / x**3 for i,x in enumerate(h) if x]


t1 = apply([F(1)])
t2 = apply(t1)
assert [t2[i]/t1[i%3] for i in range(9) if i%3] == [
    F(x,91) for x in (64,64,205,4,4,205)]
assert set(ratios(t2,t1)) == {F(52480,753571)}
print('depth one',ratios(t2,t1)[0])
n = 0
for r in (1,2,3):
    for seed in range(3):
        h = [F((i*i+seed*i+5)%13+1, 1+i%4) if i%3 else F() for i in range(3**r)]
        for k in range(3):
            g = apply(h)
            values = ratios(g,h)
            if k == 0:
                c = min(values)
            assert min(values)>=c
            n += len(values)
            h = g
print('nonsymmetric conditional tests',n)

for P,Q,bound in [(432348,10**6,'0.40325'),(43234820,10**8,'0.40325'),
                  (47545878,10**8,'0.3575360'),(49839983,10**8,'0.3348749'),
                  (50855181,10**8,'0.32518')]:
    with localcontext() as ctx:
        ctx.prec=64
        val = -(D(P)/D(Q)).ln()/(3*D(2).ln())
        print('P =',P,'rate',val)
        assert val < D(bound)
    if bound in ('0.40325','0.32518'):
        x=F(bound)
        assert P**x.denominator << (3*x.numerator) > Q**x.denominator
assert 1/F('0.32518') > F('3.0752')
assert 1/(2*F('0.32518')) > F('1.5376')
with localcontext() as ctx:
    ctx.prec=64
    a,b=D('1.64'),D('1.65')
    for _ in range(184):
        y=(a+b)/2
        if y*y.ln()-(y-1)*(y-1).ln() < D(3).ln():
            a=y
        else:
            b=y
    print('critical order', (y/(y-1)).ln()/(2*D(2).ln()))
    print('alpha', 2*y-2*D(3).ln()/D(2).ln())
