"""Finite controls for cancellation.md. Exact arithmetic except printed decimals."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import comb


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def branch(x, y, n):
    path = {x}
    for _ in range(n):
        x = step(x)
        if x <= y or x in path:
            return None
        path.add(x)
    return path


def packing(y, n):
    # Independent sets of the actual intersection graph (meetings at
    # unequal times count). Branch on a vertex with at least one conflict.
    paths = []
    for x in range(1, y+1, 2):
        if 3*x+1 > 2*y:
            p = branch(x, y, n)
            if p is not None:
                paths.append(p)
    masks = [sum(1 << j for j, p in enumerate(paths) if j != i and not p.isdisjoint(q))
             for i, q in enumerate(paths)]

    @lru_cache(None)
    def best(mask):
        for i, nb in enumerate(masks):
            bit = 1 << i
            if mask & bit and mask & nb:
                return max(best(mask ^ bit), 1 + best((mask ^ bit) & ~nb))
        return mask.bit_count()
    return len(paths), best((1 << len(paths))-1)


def brute(y, n):
    # No graph decomposition. Construct distinct full prefixes, then
    # exhaust all subsets and test equality of the union sizes.
    arcs = []
    for x in range(1, y+1):
        trace = [x]
        for _ in range(n):
            trace.append(step(trace[-1]))
        if min(trace[1:]) > y and len(set(trace)) == len(trace):
            arcs.append(trace)
    for k in range(len(arcs), -1, -1):
        for group in combinations(arcs, k):
            if len({v for path in group for v in path}) == k*(n+1):
                return len(arcs), k


def check_packing():
    top = 256
    last = [y+1 for y in range(top+1)]
    count, mergers, bands = 0, 0, 0
    for n in list(range(1, 25)) + [32, 48, 64, 80, 96, 128, 160]:
        mass, raw, selected = Q(0), 0, 0
        for y in range(1, top+1):
            total, best = packing(y, n)
            assert 0 <= best <= min(total, last[y])
            last[y] = best
            if y <= 48:
                assert (total, best) == brute(y, n)
                count += 1
            if n == 1:
                assert total == best == (y+1)//2 - ((2*y-1)//3+1)//2
            mergers += int(best < total)
            mass += Q(2*best, y*(y+1)*(y+2))
            raw += total
            selected += best
        # (13) uses the entire simple prefix of a single orbit.
        for start in range(1, 129):
            x, seen = start, set()
            while x not in seen and len(seen) <= n*top:
                seen.add(x)
                x = step(x)
            end = (len(seen)-1)//n
            if end >= start:
                assert min(last[start:end+1]) >= 1
                assert mass >= Q(1, start*(start+1)) - Q(1, (end+1)*(end+2))
                bands += 1
        if n in (1, 2, 4, 8, 16, 24, 32, 48, 64, 80, 96, 128, 160):
            print('n', n, 'through Y=256 raw', raw, 'packed', selected,
                  'partial R (rounded)', f'{float(mass):.12f}')
    print('exhaustive comparisons', count, 'strict packing reductions', mergers)
    print('nonempty bands in (13)', bands)


def full_gap(stop):
    # Intersect traces at arbitrary dates, then take transitive closure.
    # Verify the variation charge pointwise on every threshold cell.
    old, old_best = {}, {}
    positive = negative = Q(0)
    last_upper = {}
    for n in range(stop+1):
        bound = 1 << n
        parent = list(range(bound+1))

        def find(a):
            while a != parent[a]:
                a = parent[a]
            return a

        owner, weights, bad = {}, {}, set()
        for a in range(1, bound+1):
            x, odd, seen = a, 0, set()
            for i in range(n+1):
                if x in seen:
                    bad.add(a)
                seen.add(x)
                r, s = find(a), find(owner.setdefault(x, a))
                parent[max(r, s)] = min(r, s)
                if i < n:
                    odd += x % 2
                    x = step(x)
            weights[a] = Q(3**odd, x << n)
        dead = {find(a) for a in bad}
        best = {}
        for a in weights:
            m = find(a)
            if m not in dead:
                if m not in best or weights[a] > weights[best[m]]:
                    best[m] = a
        new = {m: weights[a] for m, a in best.items()}
        events = {}

        def interval(left, right, col, sign=1):
            assert 0 < left <= right <= 1
            events.setdefault(left, [0, 0])[col] += sign
            events.setdefault(right, [0, 0])[col] -= sign

        for m, v in old.items():
            interval(v, Q(1, m), 0, -1)
        for m, v in new.items():
            interval(v, Q(1, m), 0)
            if m <= bound//2:
                a = old_best[m]
                assert find(a) == m and v >= weights[a]
                assert old[m] <= last_upper.get(a, Q(1, a))
                last_upper[a] = weights[a]
                interval(weights[a], old[m], 1)
            else:
                interval(v, Q(1, m), 1)
        previous, change, allowance = Q(0), 0, 0
        for t in sorted(events):
            assert max(0, change) <= allowance
            positive += max(0, change)*(t-previous)
            negative += max(0, -change)*(t-previous)
            change += events[t][0]
            allowance += events[t][1]
            previous = t
        assert change == allowance == 0
        value = sum((Q(1, m)-v for m, v in new.items()), Q(0))
        assert value == positive-negative
        if n in (1, 2, 4, 5, 6, 8, stop):
            print('full gap stage', n, 'live', len(new), 'I, cumulative + and - (rounded)',
                  *(f'{float(v):.10f}' for v in (value, positive, negative)))
        old, old_best = new, best


def cancellation(j, q):
    floor = 1 << j
    a = (3+Q(1, floor))/q
    m = 2*floor-1
    trace = [m]
    while trace[-1] != 1 and len(trace) <= 5000:
        trace.append(step(trace[-1]))
    assert trace[-1] == 1
    drop = next(i for i, v in enumerate(trace) if v <= m and i > 0)
    below = next(i for i, v in enumerate(trace) if v < floor)
    vals = []
    for i, x in enumerate(trace[:below+1]):
        p, v = Q(1), Q(1, x)
        for k in range(i, i+x.bit_length()-5):
            if trace[k] % 2:
                p *= a
            v = max(v, p/trace[k+1])
        vals.append(v)
    assert vals[0] == Q(1, m)
    raw = discount = Q(0)
    first, first_naive = None, None
    for i in range(below):
        power = a if trace[i] % 2 else Q(1)
        raw += vals[i]-power*vals[i+1]
        discount += (1-power)*vals[i+1]
        assert raw-discount == vals[0]-vals[i+1]
        if first is None and raw <= discount:
            first = i+1
        if first_naive is None and raw <= 0:
            first_naive = i+1
    assert raw < discount and first <= drop <= below
    print('J', j, 'first corrected cancellation', first, 'first raw', first_naive,
          'first <= start', drop, 'first < H', below, 'reach 1', len(trace)-1)
    print('at first < H, scaled by start (rounded): raw, discount, net',
          *(f'{float(v*m):.8f}' for v in (raw, discount, raw-discount)))


def family(j, lost, extra):
    # h = j-lost, u odd and coprime to 3, 2^h u-1 congruent to 1 mod 3.
    y = 1 << j
    h = j-lost
    n = (3**j).bit_length()-1 + extra
    uniform = (3**(j+4)).bit_length()-1 + extra
    used = set()
    heights, counts = [], []
    for u in range(1, (1 << lost)+1, 2):
        start = (u << h)-1
        if u % 3 == 0 or start % 3 != 1 or not 3*y < 4*start <= 4*y:
            continue
        x, path, k, b = start, set(), 0, 0
        last_low = 0
        # All lower cuts through 16*y are crossed in the initial climb.
        # The final date for the last of those cuts dominates all others.
        for i in range(uniform+9):
            assert x not in used and x not in path
            path.add(x)
            if i:
                assert x > y
            if i <= h:
                assert x+1 == u*3**i*2**(h-i)
            if x <= 16*y:
                assert i < h and i <= 8
                last_low = i
            if i >= h and i <= n:
                assert 2**(i-h)*x == u*3**(h+k) - (3**k-b)
                assert (3**k-b) % 2 == 1
                if i < n and x % 2:
                    b = 3*b + (1 << (i-h))
                    k += 1
            if i == uniform+last_low:
                break
            x = step(x)
        assert i == uniform+last_low
        used.update(path)
        heights.append(min(path-{start}))
        counts.append(k)
    assert counts
    print('family J', j, 'h', h, 'n', n, 'disjoint', len(counts),
          'minimum post-prefix odd count', min(counts),
          'minimum height > H by factor (rounded)', f'{min(heights)/y:.5f}')
    print('  all cuts H..16H, uniform clock', uniform, 'distinct vertices', len(used))


def two_blocks(j, width, d, factor):
    # Small analogue of (7)-(11). One lift per word. The parameters
    # here do not invoke the asymptotic separation guarantee.
    h = j-4-width
    scale = 1 << width
    target = 1 << j
    by_word = {}
    for u in range(12*scale+1, 16*scale, 2):
        x = (u << h)-1
        if x % 3 != 1:
            continue
        assert 3*target < 4*x <= 4*target and u % 3
        y = 3**h*u-1
        word = 0
        for i in range(width):
            word |= (y % 2) << i
            y = step(y)
        if width-word.bit_count() == d:
            assert word % 2 == 0
            by_word.setdefault(word, u)
    assert len(by_word) == comb(width-1, d-1)
    bounds = (width, width*factor, width*factor**2)
    end = (3**j).bit_length()+3
    assert h+bounds[2] <= end < 2*h
    blocks, residues, union = [set(), set()], [set(), set()], set()
    counts = []
    for word, u in by_word.items():
        x = (u << h)-1
        path, bits = [], []
        for i in range(end+1):
            assert i == 0 or 8*x > 9*target
            assert x not in union
            union.add(x)
            if i >= h:
                path.append(x)
                bits.append(x % 2)
            x = step(x)
        assert word == sum(b << i for i, b in enumerate(bits[:width]))
        k = offset = 0
        for s, y in enumerate(path):
            assert 0 <= offset < 3**s
            assert (y+1) << s == 3**(h+k)*u + offset
            if bits[s]:
                offset *= 3
                k += 1
            else:
                offset += 1 << s
        pair = []
        for b, left in enumerate(bounds[:2]):
            right = bounds[b+1]
            block = tuple(bits[left:right])
            low = path[left] % (1 << (right-left))
            assert block not in blocks[b] and low not in residues[b]
            blocks[b].add(block)
            residues[b].add(low)
            pair.append(sum(block))
        counts.append(pair)
    print('two blocks J', j, 'width', width, 'even', d, 'factor', factor,
          'distinct words', *(len(b) for b in blocks), 'minimum odd counts',
          *map(min, zip(*counts)), 'disjoint through', end)


def constants():
    # Rational margins for (9)-(12), using 0.69 < ln(2), ln(3) < 1.1,
    # e < 2.72, ln(10) < 2.31 and log2(3) > 1.58.
    assert 13*Q(231, 100)+Q(4, 10) < 31
    assert 48/Q(69, 100)**4*Q(11, 10)*3*31**2 < 700000
    assert 2*30**6*3**6*Q(11, 10) < 2*10**12
    for j, a, lim in [(1, 59, 5*10**16), (2, 43, 7*10**22)]:
        assert Q(272, a)*10**(6*j)*1001*10**7 < lim
        assert lim**a < 10**990
    assert Q(158, 100)*Q(2, 100)*999 - 6 - Q(8, 10**4) > 20
    print('constant margins (9)-(12) OK')


if __name__ == '__main__':
    constants()
    check_packing()
    full_gap(12)
    cancellation(38, Q(63, 20))
    cancellation(71, Q(31, 10))
    two_blocks(512, 14, 3, 3)
    for j in (128, 256, 512, 1024):
        family(j, 10, 4)
