"""Exact dual certificates against arbitrary phases of an unobserved terminal column."""
from fractions import Fraction
from math import lcm
from pathlib import Path


def simplex(A,c):
    """Maximise c.x over x>=0 with A.x<=1. Bland pivots over rationals."""
    n,m=len(c),len(A)
    T=[[Fraction(v) for v in row]+[Fraction(i==j) for j in range(m)]+[Fraction(1)]
       for i,row in enumerate(A)]
    T.append(list(map(Fraction,[-v for v in c]+[0]*(m+1))))
    basis=list(range(n,n+m))
    while True:
        j=next((j for j in range(n+m) if T[-1][j]<0),None)
        if j is None: break
        _,_,i=min((T[i][-1]/T[i][j],b,i) for i,b in enumerate(basis) if T[i][j]>0)
        basis[i]=j
        T[i]=[x/T[i][j] for x in T[i]]
        for k,r in enumerate(T):
            if k!=i and r[j]:
                T[k]=[x-r[j]*y for x,y in zip(r,T[i])]
    x=[Fraction(0)]*n
    for i,b in enumerate(basis):
        if b<n: x[b]=T[i][-1]
    y=T[-1][n:n+m]
    assert min(x+y)>=0
    assert all(sum(a*b for a,b in zip(row,x))<=1 for row in A)
    assert all(sum(a*b for a,b in zip(col,y))>=v for col,v in zip(zip(*A),c))
    assert sum(a*b for a,b in zip(x,c))==sum(y)
    return x,y


def weights(k,w):
    ell=(1,-1,1,-1,1,1,-1,-1)
    g=3**k%8
    return [[sum(ell[g*(i-j+h)%8] for h in range(w)) for i in range(8)] for j in range(8)]


def score(H,F):
    return [sum(x*v for x,v in zip(H,col)) for col in zip(*F)]


def certify(H0,H1,k,w):
    F=weights(k,w)
    A,B=score(H0,F),score(H1,F)
    signs=[(b>0)-(b<0) for b in B]
    x,y=simplex([[v*s for v,s in zip(row,signs)] for row in F],
                [-v*s for v,s in zip(A,signs)])
    den=lcm(*(v.denominator for v in x))
    signed=[int(v*den)*s for v,s in zip(x,signs)]
    U=score(signed,list(zip(*F)))
    assert max(U)<=den and -sum(v*t for v,t in zip(A,signed))==den*sum(y)
    return sum(y),signed,U,y


def bins():
    for line in Path(__file__).with_name("split.txt").read_text().splitlines():
        if line.startswith("bins "):
            n,k,_,r,h,*v=map(int,line.split()[1:])
            yield n,k,(h<<n)>>r,v[:8],v[8:]
