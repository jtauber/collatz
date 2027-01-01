"""Exact integer checks of displacement residues in dyadic.md §§3–4."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import gcd

if not __debug__:
    raise RuntimeError("Run without -O")


@lru_cache(None)
def coord(w):
    # Direct sum, including the empty end of the word.
    return sum(3**i * 2**sum(w[i+1:]) for i in range(len(w)))


def words(t,j):
    for cuts in combinations(range(1,2*j+1),j):
        v = tuple(y-x for x,y in zip((0,)+cuts,cuts))
        for w in product(range(1,7),repeat=t):
            yield w+v


def check(t,j):
    ell = t+j
    mod = 3**ell
    buckets = defaultdict(list)
    for w in words(t,j):
        # Common parent through ell trits, no extra restriction on the next trit.
        x = 0
        for e in w[::-1]:
            x = (3*x+1)*pow(2,-e,mod)%mod
        lift,rem = divmod(2**sum(w)*x-coord(w),mod)
        assert not rem
        buckets[x].append((w,lift))
    pairs = tests = shared = 0
    for group in buckets.values():
        for g,y in group:
            assigned = {}
            for f,v in group:
                if f==g:
                    continue
                pairs += 1
                b = abs(sum(g)-sum(f))
                side = sum(f)>=sum(g)
                z = y-2**b*v if not side else v-2**b*y
                for r in range(1,ell+1):
                    end = f[-r:]
                    m = 2**sum(end)
                    lead = 3**(ell-r)*coord(end)
                    assert (coord(f)-lead)%m==0
                    a = 2**b*coord(g)-lead if side else 2**b*lead-coord(g)
                    assert (mod*z-a)%m==0
                    # At fixed total and terminal string, at most one hit
                    # per gcd-adjusted period in the progression index.
                    for step in (1,3,6,16):
                        index,offset = divmod(z,step)
                        period = m//gcd(m,step)
                        key = sum(f),end,step,offset,index//period
                        assert key not in assigned
                        assigned[key] = z
                        tests += 1
                    if r<=j and f[:-r]==g[:-r]:
                        l,k = coord(g[-r:]),coord(end)
                        assert z*3**r == (2**b*l-k if side else 2**b*k-l)
                        shared += 1
    print(t,j,sum(map(len,buckets.values())),pairs,tests,shared)


print("extra depth words ordered_pairs progression_checks common_prefix_checks")
for t,j in [(1,3),(1,4),(1,5),(2,3),(2,4)]:
    check(t,j)
print("PASS")
