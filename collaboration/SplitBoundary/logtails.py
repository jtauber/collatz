"""Verify the double-tail experiment of logtails.md from the two word recursions."""
from collections import Counter
import contextlib
from fractions import Fraction as F
import io
from pathlib import Path
import runpy

here=Path(__file__).resolve().parent
lib=runpy.run_path(str(here/'halves.py'))
stats=Counter()
data={}
for line in (here/'logtails_scan.txt').read_text().splitlines()[1:]:
    n,s,lo,b,total,t,k,low,first,last,high=map(int,line.split())
    key=n,s,t,k
    assert key not in data and s>=lo and t in (0,1) and 0<=k<=12
    assert lib['budget'](n)==(lo,b)
    count=sum(v for a,v in lib['rows'][n].items() if a>=s)
    assert total==3*count**2
    assert 0<=low<=min(first,last)<=max(first,last)<=high<=total
    data[key]=low,first,last,high,total
    stats['rows']+=1
    if not (t or k):
        stats['triples_with_threshold']+=total


def verify(n,H):
    lo,b=lib['budget'](n)
    for s in range(lo,max(lib['rows'][n])+1):
        for t in (0,1):
            for k in range(13):
                row=data[n,s,t,k]
                if k:
                    assert all(x<=y for x,y in zip(data[n,s,t,k-1],row))
                if t:
                    assert all(x<=y for x,y in zip(data[n,s,0,k],row))
                if s==max(lib['rows'][n]):
                    assert row==data[n,s,0,k]
                if H is not None:
                    hits=sum(v for (x,y,z,j),v in H.items()
                             if min(x,y)>=s and (2*s if t else x+y)-z<=b+k)
                    assert hits==row[1]
                    stats['independent_counts']+=1


if __name__=='__main__':
    c=[[0]]
    for n,old,new in lib['levels'](12):
        if n==1:
            c.append(old)
        c.append(new)
    for n in range(1,10):
        with contextlib.redirect_stdout(io.StringIO()):
            H=lib['sample'](n,c) if n<=6 else None
        verify(n,H)
    print('relaxed K positive_even_worst strict_majority_even_worst strict_majority_best minimum_fraction n s')
    for t in (0,1):
        for k in range(7):
            a=[(F(lo,total),F(hi,total),n,s)
               for (n,s,r,j),(lo,f,l,hi,total) in data.items() if (r,j)==(t,k)]
            assert len(a)==24
            print(t,k,sum(lo>0 for lo,*_ in a),sum(2*lo>1 for lo,*_ in a),
                  sum(2*hi>1 for _,hi,*_ in a),*min((lo,n,s) for lo,hi,n,s in a))
    assert data[9,22,0,2]==(1,5,1,7,6912)
    assert data[9,22,1,4][-2:]==(2113,6912)
    assert data[9,22,1,5][0]==3830
    print(sorted(stats.items()))
