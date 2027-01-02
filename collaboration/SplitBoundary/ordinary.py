"""Run with python3 -IB ordinary.py. No external dependencies."""
from collections import Counter, deque
from itertools import product
from math import comb, log
from pathlib import Path
from runpy import run_path


def walk():
    costs = run_path(str(Path(__file__).with_name("occupation.py")))["histograms"](7)
    n = 7
    g = 3**n
    for levels in [(1,3), (1,1,3), (1,3,3)]:
        for H,J,Q in [(0,0,0),(1,1,0),(2,-3,0),(4,7,0),(3,6,0),(5,0,0),
                      (0,1,1),(1,-1,1),(2,1,2),(4,10,2),(1,2,3)]:
            v = min(H,(J & -J).bit_length()-1) if J else H
            h, j = H-v, J//(2**v)
            freq = Counter()
            hits = 0
            for ks in product(*(range(3*2**l) for l in levels)):
                u = (sum(ks)*19+J) % (g//3)
                if Q:
                    assert (2**H-J)%3 == 0
                    a = 3**(Q-1)
                    u = (u-u%a+((2**H-J)//3)*pow(2**H,-1,a)%a) % (g//3)
                U = u
                M, t = -j, h
                for l,k in zip(levels, ks):
                    U = (3*U+k)*pow(2**l,-1,g//3) % (g//3)
                    M = 3*M+(3*k+3-2**l)*2**t
                    t += l
                b = len(levels)
                w = 2**h*(3*u-1)+j
                w,rem = divmod(w,3**Q)
                assert not rem and (2**t*(3*U-1)-3**(b+Q)*w-M)%g == 0
                x = M * pow(3**(b+Q),-1,2**t) % 2**t
                word = N = 0
                for i in range(t):
                    if x & 1:
                        word |= 1 << i
                        N = 3*N+2**i
                        x = 3*x-1
                    x //= 2
                freq[word] += 1
                if word.bit_count() == b+Q and word&1 and word>>(t-1):
                    d,r = divmod(M-N,3*2**t)
                    assert not r
                    assert N % 3 == M % 3 == 2**(t-1) % 3
                    y = (3*(U-d)-1)%g
                    assert (2**t*y-3**(b+Q)*w-N)%g == 0
                    if w%3:
                        assert costs[n][y] <= costs[n-Q][w%(3**(n-Q))]+t-b
                        assert costs[n-Q][w%(3**(n-Q))] <= costs[n-Q][(2**v*w)%(3**(n-Q))]+v
                        hits += 1
            assert len(freq)==2**sum(levels) and set(freq.values())=={3**len(levels)}
            print(levels, H, J, Q, len(freq), hits)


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
    counts = bytearray(S)
    for x in range(S):
        k, y = lo[x & mask]
        N = k+hi[(y+(x>>steps)*3**k) % len(hi)]
        counts[x] = N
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
    d = deque()
    H = S//G+1
    total = deficit = below = 0
    for i in range(S+H-1):
        m = counts[i%S]
        while d and d[-1][1] <= m:
            d.pop()
        d.append((i,m))
        if d[0][0] <= i-H:
            d.popleft()
        if i >= H-1:
            val = d[0][1]
            if n<=6:
                assert val == max(counts[j%S] for j in range(i-H+1,i+1))
            total += val
            below += val<n
            deficit += max(0,n-val)
    assert below == sum(v*max(0,g-H) for g,v in gap[0].items())
    print(f"max n={n} B={B} length={H} sum={total} deficit={deficit} over {S}")
    for i,c in enumerate(gap):
        c[first[i]+S-last[i]] += 1
        assert sum(d*v for d,v in c.items()) == S
        assert sum(c.values()) == (comb(B,n) if i else sum(comb(B,j) for j in range(n,B+1)))
        miss = [sum(v*max(0,d-1-(S<<b)//G) for d,v in c.items()) for b in range(7)]
        print(n,B,['>=','='][i],sum(c.values()),max(c),*miss)


if __name__ == '__main__':
    print("l_i h j q distinct words cost checks")
    walk()
    print("n B mode hits longest_gap missed_starts_at_b=0..6 denominator=2^B")
    for n in range(1,12):
        intervals(n)
