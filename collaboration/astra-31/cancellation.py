"""Finite controls for cancellation.md. Exact arithmetic except printed decimals."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations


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
    count, mergers = 0, 0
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
        if n in (1, 2, 4, 8, 16, 24, 32, 48, 64, 80, 96, 128, 160):
            print('n', n, 'through Y=256 raw', raw, 'packed', selected,
                  'partial R (rounded)', f'{float(mass):.12f}')
    print('exhaustive comparisons', count, 'strict packing reductions', mergers)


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


if __name__ == '__main__':
    check_packing()
    cancellation(38, Q(63, 20))
    cancellation(71, Q(31, 10))
    for j in (128, 256, 512, 1024):
        family(j, 10, 4)
