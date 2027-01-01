"""Exact finite checks of the local hypotheses and cost recursion in converse.md."""
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
from functools import lru_cache


@lru_cache(None)
def log_bounds(x):
    # ln x from 2*atanh((x-1)/(x+1)), reduce to [1,2].
    if x > 2:
        lo, hi = log_bounds(x/2)
        a,b = log_bounds(F(2))
        return lo+a,hi+b
    if x < 1:
        lo,hi = log_bounds(1/x)
        return -hi,-lo
    z = (x-1)/(x+1)
    y = 2*sum(z**i/i for i in range(1,53,2))
    return y, y+2*z**53/(53*(1-z*z))


a,b = F("1.64179412077"),F("1.64179412078")
l3,h3 = log_bounds(F(3))
assert a*log_bounds(a)[1]-(a-1)*log_bounds(a-1)[0]<l3
assert b*log_bounds(b)[0]-(b-1)*log_bounds(b-1)[1]>h3


def barrier(n):
    l,u=log_bounds(F(n+1))
    return (n*a+3*l/(2*log_bounds(a/(a-1))[1]),
            n*b+3*u/(2*log_bounds(b/(b-1))[0]))


def independent(M, v):
    # Push forward every first exponent through the maximum possible clock.
    n=0
    while 3**n<M: n+=1
    w={}
    options=Counter()
    for e in range(1,4*n+1):
        inv=pow(2,-e,M)
        for z,cost in v.items():
            y=(1+3*z)*inv%M
            w[y]=min(w.get(y,4*n+1),cost+e)
            options[cost+e]+=1
    assert len(w)==2*M//3
    pairs=Counter()
    for z in range(M):
        points=(z,(4*z+1)%M,(16*z+5)%M)
        pair=[w[x] for x in points if x in w]
        assert len(pair)==2
        pairs[min(pair)]+=1
    return w,options,pairs


def pair_test(n, v, hitcounts, rows):
    M=3**n
    units=2*M//3
    tests=0
    independent_rows=0
    for k in range(1,n+2):
        hist=rows[n,k]
        assert len(hist)==4*n+1
        factor=2 if k%3 else 1
        assert sum(hist)*factor==units and min(hist)>=0
        if n<=8:
            a=pow(4,k)
            b=(a-1)//3
            cnt=Counter()
            for z,cost in v.items():
                target=(a*z+b)%M
                if target in v:
                    cnt[max(cost,v[target])]+=1
            assert hist==[cnt[s] for s in range(4*n+1)]
            independent_rows+=1
        joint=0
        for u,w in enumerate(hist):
            joint+=w
            h=hitcounts.get(u,0)
            assert factor*joint<=h
            if 2*u>=3*n and 0<h<units:
                # The equal-budget pair bound with eta = 1/2.
                assert (factor*joint)**2*units<=h**3, (n,k,u)
                tests+=1
    return tests,independent_rows


def main():
    data={}
    for line in Path(__file__).with_name('counts.txt').read_text().splitlines()[1:]:
        n,s,cells,branches,both=map(int,line.split())
        data.setdefault(n,[]).append((s,cells,branches,both))
    assert list(data)==list(range(1,17))
    joint={}
    for line in Path(__file__).with_name('pairs.txt').read_text().splitlines()[1:]:
        n,k,*counts=map(int,line.split())
        assert (n,k) not in joint
        joint[n,k]=counts
    assert len(joint)==152
    pchecks=pind=0
    Amax=F(0); Bmin=F(2)
    achecks=bchecks=matches=0
    old={0:1}
    v={0:0}
    print('depth  unit cells  mean minus barrier  worst loss  least boundary')
    for n,rows in data.items():
        M=3**n
        hitcounts={}
        hits=pairs=total=0
        low,high=barrier(n)
        assert int(low)==int(high)
        maximum=F(0); minimum=F(2)
        if n<=8:
            v,options,joined=independent(M,v)
            hist=Counter(v.values())
        assert [x[0] for x in rows]==list(range(n,4*n+1))
        for s,f,g,z in rows:
            hits+=f; pairs+=z;total+=s*f
            hitcounts[s]=hits
            assert g==sum(max(s-j,0)*amount for j,amount in old.items())
            assert hits<=g
            if n<=8:
                assert (hist[s],sum(a for j,a in options.items() if j<=s),joined[s])==(f,g,z)
                matches+=1
            if 3*n<=2*s and s<=low:
                val=(F(g,hits)-1)*(1+high-s)**3
                assert val<7
                maximum=max(maximum,val)
                achecks+=1
            p=F(3*hits,2*M)
            if 0<p<1:
                val=(F(pairs,M)-p)/(p*(1-p))
                assert val>F(4,5)
                minimum=min(minimum,val)
                bchecks+=1
        assert hits==2*M//3 and pairs==M
        ntests,nind=pair_test(n,v,hitcounts,joint)
        pchecks+=ntests
        pind+=nind
        old={s:f for s,f,g,z in rows}
        Amax=max(Amax,maximum); Bmin=min(Bmin,minimum)
        print('%5d %11d %19.6f %11.6f %15.6f' %
              (n,hits,F(total,hits)-(low+high)/2,maximum,minimum))
    print('A checks:',achecks,'B checks:',bchecks,'independent histogram rows:',matches)
    print('P checks:',pchecks,'independent shift histograms:',pind)
    print('P with exponent 1/2 through depth 16 only')
    assert Amax<7 and Bmin>F(4,5)
    print('A < 7 and B > 4/5 through depth 16 only')


if __name__=='__main__':
    main()
