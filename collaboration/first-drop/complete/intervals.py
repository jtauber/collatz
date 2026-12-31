"""Every integer interval of length W >= 2^n, for 512 <= n <= 526.
All errors below are scaled by the ideal number of lifts, W / 2^j.
"""
from itertools import combinations
from lengths import uncapped, costs_from, counts, forecast
from certify import (check, Q, read_int, M, N, HERE, C, up, certify,
                     fixed_budget, survival_test, at_512)


def arbitrary_arcs(z,size):
    # Oscillation of empirical cdf minus the uniform cdf. The jumps have
    # size 1/size and the function decreases linearly in between.
    steps=[[-(1<<i)*pow(3,-(i-r),1<<N) for i in range(M)] for r in range(z)]
    residues=[sum(steps[r][i] for r,i in enumerate(t))%(1<<N)
              for t in combinations(range(M),z)
              if all(i-r >= C[i+1] for r,i in enumerate(t))]
    check(len(residues)==size,"population")
    result={}
    for j in range(513,N+1):
        m=1<<j
        points=sorted(x%m for x in residues)
        check(len(set(points))==size,"distinct")
        before=[a*m-size*p for a,p in enumerate(points)]
        result[j]=Q(max(before)+m-min(before),m*size)
    return result


def arbitrary_three(size):
    # Bound both endpoint errors of ANY arc at j=528. In bin r the
    # scaled discrepancy lies between B*A_r - (r+1)*size and
    # B*A_(r+1) - r*size, for A_r the count before the bin.
    B=1<<14
    hist=[0]*B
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
                    hist[((pair+c[k])&mask)>>(N-14)]+=1
    low=high=total=0
    for r,v in enumerate(hist):
        low=min(low,B*total-(r+1)*size)
        total+=v
        high=max(high,B*total-r*size)
    check(total==size,"three zeros")
    print("Three-zero histogram. Population, bins, lower, upper, scale",
          size,B,low,high,B*size)
    return Q(high-low,B*size)


def run():
    fixed_budget()
    survival_test()
    paths=counts()
    unc=uncapped()
    reg={(z,512+q):w for (z,q),w in certify(read_int(HERE/"integer.txt")).items()}
    arcs={(z,j):w for z in (1,2) for j,w in arbitrary_arcs(z,paths[M][z]).items()}
    arcs[3,N]=arbitrary_three(paths[M][3])
    print("n L strict tied failed largest cost/gap (1e-12, up) state")
    total=ties_total=0
    for n in [*range(512,527),512]:
        # The cap bounds a coefficient DIVIDED by lambda = W/2^512,
        # since arc_length/lambda <= 2^(512-j). Repeat without any cap.
        repeat = n==512 and total>0
        if repeat:
            print("Independent inequality check without the cap")
        base=(reg if n==512 and not repeat else unc).copy()
        for key,w in arcs.items():
            base[key]=min(base[key],w)
        costs=costs_from(n,base,{},paths)
        for k in range(C[n],334):
            # A parent class is the disjoint sum of its two one-bit lifts.
            costs[n,k,0]=costs[n,k,1]
        rows,ties=forecast(costs,n)
        failed=[r for r in rows if r[0]>=1]
        top=max(rows)
        print(n,n-M,len(rows),len(ties),len(failed),up(top[0]),*top[1:4])
        check(not failed and top[0]<Q("0.946" if repeat else "0.944"),("strict signs",n))
        if not repeat:
            total+=len(rows)
            ties_total+=len(ties)
        if n==512:
            check(all(i!=n for i,j,k in ties),"ties at 512")
            for k in (324,325):
                d=at_512(k)
                md=514 if k==324 else 529
                a=costs[512,k,16]
                other=max(v for j,v in d.items() if j!=md)
                check((1-a)*d[md]>(1+a)*other and a<Q("0.0173" if repeat else "0.0167"),"mode")
    check((total,ties_total)==(2290,183),"state counts")
    print(total,"strict signs proved for all lengths W >= 2^n.",ties_total,"ties left open.")


if __name__=="__main__":
    run()
