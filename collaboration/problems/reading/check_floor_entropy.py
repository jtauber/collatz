"""Finite renewal and prefix identities, with centred lattice walks allowing ties.

Exact integer weights. No approximation to the infinite harmonic function.
"""
from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def check(scale, centre, weights, N):
    mass=sum(weights)
    assert sum(k*w for k,w in enumerate(weights,1))*scale==centre*mass
    step=[k*scale-centre for k in range(1,len(weights)+1)]
    height=max(step)*N
    t=[[0]*(height+1) for _ in range(N+1)]
    rec=[[0]*(height+1) for _ in range(N+1)]
    v=[0]*(N+1)
    rows=[]
    for n in range(N+1):
        ties=0
        direct=Counter()
        words=Counter()
        surv=Counter()
        for w in product(range(len(weights)),repeat=n):
            h=[0]
            m=1
            for e in w:
                h.append(h[-1]+step[e])
                m*=weights[e]
            low=min(h)
            j=h.index(low)  # first maximum of -W
            ties+=m*(h.count(low)>1)
            if j==n: v[n]+=m
            if j==0:
                for k in range(n+1):
                    surv[w[:k]]+=m
            for b in range(-low,height+1):
                t[n][b]+=m
                rec[n][b]+=m*(j==n)
            for k in range(n-j+1):
                prefix=w[j:j+k]
                direct[prefix]+=m
            if not low: words[w]=m
        rows.append(words)
        for b in range(height+1):
            lhs=sum(v[n-i]*t[i][b] for i in range(n+1))
            rhs=sum(rec[i][b]*mass**(n-i) for i in range(n+1))
            assert lhs==rhs
        assert sum(v[n-i]*t[i][0] for i in range(n+1))==mass**n
        assert all(m==surv[w] for w,m in words.items())
        checks=0
        for k,row in enumerate(rows):
            for w,m in row.items():
                b=sum(step[e] for e in w)
                r=sum(rec[i][b]*mass**(n-k-i) for i in range(n-k+1))
                assert direct.pop(w)==m*r
                checks+=1
        assert not direct
        if n==N:
            assert ties
            print(scale,centre,n,mass**n,ties,checks,(height+1)*(n+1))


print('scale centre depth total_weight tied_weight final_prefixes renewal_tests')
check(3,5,[3,2,1],9)
check(2,3,[1,1],13)
check(5,9,[5,3,1,1],7)
