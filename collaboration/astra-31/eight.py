"""Eight rises after a long initial rise. Standard library only, Python 3.10+.

Search odd 0<x<T, klen(x)>=h+1, sum of eight rises >=K. In the full
test h=8, T=18*2**38, K=69. Pass --small for brute-force comparisons.
"""
from array import array
from itertools import combinations
from math import comb
from sys import argv
from rises import runs


def right(m, inv):
    # All initial segments of at most six visible transitions.
    yield 0
    for a in range(5, m):
        v = inv[a]
        p = v << a
        yield p
        for b in range(a+1, m):
            q = p - (v << b)
            yield q
            for c in range(b+1, m):
                w = inv[c-b+a]
                u = q + (w << c)
                yield u
                for d in range(c+1, m):
                    z = u - (w << d)
                    yield z
                    f = b-a+d-c
                    for e in range(d+1, m):
                        t = inv[e-f]
                        j = z + (t << e)
                        yield j
                        for g in range(e+1, m):
                            yield j - (t << g)


def search(T, h, K):
    # Work with (x+1)/2**h. The inverse powers keep the original odd counts.
    N = (T-1).bit_length()
    n = N-h
    m = K-h+3
    assert 10 <= n <= 35 and n <= m <= 64 and 0 <= h and T%2 == 0
    mask = (1 << m)-1
    ceiling = T >> h
    inv = [pow(3,-(i+h),1 << (m+n)) for i in range(m+1)]
    hits = set()

    def check(t):
        # t=0 stands for the all-odd word modulo 2**N.
        if not t:
            t = 1 << n
        if t <= ceiling and t%2 == 0:
            x = (t << h)-1
            if runs(x,8) >= K:
                hits.add(x)

    # At most seven transitions in the first N parities.
    span = range(1,n)
    for count in range(8):
        for cuts in combinations(span,count):
            total = a = prev = 0
            for i,b in enumerate(cuts):
                if i%2 == 0:
                    a += b-prev
                    total += inv[a] << b
                else:
                    total -= inv[a] << b
                prev = b
            check(total % (1 << n))

    # For L=2**f*(-start)+low modulo 2**(m+f), the desired t is
    # low + 2**f * ((q-start) mod 2**m). Use circular buckets.
    width = min(25,n//2+8,m-n+4)
    shift = m-width
    size = 1 << width
    head = array('I',[0])*size
    start = array('Q',[0])
    packed = array('I',[0])
    link = array('I',[0])
    refs = array('I',[0])
    assert packed.itemsize >= 4 and start.itemsize >= 8
    for a,b,c,d,e,g,i,j in combinations(span,8):
        f1 = b-a
        f2 = f1+d-c
        f3 = f2+g-e
        f = f3+j-i
        L = ((inv[a]<<a) - (inv[a]<<b)
             + (inv[c-f1]<<c) - (inv[c-f1]<<d)
             + (inv[e-f2]<<e) - (inv[e-f2]<<g)
             + (inv[i-f3]<<i) - (inv[i-f3]<<j))
        lo = -(L >> f) & mask
        idx = len(start)
        start.append(lo)
        packed.append((1 << f) | (L & ((1 << f)-1)))
        bucket = lo >> shift
        link.append(head[bucket])
        refs.append(idx)
        head[bucket] = len(link)-1
        end = ((lo+(ceiling >> f)) >> shift) & (size-1)
        if end != bucket:
            link.append(head[end])
            refs.append(idx)
            head[end] = len(link)-1
    print("left",len(start)-1,"bucket entries",len(link)-1,flush=True)
    assert len(start)-1 == comb(n-1,8)
    seen = matches = 0
    upper = ceiling >> 4
    for q in right(m,inv):
        seen += 1
        q &= mask
        pos = head[q >> shift]
        while pos:
            idx = refs[pos]
            delta = (q-start[idx]) & mask
            if delta <= upper:
                code = packed[idx]
                f = code.bit_length()-1
                t = code + ((delta-1) << f)
                if 0 < t <= ceiling:
                    matches += 1
                    check(t)
            pos = link[pos]
    assert seen == sum(comb(m-5,i) for i in range(7))
    print("right",seen,"candidates",matches,"hits",len(hits),flush=True)
    return hits


def replay(x):
    # Independent single shortcut steps. Keep going through rise nine.
    step = blocks = odds = 0
    before = False
    first = after = hit = None
    y = x
    while step <= 4096:
        if y == 1 and hit is None:
            hit = step
        odd = bool(y%2)
        if odd and not before:
            blocks += 1
            if blocks == 2:
                first = odds
            if blocks == 9:
                after = (odds,y)
        if hit is not None and after is not None:
            assert first == runs(x,1) and after[0] == runs(x,8)
            return first, *after, hit
        odds += odd
        y = (3*y+1)//2 if odd else y//2
        before = odd
        step += 1
    raise AssertionError((x,"unresolved"))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    for T,h,K in [(1024,0,10),(4096,1,14),(18<<11,3,18),(1<<17,2,21),
                  (18<<15,5,24),(1<<20,4,26)]:
        exact = {x for x in range((1 << (h+1))-1,T,1 << (h+1)) if runs(x,8)>=K}
        assert search(T,h,K) == exact
    print("small cases PASS",flush=True)
    if "--small" not in argv:
        H = search(18<<38,8,69)
        for x in sorted(H):
            info = replay(x)
            assert 0 < x < 18<<38 and info[0] >= 9 and info[1] >= 69
            print("start, first, eight, exit, time",x,*info)
        print("PASS")
