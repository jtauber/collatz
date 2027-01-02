"""Exact finite checks of the affine cuts and the conditional Fourier layers."""
from collections import Counter
from math import comb, isqrt
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")

word = run_path(str(Path(__file__).with_name("binary.py")))
tables, image, words = word["tables"], word["image"], word["words"]
N = 7
cost = tables["histograms"](N)


def cuts():
    best = [{} for j in range(N)]
    probes, fixes = 0, Counter()
    for j in range(1,N):
        m = 3**j
        bound = max(cost[j][3*u-1] for u in range(m//3))
        for s in range(j,bound+1):
            for t in words(j,s):
                y = image(t,m)
                if y%3==2:
                    best[j].setdefault(y,t)
        assert len(best[j])==m//3
    for n in range(2,N+1):
        for j in range(1,n):
            m, size = 3**j, 3**(n-j-1)
            for a in range(m):
                x = 3*a-1
                t = best[j][x%m]
                s = t[-1]
                assert s==cost[j][x%m]
                D = sum(3**r*2**(s-i) for r,i in enumerate(t))
                y,rem = divmod((2**s*x-D),m)
                assert rem==0
                add = 0
                while y%3!=2:
                    y = 4*y+1
                    add += 2
                assert add<=4
                fixes[add] += 1
                R = [((y+1)//3+2**(s+add)*u)%size for u in range(size)]
                assert len(set(R))==size
                for u,v in enumerate(R):
                    assert cost[n][x+3*m*u] <= s+add+cost[n-j][3*v-1]
                    probes += 1
    print("minimum-prefix lift tests",probes,"adjustments",sorted(fixes.items()))


def delta(f,r):
    # Times the size of the full group.
    m = 3**r
    diff = [m*sum(f[i::m])-(m//3)*sum(f[i%(m//3)::m//3]) for i in range(m)]
    assert all(sum(diff[i::m//3])==0 for i in range(m//3))
    return diff


def layers(n):
    m, M = n-1, 3**(n-1)
    target = 8*m//5
    law = list(words(m,target))
    W = len(law)
    assert W==comb(target-1,m-1)
    values = [cost[n][3*u-1] for u in range(M)]
    d = tables["thresholds"](n)[0]
    f = [2**max(0,x-d) for x in values]
    g = [v*((i%5)-2) for i,v in enumerate(f)]
    count = 0
    for A,b,L in ((1,0,1),(2,-1,-4),(-5,7,2)):
        actual = sum(f[u]*g[(A*u+b+L*y)%M] for y in (image(t,M) for t in law)
                     for u in range(M))
        recon = W*sum(f)*sum(g)*M
        for r in range(1,m+1):
            B = 3**r
            F,G = delta(f,r),delta(g,r)
            projected = Counter(t[:r] for t in law)
            term = 0
            k = isqrt(r)
            j = r-k
            for t,mult in projected.items():
                last = m-r
                assert mult == (comb(target-t[-1]-1,last-1) if last else 1)
                low,high = t[:j],t[j:]
                s = low[-1] if j else 0
                Y = image(t,B)
                Y0 = image(low,B)
                Y1 = image(tuple(h-s for h in high),3**k)
                slope = L*pow(2,-s,3**k)
                for a in range(3**j):
                    carry,v0 = divmod(A*a+b+L*Y0,3**j)
                    for w in range(3**k):
                        u = a + 3**j*w
                        v = (A*u+b+L*Y)%B
                        assert v == v0 + 3**j*((A*w+carry+slope*Y1)%3**k)
                        term += mult*F[u]*G[v]
                        count += 1
            recon += term*(M//B)
        assert recon==actual*M*M
    print("depth",n,"compositions",W,"projected affine pairs",count)


if __name__ == "__main__":
    cuts()
    for i in range(3,N+1):
        layers(i)
