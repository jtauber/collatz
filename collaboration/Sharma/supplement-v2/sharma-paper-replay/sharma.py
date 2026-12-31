"""Integer checks for (9) and illustrative weighted survival ratios."""
from collections import Counter
from math import comb, log2, log, exp
from check import need


def nonnegative(j,k):
    # j*kappa-k >= 0 even for signed integer coordinates
    return 3**max(j,0) * 2**max(-k,0) >= 3**max(-j,0) * 2**max(k,0)


def histories(j,k,t,cap,sign=1):
    """Count surviving valuation strings by sum, without probability weights."""
    rows = [Counter({0:1})]
    for i in range(1,t+1):
        layer = Counter()
        for old,count in rows[-1].items():
            for new in range(old+1,cap+1):
                if nonnegative(j+sign*i,k+sign*new):
                    layer[new]+=count
        rows.append(layer)
    return rows


def marked():
    # The minus walk can have arbitrarily large individual valuations.
    # For one test at total k all three pieces have sum at most k.
    cap, t = 48, 20
    plus = histories(0,0,t,cap)
    minus = histories(0,0,t,cap,-1)
    count = 0
    for a,b in [(0,0),(1,1),(3,4),(8,9),(0,-2),(-2,-4)]:
        actual = histories(a,b,t,cap)
        for n in range(1,t+1):
            for k,number in actual[n].items():
                rhs = 0
                for i in range(n):
                    for d,s in minus[i].items():
                        if not nonnegative(a+i,b+d):
                            continue
                        for j in range(n-i):
                            for v,r in plus[j].items():
                                if not nonnegative(a+n-j,b+k-v):
                                    continue
                                length,total = n-i-j,k-d-v
                                if total>=length:
                                    rhs+=s*r*comb(total-1,length-1)
                need(n*number == rhs,(a,b,n,k,rhs,n*number))
                count+=1
    print("marked-time comparisons",count)


def weighted(end):
    # At common terminal phase compare weighted continuation and origin.
    gamma = log2(3)
    p = 1/gamma
    q = 1-p
    lam = -log(2*q)
    def prob(j,k,steps):
        totals = [1.]
        row = [1.]
        for i in range(1,steps+1):
            top = (3**(i+j)).bit_length()-1-k
            # running geometric sum for all possible valuation lengths
            new = [0.]*(top+1)
            for s in range(i,top+1):
                new[s] = q*new[s-1]+(p*row[s-1] if s<=len(row) else 0.)
            totals.append(sum(new[s]*exp(-lam*((i+j)*gamma-k-s))
                              for s in range(i,top+1)))
            row = new
        return totals
    denom = prob(0,0,end)
    print("prefix j,K then H_(r-j)(a)/H_r(0) at r=64,256,1024,2048")
    for j,k in [(1,1),(3,4),(8,9)]:
        num = prob(j,k,end-j)
        print(j,k,*["%.8f"%(num[r-j]/denom[r]) for r in (64,256,1024,end)])


if __name__=="__main__":
    marked()
    weighted(2048)
    print("PASS (finite identities only)")
