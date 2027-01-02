"""Verify the merging inequalities using integer arithmetic, and (E5) by integers."""
from collections import Counter
from math import comb


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def pair(i, k, cell, x, y):
    # Starts x and y chosen from [0,2**i); align their terminal states exactly.
    x0, y0 = x, y
    for _ in range(i):
        x, y = step(x), step(y)
    assert x % 3**k == y % 3**k == cell
    x, y = x0, y0 + 2**i * ((x-y)//3**k)
    gap = abs(y-x)
    assert gap > 0
    m = ell = s = t = 0
    for _ in range(i):
        assert s != t or x != y
        m += x%2 != y%2
        ell += s != t and x%2 == y%2
        s += x%2
        t += y%2
        x, y = step(x), step(y)
    assert (x, s) == (y, t) and s == k
    assert gap*3**k <= 2**i * 3**(m+ell)


def run():
    totals = [Counter({0: 1})]
    defect = [Counter()]
    print("bits   classes    pairs    all last-bit pair checks")
    for i in range(1, 17):
        states = {}
        for start in range(2**i):
            x = start
            k = 0
            for _ in range(i):
                last = x%2
                k += last
                x = step(x)
            key = k, x % 3**k
            states.setdefault(key, {}).setdefault(last, []).append(start)
        count = Counter(k for k, cell in states)
        both = Counter()
        n = 0
        for (k, cell), arms in states.items():
            if len(arms) == 2:
                both[k] += 1
                for x in arms[0]:
                    for y in arms[1]:
                        pair(i, k, cell, x, y)
                        n += 1
        totals.append(count)
        defect.append(both)
        for k in range(i+1):
            assert both[k] == totals[i-1][k]+totals[i-1][k-1]-count[k]
            assert count[k] == comb(i, k)-sum(
                defect[j][l]*comb(i-j, k-l)
                for j in range(1, i+1) for l in range(min(j, k)+1))
            if k:
                assert sum(row[k] for row in defect) == sum(
                    row[k-1] for row in totals[:-1])-count[k]
        print(f"{i:4d} {len(states):9d} {sum(both.values()):8d} {n:12d}")


if __name__ == "__main__":
    run()
