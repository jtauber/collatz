"""Exact projection energies and conditional cost laws for two sparse words."""
from collections import Counter
from itertools import accumulate, product
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")
word = run_path(str(Path(__file__).with_name("binary.py")))
tables, image, words = word["tables"], word["image"], word["words"]
N = 7
cost = tables["histograms"](N)


def check(n):
    m,M = n-1,3**(n-1)
    Q = pow(2,-1,M)
    f = [cost[n][3*u-1] for u in range(M)]
    D = [image(tuple(accumulate(w)),M) for w in product((1,2),repeat=m)]
    assert D[0]==M-1 and len(set(D))==2**m
    Y = Counter(image(w,M) for w in words(m,8*m//5))
    W = sum(Y.values())
    values = range(min(f),max(f)+1)
    p = [sum(x>z for x in f) for z in values]
    comparisons = 0
    for h in range(1,m+1):
        H = 3**h
        U = Counter(d%H for d in D)
        assert set(U.values())=={2**(m-h)}
        law = Counter()
        for y,w in Y.items():
            law[y%H] += w
        # Test each projected primitive layer with a mean-zero input.
        g = [((3*j+5)%13)-6 for j in range(H)]
        a = [3*x-sum(g[j%(H//3)::H//3]) for j,x in enumerate(g)]
        assert all(sum(a[j::H//3])==0 for j in range(H//3))
        energy = 0
        for d in U:
            shifts = [(-Q*d*y%H,w) for y,w in law.items()]
            for u in range(H):
                energy += sum(w*a[(u+r)%H] for r,w in shifts)**2
                comparisons += 1
        assert energy<=H*sum(w*w for w in law.values())*sum(x*x for x in a)
    Z = []
    for d in D:
        shifts = [(Q*(1-d*y)%M,w) for y,w in Y.items()]
        for u in range(M):
            hist = Counter()
            for s,w in shifts:
                hist[f[(u+s)%M]] += w
            mass,dist = W,0
            for z,k in zip(values,p):
                mass -= hist[z]
                dist += abs(M*mass-W*k)
            assert dist>=abs(M*sum(z*w for z,w in hist.items())-W*sum(f))
            Z.append(dist)
            if d==M-1 and u==0:
                assert max(hist)<=1+8*m//5
                assert dist>=W*(sum(f)-M*(1+8*m//5))
    print(n,comparisons,len(Z),M*W,Z[0],max(Z),sum(Z))


if __name__=="__main__":
    print("depth projected_outputs anchor_pairs scale aligned maximum sum")
    for n in range(2,N+1):
        check(n)
