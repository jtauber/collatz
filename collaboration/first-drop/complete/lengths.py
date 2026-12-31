"""Propagate the same 334-bit certificate to longer input intervals."""
from certify import Q, M,N,D,A,H,C,HERE,S,read_int,check,weights,up
from bounds import counts
from forecast import forecast
from itertools import combinations


def uncapped():
    rows=read_int(HERE/"integer.txt")
    lines=(HERE/"extra.txt").read_text().splitlines()
    check(lines[0]=="0 22016" and len(lines)==len(rows)+1,"extra header")
    ws=weights()
    correction=[0]*16
    for h in range(1,22017):
        j=min((h&-h).bit_length()-1,15)
        correction[j]+=max(0,(2*A-1)//(3*h)+1-2*A//H)
    check((2*A-1)//(3*22016)+1 <= 2*A//H,"extra support")
    ws=[x+Q(y,A) for x,y in zip(ws,correction)]
    for z,row in enumerate(rows):
        index,*nums=lines[z+1].split()
        check(int(index)==z and len(nums)==16,"extra row")
        for t,val in enumerate(nums):
            check(len(val)==32 and 0<=int(val,16)<2**118,"extra field")
            row[t]+=int(val,16)
    out={}
    for b,w in enumerate(ws):
        check(abs(Q(rows[0][b], A*S)-w) <= w*Q(1,2**36),"uncapped unit")
    for z,row in enumerate(rows):
        for j in range(513,N+1):
            d=1<<(N-j)
            out[z,j]=d*(Q(1,D)+Q(sum(row[N-j:]),A*S)+sum(ws[N-j:])*Q(1,2**36))
    return out


def few_zeros(z,size):
    # The shifted state x+1 assigns the phase -2^i/3^(i-r)
    # to the zero at position i with r earlier zeros.
    steps=[[-(1<<i)*pow(3,-(i-r),1<<N) for i in range(M)] for r in range(z)]
    residues=[sum(steps[r][i] for r,i in enumerate(t))%(1<<N)
              for t in combinations(range(M),z)
              if all(i-r >= C[i+1] for r,i in enumerate(t))]
    check(len(residues)==len(set(residues))==size,("count",z))
    result={}
    for j in range(514,N+1):
        m=1<<j
        points=sorted(x%m for x in residues)
        points+= [m+x for x in points]
        for n in range(513,min(j,527)):
            width=1<<n
            max_count,min_count,hi=0,size,0
            for a in range(size):
                edge=points[a]+width
                while points[hi]<edge:
                    hi+=1
                max_count=max(max_count,hi-a)
                min_count=min(min_count,hi-a-1+int(points[hi]==edge))
            ref=Q(width,m)
            result[n,j]=max(Q(max_count,size)-ref,ref-Q(min_count,size))
    return result


def costs_from(n,base,tiny,paths):
    raw={j:[num*min(1,base[z,j],tiny[z][n,j] if z in tiny else 1)
            for z,num in enumerate(paths[M])] for j in range(n+1,N+1)}
    costs={}
    for i in range(n,N):
        m=M+i-n
        for j in raw:
            if i>n:
                v=raw[j]
                raw[j]=[x+y for x,y in zip([0]+v,v+[0])][:len(paths[m])]
            if j<i:
                continue
            worst=Q(0)
            for ell in range(C[m],334):
                z=m-ell
                worst=max(worst,raw[j][z]/paths[m][z])
                if ell >= C[i]:
                    costs[i,ell,j-n]=worst*(1<<(j-n))
    return costs


def three_zeros(size):
    # The only additional check needed is at j=528 for length 2^523.
    limit=1<<12
    hist=[0]*limit
    a,b,c=[[-(1<<i)*pow(3,-(i-r),1<<N) for i in range(M)] for r in range(3)]
    mask=(1<<N)-1
    for i in range(M):
        if i<C[i+1]:
            continue
        for j in range(i+1,M):
            if j-1<C[j+1]:
                continue
            pair=a[i]+b[j]
            for k in range(j+1,M):
                if k-2>=C[k+1]:
                    hist[((pair+c[k])&mask)>>(N-12)]+=1
    check(sum(hist)==size,"three zeros")
    line=hist+hist
    low=min(sum(line[x:x+127]) for x in range(limit))
    high=max(sum(line[x:x+129]) for x in range(limit))
    print("Three-zero population and bounds for 127 and 129 bins:",size,low,high)
    return max(Q(high,size)-Q(1,32),Q(1,32)-Q(low,size))


def run():
    base=uncapped()
    paths=counts()
    tiny={z:few_zeros(z,paths[M][z]) for z in [1,2]}
    print("Small supports",len(tiny),paths[M][1],paths[M][2])
    print("n L strict tied failed largest cost/gap (1e-12, up) state")
    for n in range(513,527):
        local=base.copy()
        if n==523:
            local[3,528]=min(base[3,528],three_zeros(paths[M][3]))
        costs=costs_from(n,local,tiny,paths)
        rows,ties=forecast(costs,n)
        fails=[r for r in rows if r[0]>=1]
        top=max(rows)
        print(n,n-M,len(rows),len(ties),len(fails),up(top[0]),*top[1:4])
        if fails:
            print("  unresolved",[(r[1:4],up(r[0])) for r in fails[:8]])
        check(not fails and top[0]<Q("0.90"),("strict decisions",n))


if __name__=="__main__":
    run()
