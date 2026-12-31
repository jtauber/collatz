"""Exact checks for the variable-horizon supplement to Paper 3.

Regenerate both integer scans and grid.txt as described in horizons.md.
The verifier itself uses only the Python standard library.
"""
from pathlib import Path
from fractions import Fraction as Q
from functools import lru_cache
from collections import Counter, deque
from itertools import accumulate
import sys

HERE=Path(__file__).resolve().parent
D,A,S=1<<22,1<<48,1<<60
# The first scan is shared with the manuscript. A self-contained copy is
# included in the review bundle.
earlier=HERE/'scan528'
if not earlier.exists():
    earlier=HERE.parent/'paper3-replay'
SCANS={528:earlier/'sums.txt', 541:HERE/'scan541'/'sums.txt'}
LIMIT=max(SCANS)+1
C=[0]
for i in range(1,LIMIT+1):
    C.append(C[-1]+int(3**C[-1]<2**i))

def require(ok,where):
    if not ok:
        raise ArithmeticError(where)

def paths():
    p=[{0:1}]
    for i in range(1,370):
        v=p[-1]
        p.append({z:v.get(z-1,0)+v.get(z,0) for z in range(i-C[i]+1)})
    return p

pop=paths()

def budget():
    require(all(3**(C[i]-1)<2**i<3**C[i] for i in range(1,LIMIT+1)),"barriers")
    cutoff,day=max((i*3**(C[i]-1)//(3*(2**i-3**(C[i]-1))),i)
                   for i in range(1,LIMIT+1))
    for x in range(2,cutoff+1):
        a,y=0,x
        for h in range(1,LIMIT+1):
            a+=y&1
            y=(3*y+1)//2 if y&1 else y//2
            require((y<x)==(a<C[h]),(x,h))
            if y<x:break
    print("Small starts to",cutoff,"at date",day,"checked through",LIMIT)
    R=2**120
    require((1+Q(7,R))**255-1<Q(4000,R) and
            (1+Q(4002,R))**8-1<Q(65536,R),"root table")
    require(Q(65536,R)+Q(7,2**64)+Q(2,S)<Q(4,S),"angle rounding")
    require(4+7*(4095+255)<32768 and 4*32768<S,"rotations")
    require(32769*350*32772<S and 350*32772*2**36<S,"normalised states")
    require(3*(2*S)**2<2**127 and (23*2**49+D)*2**62<2**128,"integer sizes")

@lru_cache(None)
def weights():
    w=[0]*16
    for h in range(1,D):
        w[min(15,(h&-h).bit_length()-1)]+=(2*A+3*h-1)//(3*h)+2*A//D
    require(sum(w)<23*2**49+D,"sum of weights")
    return w

def tables(N):
    M=C[N]
    it=iter(SCANS[N].read_text().splitlines())
    v=[[0]*16 for z in pop[M]]
    for a in range(0,D,D//4):
        require(next(it)==f"{a} {a+D//4}","scan range")
        for z,row in enumerate(v):
            idx,*vals=next(it).split()
            require(int(idx)==z and len(vals)==16,"shape")
            for h,val in enumerate(vals):
                require(len(val)==32 and 0<=int(val,16)<2**128,"bucket")
                row[h]+=int(val,16)
    require(next(it,None) is None,"trailing data")
    w=weights()
    require(all(abs(v[0][b]-S*w[b])<=w[b]*(S>>36) for b in range(16)),"unit")
    # R[m,r,z] bounds the unnormalised, weighted, NONCONSTANT
    # Fourier sum, in units of 1/(A*S). All transfers are integer.
    R={}
    for b in range(16):
        r=N-b
        R[M,r]=[(p*(sum(v[z][b:])+(S>>36)*sum(w[b:])))<<b
                for z,p in pop[M].items()]
        for m in range(M-1,C[N-16]-1,-1):
            R[m,r]=list(accumulate(R[m+1,r]))[:len(pop[m])]
        for m in range(M+1,M+16):
            prev=R[m-1,r]
            R[m,r]=[a+b for a,b in zip([0]+prev,prev+[0])][:len(pop[m])]
    return R

def gridbounds():
    result={}
    for ln in (HERE/'grid.txt').read_text().splitlines():
        if ln.startswith('base '):
            T=int(ln.split()[1])
            continue
        r,m,z,b,P,*ranges=map(int,ln.split())
        require(0<z<=9 and m<=350 and 0<P==pop[m][z]<2**64,"grid population")
        require(1<=r-T<=16 and b<=23 and b>=r-T+3 and len(ranges)==r-T,"grid")
        require((P<<b)<2**125,"range width")
        for n,R in enumerate(ranges,T):
            require(0<=R<=P<<b,"empirical range")
            # In scaled bin units, a residual arc has length in [L,2L).
            # Its integer envelope grows by at most z+1.
            L=1<<(b+n-r)
            require(z+1<=L,"local range")
            key=(T,n,m,r,z)
            require(key not in result,"duplicate")
            result[key]=Q(R+(z+1)*P,L*P)
    return result

@lru_cache(None)
def law(i,j,k):
    survivors=Counter({k:1})
    probs={}
    for r in range(i+1,j+1):
        v=Counter()
        for a,b in survivors.items():
            v[a]+=b
            v[a+1]+=b
        dead=sum(b for a,b in v.items() if a<C[r])
        survivors={a:b for a,b in v.items() if a>=C[r]}
        probs[r]=Q(dead,1<<(r-i))
    p=sum(probs.values())
    require(p+Q(sum(survivors.values()),1<<(j-i))==1,"partition")
    return p,probs

def atoms(m,z):
    # The common additive shift in (13) is not needed.
    for a in range(m):
        if a<C[a+1]:continue
        x=-(1<<a)*pow(3,-a,1<<LIMIT)
        if z==1:yield x
        elif z==2:
            for b in range(a+1,m):
                if b-1>=C[b+1]:
                    yield x-(1<<b)*pow(3,1-b,1<<LIMIT)
        else: raise ArithmeticError("unexpected sparse size")


def ranks(n,i,j,k,m,z):
    # Ordered by residue modulo 2^i separately in each successive block.
    from bisect import bisect_right
    P=pop[m][z]
    W=1<<(j-i)
    ss=[0]*W
    for v in range(W):
        y=v
        a=k
        for h in range(i+1,j+1):
            a+=y&1
            if a<C[h]: break
            y=(3*y+1)//2 if y&1 else y//2
        ss[(v*pow(3,-k,W))%W]=1 if a<C[h] else -1
    diff=sum(ss)
    require(Q(diff,W)==2*law(i,j,k)[0]-1 and diff!=0,"mask")
    if diff<0:ss=[-x for x in ss]
    points,labels=zip(*sorted((x%(1<<i),(x>>i)%W) for x in atoms(m,z)))
    require(len(set(points))==P==len(labels),"row count")
    if i==n:
        low,high=P,2*P
    else:
        line=points+tuple(x+(1<<i) for x in points)
        low=min(bisect_right(line,x+(1<<n))-a-1 for a,x in enumerate(points))
        high=P
    require(0<low<=P,"minimum population")
    q=deque([(0,0)])
    best=2*P
    prefix=0
    start=0
    start_block,start_index=0,0
    r=0
    for y in range(W+2):
        for offset in labels:
            prefix+=ss[(y-offset)%W]
            r+=1
            if r>low:
                start+=ss[(start_block-labels[start_index])%W]
                start_index+=1
                if start_index==P:
                    start_index=0
                    start_block+=1
                while q and q[-1][1]<=start:q.pop()
                q.append((r-low,start))
            if r>=low:
                while q[0][0]<r-high:q.popleft()
                best=min(best,prefix-q[0][1])
    return best



def run(N,first_j,gr,covered):
    T=N-16
    R=tables(N)
    @lru_cache(None)
    def widths(n,m,r):
        b=N-r
        vals={}
        best=Q(0)
        for z in reversed(pop[m]):
            e=Q(R[m,r][z],A*S*pop[m][z])+Q(1<<b,D)
            best=max(best,min((1<<(r-n))*min(1,e),gr.get((T,n,m,r,z),1<<(r-n))))
            vals[z]=best
        return vals
    def cost(n,i,j,k,m,z):
        p,probs=law(i,j,k)
        w=lambda r:widths(n,m,max(r,n+1))[z]
        a=w(j)
        b=w(i)
        gap=abs(1-2*p)
        return min(a,b+(1-gap)*a,b+2*sum(w(r)*v for r,v in probs.items()))/gap
    print("scan",N,"M",C[N])
    print("j K first_n last_n strict ties first_bit_rank_tests worst_ratio_ppb rank_margin")
    failed=[]
    total=Counter()
    for j in range(first_j,N+1):
        if C[j]==C[j-1]:
            continue
        K=C[j]-1
        require(2**(j-1)<3**K<2**j,"jump")
        x=(1<<K)*pow(3**K,-1,1<<(j-K))-1
        y=x
        for r in range(1,j+1):
            require((y&1)==int(r<=K),"witness")
            y=(3*y+1)//2 if y&1 else y//2
            require((y<x)==(r==j),"drop")
        strict=ties=0
        worst=Q(0)
        margins=[]
        for n in range(T,j-1):
            require(K<n,"upper bound applicable")
            require((n,j) not in covered,"duplicate date")
            covered.add((n,j))
            total["pairs"]+=1
            for i in range(n,j):
                for k in range(C[i],K+1):
                    p,_=law(i,j,k)
                    if p==Q(1,2):
                        ties+=1
                        continue
                    strict+=1
                    # At both lengths cover all z >= 1. z=0 can occur
                    # only when i=n, k=K, shift=0. Handle it analytically.
                    for shift in (0,1):
                        m=K+i-n+shift
                        z=max(1,m-k)
                        value=cost(n,i,j,k,m,z)
                        while value>=1 and z<=2 and j-i<=8:
                            margin=ranks(n,i,j,k,m,z)
                            margins.append(margin)
                            if margin<=0:failed.append(("rank",n,i,j,k,m,z,margin))
                            z+=1
                            value=cost(n,i,j,k,m,z)
                        if value>=1:
                            failed.append(("width",n,i,j,k,m,z,-(-value*1000//1)))
                        worst=max(worst,value)
        print(j,K,T,j-2,strict,ties,len(margins),-(-worst*10**9//1),min(margins,default="-"))
        total["strict"]+=strict
        total["ties"]+=ties
        total["rank"]+=len(margins)
    print("totals",dict(total))
    if failed: print("Unresolved",len(failed),failed[:30])
    require(not failed,"horizon checks")
    return total

def calendars(covered):
    pairs=Counter()
    print("F j K first_n last_n pairs no_terminal_tie no_tie_at_any_deadline_from_n")
    for F in range(514,543):
        j=max(r for r in range(1,F+1) if C[r]>C[r-1])
        K=C[F]-1
        low=512 if F<=529 else 525
        row=Counter()
        for n in range(low,j-1):
            require(C[j]==C[F] and (n,j) in covered,"terminal coverage")
            # Every earlier strict nontrivial question was decided with
            # at least as much information as is now disclosed.
            for h in range(n+2,j):
                if C[h]>C[h-1]:
                    require((n,h) in covered and C[h]-1<=K-1,"earlier date")
            tied={r for r in range(n+1,F+1) for k in range(C[n],C[r])
                  if law(n,r,k)[0]==Q(1,2)}
            row["pairs"]+=1
            row["terminal"]+=int(F not in tied)
            row["every"]+=int(not tied)
            if n==512:require(not tied,"step 512")
        print(F,j,K,low,j-2,row["pairs"],row["terminal"],row["every"])
        pairs+=row
    print("Calendar totals",dict(pairs))
    require(pairs==Counter(pairs=255,terminal=241,every=43),"calendar")

def main():
    budget()
    gr=gridbounds()
    take=sys.argv[1:] or ["528","541"]
    covered=set()
    totals=Counter()
    for scan in take:
        N=int(scan)
        totals+=run(N,{528:514,541:530}[N],gr,covered)
    if not sys.argv[1:]:
        print("Combined",dict(totals))
        require(totals==Counter(pairs=157,strict=3367,ties=216,rank=52),"summary")
        calendars(covered)
    print("PASS")

if __name__=="__main__":
    main()
