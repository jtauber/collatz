"""Inner conditioned blocks. Exact path weights at each total, numerical K."""
from fractions import Fraction
from math import floor, log
from pathlib import Path


here = Path(__file__).parent
hits = {}
for path in (here.parent / 'SplitConverse/counts.txt', here / 'counts_17_20.txt'):
    for row in path.read_text().splitlines()[1:]:
        t, u, new, *_ = map(int, row.split())
        hits[t, u] = new + hits.get((t, u-1), 0)


def count(t, u):
    if u < t:
        return 0
    return hits[t, min(u, 4*t)] if t else 1


lo, hi = 1.6, 1.7
for _ in range(55):
    a = (lo+hi)/2
    if a*log(a)-(a-1)*log(a-1) < log(3):
        lo = a
    else:
        hi = a
p, r = 1/a, 1-1/a
# Nonnegative height at t is equivalent to u<=cap[t]. Propagate terminal
# K bounds backwards along the entire grid. No space truncation.
horizon = 1024
cap = [floor(a*t) for t in range(horizon+1)]
h = {}
for plus in (False, True):
    row = [a*horizon-u+a-1+plus for u in range(cap[horizon]+1)]
    for t in reversed(range(horizon)):
        new = [0.]*(cap[t]+2)
        # At u=cap[t]+1 the continuation need not vanish, even though
        # this parent is outside the grid. Include its contribution.
        tail = 0.
        for u in reversed(range(len(row)-1)):
            tail = p*row[u+1]+r*tail
            if u <= cap[t]:
                new[u] = tail
        row = new[:cap[t]+1]
        if t <= 20:
            h[t, plus] = row
print('K(0) approximations', *(f'{h[0,b][0]:.10f}' for b in (False, True)))


def weight(t, u):
    return p**t*r**(u-t)


def average(t, values, plus):
    return sum(weight(t, u)*float(v)*h[t, plus][u] for u, v in values.items())


def advance(row, u):
    return sum(v for s, v in row.items() if s < u)


# For each u, divide out the common probability p^t r^(u-t).
# Keep every last entrance time separately in an exact reconstruction.
components = [{0: Fraction(1)}]
free = {0: 1}
whole = free
print('block  lower-est   upper-est   retained-low  retained-high  positive-injections')
injected = 0
for t in range(1, 21):
    if t & (t-1) == 0:
        start, block = t, free
    grid = range(t, cap[t]+1)
    top = {u: sum(count(t-1, s) for s in range(t-1, u)) for u in grid}
    inv = {u: Fraction(count(t, u), top[u]) for u in grid}
    assert all(0 < x <= 1 for x in inv.values())

    def step(row):
        return {u: advance(row, u)*inv[u] for u in grid}

    free = {u: advance(free, u) for u in grid}
    block, whole = step(block), step(whole)
    components = [step(row) for row in components]
    incoming = {u: inv[u]*sum(count(t-1, s) for s in range(cap[t-1]+1, u))
                for u in grid}
    components.append(incoming)
    injected += sum(x > 0 for x in incoming.values())
    assert components[0] == whole
    for u in grid:
        assert sum(row[u] for row in components) == count(t, u)
        assert 0 < whole[u] <= block[u] <= free[u]
    for b in (False, True):
        assert abs(average(t, free, b)-h[0, b][0]) < 1e-12
    if t == 2*start-1 or t == 20:
        deficit = {u: free[u]-block[u] for u in grid}
        bounds = []
        for values in (deficit, whole):
            complement = {u: free[u]-values[u] for u in grid}
            for b in (False, True):
                num = average(t, values, b)
                bounds.append(num/(num+average(t, complement, not b)))
        print(f'{start:2d}-{t:2d}', *(f'{x:11.8f}' for x in bounds), injected)
