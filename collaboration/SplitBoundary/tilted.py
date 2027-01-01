"""Exact checks for block savings and offset penalties in tilted.md."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod
from pathlib import Path
import runpy

root=Path(__file__).resolve().parents[1]
lib=runpy.run_path(str(root/'SplitBoundary/ends.py'))
lo_a,hi_a,ln,levels,offsets=(lib[k] for k in ('a','b','bounds','levels','offsets'))
checks=Counter()


def rounding(x,up):
    den=10**14
    return F(int(x*den)+int(up),den)


def neg_exp(x,up):
    # Positive x<=4. Positive Taylor partial sum, then geometric remainder.
    assert 0<=x<=4
    a=t=F(1)
    for j in range(1,38):
        t=t*x/j
        a+=t
    assert x/39<1
    return rounding(1/(a if up else a+t*x/38/(1-x/39)),up)


def coefficients():
    l,h=ln(F(3))
    print("lambda delta m_interval gamma_upper gamma_with_epsilon_upper")
    for x,y,d,cap,high,eps,new_limit in [
            (rounding(l,False),rounding(h,True),F(13,80),F('2.294141'),F('.65235'),F('0.000001'),F('.65235')),
            (F(3,2),F(3,2),F(4817,25000),F('2.105335'),F('.63290'),F(1,20000),F('.633'))]:
        def value(v,up):
            t=x if up else y
            z=1+neg_exp(t,up)+neg_exp(t*(2-v),up)
            return 2-v/3+ln(z)[int(up)]/t
        m0,m1=[max(value(d,up),d+value(F(1),up)) for up in (False,True)]
        g=y*(m1-lo_a)/l
        assert m0<m1<cap and g<high and y*(m1-lo_a+eps)/l<new_limit
        print(float(x),float(d),float(m0),float(m1),float(g),float(y*(m1-lo_a+eps)/l))


def digits():
    # r=1/3 and q over all triples through 12, test both integer shapes.
    for v in (0,1):
        a=(1,2,3-v)
        weights=[3**(3-j) for j in a]
        for q in product(range(13),repeat=3):
            if sum(q):
                H=[max(q[j]*weights[(b+j)%3] for j in range(3)) for b in range(3)]
                assert max(H)<=3**(2-v)*min(H)
                # (prod H)^(1/3) >= 9 * sum(q) * (prod weights)^(1/3) / sum(weights)
                assert prod(H)*sum(weights)**3 >= (9*sum(q))**3*prod(weights)
                checks['row_bounds']+=1


def types(c):
    for i in range(1,len(c)-2):
        N=len(c[i])
        for x,v in enumerate(c[i]):
            if v==999:
                continue
            stamps=sorted((c[i+1][x+j*N]-v,x+j*N) for j in range(3))
            digits=tuple(d for d,_ in stamps)
            assert digits in ((1,2,4),(1,2,3),(1,2,2),(1,1,2),(1,1,1))
            checks['parents']+=1
            if digits==(1,2,3):
                y=stamps[-1][1]
                assert max(c[i+2][y+j*N*3] for j in range(3))<=v+5
                checks['forced_good']+=1


def unions(c):
    # All R_d through allowance h. A larger D cannot improve V even with
    # every residue, since e^lambda=3 and all k below are <=4.
    h=8
    prior={0:[{0}]+[set() for _ in range(h)]}
    for i in range(1,6):
        prior={y:offsets(i,y,h,c,81,prior) for y,v in enumerate(c[i]) if v<999}
        for k in range(1,5):
            n=3**k
            pay=[c[k][u] if u%3 else 2+c[k][(4*u+1)%n] for u in range(n)]
            for y,storage in prior.items():
                cost=c[i][y]
                layer=[{r%n for r in st} for st in storage]
                W=max(F(len(a),3**d) for d,a in enumerate(layer))
                A=[c[i+k][y+j*3**i]-cost for j in range(n)]
                assert max(A)<=4*k
                # Check the moment at t=ln3 against smaller rational bounds.
                # 3^(2+3delta)>9 and 3^m exp((ln 3)^2/2)>20.
                assert sum(3**u for u in A)*W<=n*9*20**k
                checks['single_layer']+=1
                S=set()
                V=[F(0)]*3
                single=[F(0)]*3
                direct=[999]*n
                for d,a in enumerate(layer):
                    S={2*r%n for r in S}|a
                    for b in range(3):
                        cnt=Counter((r+(b<<(cost+d)))%3 for r in S)
                        one=Counter((r+(b<<(cost+d)))%3 for r in a)
                        for j in (1,2):
                            V[b]=max(V[b],F(cnt[j],3**(d+3-j)))
                            single[b]=max(single[b],F(one[j],3**(d+3-j)))
                    for r in S:
                        for j in range(n):
                            z=(r+(j<<(cost+d)))%n
                            if z%3:
                                assert d+c[k][z]>=A[j]
                                checks['available']+=1
                            if r in a:
                                direct[j]=min(direct[j],d+pay[z])
                if k<=2:
                    assert direct==A
                for b in range(3):
                    assert V[b]>=max(single[b],F(1,81))
                    if k==1:
                        assert V[b]==F(1,3**A[b])
                    if V[b]>single[b]:
                        checks['strict_union']+=1
                    # 3^(1+2delta)>3.
                    assert sum(3**u for u in A[b::3])*V[b]<=n*20**(k-1)
                    checks['unions']+=1


def moments(c,z):
    K=2*(1+z+z**3)/(3*(1+z))
    M={i:sum(z**x*h for x,h in Counter(cost).items() if x<999)/(2*3**(i-1))
       for i,cost in enumerate(c) if i}
    powers={j:z**j for j in range(48)}

    @lru_cache(None)
    def block(i,k,y):
        return sum(powers[c[i+k][y+d*3**i]-c[i][y]] for d in range(3**k))/3**k

    for n in range(2,9):
        for i in range(1,n):
            k=n-i
            pay=Counter(v if j%3 else 2+c[k][(4*j+1)%3**k] for j,v in enumerate(c[k]))
            assert sum(powers[v]*h for v,h in pay.items())/3**k==K*M[k]
            pos=neg=0
            for y,price in enumerate(c[i]):
                if price==999:
                    continue
                A=block(i,k,y)
                saving=K*M[k]/A
                assert saving>=1
                q=powers[price]/(2*3**(i-1))
                pos+=q*A*saving/M[n]
                neg+=q/saving/M[i]
            assert pos==K*M[i]*M[k]/M[n] and pos*neg==1
            checks['cuts']+=1

        # Exact (13) with at most three possible lengths, selected from
        # the known cost and known cell before reading the block.
        @lru_cache(None)
        def walk(i,y):
            if i==n:
                return powers[c[i][y]]
            k=min(n-i,1+(c[i][y]+y)%3)
            return sum(walk(i+k,y+d*3**i) for d in range(3**k))/(3**k*block(i,k,y))
        for i in range(1,n):
            assert sum(walk(i,y) for y in range(3**i) if y%3)==M[i]*(2*3**(i-1))
            checks['adapted']+=1


if __name__=='__main__':
    coefficients()
    digits()
    tables=[[0]]
    for i,old,new in levels(12):
        if i==1:
            tables.append(old)
        tables.append(new)
    types(tables)
    unions(tables)
    for r in (F(17,16),F(6,5)):
        moments(tables,r)
    print(sorted(checks.items()))
