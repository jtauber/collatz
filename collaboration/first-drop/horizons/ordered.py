"""Exact translate-averaged binary accuracy for any n < j and width 2^n.

Computes the coefficient-barrier problem. For actual drops the result holds
above the finite cutoff in horizons.md and at every start >= 2 for j <= 542.
The routine enumerates hidden words and continuations, not all suffix orders.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction
from itertools import product


def need(test,what):
    if not test: raise ArithmeticError(what)


def barrier(j):
    c=[0]
    for i in range(1,j+1):
        c.append(c[-1]+int(3**c[-1]<2**i))
    return c


def positive(m,c,mod):
    # A row contains residues at precision j, indexed by hidden weight.
    row={0:[0]}
    for i in range(m):
        new=defaultdict(list)
        for k,points in row.items():
            step=(1<<i)*pow(3,-k-1,mod)
            new[k+1].extend((x-step)%mod for x in points)
            if k>=c[i+1]:new[k].extend(points)
        row=new
    return row


def suffix(m,n,ell,c):
    v=Counter({ell:1})
    for i in range(m+1,n+1):
        new=Counter()
        for k,size in v.items():
            new[k+1]+=size
            if k>=c[i]:new[k]+=size
        v=new
    return v


def averaged(n,j,L):
    need(0<=L<=n<j,"parameters")
    c=barrier(j)
    m=n-L
    Q=1<<j
    B=1<<n
    @lru_cache(None)
    def shifts(k):
        # Encode each future parity word by its affine residue contribution.
        out=[]
        for bits in product([0,1],repeat=j-n):
            a,x,drop=k,0,False
            for h,b in enumerate(bits,n):
                a+=b
                if b:x-=(1<<h)*pow(3,-a,Q)
                drop|=a<c[h+1]
            out.append((x%Q,drop))
        need(len(set(x for x,d in out))==Q//B,"lifts")
        return out
    survivors=total=0
    strict=True
    for ell,points in positive(m,c,Q).items():
        P=len(points)
        for k,mult in suffix(m,n,ell,c).items():
            survivors+=mult*P
            if k>=c[j]:
                total+=mult*P*Q
                continue
            v=shifts(k)
            sign=2*sum(d for x,d in v)-len(v)
            line=sorted(((x+t)%Q,int(d)) for t,d in v for x in points)
            need(len(set(x for x,d in line))==len(line),"distinct")
            drops=sum(d for x,d in line[:P])
            for s,(x,d) in enumerate(line):
                gap=(x-line[s-1][0])%Q
                total+=mult*gap*max(drops,P-drops)
                if sign and sign*(2*drops-P)<=0:strict=False
                drops+=line[(s+P)%len(line)][1]-d
    return Fraction(total,Q*survivors),survivors,strict


def direct(n,j):
    # Actual orbits for one full period of interval placements.
    Q=1<<j
    B=1<<n
    rows=[]
    for x in range(2,2+Q+B):
        y=x
        word=k=0
        for r in range(1,j+1):
            if r<=n:
                word=2*word+(y&1)
                k+=y&1
            y=(3*y+1)//2 if y&1 else y//2
            if y<x:break
        rows.append((k,word,int(y<x)) if r>n else None)
    survivors=sum(t is not None for t in rows[:B])
    total=[0]*(n+1)
    for L in range(n+1):
        cells=defaultdict(lambda:[0,0])
        score=0
        def add(t,delta):
            if t is None:return
            k,w,d=t
            a=cells[k,w%2**L]
            nonlocal score
            score-=max(a)
            a[d]+=delta
            score+=max(a)
        for t in rows[:B]:add(t,1)
        for l in range(Q):
            total[L]+=score
            add(rows[l],-1)
            add(rows[l+B],1)
    return [Fraction(x,Q*survivors) for x in total],survivors


def examples():
    def cell(left,L):
        labels=[]
        for x in range(left,left+1024):
            y=x
            k=w=0
            for h in range(1,13):
                if h<=10:
                    k+=y%2
                    w=2*w+y%2
                y=(3*y+1)//2 if y%2 else y//2
                if y<x:break
            if h>10 and k==7 and w%2**L==0:
                labels.append((x,int(y<x)))
        return labels
    for left,L,expected in [(1647,1,(18,9)),(2031,0,(30,8)),(2031,2,(6,4))]:
        data=cell(left,L)
        need((len(data),sum(d for x,d in data))==expected,"translated interval")
        print("Left",left,"suffix of",L,"zeros, population and drops",*expected)
        if L==2:print(data)


if __name__=="__main__":
    examples()
    for n,j in [(6,9),(8,13),(10,12),(11,16)]:
        ref,S=direct(n,j)
        print("n j survivors",n,j,S)
        for L in range(n+1):
            a,s,strict=averaged(n,j,L)
            need(a==ref[L] and s==S,("accuracy",n,j,L))
            if n==10:
                print("L",L,"mean",a,"gain",a-ref[0],"strict signs",strict)
                need(strict==(L==0) and (a==ref[0])==(L<=1),"counterexample")
        print("Exhaustive agreement at every suffix length.")
    print("PASS")
