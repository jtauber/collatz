"""Exact tests of projected retention for arbitrary destination events (Q5)."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path
if not __debug__:
    raise RuntimeError("Enable assertions")
data = run_path(str(Path(__file__).with_name('translation_counts.py')))
tables,word = data['tables'],data['word']


def test(n,costs):
    m=n-1
    M=3**m
    d=tables['thresholds'](n)[0]
    B=[costs[3*u-1] for u in range(M)]
    shifts=Counter(word["image"](w,M) for w in word["words"](m,8*m//5))
    W=sum(shifts.values())
    for k in range(d+1,max(B)):
        src=[u for u,b in enumerate(B) if b>k]
        if len(src)*n*n<M: continue
        base=W*len(src)
        dest=[0]*M
        for y,num in shifts.items():
            for u in src: dest[(u+y)%M]+=num
        assert sum(dest)==base
        # The mixed target allows a fall of one. Keep every competing letter.
        target=[v for v in range(M) if B[v]>=k]
        diff=[M*z-base for z in dest]
        def norm(values):
            return max(sum(max(0,z) for z in values),sum(max(0,-z) for z in values))
        all_events=norm([diff[v] for v in target])
        by_trit=[sum(diff[v] for v in target if v%3==i) for i in range(3)]
        assert norm(by_trit)<=all_events
        assert abs(sum(by_trit))<=norm(by_trit)
        for q in range(m+1):
            cells=3**q
            width=M//cells
            projected=[sum(dest[i::cells]) for i in range(cells)]
            s=[0]*cells
            g=[0]*cells
            for u in src:s[u%cells]+=1
            for v in target:g[v%cells]+=1
            # This identity compares shift-first and projection-first counting.
            if q<=3:
                assert all(projected[i]==sum(z*s[(i-y)%cells] for y,z in shifts.items())
                           for i in range(cells))
            low=[cells*projected[v%cells]-base for v in target]
            high=[diff[v]-x for v,x in zip(target,low)]
            assert norm(low)<=cells*W*(cells*max(s)-len(src))*max(g)
            assert all_events<=norm(low)+norm(high)
            if q==m: assert norm(high)==0
            if q==0: assert norm(low)==0
        print(n,k-d,len(src),len(target),M*base,sum(by_trit),by_trit[2],norm(by_trit),all_events)


print("n allowance source target denominator mixed_error nonunit_error trit_sup event_sup")
for n,costs in enumerate(tables['histograms'](9)[6:],6):
    test(n,costs)
