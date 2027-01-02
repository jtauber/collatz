"""Finite checks for the binary and geometric statements in scales.md."""
from collections import defaultdict
from itertools import product
from fractions import Fraction as F
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")


def parity(bits):
    # Read in forward shortcut time. Use the affine numerator for the cell.
    q=0
    for i,b in enumerate(bits):
        if b:
            q=3*q+2**i
    return q


def assess(a,b):
    # Recover every short-cut gap directly. Count runs even at unequal counts.
    n=len(a)
    h=j=0
    cuts=[]
    for j in range(n):
        if sum(a[:j])==sum(b[:j]):
            cuts.append(j)
            z,r=divmod(parity(a[j:])-parity(b[j:]),3**sum(a[j:]))
            assert r==0 and z
            ell=0
            while j+ell<n and a[j+ell]==b[j+ell]:
                ell+=1
            assert abs(z)>=2**ell and z%2**(ell+1)==2**ell
    for j in cuts:
        m=runs=r=unequal=quiet=0
        active=False
        for x,y in zip(a[j:],b[j:]):
            if x!=y:
                m+=1
            elif r:
                unequal+=1
            else:
                quiet+=1
                runs+=not active
            active=(x==y and r==0)
            r+=x-y
        assert m+unequal+quiet==n-j and r==0 and runs<=m+1
        h+=runs
    return len(cuts),h


def binary():
    cut=pairs=runs=0
    old={0:1}
    for n in range(1,15):
        cells=defaultdict(list)
        counts=defaultdict(int)
        for word in product((0,1),repeat=n):
            k=sum(word)
            cells[k,parity(word)%3**k].append(word)
        dual=defaultdict(int)
        for (k,_),words in cells.items():
            counts[k]+=1
            ends=[[w for w in words if w[-1]==e] for e in (0,1)]
            dual[k]+=all(ends)
            for a,b in product(*ends):
                c,h=assess(a,b)
                cut+=c
                runs+=h
                pairs+=1
        for k in range(n+1):
            assert old.get(k-1,0)+old.get(k,0)-dual[k]==counts[k]<=comb(n,k)
        old=counts
    print("through 14 bits, opposite-final-bit pairs",pairs,"equal cuts",cut,"runs",runs)


def geometric():
    # Finite truncation of iid geometric letters. Test the prepending identity,
    # posterior agreement, and the padding and trimming used in (H8).
    p=F(5,8)
    law={e:p*(1-p)**(e-1)/(1-(1-p)**4) for e in range(1,5)}
    prev={0:F(1)}
    comparisons=0
    for n in range(1,7):
        words=defaultdict(list)
        mod=3**n
        for w in product(range(1,5),repeat=n):
            y=0
            weight=F(1)
            for e in w[::-1]:
                y=(3*y+1)*pow(2,-e,mod)%mod
                weight*=law[e]
            words[y].append((w,weight))
        prob={}
        disagree=F(0)
        for y,items in words.items():
            group=defaultdict(F)
            for w,v in items:
                group[w[0]]+=v
            total=prob[y]=sum(group.values())
            assert total
            for e,v in group.items():
                parent=((2**e*y-1)//3)%(3**(n-1))
                assert v==law[e]*prev[parent] and 0<v<=total
            disagree+=total-sum(v*v/total for v in group.values())
            for w,v in items:
                alt=next((z for z,_ in items if z[0]!=w[0]),None)
                if alt is None:
                    continue
                i=max(sum(w),sum(alt))
                drop=min(w[0],alt[0])-1
                bits=[]
                for u in (w,alt):
                    t=[0]*i
                    for j in range(1,n+1):
                        t[i-sum(u[:j])]=1
                    assert parity(t)*pow(2,-i,mod)%mod==y
                    bits.append(t[:i-drop])
                a,b=bits
                assert sum(a)==sum(b)==n and a[-1]!=b[-1]
                assert (parity(a)-parity(b))%mod==0
                comparisons+=1
        assert sum(prob.values())==1 and 0<disagree<1
        prev=prob
    print("truncated source through six letters, trims",comparisons,
          "final posterior disagreement rounded",round(float(disagree),8))


if __name__=="__main__":
    binary()
    geometric()
