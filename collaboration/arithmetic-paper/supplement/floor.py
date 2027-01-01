"""Exact finite checks for Part C. Run with python3 -I -B floor.py."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations

CLASSES = (4, 6)


def odd_step(x):
    z = 3*x+1
    v = (z & -z).bit_length()-1
    return z >> v, v


def orbit(x, cap):
    """Odd vertices up to and including the first exit, or None on repeat."""
    seen, path, times = set(), [], [0]
    while x <= cap:
        if x in seen:
            return None
        seen.add(x)
        path.append(x)
        x, v = odd_step(x)
        times.append(times[-1]+v)
    return path+[x], times


def cover(k, v):
    limit = 2*k+13
    rows = {}
    for tail in combinations(range(v+1, limit+1), k-2):
        u = (0, v)+tail
        if any(8*3**i > 3 << u[i] for i in range(1, k)):
            continue
        c = sum(3**(k-1-i) << t for i, t in enumerate(u))
        r = c % 3**k
        if r not in rows or u[-1] < rows[r][0][-1]:
            rows[r] = (u, c)
    assert rows.keys() == {r for r in range(3**k) if r % 3}
    print(f"k={k} v={v} units={len(rows)} max last time={max(u[-1] for u,c in rows.values())}")
    return rows


def pad(z, cap, tables):
    assert z >= 11 and z % 2 and z % 3 and cap >= z << 19
    k = 4
    s = (cap*3**k//z).bit_length()-1
    if 5*(z << s) < 3*cap*3**k:
        k, s = 5, s+2
    assert 3*cap*3**k <= 5*(z << s) <= 5*cap*3**k
    pair = []
    for v in CLASSES:
        u, c = tables[k,v][(z << s) % 3**k]
        x, rem = divmod((z << s)-c, 3**k)
        assert not rem and x % 2 and cap < 2*x <= 2*cap and s-u[-1] >= 4
        w, d = x, 0
        for i in range(k):
            assert d == u[i] and w > z
            if i:
                assert 8*w <= 3*cap+8*6
            w, e = odd_step(w)
            d += e
        assert (w, d) == (z, s)
        pair.append(x)
    return k, s, pair


def padding_checks(tables):
    hits = Counter()
    for z in range(11, 3072, 2):
        if z % 3 == 0:
            continue
        # Both sides of the dyadic reset and the 3/5 switch.
        for s in (26, 34, 81):
            for num, den in ((1,81), (5,243)):
                edge = (num*z << s)//den
                for cap in (edge-1, edge, edge+1):
                    k, t, _ = pad(z, cap, tables)
                    hits[k, t] += 1
        hits[pad(z, z << 19, tables)[0], 0] += 1
    print("padding tests by depth", {k:sum(n for (i,_),n in hits.items() if i == k)
                                    for k in (4,5)})


def witness(m, shift, tables):
    floor, cap = 1 << m, 1 << (m+shift)
    b = floor-1
    path, times = orbit(b, cap)
    a = path[1]
    assert len(path) <= m and all(w == (3**i << (m-i))-1 for i,w in enumerate(path))
    assert a == 3*floor//2-1 and a % 3 and times[-1] == len(path)-1
    d = 0
    units = {a}
    while (128**(d+1)*a << 19) <= 3**(d+1)*cap:
        layer = set()
        for z in units:
            parents = [(z*2**e-1)//3 for e in range(2,8) if z*2**e % 9 in (4,7)]
            assert len(parents) == 2 and min(parents) > z
            layer.update(parents)
        d += 1
        assert len(layer) == 2**d
        units = layer
    counts, sources = {v:Counter() for v in CLASSES}, set()
    for z in sorted(units):
        k, _, pair = pad(z, cap, tables)
        for x,v in zip(pair,CLASSES):
            assert x not in sources and odd_step(x)[1] == v
            sources.add(x)
            traj, t = orbit(x,cap)
            assert traj[k] == z and traj[k+d:] == path[1:]
            assert min(traj[:k+d]) > a and min(traj) == a
            counts[v][traj[-1],len(t)-1,t[-1],min(traj)] += 1
    assert counts[4] == counts[6]
    pairs = sum(n*n for n in counts[4].values())
    print(f"m={m} shift={shift} d={d} per class={2**d} labels={len(counts[4])} pairs={pairs}")
    if d == 0:
        print(f"A={floor} Y={cap} b={b} a={a} x4={pair[0]} x6={pair[1]}")
        print("exit, k, s, minimum", *next(iter(counts[4])))


def from_shortcuts(x, cap):
    """Independent forward path, including even intermediates."""
    seq, seen, odds = [], set(), 0
    while x <= cap or x % 2 == 0:
        if x in seen:
            return None
        seen.add(x)
        seq.append(x)
        odds += x % 2
        x = (3*x+1)//2 if x % 2 else x//2
    minimum = min(seq)
    j = minimum.bit_length()-1
    i = next(i for i,w in enumerate(seq) if w < 2 << j)
    z = seq[i]
    assert 1 << j <= z < 2 << j
    t = len(seq)-i
    if t >= 4*j:
        assert all(2*w >= z for w in (seq+[x])[i:i+4*j+1])
    else:
        q = sum(w % 2 for w in seq[i:])
        # Here 4j/(3*2^j) <= 2/3 and exp(u)-1 <= 2u.
        assert 3**q*z <= x << t <= 3**q*(z+2*t)
    return x, odds, len(seq), minimum


def census(cap):
    labels = []
    for v in CLASSES:
        count = Counter()
        for x in range(cap//2+1,cap+1):
            if x % 2 == 0 or odd_step(x)[1] != v:
                continue
            traj = orbit(x,cap)
            lab = from_shortcuts(x,cap)
            if traj:
                path, times = traj
                assert lab == (path[-1], len(path)-1, times[-1], min(path))
                count[lab] += 1
            else:
                assert lab is None
        labels.append(count)
    shared = sum(n*labels[1][lab] for lab,n in labels[0].items())
    def marginal(c):
        out = Counter()
        for (y,_,_,bottom), n in c.items():
            out[y] += n
        return out
    left, right = map(marginal, labels)
    print(f"Y={cap} exits={sum(left.values())},{sum(right.values())} "
          f"same exit={sum(n*right[y] for y,n in left.items())} same full label={shared}")


def clock_checks():
    # Bound log_2(3) with integer powers. All comparisons below are rational.
    assert 2**15849 < 3**10000 < 2**15850
    lo, hi = F(15849,10000), F(15850,10000)
    assert 1/(2-hi) < F(242,100) and 2/(2-hi)+1 < 10
    assert F(495,1000)*lo > F(74,100)
    assert F(505,1000)*hi < F(82,100)
    assert F(72,100)-F(70,100) > F(1,100)
    total = F(49,100)+F(4,10)*F(70,100)+F(99,100)/(hi-1)
    late = F(39,40)*(1/(2-lo)+1/(hi-1))
    assert total > F(246,100) and late > 4
    print(f"clock coefficients: incoming < 2.42, return > {total}, late > {late}")


def climb_checks():
    # Enumerate crossing words by cumulative valuation. Count the corresponding
    # starts independently by following the odd map on an interval.
    budget = 13
    a = 24 << budget
    for ratio in (2, 4, 8, 16, 32):
        cap = a*ratio
        stack = [(0,0)]
        words = []
        while stack:
            k,s = stack.pop()
            for u in range(s+1,budget+1):
                g = F(3**(k+1),2**u)
                if g < 1:
                    continue
                if g >= ratio:
                    words.append((k+1,u))
                else:
                    stack.append((k+1,u))
        fair = sum(F(1,2**s) for k,s in words)
        tilted = sum(F(3**k,4**s) for k,s in words)
        assert ratio*fair <= tilted <= F(3,2)*ratio*fair
        observed = 0
        for start in range(a+1, 3*a//2, 2):
            if start % 3 == 0:
                continue
            x, k, s = start, 0, 0
            while True:
                x, e = odd_step(x)
                s += e
                k += 1
                if s > budget or 3**k < 2**s:
                    break
                assert x > start
                if 3**k >= ratio << s:
                    assert x > cap
                    observed += 1
                    break
        # The interval length is divisible by 3*2**(budget+1).
        assert observed == fair*a/6
        print(f"R={ratio} crossing words={len(words)} unit starts={observed}")


if __name__ == "__main__":
    print('python3 -I -B floor.py')
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    tables = {(k,v):cover(k,v) for k in (4,5) for v in CLASSES}
    clock_checks()
    climb_checks()
    padding_checks(tables)
    for m, shift in ((48,20), (80,32), (120,45), (160,64)):
        witness(m,shift,tables)
    for cap in (513, 4096, 65537, 262144, 2178917):
        census(cap)
