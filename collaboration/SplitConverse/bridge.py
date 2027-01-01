"""Cross-check (6) and (13) of converse.md by exact path counts."""
from collections import Counter
from fractions import Fraction as F
from math import comb
from pathlib import Path
from test import barrier


def path_counts(n, s, sign, ceiling=None):
    """Count weak meanders, or walks below a fixed ceiling, by duration and sum."""
    rows=[{0:1}]
    for t in range(1,n+1):
        row={}
        count=0
        for u in range(t,s-n+t+1):
            count+=rows[-1].get(u-1,0)
            h=sign*(t*s-n*u)
            if (h>=0 if ceiling is None else h<=ceiling) and count:
                row[u]=count
        rows.append(row)
    return rows


def check(n, hist, loss):
    lo,hi=barrier(n)
    s=int(lo)
    assert s==int(hi)
    plus,minus=[path_counts(n,s,sign) for sign in [1,-1]]
    total=plus[n][s]
    assert total==minus[n][s] and n*total>=comb(s-1,n-1)
    records=0
    for sign,rows in [(1,plus),(-1,minus)]:
        for t in range(1,n+1):
            for u in range(t,s-n+t+1):
                end=sign*(t*s-n*u)
                if end>=0:
                    rev=path_counts(n,s,sign,end)[t].get(u,0)
                    assert rev==rows[t].get(u,0)
                    records+=1

    # A bridge of total s has constant P_q weight, so (6) uses weight 3^-n
    # per path before the factors 1/rho. Also count every marked letter
    # by gluing the two meanders at its endpoints.
    weight={0:F(1)}
    marked=Counter()
    for t in range(1,n+1):
        new={}
        at_t=0
        for u in plus[t]:
            before=sum(x for v,x in weight.items() if v<u)
            new[u]=before/loss[t,u]
            j=(s*t-n*u)//n
            for v,num in plus[t-1].items():
                if v>=u: continue
                count=num*minus[n-t].get(s-u,0)
                marked[j,u-v]+=count
                at_t+=count
        assert at_t==total
        weight=new
    assert sum(marked.values())==n*total
    # Finite check only. Fourth powers avoid rounding the factor 2^(5e/4).
    for (j,e),m in marked.items():
        assert m**4*2**(5*e) <= (8*total*(j+2+e))**4
    lower=weight[s]/3**n
    exact=F(hist[n,s],3**n)
    assert 0<lower<=exact
    return records,total,lower,exact


def main():
    hist={}
    loss={}
    for line in Path(__file__).with_name('counts.txt').read_text().splitlines()[1:]:
        n,u,h,g,_=map(int,line.split())
        hist[n,u]=hist.get((n,u-1),0)+h
        loss[n,u]=F(g,hist[n,u])
    records=0
    print('depth  bridges  Haar lower (6)  Haar exact')
    for n in range(1,17):
        r,b,a,f=check(n,hist,loss)
        print('%5d %8d %15.8f %11.8f' % (n,b,a,f))
        records+=r
    print('record endpoint checks:',records)
    print('marked occupation (13): q0=5/4, constant 8 through depth 16 only')


if __name__=='__main__':
    main()
