"""Exact local checks of the backward and forward decoders for gap_lists.md."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


@lru_cache(maxsize=None)
def Q(word):
    z = 0
    for i,b in enumerate(word):
        if b:
            z = 3*z + 2**i
    return z


def order(z):
    assert z
    u = 0
    while z % 3 == 0:
        u += 1
        z //= 3
    return u


def block(A,B,L,z):
    # z is the difference of the two states at the right boundary.
    s,h,b = sum(A),sum(L),len(A)
    assert sum(A)==sum(B) and A != B
    delta = Q(B)-Q(A)
    assert 0 < abs(delta) < 3**b
    g, rem = divmod(2**b*z+delta, 3**s)
    assert not rem and g % 3**h == 0 and g
    divisor = 3**(s+min(h,b))
    # Enumerate candidates by index relative to the closest multiple.
    middle = ((2**b*z)*2+divisor)//(2*divisor)
    idx = g//3**min(h,b)-middle
    assert abs(idx)*divisor <= 2*abs(delta)
    if 2*abs(delta) < 3**(s+h):
        assert not idx
        stats["nearest"] += 1
    if delta % 3**(s+h):
        assert z and order(z) == order(delta) < b
        stats["valuation"] += 1
    else:
        stats["divisible"] += 1
    if abs(idx):
        stats["nonzero index"] += 1
    x = -Q(A)*pow(3,-s,2**b) % 2**b
    y = (x-g) % 2**b
    rows = [[a for a,c in zip(A,B) if (a!=c)==d][::-1] for d in (0,1)]
    for a,c in zip(A,B):
        d = (x-y) % 2
        item = rows[d].pop()
        assert (item, item^d) == (a,c) == (x%2,y%2)
        x = (3*x+1)//2 if a else x//2
        y = (3*y+1)//2 if c else y//2
    stats["blocks"] += 1
    g0,rem = divmod((2**len(L))*g,3**h)
    assert not rem
    return g0,g


def check(A,B):
    n=len(A)
    cuts = [i for i in range(n+1) if sum(A[:i])==sum(B[:i])]
    gap = {i:(Q(B[i:])-Q(A[i:]))//3**sum(A[i:]) for i in cuts}
    # Enumerate individual blocks and adjacent blocks at every equal cut.
    prev = defaultdict(list)
    for i in cuts:
        for j in cuts:
            if j<=i or A[i:j]==B[i:j]:
                continue
            d=Q(B[i:j])-Q(A[i:j])
            prev[j].append((j-i, d, sum(A[i:j])))
    for i in cuts:
        for k in cuts:
            if k<i or A[i:k]!=B[i:k]:
                continue
            for j in cuts:
                if j<=k or A[k:j]==B[k:j]:
                    continue
                g0,g = block(A[k:j],B[k:j],A[i:k],gap[j])
                assert g0 == gap[i] and g == gap[k]
                for b,d,s in prev[i]:
                    if d % 3**s:
                        assert order(g)-order(d)==sum(A[i:k])
                        assert order(g)-sum(A[i:k]) < b
                        stats["previous valuation"] += 1


stats=Counter()
for n in range(1,12):
    table=defaultdict(list)
    for A in product((0,1),repeat=n):
        table[sum(A),Q(A)%3**sum(A)].append(A)
    for bucket in table.values():
        for A,B in product([A for A in bucket if not A[-1]], [B for B in bucket if B[-1]]):
            stats["pairs"] += 1
            check(A,B)
print("through length 11",sorted(stats.items()))

# For any required number of ones the sum of word weights over lengths
# is 1/p, by stopping before the next one. Bound every partial sum.
from fractions import Fraction as F
from math import comb
for p in (F(3,5),F(61,100),F(13,20)):
    for h in range(20):
        q = sum(comb(l,h)*p**h*(1-p)**(l-h) for l in range(h,101))
        assert 0 < 1/p-q < F(1,10**13)
print("60 partial sums of run masses bounded by 1/p")
