"""Exact equal-cut trials and histogram checks of halves.md."""
from collections import Counter, defaultdict
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from pathlib import Path
import runpy

root=Path(__file__).resolve().parents[1]
converse=runpy.run_path(str(root/'SplitConverse/test.py'))
barrier=converse['barrier']
levels=runpy.run_path(str(root/'SplitBoundary/lifts.py'))['levels']
rows=defaultdict(Counter)
for line in (root/'SplitConverse/counts.txt').read_text().splitlines()[1:]:
    n,s,h,*rest=map(int,line.split())
    if h:
        rows[n][s]=h
checks=Counter()
record={}


def budget(n):
    lo,hi=barrier(n)
    l2,h2=barrier(2*n)
    assert int(lo)==int(hi) and int(lo)<lo and int(2*lo-h2)==int(2*hi-l2)
    return int(hi)+1,int(2*lo-h2)


def mean(n):
    return F(sum(v*p for v,p in rows[n].items()),sum(rows[n].values()))


def moment(n,z):
    return sum(z**v*p for v,p in rows[n].items())/sum(rows[n].values())


def prefix(x,n,cost):
    # Return the constant term of the inverse word for the chosen
    # representative. Apply the smallest minimizing letter at each step.
    y=x
    for i in range(n,0,-1):
        for e in range(3-y%3,4*i+1,2):
            a=((y<<e)-1)//3
            if cost[i][y%(3**i)]==e+cost[i-1][a%(3**(i-1))]:
                y=a
                break
        else:
            raise AssertionError((x,n,i))
    return y


def sample(n,cost):
    L=3**n
    table=cost[n]
    deep=cost[2*n]
    H=Counter()
    for x,c in enumerate(table):
        if c==999:
            continue
        r0=prefix(x,n,cost)
        slope=pow(2,c,L)
        seen=Counter()
        for d in range(L):
            v=deep[x+d*L]
            r=(r0+d*slope)%L
            total=0
            for j in range(3):
                if r%3:
                    assert v<=c+2*j+table[r]
                    H[c,table[r],v,j]+=1
                    seen[r,j]+=1
                    total+=1
                r=(4*r+1)%L
            assert total==2
        # The remainders for a fixed first half give all pairs (unit, index).
        assert len(seen)==2*L and set(seen.values())=={1}
        checks['prefixes']+=1
    count=sum(H.values())
    assert count==3*(2*L//3)**2
    checks['triples']+=count
    for u,p in rows[n].items():
        for v,q in rows[n].items():
            for j in range(3):
                assert sum(h for (a,b,_,l),h in H.items() if a==u and b==v and l==j)==p*q
    assert F(sum(h*(a+b+2*j-w) for (a,b,w,j),h in H.items()),count)==2*mean(n)-mean(2*n)+2
    for z in [F(17,16),F(6,5)]:
        numerator=sum(h*z**(a+b)*z**(w-a-b) for (a,b,w,j),h in H.items())
        denominator=sum(h*z**(a+b) for (a,b,w,j),h in H.items())
        assert numerator/denominator==moment(2*n,z)/moment(n,z)**2
        checks['tilts']+=1
    s0,budget0=budget(n)
    for s in range(s0,max(rows[n])+1):
        A=Counter()
        for (u,v,w,j),h in H.items():
            if max(u,v)>=s:
                A[u+v-w]+=h
        record[n,s]=A
        q=sum(A.values())
        p=F(sum(j for u,j in rows[n].items() if u>=s),sum(rows[n].values()))
        assert F(q,count)==p*(2-p)
        def share(k):
            return F(sum(j for d,j in A.items() if d<=budget0+k),q)
        k=0
        while share(k)<=F(1,2):
            k+=1
        print(n,s,q,share(0),share(1),share(2),k)
        checks['tails']+=1
    return H


def center(n):
    # Midpoint from exact bounds, used only in the descriptive table.
    lo,hi=barrier(n)
    assert hi-lo<F(1,10**8)
    return (hi+lo)/2


def histogram():
    print('n E[X_n] E[W] D_log(6/5) E[S]')
    with localcontext() as ctx:
        ctx.prec=50
        def num(x):
            return D(x.numerator)/D(x.denominator)
        z=F(6,5)
        for n in range(1,9):
            b=2*center(n)-center(2*n)
            m=2*mean(n)-mean(2*n)
            t=num(z).ln()
            delta=num(moment(n,z)**2/moment(2*n,z)).ln()/t-num(b)
            print(n,*(format(x,'.7f') for x in (num(mean(n)-center(n)),num(m-b),delta,num(m+2))))
    for n in range(1,9):
        j=n
        for z in (F(17,16),F(6,5)):
            prod=F(1)
            j=n
            r=0
            while 2*j<=16:
                prod=prod**2*moment(j,z)**2/moment(2*j,z)
                j*=2
                r+=1
                assert prod*moment(j,z)==moment(n,z)**(2**r)
                checks['telescopes']+=1


def replay_scan():
    # Streaming C++ enumeration of all equal cuts through depth 18.
    # Check every joint excess count against the direct method where present.
    ties=(root/'SplitBoundary/halves_ties.txt').read_text().splitlines()
    ext={int(row[0]):list(map(int,row.split()[1:])) for row in ties[3:]}
    assert 2*ext[2][-1] < 3772224 < 2*ext[3][0]
    best=[[] for _ in range(5)]
    for line in (root/'SplitBoundary/halves_scan.txt').read_text().splitlines():
        label,ns,choice,ss,nn,*counts=line.split()
        n,j,s,m=map(int,(ns,choice,ss,nn))
        if label=='summary':
            assert s==3*(2*3**(n-1))**2
            checks['scan_triples']+=s
            if 2*n<=16:
                assert F(m,s)==2*mean(n)-mean(2*n)+2
            continue
        data=Counter({i-4:int(v) for i,v in enumerate(counts) if int(v)})
        assert sum(data.values())==m and len(counts)==8*n+5
        a=sum(h for v,h in rows[n].items() if v>=s)
        assert m==3*a*(4*3**(n-1)-a)
        if (n,s) in record and j==0:
            assert data==record[n,s]
            checks['scan_vs_direct']+=1
        limit,b=budget(n)
        if s<limit:
            continue
        for k in range(5):
            yes=sum(v for d,v in data.items() if d<=b+k)
            if n==9 and s==22:
                assert b==2 and yes==ext[k][j+1]
                checks['extreme_vs_direct']+=1
            best[k].append((F(yes,m),n,j,s))
    print("K passes tests min_all n convention threshold min_through_half_8")
    for k,d in enumerate(best):
        print(k,sum(2*f>1 for f,*_ in d),len(d),*min(d),min(f for f,n,j,s in d if n<=8))


if __name__=='__main__':
    histogram()
    c=[[0]]
    for n,old,new in levels(12):
        if n==1:
            c.append(old)
        c.append(new)
    for n,h in enumerate(c[1:],1):
        assert Counter(v for v in h if v<999)==rows[n]
    print('n threshold triples fraction_W_le_0 fraction_W_le_1 fraction_W_le_2 first_nonnegative_K_strict_majority')
    for n in range(1,7):
        sample(n,c)
    replay_scan()
    print(sorted(checks.items()))
