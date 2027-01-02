"""Exact conditional counts for a sparse word and a choice of affine rule."""
from collections import Counter
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")
word = run_path(str(Path(__file__).with_name("binary.py")))
tables, image, words = word["tables"], word["image"], word["words"]
N = 10
cost = tables["histograms"](N)


def project(g, r):
    # Return 3^m times the conditional expectation.
    B = 3**r
    v = [B*sum(g[i::B]) for i in range(B)]
    return v*(len(g)//B)


def check(n):
    m = n-1
    total, M = 8*m//5, 3**m
    d = tables["thresholds"](n)[0]
    E = [u for u in range(M) if cost[n][3*u-1]>d]
    size = len(E)
    word_counts = Counter(image(t,M) for t in words(m,total))
    W = sum(word_counts.values())
    assert W==comb(total-1,m-1)
    # For each u and sign, count successful words. All b are shifts of this array.
    hit = []
    for sign in [1,-1]:
        g = [0]*M
        for y,w in word_counts.items():
            for v in E:
                g[(v-sign*y)%M] += w
        assert sum(g)==W*size and max(g)<=W
        hit.append(g)
        # Compare with explicit projection of the two inputs at each layer.
        prev = [W*size]*M
        for r in range(1,m+1):
            B = 3**r
            prob = Counter()
            for y,w in word_counts.items():
                prob[y%B] += w
            target = Counter(v%B for v in E)
            low = [0]*B
            for y,w in prob.items():
                for v,a in target.items():
                    low[(v-sign*y)%B] += w*a*B
            new = project(g,r)
            assert new==low*(M//B)
            diff = [a-b for a,b in zip(new,prev)]
            assert set(project(diff,r-1))=={0}
            if r==min(2,m):
                err = sum(abs(M*a-b)**4 for a,b in zip(g,new))
                assert err <= sum(abs(M*a-W*size)**4 for a in g)*16
            prev = new
        assert prev==[M*a for a in g]
    # Contrast a single rule, the best fixed rule on E, and the best per anchor.
    controls = [(k,b) for k in range(2) for b in range(9)]
    one = sum(hit[0][u] for u in E)
    fixed = max(sum(hit[k][(u+b)%M] for u in E) for k,b in controls)
    adaptive = [max(hit[k][(u+b)%M] for k,b in controls) for u in range(M)]
    chosen = sum(adaptive[u] for u in E)
    assert one<=fixed<=chosen<=size*W
    exceptional = sum(a*M>2*size*W for a in adaptive)
    union = sum(a*M>2*size*W for g in hit for a in g)*9
    assert exceptional<=union
    print(n,M,W,size,one,fixed,chosen,exceptional,union)


if __name__=="__main__":
    print("depth cells words high one fixed adaptive over_twice sum_over_twice")
    for n in range(4,N+1):
        check(n)
