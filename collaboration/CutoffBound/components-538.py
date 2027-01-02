"""Independent finite checks for the pooled three-edge components of rStation 538."""
from collections import Counter


def step(x):
    y = 3*x+1
    return y//(y & -y)


def test(R):
    L = 1 << R
    starts = range(L+1, 2*L, 2)
    departures = set()
    for x in starts:
        for i in range(3):
            departures.add(x)
            x = step(x)
    absent = next(x for x in range(1, L, 2) if x % 3 and x not in departures)
    assert absent == 9*L//64+13
    # Sinks label components. In a cycle use its least vertex.
    labels = {}
    for x in departures:
        if x in labels:
            continue
        path = {}
        z = x
        while z in departures and z not in labels and z not in path:
            path[z] = len(path)
            z = step(z)
        root = (min(a for a, j in path.items() if j >= path[z])
                if z in path else labels.get(z, z))
        labels.update(dict.fromkeys(path, root))
    assert all(labels[x] == labels.get(step(x), step(x)) for x in departures)
    if R <= 14:
        # Independent check on the undirected graph.
        parent = {}
        def rep(x):
            while parent.get(x, x) != x:
                x = parent[x]
            return x
        for x in departures:
            a, b = rep(x), rep(step(x))
            if a != b:
                parent[max(a, b)] = min(a, b)
        parts = {(labels[x], rep(x)) for x in departures}
        assert len(parts) == len(set(labels.values())) == len({b for a, b in parts})
    hist = Counter(labels[x] for x in starts)
    first, second = sorted(hist.values(), reverse=True)[:2]
    h = next(i for i in range(1, L) if i**5 >= L)
    big = sum(m for m in hist.values() if m >= h)
    if R == 20:
        assert (h, big, first, second) == (16, 290574, 218203, 1500)
    # Exact inclusion behind the upper bound. A fixed early sink has at
    # most 2**T starting paths with total at most T, including length zero.
    J, T = 3, 5
    short = Counter()
    for x in starts:
        y, t = x, 0
        for j in range(J+1):
            if y not in departures:
                assert labels[x] == y
                if t <= T:
                    short[y] += 1
                break
            a = 3*y+1
            t += (a & -a).bit_length()-1
            y = step(y)
    assert max(short.values(), default=0) <= 2**T
    print(R, len(starts), absent, h, big, first, second, hist[labels[1]],
          sum(a*a for a in hist.values()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("R starts first_missing threshold big largest second component_1 ordered_pairs")
    for exponent in (9, 10, 11, 12, 13, 14, 16, 18, 20):
        test(exponent)
