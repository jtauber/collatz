"""Paper 3. Standalone exact checker for the single-pass transform.

Python 3.9+ standard library. See the manuscript for the proof that the
integer C scan encloses the Fourier moduli. Rebuild sums.txt with odd.py.
This checker imports no code from the scan or from earlier research notes.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from pathlib import Path

M, N, D = 334, 528, 2**22
A, S = 2**48, 2**60
C = [0]
for i in range(1, N+1):
    C.append(C[-1] + int(3**C[-1] < 2**i))


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def upper(x):
    return -(-x*10**12//1)


def arithmetic():
    require(all(3**(C[i]-1) < 2**i < 3**C[i] for i in range(1,N+1)), "barrier")
    cutoff, date = max((i*3**(C[i]-1)//(3*(2**i-3**(C[i]-1))),i)
                       for i in range(1,N+1))
    require((cutoff,date)==(158068,485), "small starts")
    for x in range(2,cutoff+1):
        a,y=0,x
        for i in range(1,N+1):
            a+=y&1
            y=(3*y+1)//2 if y&1 else y//2
            require((y<x)==(a<C[i]),(x,i))
            if y<x:
                break
    x=(1<<333)*pow(3**333,-1,1<<195)-1
    y=x
    for i in range(1,N+1):
        require((y&1)==int(i<=333),"witness parity")
        y=(3*y+1)//2 if y&1 else y//2
        require((y<x)==(i==528),"witness drop")
    require((C[512],C[527],C[528])==(324,333,334),"endpoint")
    R=2**120
    require((1+Q(7,R))**255-1<Q(4000,R) and
            (1+Q(4002,R))**8-1<Q(65536,R),"root table")
    require(Q(65536,R)+Q(7,2**64)+Q(2,S)<Q(4,S),"angle rounding")
    require(4+7*(4095+255)<32768 and 4*32768<S,"rotations")
    require(32769*M*32772<S and M*32772*2**36<S,"normalised states")
    require(3*(2*S)**2<2**127 and (23*2**49+D)*2**62<2**128,"integer sizes")
    print("Small starts through",cutoff,"at date",date,"and obstruction checked.")


def paths():
    # z is the number of zeros. Positivity needs testing only at zeros.
    p=[{0:1}]
    for i in range(1,513):
        d=Counter(p[-1])
        for z,v in p[-1].items():
            if i-z-1>=C[i]:
                d[z+1]+=v
        p.append(dict(d))
    require(len(p[M])==124,"transform size")
    print("Survivors per 2^512 starts",sum(p[512].values()))
    return p


def fourier():
    # Each entry is sum w_h ceil(S |approximation|) on one valuation class.
    it=iter(Path(__file__).with_name("sums.txt").read_text().splitlines())
    sums=[[0]*16 for _ in range(124)]
    for a in range(0,D,D//4):
        require(next(it)==f"{a} {a+D//4}","scan range")
        for z,row in enumerate(sums):
            index,*vals=next(it).split()
            require(int(index)==z and len(vals)==16,"shape")
            for b,v in enumerate(vals):
                require(len(v)==32 and 0<=int(v,16)<2**128,"field")
                row[b]+=int(v,16)
    require(next(it,None) is None,"trailing data")
    w=[0]*16
    for h in range(1,D):
        b=min(15,(h&-h).bit_length()-1)
        w[b]+=(2*A+3*h-1)//(3*h)+2*A//D
    require(sum(w)<23*2**49+D,"sum of weights")
    require(all(abs(sums[0][b]-S*w[b])<=w[b]*(S>>36) for b in range(16)),
            "all odd")
    # Use the full weights throughout. One unit of grid corresponds to 1/(A S).
    f={}
    for z,row in enumerate(sums):
        u=A*S//D
        for b in range(15,-1,-1):
            u+=row[b]+w[b]*(S>>36)
            f[z,N-b]=Q(u<<b,A*S)
    return f


@lru_cache(None)
def law(i,k):
    # Exhaustive fair futures. Classify them at the first failing date.
    counts=Counter()
    for word in range(1<<(N-i)):
        a=k
        for j in range(i+1,N+1):
            a+=(word>>(j-i-1))&1
            if a<C[j]:
                counts[j]+=1
                break
        else:
            counts[N+1]+=1
    require(sum(counts.values())==1<<(N-i),"partition")
    return {j:Q(counts[j],1<<(N-i)) for j in range(i+1,N+2)}


def atoms(m,z,skip=0):
    # j_r is the position of zero r. The admissibility condition
    # j_r - r >= c[j_r+1] is monotone in j_r.
    table=[]
    for r in range(skip,z):
        first=next(j for j in range(m) if j-r>=C[j+1])
        require(all(j-r>=C[j+1] for j in range(first,m)),"monotone")
        table.append({j:-(1<<j)*pow(3,r-j,1<<N) for j in range(first,m)})
    mask=(1<<N)-1
    if len(table)==1:
        for x in table[0].values():
            yield x&mask
    elif len(table)==2:
        a,b=table
        for j,k in combinations(range(m),2):
            if j in a and k in b:
                yield (a[j]+b[k])&mask
    else:
        a,b,c=table
        for j,x in a.items():
            for k,y in b.items():
                if j>=k:
                    continue
                t=x+y
                for l,v in c.items():
                    if k<l:
                        yield (t+v)&mask


def tighten(f,p):
    base={k:min(v,1) for k,v in f.items()}
    for z in (1,2):
        pts=list(atoms(M,z))
        size=p[M][z]
        require(len(pts)==size==len({x%(1<<M) for x in pts}),"one or two zeros")
        for j in range(513,N+1):
            m=1<<j
            e=[a*m-x*size for a,x in enumerate(sorted(x%m for x in pts))]
            base[z,j]=min(base[z,j],Q(max(e)+m-min(e),m*size))
    b=14
    hist=Counter(x>>(N-b) for x in atoms(M,3))
    size=p[M][3]
    require(sum(hist.values())==size,"three zeros")
    # At bin boundaries, uniform count changes by size in scaled units.
    # Throughout a bin its signed error lies between the smaller CDF
    # minus the larger baseline and the larger CDF minus the smaller baseline.
    total=lo=hi=0
    for r in range(1<<b):
        lo=min(lo,total-(r+1)*size)
        total+=hist[r]<<b
        hi=max(hi,total-r*size)
    print("CDF extrema and scale",lo,hi,total)
    base[3,N]=min(base[3,N],Q(hi-lo,total))
    return base


def compare(i,k,j,w,dated=False):
    a=law(i,k)
    prob=sum(a[r] for r in a if r<=j)
    gap=abs(1-2*prob)
    if gap==0:
        return None
    cost=min(w[j],w[i]+(1-gap)*w[j])
    if dated and prob<Q(1,2):
        cost=min(cost,w[i]+2*sum(w[r]*a[r] for r in a if r<=j))
    return cost/gap


def mode(k,w):
    a=law(512,k)
    med=next(r for r in a if sum(a[j] for j in a if j<=r)>Q(1,2))
    require(med=={324:517,325:525}.get(k,529),"median")
    if k<=325:
        winner=514 if k==324 else 529
        other=max(v for r,v in a.items() if r!=winner)
        require((1-w)*a[winner]>(1+w)*other,"mode")
    else:
        require(a[529]>Q(1,2),"majority")


def forward(base,p):
    # Compute once per hidden length, then use every n. Never assume
    # independence of the post-interval bits.
    totals={(z,j):e*p[M][z] for (z,j),e in base.items()}
    ratios={n:[] for n in range(512,527)}
    ties=Counter()
    for m in range(M,M+16):
        if m>M:
            totals={(z,j):totals.get((z-1,j),0)+totals.get((z,j),0)
                    for z in p[m] for j in range(513,N+1)}
        for n in ratios:
            i=n+m-M
            if i>=N:
                continue
            for k in range(C[i],C[N]):
                w={j:(1<<(j-n))*max(totals[z,j]/p[m][z] for z in p[m] if m-z<=k)
                   for j in range(max(n+1,i),N+1)}
                if i==n:
                    w[i]=w[i+1]
                for j in range(i+1,N+1):
                    if k>=C[j]:
                        continue
                    v=compare(i,k,j,w)
                    if v is None:
                        require(i!=512,"tie at 512")
                        ties[n]+=1
                    else:
                        ratios[n].append((v,i,j,k))
                if i==512:
                    mode(k,w[N])
                    if k<=325:
                        require(w[N]<Q("0.0173"),"mode margin")
                        print("Step 512, k, relative error, mode and runner-up counts",
                              k,upper(w[N]),*[int(v*65536)
                                             for v in sorted(law(i,k).values(),reverse=True)[:2]])
    print("n L strict tied largest ratio (scaled) i j k")
    for n,results in ratios.items():
        worst,i,j,k=max(results)
        require(worst<Q("0.946"),("strict signs",n))
        print(n,n-M,len(results),ties[n],upper(worst),i,j,k)
    require(sum(map(len,ratios.values()))==2290 and sum(ties.values())==183,
            "state counts")
    require(sum(v for j,v in law(512,325).items() if j<=524)==Q(1007,2048),
            "closest reference probability")
    print("2290 strict signs verified. 183 ties excluded.")


def backward(f,p):
    print("One more bit. k, maximum ratio (scaled), date, final relative width (scaled)")
    pop=p[M-1]
    require(all(p[M][z]==pop.get(z-1,0)+pop.get(z,0) for z in p[M]),"extension")
    require(pop[1]==331 and p[M][1]==332,"sparse counts")
    e={}
    for j in range(513,N+1):
        fee=Q(1<<(N-j),D)
        raw=0
        for z in sorted(pop):
            raw+=p[M][z]*(f[z,j]-fee)
            e[z,j]=(1<<(j-512))*(fee+raw/pop[z])
    for k in range(324,329):
        w={j:max(e[z,j] for z in pop if M-1-z<=k) for j in range(513,N+1)}
        w[512]=w[513]
        worst,j=max((compare(512,k,j,w,True),j) for j in range(513,N+1))
        require(worst<Q("0.981"),("backward",k))
        mode(k,w[N])
        print(k,upper(worst),j,upper(w[N]))
    print("z, positive words, histogram population, nine bins, bad words, fraction (scaled)")
    for z in range(1,5):
        h=Counter(x>>(N-18) for x in atoms(M-1,z,int(z==4)))
        s=sum(h.values())
        if z<4:
            require(s==pop[z],"sparse histogram")
        window=sum(h[i] for i in range(9))
        peak=window
        for t in range(1,1<<18):
            window+=h[(t+8)%(1<<18)]-h[t-1]
            peak=max(window,peak)
        bad=(1-law(512,333-z)[529])*65536
        bound=bad*peak*(pop[1] if z==4 else 1)/pop[z]
        require(bound<Q(1,2),"sparse majority")
        print(z,pop[z],s,peak,bad,upper(bound))


def translates():
    # Exhaustive finite analogues for interval endpoints, wraparound
    # and tie conventions. The formula at full scale is proved in the text.
    for b in range(1,18):
        period=8*b
        for width in range(b,2*period+1):
            wins=ties=0
            for left in range(period):
                a=(left+width-1)//b-(left-1)//b
                d=(left+width-1)//period-(left-1)//period
                wins+=max(0,2*d-a)
                ties+=int(2*d==a)
            require(wins==max(0,2*b-width) and ties==2*max(0,b-abs(width-2*b)),
                    "translate formula")
    print("Translate formulas matched for B=1,...,17 with period 8B, B <= W <= 16B.")


if __name__=="__main__":
    print("Scaled quantities rounded up in units of 10^-12.")
    arithmetic()
    translates()
    p=paths()
    f=fourier()
    forward(tighten(f,p),p)
    backward(f,p)
    print("PASS")
