"""Critical mass and the first moment of its loss, using finite histograms."""
from collections import defaultdict
from decimal import Decimal as D, getcontext
from pathlib import Path

getcontext().prec = 70
data = defaultdict(list)
for row in (Path(__file__).parent.parent/'SplitConverse/counts.txt').read_text().splitlines()[1:]:
    n, u, h, first, _ = map(int, row.split())
    data[n].append((u, h, first))

lo, hi = D('1.6'), D('1.7')
for _ in range(208):
    a = (lo+hi)/2
    if a*a.ln()-(a-1)*(a-1).ln() < D(3).ln():
        lo = a
    else:
        hi = a
a = (lo+hi)/2
r = (a-1)/a
theta = -r.ln()
sigma = (a*(a-1)).sqrt()
pi = D('3.141592653589793238462643383279502884197169399375')
old = 1/(1-r)
der = -r*old**2
print('n    sqrt(n) M     L_n      sqrt(2/pi) L_n/sigma   n weighted loss / Mprev')
for n, rows in data.items():
    center = n*a
    d = center + 3*D(n+1).ln()/(2*theta)
    mass = moment = loss = signed = weighted = D(0)
    hits = 0
    for u,h,first in rows:
        hits += h
        assert first >= hits
        # r^(-an) / 3^n = (a-1)^(-n) by entropy.
        w = r**u/(a-1)**n
        b = w*(first-hits)
        mass += w*hits
        moment += w*hits*(center-u)
        loss += b
        signed += b*(u-center)
        weighted += b*(1+max(d-u, D(0)))
    # Above 4n every budget adds exactly the previous count of units
    # (one at depth zero) to the number of first-letter options.
    assert hits == 2*3**(n-1) and u == 4*n and u > d
    prior = 1 if n == 1 else hits//3
    x = r/(1-r)
    y = r/(1-r)**2
    z = r*(1+r)/(1-r)**3
    b = w*((first-hits)*x+prior*y)
    loss += b
    weighted += b
    signed += b*(u-center)+w*((first-hits)*y+prior*z)
    mass += w*hits*x
    moment += w*hits*((center-u)*x-y)
    assert abs(old-mass-loss) < D('1e-53')
    assert abs(der+signed-moment) < D('1e-53')
    print(f'{n:2d}   {D(n).sqrt()*mass:.8f}   {moment: .8f}       '
          f'{(2/pi).sqrt()*moment/sigma: .8f}             {n*weighted/old:.8f}')
    old, der = mass, moment
