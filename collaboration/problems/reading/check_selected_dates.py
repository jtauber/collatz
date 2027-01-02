"""Finite check of the selected-date inequality in Q1 using direct optimisation."""
from bisect import bisect_right
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
from runpy import run_path
if not __debug__:
    raise RuntimeError("Enable assertions")
segment = run_path(str(Path(__file__).with_name("check_phase_windows.py")))["segment"]


def check(p,q,K):
    assert 3**(p*q-1)<=2**(q*q)<=3**(p*q+1)
    pairs = positive = split = 0
    for start in [27,871,6171,77031,837799,2**(3*q)-1,2**(4*q)]:
        path=segment(start,4*q)
        powers=[1]
        while powers[-1]<=max(path)**K:
            powers.append(powers[-1]*3)
        labels=[(bisect_right(powers,x**K)-1)%K for x in path]
        # Test all pairs of disjoint stretches from this grid, including
        # adjacent intervals with different targets and incomplete blocks.
        grid=sorted({0,1,q-1,q,q+3,2*q,2*q+1,3*q-1,3*q,4*q})
        drift=[F(0)]
        for x in path:
            drift.append(drift[-1]+(F(1,max(K,x)) if x%2 else 0))
        for a,b in combinations(grid,2):
            for c,d in combinations(grid,2):
                if c<b: continue
                segs=((a,b),(c,d))
                t=b-a+d-c
                blocks=(b-a)//q+(d-c)//q
                rem=t-blocks*q
                loss=drift[b]-drift[a]+drift[d]-drift[c]
                before=F(t-rem,K)-4*blocks-2*q*loss
                for cut in (0,q*q):
                    # Delete a moving interval in addition to the initial one.
                    centre=path[b-1]
                    totals=[]
                    removed=0
                    for i,j in segs:
                        counts=[0]*K
                        for idx in range(i,j):
                            x=path[idx]
                            if x<=cut or abs(x-centre)<=3:
                                removed+=1
                            else:
                                counts[labels[idx]]+=1
                        totals.append(counts)
                    best=min(totals[0])+min(totals[1])
                    common=min(sum(z) for z in zip(*totals))
                    assert best==min(x+y for x,y in product(*totals))
                    assert best>=before-removed
                    positive+=before>removed
                    split+=best<common
                    pairs+=1
    assert split and positive
    print(p,q,K,pairs,split,positive)


print("p q K tests separate_strictly_better positive_bounds")
for row in [(12,19,3),(41,65,4),(53,84,5)]:
    check(*row)
