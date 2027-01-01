"""Exact controls for joins, stopped prefix corrections and the projection in (9)."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
from runpy import run_path

here = Path(__file__).parent
tables = run_path(str(here/"occupation.py"))
costs = tables["histograms"](8)
a = tables["a"]
floors = [0]+[tables["thresholds"](i)[1]+1 for i in range(1, 9)]


def remainder(x, w):
    for e in w:
        y = (x << e)-1
        assert y % 3 == 0
        x = y//3
    return x


def output(w):
    x = 0
    m = 3**len(w)
    for e in reversed(w):
        x = ((3*x+1)*pow(2, -e, m)) % m
    return x


def minimum(n, x):
    if n == 0:
        return ()
    for e in range(1, costs[n][x]+1):
        if (x << e) % 3 == 1:
            y = remainder(x, (e,)) % 3**(n-1)
            if costs[n][x] == e+costs[n-1][y]:
                return (e,)+minimum(n-1, y)
    raise AssertionError((n, x))


def joins():
    count = laws = 0
    for n in range(2, 9):
        for i in range(1, n):
            t = n-i
            for z in range(3**i):
                if z % 3 == 0:
                    continue
                pre = minimum(i, z)
                assert output(pre) == z
                joint = Counter()
                for x in range(z, 3**n, 3**i):
                    y = remainder(x, pre)
                    for j in range(3):
                        if y % 3:
                            r = y % 3**t
                            assert costs[n][x] <= sum(pre)+2*j+costs[t][r]
                            joint[r, j] += 1
                            count += 1
                        y = 4*y+1
                assert len(joint) == 2*3**t and set(joint.values()) == {1}
                laws += 1
    print("coupled cost bounds, exact conditional product laws:", count, laws)


def hits(n, k, height, width):
    valid = []
    def visit(w, u):
        i = len(w)
        if i and u >= floors[i]+height:
            if u < floors[i]+height+width:
                valid.append(w)
            return
        if i == k:
            return
        for e in range(1, floors[i+1]+height+width-u):
            if u+e >= floors[i+1]:
                visit(w+(e,), u+e)
    visit((), 0)
    # Independent first-hit condition. All heights are integers.
    trees = defaultdict(Counter)
    count = 0
    for w in valid:
        i = len(w)
        assert all(0 <= sum(w[:j])-a*j < height for j in range(1, i))
        assert height <= sum(w)-a*i <= height+width
        for x in range(output(w), 3**n, 3**i):
            y = remainder(x, w)
            j = int(not y % 3)
            v = w[:-1]+(w[-1]+2*j,)
            r = remainder(x, v) % 3**(n-i)
            assert r % 3 and r == (y if not j else 4*y+1) % 3**(n-i)
            tail = minimum(n-i, r)
            assert output(v+tail) == x
            assert costs[n][x] <= sum(v+tail)
            trees[x][v] += 1
            count += 1
    merged = 0
    for words in trees.values():
        for w, mult in words.items():
            assert 1 <= mult <= 3
            merged += mult-1
            assert not any(w[:j] in words for j in range(1, len(w)))
    print("height, width, prefixes, corrections checked, extra copies:", height, width, len(valid), count, merged)
    if width > 2:
        assert merged


def projection(k, height):
    # Finite terminal weights 4,2,1 per letter for e=1,2,3, with
    # a floor through k. Use the actual conditional mass in place
    # of the infinite harmonic continuation. All ratios clear exactly.
    n = 3**k
    cells = [0]*n
    missed = 0
    stop = Counter()
    for w in product((1, 2, 3), repeat=k):
        path = [sum(w[:j])-floors[j] for j in range(1, k+1)]
        if min(path) < 0:
            continue
        mass = 2**(3*k-sum(w))
        cells[output(w)] += mass
        j = next((i for i, d in enumerate(path, 1) if d >= height), None)
        if j is None or path[j-1] > height:
            missed += mass
        else:
            stop[j, output(w[:j])] += mass
    slices = defaultdict(Counter)
    for (j, z), mass in stop.items():
        for x in range(z, n, 3**j):
            slices[x][j] += mass * 3**j
    total = [sum(slices[x].values()) for x in range(n)]
    assert sum(total) == n*(sum(cells)-missed)
    by_value = Counter()
    for amount, val in zip(cells, total):
        by_value[val] += amount
    acc = 0
    for val in sorted(by_value):
        acc += by_value[val]
        # u just above val, in unnormalised density units.
        assert acc <= missed+k*val
    return len(by_value)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    joins()
    for d in (1, 2, 3):
        hits(7, 5, d, 1)
        hits(7, 5, d, 4)
    print("projection thresholds:", sum(projection(k, h)
          for k in range(3, 8) for h in (1, 2, 3)))
