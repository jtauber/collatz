"""Exact common cylinder envelopes and conditional Wasserstein distances."""
from collections import Counter, deque
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")
word = run_path(str(Path(__file__).with_name("binary.py")))
tables, image, words = word["tables"], word["image"], word["words"]
N = 9
cost = tables["histograms"](N)


def minima(f,H):
    a = f+f[:H-1]
    d = deque()
    out = []
    for i,x in enumerate(a):
        if d and d[0]<=i-H:
            d.popleft()
        while d and a[d[-1]]>=x:
            d.pop()
        d.append(i)
        if i>=H-1:
            out.append(a[d[0]])
    assert len(out)==len(f)
    if len(f)<=243:
        assert out==[min(a[i:i+H]) for i in range(len(f))]
    return out


def tails(counts,zs):
    s = sum(counts.values())
    out = []
    for z in zs:
        s -= counts[z]
        out.append(s)
    return out


def check(n):
    m,M = n-1,3**(n-1)
    f = [cost[n][3*u-1] for u in range(M)]
    zs = range(n,max(f)+1)
    assert min(f)==n
    ordinary = Counter(f)
    p = tails(ordinary,zs)
    projections = [[p]]
    lower = [p]
    checked = 0
    for h in range(1,m+1):
        H = 3**h
        q = tails(Counter(minima(f,H)),zs)
        old = projections[-1]
        new = [[t*H for t in tails(Counter(f[u::H]),zs)] for u in range(H)]
        deltas = []
        for i,z in enumerate(zs):
            upper = p[i-3*h] if i>=3*h else M
            assert q[i]<=min(a[i] for a in new)<=max(a[i] for a in new)<=upper
            deltas.append(max(abs(a[i]-old[u%(H//3)][i]) for u,a in enumerate(new)))
            checked += H
        assert sum(deltas)<=3*h*M+sum(p)-sum(q)
        projections.append(new)
        lower.append(q)
    assert sum(p)-sum(q)==sum(f)-M*n
    law = Counter(image(t,M) for t in words(m,8*m//5))
    W = sum(law.values())
    assert W==comb(8*m//5-1,m-1)
    # Store every ordinary shift, conditioning on that anchor throughout.
    rows = []
    Z = []
    for u in range(M):
        counts = Counter()
        for y,w in law.items():
            counts[f[(u+y)%M]] += w
        row = tails(counts,zs)
        rows.append(row)
        Z.append(sum(abs(M*a-W*b) for a,b in zip(row,p)))
        assert Z[-1]>=abs(M*sum(row)-W*sum(p))
    for i,b in enumerate(p):
        assert sum(row[i] for row in rows)==W*b
    windows = 0
    for h in range(1,m+1):
        H = 3**h
        # The low projection of the output must also be the displaced
        # low projection of the input. All values scaled by M*W.
        projected = Counter()
        for y,w in law.items():
            projected[y%H] += w
        for a in range(H):
            block = rows[a::H]
            low = [H*sum(c) for c in zip(*block)]
            if h<m:
                by_word = [0]*len(zs)
                for y,w in projected.items():
                    src = projections[h][(a+y)%H]
                    for i,t in enumerate(src):
                        by_word[i] += w*t
                assert low==by_word
            common = [W*x for x in lower[h]]
            assert all(x>=y for x,y in zip(low,common))
            for u in range(a,M,H):
                row = [M*x for x in rows[u]]
                rem = sum(abs(x-y) for x,y in zip(row,low))
                assert Z[u]<=3*h*M*W+W*(sum(p)-sum(lower[h]))+rem
                # (W8) before the loss and remainder are estimated.
                for i in range(0,len(zs)-1,3):
                    width = min(3,len(zs)-1-i)
                    loss = W*sum(p[i:i+width])-sum(common[i:i+width])
                    assert width*W*p[i+width]<=width*row[i]+loss+rem
                    windows += 1
    print(n,checked,windows,M*W,max(Z),sum(Z),M)


if __name__=="__main__":
    print("depth cylinder_tests local_tests unit max_dist sum_dist anchors")
    for n in range(2,N+1):
        check(n)
