"""Verify fixed and stopped binary suffixes at all short cells and budgets."""
from collections import defaultdict, Counter
from itertools import product, combinations
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Enable assertions")


def step(y,t,w):
    for e in w:
        t+=e
        mod=3**t
        y=((3*y+1) if e else y)*((mod+1)//2)%mod
    return y


def cut(word,s):
    for j in range(len(word)-1,-1,-1):
        s-=word[j]
        if s==0:
            return j
    raise AssertionError


rows=defaultdict(lambda:defaultdict(set))
ct=Counter()
p=F(3,5)
for j in range(13):
    for w in product((0,1),repeat=j):
        rows[j,sum(w)][step(0,0,w)].add(w)
    for t in range(1,j+1):
        row=rows[j,t]
        for s in range(1,t+1):
            fixed=defaultdict(set)
            stop=defaultdict(set)
            price=p**t*(1-p)**(j-t)
            left=right=F(0)
            for y,words in row.items():
                for w in words:
                    fixed[w[-s:]].add(y)
                    stop[y].add(w[cut(w,s):])
                left+=price
                for a,b in combinations(stop[y],2):
                    k=0
                    while a[-1-k]==b[-1-k]:
                        k+=1
                        assert k < min(len(a),len(b))
                    q=s-sum(a[len(a)-k:])
                    assert 1<=q<=min(len(a),len(b))-k
                    assert a[-k-q:len(a)-k][-1]!=b[-k-q:len(b)-k][-1]
                    ct["separations"]+=1
            for w in product((0,1),repeat=s):
                assert len(fixed[w])==len(rows[j-s,t-sum(w)])
                ct["fixed counts"]+=1
            arrived=defaultdict(set)
            for l in range(s,j+1):
                for rest in product((0,1),repeat=l-1):
                    if sum(rest)!=s-1:
                        continue
                    w=(1,)+rest
                    for y0 in rows[j-l,t-s]:
                        y=step(y0,t-s,w)
                        assert w not in arrived[y]
                        arrived[y].add(w)
                        right+=price/len(stop[y])
                        ct["stopped incidences"]+=1
            assert left==right and stop==arrived
            ct["reciprocal sums"]+=1
print("through length 12",sorted(ct.items()))
