"""Finite checks for flux.md. Python 3.10+, standard library, no file writes."""
from collections import defaultdict
from fractions import Fraction as Q


def step(x):
    return (3*x + 1)//2 if x % 2 else x//2


def ratio(x):
    return Q(3*x, 3*x+1) if x % 2 else Q(1)


def forward(b):
    # Direct enumeration. Stop before the first repeat, even for the 1,2 cycle.
    w, g = [0]*(b+1), [0]*(b+1)
    for start in range(1, b+1):
        seen, x, gain = set(), start, Q(1)
        while x <= b and x not in seen:
            seen.add(x)
            w[x] = max(w[x], Q(1, start))
            g[x] = max(g[x], gain/x)
            gain *= Q(3 if x % 2 else 1, 2)
            x = step(x)
    return w, g


def backward(b):
    # Iterated maximum over incoming edges, without following a forward path.
    w = g = [0] + [Q(1, z) for z in range(1, b+1)]
    for _ in range(b):
        a, c = w.copy(), g.copy()
        for z in range(1, b+1):
            if 2*z <= b:
                a[z] = max(a[z], w[2*z])
                c[z] = max(c[z], g[2*z])
            if z % 3 == 2:
                x = (2*z-1)//3
                a[z] = max(a[z], w[x])
                c[z] = max(c[z], Q(2*z-1, 2*z)*g[x])
        if (a, c) == (w, g):
            return a, c
        w, g = a, c
    raise AssertionError('no fixed point')


def check(b):
    w, g = forward(b)
    assert (w, g) == backward(b)
    v = range(1, b+1)
    land = [0] + [step(x) for x in v]
    r = [0] + [g[x]*ratio(x) for x in v]
    points = sorted(set(w+g+r))
    classes = defaultdict(set)
    for x in v:
        classes[w[x].denominator].add(x)
    traces = []
    for a, members in classes.items():
        x, trace = a, []
        while x in members:
            members.remove(x)
            trace.append(x)
            x = land[x]
        assert not members and g[a] == w[a] == Q(1, a)
        traces.append(trace)
    # Each interval is open on its left and closed on its right.
    moments = [defaultdict(int) for _ in range(2)]
    negative, negative_area, checked = 0, 0, 0
    for lo, t in zip(points, points[1:]):
        defect = [int(g[x] < t <= w[x]) for x in range(b+1)]
        source = [int(r[x] < t <= g[x]) for x in range(b+1)]
        incoming, loss = [0]*(b+1), [0]*(b+1)
        for x in v:
            if land[x] <= b:
                incoming[land[x]] += source[x]
                loss[land[x]] += int(r[x] < t <= w[x])
            loss[x] -= defect[x]
        assert min(loss) >= 0
        total = sum(source)
        assert sum(loss) <= total <= 1//t
        # Test (12) at every cut where the contribution of a class changes.
        for trace in traces:
            changes = defaultdict(int)
            costs = jumps = prev = 0
            for x in trace:
                costs += source[x]
                jumps += int(defect[x] > prev)
                prev = defect[x]
                if prev:
                    changes[x] += 1
                    changes[land[x]] -= 1
            assert jumps <= costs
            net = 0
            for y in sorted(changes):
                net += changes[y]
                assert abs(net) <= jumps
            assert net == 0
        signed = paid = 0
        crossing = [0]*(b+1)
        for x in v:
            if defect[x]:
                crossing[x] += 1
                if land[x] <= b:
                    crossing[land[x]] -= 1
        direct = 0
        for y in v:
            checked += 1
            signed += incoming[y]-loss[y]
            paid += incoming[y]
            direct += crossing[y]
            assert direct == signed and paid-total <= signed <= paid
            if signed < 0:
                negative += 1
            if signed:
                moments[0][y] += (t-lo)*signed
                moments[1][y] += (t*t-lo*lo)*signed
    for p in (1, 2):
        weights = [w[x]**p-g[x]**p for x in range(b+1)]
        for y in v:
            via_parity = sum(weights[x] for x in range(1, y+1, 2) if 3*x+1 > 2*y)
            via_parity -= sum(weights[x] for x in range(y+1, min(2*y,b)+1) if x % 2 == 0)
            assert via_parity == moments[p-1][y]
            if p == 1 and via_parity < 0:
                negative_area += 1
    return checked, negative, negative_area


def short_family(y):
    # The two-vertex example in the failure at p=0.
    w, g = forward(y)
    count, lower = 0, Q(0)
    for a in range(3, y+1, 12):
        z = step(a)
        if 2*a <= y or z > y:
            continue
        assert z % 2 and step(z) > y and 2*z > y
        assert (w[z], g[z]) == (Q(1, a), Q(3, 3*a+1))
        assert w[z] < Q(2, y)
        count += 1
        lower += Q(1, 3*a+1)  # log(1+u) >= u/(1+u)
    return count, lower


def main():
    assert 3**24 < 2**39 and 2*Q(5, 4)**40 < Q(3, 2)**24
    for b in (6, 8):
        w, g = forward(b)
        assert (g[5], w[5]) == (Q(3, 10), Q(1, 3))
    assert (g[8], w[8]) == (Q(9, 32), Q(1, 3))
    checks = [check(b) for b in range(1, 97)]
    print('caps 1..96, all cuts', 96*97//2, 'two constructions, powers 1 and 2')
    print('threshold cells, negative cells, negative p=1 cuts', *map(sum, zip(*checks)))
    for y in (16, 64, 256, 1024, 4096):
        count, lower = short_family(y)
        print('log example', y, 'pairs', count, 'lower (rounded)', f'{float(lower):.8f}')
    # Obstruction for arbitrary fixed multiples in Section 6.3.
    y = 16384
    w, g = forward(y)
    counts = []
    for k in range(1, 8):
        hits = 0
        for z in range(2*3**k-1, y+1, 2*3**k):
            if 4*z <= 3*y:
                continue
            assert step(z) > y and g[z] >= Q(3, 2)**k/z
            assert g[z] <= (1-Q(1, 2*z))*w[z]
            hits += 1
        counts.append(hits)
    print('least-ancestor classes and (12) passed; fixed-multiple examples', y, counts)
    # 27 has a long excursion. Compare allowing returns to cutting at Y.
    for b in (100, 200, 400, 1000, 10000):
        w, g = backward(b)
        up = sum(w[x]-g[x] for x in range(1, 101) if step(x) > 100)
        down = sum(w[x]-g[x] for x in range(101, b+1) if step(x) <= 100)
        print('Y 100, B', b, 'out, in, net (rounded)', *(f'{float(s):.8f}' for s in (up, down, up-down)))


if __name__ == '__main__':
    main()
