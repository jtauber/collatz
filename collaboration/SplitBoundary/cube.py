"""Integer checks for cube.md. No trajectory truncation enters these identities."""
from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).parent
tables = run_path(str(here/"occupation.py"))
costs = tables["histograms"](10)
worst = [max(h for h in row if h < 999) for row in costs]


def minimum(x, depth):
    """Recover a realizing word and the actual (unreduced) inverse state."""
    word = []
    for l in range(depth, 0, -1):
        c = costs[l][x % 3**l]
        assert c < 999
        for e in range(1,c+1):
            y, r = divmod((x << e)-1,3)
            if r == 0 and e+costs[l-1][y % 3**(l-1)] == c:
                word.append(e)
                x = y
                break
        else:
            raise AssertionError("missing minimum")
    return word,x


def trit_transform(y,j):
    return (y << (2*j)) + (4**j-1)//3


def extend(words,x,S,L):
    D = L-1-S
    hits = [j for j in range(9) if ((trit_transform(x,j) << (D-2*j))%9) == 7]
    assert len(hits) == 1
    j, = hits
    y,rem = divmod((trit_transform(x,j) << (D-2*j+1))-5,9)
    assert rem == 0
    ans = [w[:-1]+[w[-1]+2*j,D-2*j-h,1+h] for w in words for h in range(6)]
    assert all(min(w)>0 and sum(w)==L for w in ans)
    return ans,y


def forward(w,y):
    # Evaluate from the right, with an exact common denominator 2**sum(w).
    d = 1
    for e in reversed(w):
        y = 3*y+d
        d <<= e
    return y,d


def grid(t,L,q,positions=None):
    if positions is None:
        positions = [t+2*i for i in range(len(L))]
    steps = [3**i*pow(2,1-l,q) % q for i,l in zip(positions,L)]
    shifts = [sum((2**h-1)*s for h,s in zip(hs,steps)) % q
              for hs in product(range(6),repeat=len(L))]
    assert len(set(shifts)) == 6**len(L)
    return shifts


def check(t,k,spare):
    m = t+2*k
    n = m+2
    B = worst[t]+spare
    L = [B+23*i for i in range(1,k+1)]
    shifts = grid(t,L,3**n)
    assert len({v % 3**m for v in shifts}) == len(shifts)
    count = 0
    for b in range(3**t):
        if not b%3:
            continue
        pre,post = Counter(), Counter()
        for x in range(b,3**n,3**t):
            w,y = minimum(x,t)
            words = [w]
            for i,l in enumerate(L):
                assert len(words[0]) == t+2*i
                words,y = extend(words,y,sum(words[0]),l)
            pre[y%9] += 1
            for j in range(3):
                z = trit_transform(y,j)
                if z%3 == 0:
                    continue
                post[z%9] += 1
                suffix,end = minimum(z,n-m)
                for w,v in zip(words,shifts):
                    whole = w[:-1]+[w[-1]+2*j]+suffix
                    num,den = forward(whole,end)
                    assert (num-den*(x+v)) % (3**n) == 0
                    # Stronger than the cell test. Compute (1) without reduction.
                    delta = 0
                    for i,l in enumerate(L):
                        # Later corrections can change the second letter, so
                        # recover h from the first compared with the zero word.
                        h = words[0][t+2*i]-w[t+2*i]
                        delta += 3**(t+2*i)*(2**h-1)*(den >> (l-1))
                    assert num == den*x+delta
                    count += 1
        assert pre == Counter({j:9**k for j in range(9)})
        assert post == Counter({j:3*9**k for j in range(9) if j%3})
    print(t,k,spare,len(shifts),count)


def separated():
    # Two gadgets with a gap of length one. Include both unit corrections.
    grid_l = [worst[1]+23, 2*worst[1]+46+4]
    shifts = grid(1,grid_l,3**6,positions=[1,4])
    count = 0
    for x in range(1,3**6):
        if x%3 == 0:
            continue
        w,y = minimum(x,1)
        ws,y = extend([w],y,sum(w),grid_l[0])
        for j in range(3):
            z = trit_transform(y,j)
            if z%3 == 0:
                continue
            gap,r = minimum(z,1)
            filled = [w[:-1]+[w[-1]+2*j]+gap for w in ws]
            final,end = extend(filled,r,sum(filled[0]),grid_l[1])
            for w,v in zip(final,shifts):
                num,den = forward(w,end)
                assert (num-den*(x+v)) % 3**6 == 0
                count += 1
    print("Separated pairs checked",count)


def sizes():
    print("n t k allowance high union max_union_in_one_prefix lifts_per_prefix")
    for n in (8,10):
        cut = tables["thresholds"](n)[0]
        for t,k in ((1,1),(2,2),(4,2)):
            L = [worst[t]+23*i for i in range(1,k+1)]
            shifts = grid(t,L,3**n)
            for s in (1,2,3):
                high = [i for i,x in enumerate(costs[n]) if cut+s < x < 999]
                merged = {(i-v) % 3**n for i in high for v in shifts}
                assert set(high) <= merged
                cells = Counter(i % 3**t for i in merged)
                print(n,t,k,s,len(high),len(merged),max(cells.values()),3**(n-t))


def phases():
    """Compare the exact modular phases with the window decomposition (12)."""
    masks = terms = 0
    M = 3**210
    for j in range(1,7):
        D = 2**(1+23*j)
        assert 13*D*6**j < M
        actual = grid(1,[2+23*i for i in range(1,j+1)],3*M)
        phases_seen = set()
        for v,ds in zip(actual,product(range(6),repeat=j)):
            num = sum((2**d-1)*9**i << (23*(j-1-i)) for i,d in enumerate(ds))
            assert 0 <= num < D
            b = -num*pow(M,-1,D) % D
            phases_seen.add(b)
            assert v%3 == 0 and v//3*D == b*M+num
            terms += 1
        assert len(phases_seen) == 6**j
        masks += 1
    print("Distinct exact phases across",masks,"scales",terms)


def energy():
    from cmath import exp
    from math import pi
    # Compare independent direct integer convolutions with the multiplier.
    M = 3**6
    roots = [exp(2j*pi*i/M) for i in range(M)]
    checked = 0
    for k in (1,2):
        vs = [v//3 for v in grid(1,[2+23*i for i in range(1,k+1)],3*M)]
        steps = [9**(i-1)*pow(2,-1-23*i,M)%M for i in range(1,k+1)]
        mask = []
        for h in range(M):
            z = 1
            for w in steps:
                z *= sum(roots[h*(2**d-1)*w%M] for d in range(6))/6
            assert abs(z-sum(roots[h*v%M] for v in vs)/len(vs)) < 1e-12
            mask.append(abs(z)**2)
        for threshold in (13,14,15,16):
            vals = costs[7]
            assert all(vals[x]==1+vals[2*x%(3*M)] for x in range(1,3*M,3))
            f = [u for u in range(M) if vals[2+3*u] >= threshold]
            q = len(f)/M
            conv = Counter((u-v)%M for u in f for v in vs)
            support = len(conv)/M
            var = sum(w*w for w in conv.values())/(M*len(vs)**2)-q*q
            coeff = [abs(sum(roots[h*u%M] for u in f)/M)**2 for h in range(M)]
            spectral = sum(mask[h]*coeff[h] for h in range(1,M))
            assert abs(spectral-var) < 1e-12
            assert (1-support)*q*q <= support*var+1e-12
            checked += 1
    print("Convolution variance and support comparisons",checked)


if __name__ == "__main__":
    print("t k extra_budget shifts exact_completions")
    for args in ((1,1,0),(2,1,3),(1,2,0),(2,2,1)):
        check(*args)
    separated()
    phases()
    energy()
    sizes()
