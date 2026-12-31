"""What can the next disclosed bit buy at step 512?
Uniform over every interval width W >= 2^512. No second transform needed.
"""
from certify import (check, Q, read_int, M, N, D, H, HERE, C, up, certify,
                     fixed_budget, survival_test, at_512)
from bounds import counts
from lengths import uncapped
from itertools import combinations

U=M-1


def remove_last_bit(no_cap=False):
    pop=counts()[M]
    prev=[1]
    for i in range(1,U+1):
        prev=[x+y for x,y in zip(prev+[0],[0]+prev)][:i-C[i]+1]
    check(pop==[x+y for x,y in zip(prev+[0],[0]+prev)],"334 extends 333")
    if no_cap:
        widths={(z,j-512):v for (z,j),v in uncapped().items()}
    else:
        widths=certify(read_int(HERE/"integer.txt"))
    result={}
    for q in range(1,17):
        fee=Q(1<<(16-q),D)
        raw=0
        for z,num in enumerate(prev):
            # Undo the final odd branch by triangle inequality. The other
            # branch is bounded by the previous row. Exclude the constant fee.
            raw+=(widths[z,q]-fee)*pop[z]
            result[z,q]=(raw/num+fee)*(1<<q)
    return prev,result


def sparse_hist(z):
    # Four zeros use a free translation for the first, then a histogram
    # of the other three, even allowing them to precede the first.
    b=18
    start=max(0,z-3)
    steps=[[-(1<<i)*pow(3,-(i-r),1<<N) for i in range(U)] for r in range(start,z)]
    mask=(1<<N)-1
    hist=[0]*(1<<b)
    if z<3:
        for t in combinations(range(U),z):
            if all(i-r >= C[i+1] for r,i in enumerate(t)):
                hist[(sum(steps[r][i] for r,i in enumerate(t))&mask)>>(N-b)]+=1
    else:
        a,h,c=steps
        for i in range(U):
            if i-start<C[i+1]:
                continue
            for j in range(i+1,U):
                if j-1-start<C[j+1]:
                    continue
                u=a[i]+h[j]
                for k in range(j+1,U):
                    if k-2-start>=C[k+1]:
                        hist[((u+c[k])&mask)>>(N-b)]+=1
    # W < 2^513 means an arc of width less than 8 bins.
    chain=hist+hist[:8]
    largest=max(sum(chain[i:i+9]) for i in range(len(hist)))
    return sum(hist),largest


def run():
    fixed_budget()
    survival_test()
    prev,bounds=remove_last_bit()
    print("Survivors per full interval at step 512",sum(count512()))
    print("z, population, histogram population, nine bins, max drop fraction (1e-12 up)")
    for z in range(1,5):
        total,top=sparse_hist(z)
        if z<4:
            check(total==prev[z],"sparse population")
        cap=top*(prev[1] if z==4 else 1)
        # k >= 333-z. Drop probability for the reference is decreasing in k.
        fraction=Q(cap*(H-at_512(U-z)[529]),prev[z])
        check(fraction<Q(1,2),"sparse majority")
        print(z,prev[z],total,top,up(fraction))
    decisions(prev,bounds,False)
    print("Independent inequality check without the cap, using first-drop dates")
    pop,alt=remove_last_bit(True)
    check(prev==pop,"populations")
    decisions(prev,alt,True)
    print("Only the all-odd hidden prefix can change a decision.")


def decisions(prev,bounds,no_cap):
    print("k, largest cost/gap (1e-12 up), deadline, 16-bit relative width (1e-12 up)")
    for k in range(C[512],329):
        dist=at_512(k)
        w={q:max(bounds[z,q] for z in range(U-k,len(prev))) for q in range(1,17)}
        costs=[]
        for j in range(513,529):
            p=Q(sum(v for d,v in dist.items() if d<=j),H)
            gap=abs(1-2*p)
            x=w[j-512]
            cost=min(x,w[1]+(1-gap)*x)
            if no_cap and p<Q(1,2):
                # Count the disjoint first-drop events at their own dates.
                dated=sum(Q(dist[r],H)*w[r-512] for r in range(513,j+1))
                cost=min(cost,w[1]+2*dated)
            costs.append((cost/gap,j))
        ratio,j=max(costs)
        check(ratio<Q("0.981" if no_cap else "0.962"),"majority signs")
        print(k,up(ratio),j,up(w[16]))
        if k<=325:
            mode=514 if k==324 else 529
            check((1-w[16])*dist[mode]>(1+w[16])*max(v for d,v in dist.items() if d!=mode),
                  "mode")
    check(H-at_512(328)[529]<H//2,"monotone extension")


def count512():
    v=[1]
    for i in range(1,513):
        v=[x+y for x,y in zip(v+[0],[0]+v)][:i-C[i]+1]
    return v


if __name__=="__main__":
    run()
