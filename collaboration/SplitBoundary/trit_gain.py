"""Subtract low-trit projections before and after the 18-way selection."""
from pathlib import Path
from runpy import run_path
from collections import Counter

e = run_path(str(Path(__file__).with_name("exceptional.py")))
tables, image, words, project = (e[x] for x in ("tables","image","words","project"))
print("n h scale full_gain low_gain same_rule_residual best_residual")
for n in range(6,11):
    m,M = n-1,3**(n-1)
    d = tables["thresholds"](n)[0]
    E = [u for u in range(M) if e["cost"][n][3*u-1]>d]
    law = Counter(image(t,M) for t in words(m,8*m//5))
    W = sum(law.values())
    hits = []
    for sign in [1,-1]:
        g = [0]*M
        for y,w in law.items():
            for v in E:
                g[(v-sign*y)%M] += w
        hits.append(g)
    scale = M*W*len(E)
    for h in range(m+1):
        coarse = [project(g,h) for g in hits]
        full = low = same = best = 0
        for u in E:
            pairs = [(M*hits[j][(u+b)%M]-W*len(E),coarse[j][(u+b)%M]-W*len(E))
                     for j in range(2) for b in range(9)]
            a,c = max(pairs)
            full += a
            low += max(y for x,y in pairs)
            same += a-c
            best += max(x-y for x,y in pairs)
        assert full-low<=same<=best
        if h==0:
            assert low==0 and full==same==best
        if h==m:
            assert low==full and same==best==0
        if n==10:
            assert full==1306346*M-W*len(E)**2
        print(n,h,scale,full,low,same,best)
