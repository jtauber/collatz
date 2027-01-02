"""Run with python3 -IB ordinary.py. No external dependencies."""
from collections import Counter
from itertools import product
from math import comb, log
from pathlib import Path
from runpy import run_path


def walk():
    costs = run_path(str(Path(__file__).with_name("occupation.py")))["histograms"](7)
    n = 7
    g = 3**n
    for levels in [(1,3), (1,1,3), (1,3,3)]:
        for H,J in [(0,0), (1,1), (2,-3), (4,7), (3,6), (5,0)]:
            v = min(H,(J & -J).bit_length()-1) if J else H
            h, j = H-v, J//(2**v)
            freq = Counter()
            hits = 0
            for ks in product(*(range(3*2**l) for l in levels)):
                u = (sum(ks)*19+J) % (g//3)
                U = u
                M, t = -j, h
                for l,k in zip(levels, ks):
                    U = (3*U+k)*pow(2**l,-1,g//3) % (g//3)
                    M = 3*M+(3*k+3-2**l)*2**t
                    t += l
                b = len(levels)
                w = 2**h*(3*u-1)+j
                assert (2**t*(3*U-1)-3**b*w-M)%g == 0
                x = M * pow(3**b,-1,2**t) % 2**t
                word = N = 0
                for i in range(t):
                    if x & 1:
                        word |= 1 << i
                        N = 3*N+2**i
                        x = 3*x-1
                    x //= 2
                freq[word] += 1
                if word.bit_count() == b and word&1 and word>>(t-1):
                    d,r = divmod(M-N,3*2**t)
                    assert not r
                    y = (3*(U-d)-1)%g
                    assert (2**t*y-3**b*w-N)%g == 0
                    if w%3:
                        assert costs[n][y] <= costs[n][w%g]+t-b
                        assert costs[n][w%g] <= costs[n][(2**v*w)%g]+v
                        hits += 1
            assert len(freq)==2**sum(levels) and set(freq.values())=={3**len(levels)}
            print(levels, H, J, len(freq), hits)


def intervals(n):
    a = 1.6417941206
    B = int(a*n+1.5*log(n+1)/log(a/(a-1)))
    S,G = 2**B,3**n
    steps = B//2
    mask = 2**steps-1
    def run(x,t):
        count = 0
        for _ in range(t):
            if x&1:
                x = 3*x+1
                count += 1
            x >>= 1
        return count,x
    lo = [run(z,steps) for z in range(2**steps)]
    hi = [run(z,B-steps)[0] for z in range(2**(B-steps))]
    gap = [Counter(),Counter()]
    first = [None,None]
    last = [None,None]
    for x in range(S):
        k, y = lo[x & mask]
        N = k+hi[(y+(x>>steps)*3**k) % len(hi)]
        if N >= n:
            if n<=7:
                t = 0
                z = x
                R = m = 0
                while m<n:
                    if z&1:
                        R = 3*R+2**t
                        m += 1
                        z = 3*z+1
                    t += 1
                    z //= 2
                assert z*2**t == G*x+R
                assert run(x,B)[0] == N
            for i in range(1+(N==n)):
                if last[i] is None:
                    first[i]=x
                else:
                    gap[i][x-last[i]] += 1
                last[i]=x
    for i,c in enumerate(gap):
        c[first[i]+S-last[i]] += 1
        assert sum(d*v for d,v in c.items()) == S
        assert sum(c.values()) == (comb(B,n) if i else sum(comb(B,j) for j in range(n,B+1)))
        miss = [sum(v*max(0,d-1-(S<<b)//G) for d,v in c.items()) for b in range(7)]
        print(n,B,['>=','='][i],sum(c.values()),max(c),*miss)


if __name__ == '__main__':
    print("l_i h j distinct words cost checks")
    walk()
    print("n B mode hits longest_gap missed_starts_at_b=0..6 denominator=2^B")
    for n in range(1,12):
        intervals(n)
