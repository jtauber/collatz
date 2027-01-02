"""Rational checks for the two-row reduction. No import of D4 or the terminal cap."""
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError("Enable assertions")

N,G=28*10**18, 2**80-1
A=F(317,200)
D1=127332079089113630849
D3=128799635244565502


def extend(height,index,total,length):
    while index<length:
        total+=height-index+(117*total+199)//200
        index+=1
    return total


def U(r):
    return int(80*(A**r-1)/(A-1))


def log_bounds(u):
    r=F(u-1,u+1)
    lo=sum(2*r**j/j for j in range(1,301,2))
    return lo,lo+2*r**301/(301*(1-r*r))


l2,h2=log_bounds(2)
l3,h3=log_bounds(3)


def farey(label,cap,scale,minimum):
    # Continued fractions of a rational strictly above the desired ratio.
    x=h3/l2
    P,Q,p,q=1,0,0,1
    while True:
        t=int(x)
        if q+t*Q>cap:
            t=(cap-q)//Q
            p,q=p+t*P,q+t*Q
            break
        p,P,q,Q=P,p+t*P,Q,q+t*Q
        x=1/(x-t)
    if p*Q>P*q:
        p,P,q,Q=P,p,Q,q
    assert P*q-Q*p==1 and max(Q,q)<=cap<q+Q
    assert p*h2<q*l3 and P*l2>Q*h3
    lo=scale*(P*l2-Q*h3)
    print(label,cap,p,q,P,Q,int(lo*10**6))
    assert lo>minimum
    return p,q,P,Q


assert (8+F(133*152,10))*(A**153-1)/(A-1)<2**150
assert 3**200*(N+1)**200 < 2**317*N**200
assert 154**2<N and 154<2**8
assert 153*2**81<2**90-1
assert 107*90*(A**47-1)/(A-1)<D1
assert F(153*N,G)<F(4,1000)
print("case cap lower_p lower_q upper_P upper_Q floor(10^6 * scaled gap)")
farey("initial",2**150,2**191-1,153)
farey("high",extend(191,146,D1,151),G,107)
farey("short",D1,G,153)
assert U(11)<22000
assert 2*D3+151*U(51)<extend(80,142,D3,144)
farey("short pieces",extend(80,142,D3,144)+22000,N,50)
farey("fifty",D3+49*U(52),N,196)
farey("many",extend(80,142,D3,149)+22000,N,F(4247,1000))
cap=extend(80,142,D3,151)+22000
p,q,P,Q=farey("one or two",cap,N,F(755117,10**6))
assert N*(P*h2-Q*l3)<F(755118,10**6)
assert N*(q*l3-p*h2)>3 and cap<2*Q
assert 4*N<2**67
for r in (1,2,5,6,7):
    gap=F(755,1000) if r<3 else F(4247,1000)
    upper=r-gap+F(4,1000)
    assert upper<(r-(0 if r<3 else 4))*F(N,N+154)
assert F(755117,10**6)-F(153**2,2*N)-F(N+1,G-153)*151>F(7516,10000)
assert F(755118,10**6)+F(153,N)+F(N+1,2*G+1)<F(75514,100000)
assert N*10000*50<7516*67*N
assert (67*N+50)*3**27<50*(2*G+1)*2**27
assert F(4247,1000)-F(153*N,G)>F(106,25)
assert F(6*25,106)+F(2,N)<F(100,66)
assert F(5*25,106)<F(125,100)
print("No D4 needed in the cutting step through 153. All bounds for 151 passed.")
B=200000000
assert 2**191+154<2**192
farey("152 high",extend(191,146,D1,151)+B,G,107)
farey("152 short",extend(80,142,D3,144)+B+22000,N,50)
farey("152 many",extend(80,142,D3,149)+B+22000,N,F(4247,1000))
cap2=extend(80,142,D3,151)+B+22000
assert farey("152 up to two",cap2,N,F(755117,10**6))==(p,q,P,Q)
assert cap2<2*Q
print("With the terminal cap only, the same sets of searches cover 152.")
