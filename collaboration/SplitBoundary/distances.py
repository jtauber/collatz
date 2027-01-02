"""Controls for the distance to the next cell at the centred budget."""
from collections import Counter
from pathlib import Path
from runpy import run_path
if not __debug__:
    raise RuntimeError("Enable assertions")

# 8/5 < a < 5/3 by the defining entropy equation. q < 3/2.
assert 8**8 < 3**3*5**5*3**5 and 5**5 > 2**2*3**3*3**3
assert 8**2 < 8*3**2
# 3/2*(2/3 + 1/16 + 1/32) + log2(17^17/16^16)/16 + 1/16 < log2 3.
assert 2**(73+4)*17**68 < 3**64*16**64

lib = run_path(str(Path(__file__).with_name("occupation.py")))
tables = lib["histograms"](12)
stats = Counter()


def check(n, budget):
    B = [tables[n][3*u-1] for u in range(3**(n-1))]
    M = len(B)
    good = [i for i,x in enumerate(B) if x<=budget]
    assert good[0]==0
    gaps = [b-a for a,b in zip(good,good[1:]+[M])]
    nxt = M
    D = [0]*M
    for i in reversed(range(M)):
        if B[i]<=budget:
            nxt=i
        D[i]=nxt-i
    assert max(gaps)==1+max(D)
    weighted=0
    for b in range(n):
        H=3**b
        count=sum(d>=H for d in D)
        assert count==sum(max(d-H,0) for d in gaps)
        weighted+=count
        stats["gap identities"]+=1
        if not b:
            continue
        r=n-b
        short=[tables[r][3*u-1] for u in range(3**(r-1))]
        for i in range(M):
            v=pow(2,b)*((i+H-1)//H)%len(short)
            assert B[((i+H-1)//H*H)%M]<=b+short[v]
            stats["all-ones lifts"]+=1
        prefix=H*sum(x>budget-b for x in short)
        assert count<=prefix
        for t in (b//16,1,2,3):
            drop=sum(short[i%len(short)]>budget-b and x<=budget+t
                     for i,x in enumerate(B))
            assert prefix<=sum(x>budget+t for x in B)+drop
            if t==0:
                assert not drop
            stats["transfers"]+=1
            stats["nonzero drops"]+=bool(drop)
    return M,len(good),max(gaps),weighted


print("depth cells good longest_gap sum_of_G")
for n in range(1,13):
    budget,_=lib["thresholds"](n)
    print(n,*check(n,budget))
    check(n,max(n,budget-2))
for k,v in sorted(stats.items()):
    print(k,v)
