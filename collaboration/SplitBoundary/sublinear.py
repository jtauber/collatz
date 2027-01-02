"""Exact finite checks of the prefix projection and the scalar divisors."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import floor, log
from pathlib import Path


hits = defaultdict(int)
for line in (Path(__file__).parent.parent / "SplitConverse/counts.txt").read_text().splitlines()[1:]:
    k, i, new, first, _ = map(int, line.split())
    hits[k, i] = hits[k, i-1] + new


@lru_cache(None)
def f(k, i):
    if i < k:
        return Q(0)
    if k == 0:
        return Q(1)
    return Q(hits[k, min(i, 4*k)], 3**k)


@lru_cache(None)
def rho(k, i):
    assert i >= k > 0
    return sum(f(k-1, i-e) for e in range(1, i-k+2)) / (3*f(k, i))


def check(n, s, b, j, stop):
    # The grouped mass at the cut has key S_j. Before the cut remember S_i.
    states = {(0, 0): (1, Q(1))}
    dead = Q(0)
    for i in range(stop+1):
        mass = Counter()
        kept, prior_dead = Q(0), dead
        after = defaultdict(lambda: (0, Q(0)))
        gain, drop = Counter(), Counter()
        for (total, key), (num, weight) in states.items():
            parent = f(n-i, s-total) / 3**i
            mass[key] += num * parent
            kept += weight * parent
            if i == stop:
                continue
            div = rho(n-i, s-total)
            assert div >= 1
            gain[key] += num * parent * (div-1)
            for letter in range(1, s-total-(n-i)+2):
                new = total+letter
                if new < (i+1)*a-b:
                    child = f(n-i-1, s-new) / 3**(i+1)
                    dead += weight*child/div
                    drop[key] += num * child
                    continue
                loc = (new, new if i+1 == j else key)
                count, value = after[loc]
                after[loc] = count+num, value+weight/div
        assert kept + prior_dead == f(n, s)
        if i == j:
            saved = mass
            increase, decrease = Counter(), Counter()
        if i > j:
            for key in saved.keys() | mass.keys() | increase.keys() | decrease.keys():
                assert mass[key] - saved[key] == increase[key] - decrease[key]
        if i >= j:
            increase.update(gain)
            decrease.update(drop)
        states = after
    return sum(increase.values()), sum(decrease.values())


a = 1.64179412  # Only to choose cuts for finite identities.
beta = 1.5 / log(a/(a-1))
print("n   tests   total gains    total drops")
for n in range(4, 17):
    s0 = floor(a*n + beta*log(n+1))
    cases = [check(n, s, b, j, n//2) for s in (s0-1, s0, s0+1)
             for b in (0, 1, 3) for j in range(1, n//2)]
    up, down = map(sum, zip(*cases))
    print(f"{n:2d}  {len(cases):5d}  {float(up):12.7f}   {float(down):11.7f}")
