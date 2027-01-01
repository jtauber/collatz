"""Pointwise last-meeting expansion for actual Collatz votes. Exact integers."""
from functools import lru_cache
from check import need, barrier, walk, safe, label, tied


def tail_counts(n):
    """Unnormalised Pr(n-T>L) from two marginal count tables."""
    need(tied(n) and n>=5,"date")
    k,m=barrier(n),n-1
    c=[barrier(i) for i in range(m+1)]
    p=[[1]]
    for i in range(1,m+1):
        row=p[-1]
        p.append([x+y if a>=c[i] else 0
                  for a,(x,y) in enumerate(zip([0]+row,row+[0]))])
    total=p[m][k]*p[m][k-1]
    tails=[total]
    f=[(int(a==k),int(a==k-1)) for a in range(m+1)]
    for j in range(m,1,-1):
        low=high=mass=0
        for r,(u,v) in zip(p[j],f):
            mass+=r*(low*u-high*v)
            high+=r*u
            low+=r*v
        need(high*low==total and 0<=mass<=tails[-1],"tail monotonicity")
        tails.append(mass)
        f=[(u+x,v+y) if a>=c[j-1] else (0,0)
           for a,((u,v),(x,y)) in enumerate(zip(f,f[1:]))]
    need(tails[1]==total and tails[-1]==0,"tail endpoints")
    return tails


def meeting(n,x,w,stop):
    k, B = barrier(n), 1<<n
    M = 8*B
    c = [barrier(i) for i in range(n+1)]
    step = [pow(3,-i,M) for i in range(k+1)]
    # Ordinary integer walks give an independent reference at small dates.
    def direct():
        vals=[0,0]
        for z in range(x,x+B):
            y,v=walk(z,n)
            if sum(v)==k and safe(v):
                vals[v[-1]]+=sum(label((y+j*3**k)%8) for j in range(w))
        return vals

    @lru_cache(None)
    def score(i,a,u):
        # u = x minus the tail contribution to the zero-state source.
        if a<c[i] or a>i:
            return 0
        if not i:
            return sum(label((3**k*((u+B-1)//B+h))%8) for h in range(w))
        return score(i-1,a,u)+score(i-1,a-1,(u+(step[a]<<(i-1)))%M)

    @lru_cache(None)
    def count(i,a):
        if a<c[i] or a>i:
            return 0
        if not i:
            return 1
        return count(i-1,a)+count(i-1,a-1)

    m=n-1
    u0=(x+(step[k]<<m))%M
    d0,d1=score(m,k,x),score(m,k-1,u0)
    if n<=13:
        need([d0,d1]==direct(),"direct votes")
    total=count(m,k-1)*count(m,k)
    acc=covered=0
    pairs=[(k-1,k,u0,x)]
    rows=[]
    for i in range(m-1,stop-1,-1):
        more=[]
        for a,b,u,v in pairs:
            for e in [0,1]:
                r=a-e
                if not count(i,r): continue
                y=(u+e*(step[a]<<i))%M
                for f in [0,1]:
                    s=b-f
                    if not count(i,s): continue
                    z=(v+f*(step[b]<<i))%M
                    if r==s:
                        need((y-z)%(1<<(i+1))==(1<<i),"shift order")
                        acc+=score(i,r,y)*score(i,s,z)
                        covered+=count(i,r)**2
                    else:
                        need(r<s,"strict order")
                        more.append((r,s,y,z))
        pairs=more
        signed=budget=mass=0
        for r,s,y,z in pairs:
            weight=score(i,r,y)*score(i,s,z)
            signed+=weight
            budget+=abs(weight)
            mass+=count(i,r)*count(i,s)
        need(acc+signed==d0*d1,"pointwise")
        need(covered+mass==total,"mass")
        need(budget<=9*mass,"bound")
        rows.append((n-i,acc,signed,budget,mass))
    if stop==2:
        need(rows[-1][2:]==(0,0,0),"full expansion")
    return (d0,d1),rows


def run():
    print("n w L 8x/B D0 D1 subtotal signed_remainder absolute_budget unresolved_pairs")
    for n in (5,10,13,18,21):
        tails=tail_counts(n)
        for w in (1,3):
            best=None
            for j in [8*i for i in range(8)]+[35]:
                x=j<<(n-3)
                d,table=meeting(n,x,w,2 if n<=13 else max(2,n-6))
                for L,subtotal,residual,budget,mass in table:
                    need(mass==tails[L],"independent tail determinant")
                    if subtotal+budget<0 and (best is None or L<best[0]):
                        best=(L,j,*d,subtotal,residual,budget,mass)
            need(best is not None, "certificate")
            print(n,w,*best)
    print("n median_R mean_R second_moment_R (decimal display only)")
    for n in (5,10,13,18,21,67,70,102,251,503,1002):
        tails=tail_counts(n)
        median=next(L for L,u in enumerate(tails) if 2*u<=tails[0])
        first=sum(tails)/tails[0]
        second=sum((2*L+1)*u for L,u in enumerate(tails))/tails[0]
        print(n,median,"%.8f %.8f"%(first,second))
    print("PASS")


if __name__=="__main__":
    run()
