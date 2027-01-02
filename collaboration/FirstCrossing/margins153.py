"""153 rises. All logarithm comparisons in this file are rational."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path
if not __debug__:
    raise RuntimeError("Enable assertions")

source=run_path(str(Path(__file__).with_name("two_low.py")))
N,A,D1,D3,D4,B,G,extend,check,P,Q,p,q,l2,h2,l3,h3=(
    source[k] for k in "N A D1 D3 D4 B high extend check P Q p q l2 h2 l3 h3".split())
E=extend(D4,76)
assert 3**200*(N+1)**200 < 2**317*N**200
assert 154**2<N and 154<256
assert (8+F(133*152,10))*sum(A**i for i in range(153))<2**150
assert 153*2**81<2**90-1
assert 107*90*sum(A**i for i in range(47))<D1[2]
print("comparison D p q P Q floor(1000 times lower bound)")
check("initial",2**150,2**191-1,153)
check("high",extend(D1,152)+B,G,F(107603,1000))
check("short",D1[2],G,153)
check("single",extend(D3,152)+B,N,F(755,1000))
cap=extend(D3,151)+B+2*E
check("pin",cap,N,F(755,1000))
check("many",extend(D3,149)+B+7*E,N,F(4247,1000))
check("cut",extend(D3,144)+B+8*E,N,F(50211,1000))
check("last",D3[2]+11*E,N,153)
assert F(153*N,G)<F(4,1000)
eps=F(100,N)
for r in (1,2,3,5,6,7,8):
    bound=F(751 if r<4 else 4243,1000)
    max_delta=r-(1 if r<4 else 5)
    assert r-bound < F((max_delta+1)*N,N+154)
    if r in (1,5,6,7,8):
        assert r*N/bound < 2**66
    assert r*N/bound<4*N
assert P*q-Q*p==1 and cap<min(q+Q,2*Q)
assert N*(q*l3-p*h2)>F(3004,1000)
lower,upper=N*(P*l2-Q*h3),N*(P*h2-Q*l3)
assert F(755117,10**6)<lower<upper<F(755118,10**6)
assert (F(755117,10**6)-F(151*N,G))*2**66/N>F(198,100)
assert F(755117,10**6)-F(151*N,G)-eps>F(7516,10000)
assert F(755118,10**6)+F(N+1,2*G+1)+eps<F(75514,100000)
assert F(755118,10**6)+F(2,3)**28+eps<F(75514,100000)
assert F(7516,10000)*F(67,50)>1
assert 7*N/F(424,100)+3 < 5*N/3
assert F(145*N,G)<F(4,1000)
assert (N+1)*3**30 > (2*G+1)*2**30
cap8=extend(D3,145)+B+7*E
check("eight",cap8,N,F(4247,1000))
r,s,R,S=423372672964960618,267118416222671843,630118245525664765,397560349370386783
assert R*s-r*S==1 and max(s,S)<=cap8<min(s+S,2*S)
assert N*(s*l3-r*h2)>45
assert F(4247225,10**6)<N*(R*l2-S*h3)<N*(R*h2-S*l3)<F(4247226,10**6)
assert F(4247225,10**6)-F(145*N,G)-F(17,2*N)>F(42438,10000)
assert F(4247226,10**6)+F(17,2*N)<F(424723,100000)
print('PASS: cuts, open endpoints, pinning and both charge windows')
