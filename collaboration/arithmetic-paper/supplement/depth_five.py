"""Exact certificate for Part B. Standard library, no file access.

Run python3 -I -B depth_five.py.
pair(r, Y) returns two starts and the first clock pair throughout the stated range.
All decisions use integers. The inverse search at the end is a separate check.
"""
from functools import cache
from fractions import Fraction
from itertools import combinations

# (level, 2^level*r mod 81, r mod 162, twice lower correction, upper correction)
EXPECTED = [(24, 25, 43, 1051318, 1049131),
            (24, 44, 53, 2491574, 524651),
            (25, 25, 143, 1051318, 1049131)]


@cache
def dates(a, b, v, r0, limit_gain=False):
    """Minimum and maximum corrections for each residue. r0=0: necessary test only."""
    mod = 3**a
    rows = {i: [] for i in range(mod) if i % 3}
    for tail in combinations(range(v+1, b), a-2):
        u = (0, v, *tail, b)
        if limit_gain and any(2**j < 3**i for i, j in enumerate(u[:-1])):
            continue
        p, c, m = 1, 0, 1
        for j in reversed(range(a)):
            q = 1 << (u[j+1]-u[j])
            p, c, m = p*q, c*q+m, 3*m
            # The current vertex is (p*r-c)/m.
            if p <= m or (r0 and (p-m)*r0 <= c):
                break
        else:
            assert p == 1 << b and m == mod
            rows[c % mod].append(c)
    return {i: sorted(row) for i, row in rows.items()}


def parameters(r, n):
    # For larger levels, keep every internal date and increase only the last gap.
    return (min(n, 27), 1) if r == 1 else (min(n, 26), 5)


def choose(n, r0, z, k):
    """z = 2^n r, known modulo 3^(k+1). Return corrections and any gap."""
    s = n+2*(k-3)
    w = z << (s-n)
    first = dates(k, s, 4, r0)[w % 3**k]
    second = dates(k+1, s+1, 6, r0)[2*w % 3**(k+1)]
    need = 0
    if k == 5 or (k == 4 and n > 23):
        prev = dates(k, s-1, 6, r0)[(w//2) % 3**k]
        need = 2*prev[0]
    c = next((x for x in first if x >= need), first[-1])
    d = second[0]
    assert 4*c <= (r0 << s) and 8*d <= (r0 << (s+1))
    return c, d, need


def grid_tests():
    # Depth one has a fixed total of four. At greater depths the following
    # inspects all powers of two in the possible interval, including ties.
    for n in (24, 25):
        scale = Fraction(2**(n+2), 81)
        assert Fraction(16, 3) < scale/3
        nearby = []
        for k in range(2, 6):
            s = 0
            while True:
                ratio = Fraction(2**s, 3**k)/scale
                if ratio >= Fraction(9, 8):
                    break
                if ratio > Fraction(2, 3):
                    nearby.append((k, s, ratio))
                s += 1
        assert nearby == [(3, n, Fraction(3, 4)), (4, n+2, 1)]
    scale = Fraction(2**27, 729)
    assert Fraction(16, 3) < scale/3
    below = []
    for k in range(2, 8):
        s = 0
        while Fraction(2**(s+1), 3**k) < scale:
            s += 1
        w = Fraction(2**s, 3**k)/scale
        below.append(w)
        if w > Fraction(2, 3):
            assert (k, s) in [(3, 22), (5, 25)]
    assert below == [Fraction(x, y) for x, y in
                     [(81, 128), (27, 32), (9, 16), (3, 4), (1, 2), (2, 3)]]
    print('depth 1 fixed; five- and seven-step grid exclusions OK')


def certificate():
    failures = []
    count = 0
    for r0, top in [(5, 26), (1, 27)]:
        for n in range(23, top+1):
            worst = []
            for k in range(4 if n == 23 else 3, 6):
                m = 3**(k+1)
                zs = [1 << n] if r0 == 1 and n < top else range(m)
                pairs = []
                for z in zs:
                    if z % 3 == 0:
                        continue
                    c, d, need = choose(n, r0, z, k)
                    count += 1
                    pairs.append((c, d))
                    if c < need:
                        assert (r0, k) == (5, 4) and n < top
                        r = (z * pow(2, -n, 81)) % 81
                        if r % 2 == 0:
                            r += 81
                        failures.append((n, z % 81, r, need, c))
                worst.append((k, max(x for x, _ in pairs), max(y for _, y in pairs)))
            print('r0, n, (k, max first, max second)', r0, n, *worst)
    # The extra ternary digit used in the second branch gives three copies.
    assert sorted(failures) == sorted(EXPECTED*3)
    print('admissible residue tests', count, 'failed overlaps', len(failures)//3)
    for n, z, r, lo, hi in EXPECTED:
        # Forget all but the necessary strict slope inequality at every date.
        b = dates(4, n+1, 6, 0)[2*z % 81]
        a = dates(4, n+2, 4, 0)[4*z % 81]
        assert 2*min(b) == lo and max(a) == hi
        assert (lo-hi) % 81 == 0 and (r << n) % 81 == z
        assert 1000*lo < (r << (n+2)) and r >= 43
        print('n, r mod 162, B candidates, A candidates, width',
              n, r, b, a, (lo-hi)//81)
    # The last gap is at least two, halving the crude geometric sum.
    assert 9*(64*43-(3**5-32)) > 8*64*43
    # Extra depth. The slope extrema suffice at the smallest level and r=5.
    for a, b, v, factor in [(6, 29, 4, 4), (7, 30, 6, 8)]:
        rows = dates(a, b, v, 5)
        worst = max(min(row) for row in rows.values())
        assert factor*worst <= 5 << b
        print('extra branch a, b, units, max correction', a, b, len(rows), worst)


def gaps(r):
    for n, _, residue, lo, hi in EXPECTED:
        if r % 162 == residue:
            t = r << (n+2)
            assert (t-lo) % 81 == (t-hi) % 81 == 0
            yield n, (t-lo)//81, (t-hi)//81


def follow(x, r, Y, k, s, v):
    assert Y < 2*x <= 2*Y and x % 2
    for j in range(k):
        assert r < x <= Y
        y = 3*x+1
        e = (y & -y).bit_length()-1
        assert j or e == v
        x = y >> e
        s -= e
    assert (x, s) == (r, 0)


def make(r, Y, k, s, c, d):
    x, rem = divmod((r << s)-c, 3**k)
    assert rem == 0
    y, rem = divmod((r << (s+1))-d, 3**(k+1))
    assert rem == 0
    if Y < 2*y and x <= Y:
        follow(x, r, Y, k, s, 4)
        follow(y, r, Y, k+1, s+1, 6)
        return x, y, k, s


SIX = [(6, 27), (4, 24), (5, 26), (6, 28), (4, 25)]


def six_rows(r):
    r0 = 1 if r == 1 else 5
    for k, s in SIX:
        c = dates(k, s, 4, r0)[(r << s) % 3**k][-1]
        d = dates(k+1, s+1, 6, r0)[(r << (s+1)) % 3**(k+1)][0]
        assert 4*c <= (r0 << s) and 8*d <= (r0 << (s+1))
        yield k, s, c, d


def six_certificate():
    # Check every unit including the residue of 1 in the general r >= 5 case.
    for reps in ([1], range(5, 4376, 2)):
        slack = []
        for r in reps:
            if r % 3 == 0:
                continue
            row = list(six_rows(r))
            slack.append((row[2][2]-2*row[1][3], row[3][2]-2*row[2][3]))
            assert min(slack[-1]) >= 0
        print('six: targets / min overlap numerators', len(slack), *map(min, zip(*slack)))
    # The only internal gain above 3/4 in the first branch forces these dates.
    assert sum(3**(5-i) << j for i, j in enumerate((0, 4, 5, 6, 7, 8))) == 3619
    for a, b, v, missing in [(3, 22, 4, [13, 26]), (6, 26, 6, [269, 647])]:
        rows = dates(a, b, v, 0)
        failed = [r for r in range(3**a) if r % 3 and not rows[(r << b) % 3**a]]
        assert failed == missing
        print('necessary slope filter: a, b, missing target classes', a, b, failed)
    assert (3**7-2**7) < 9*2**8
    assert 9*((269-9)*2**27-729) > 8*269*2**27
    for a, b, v, factor in [(8, 30, 4, 4), (9, 31, 6, 8)]:
        rows = dates(a, b, v, 5, True)
        worst = max(min(row) for row in rows.values())
        assert factor*worst <= 5 << b
        print('eight: a, b, units, max correction', a, b, len(rows), worst)


def pair(r, Y):
    assert r > 0 and r % 6 in (1, 5) and 729*Y >= r << 27
    if 81*Y < r << 25:
        for row in six_rows(r):
            result = make(r, Y, *row)
            if result:
                return result
        raise AssertionError((r, Y))
    for n, low, high in gaps(r):
        if low <= Y < high:
            s = n+5
            c = dates(6, 29, 4, 5)[(r << s) % 729][0]
            d = dates(7, 30, 6, 5)[(r << (s+1)) % 2187][0]
            result = make(r, Y, 6, s, c, d)
            assert result
            return result
    # W_4(level) <= Y < W_4(level+1). Include the next level's left endpoints.
    level = (81*Y//r).bit_length()-3
    for n in (level, level+1):
        base, r0 = parameters(r, n)
        for k in range(4 if n == 23 else 3, 6):
            c, d, _ = choose(base, r0, r << n, k)
            result = make(r, Y, k, n+2*(k-3), c, d)
            if result:
                return result
    raise AssertionError((r, Y))


def inverse_intervals(r, cap, depth=6):
    """All cap intervals through the given depth, without the date formula.

    For fixed clocks and branch, each legal start x gives [max(path),2*x).
    Merge these intervals, then intersect the two lists for matching clocks.
    """
    starts = {4: {}, 6: {}}
    stack = [(r, 0, 0, r)]
    while stack:
        z, k, s, peak = stack.pop()
        if k == depth+1 or z % 3 == 0:
            continue
        e = 1
        while z << e <= 3*cap+1:
            x, rem = divmod((z << e)-1, 3)
            if not rem and x > r:
                top = max(x, peak)
                stack.append((x, k+1, s+e, top))
                if e in starts and top < 2*x:
                    starts[e].setdefault((k+1, s+e), []).append((top, 2*x))
            e += 1

    def merge(rows):
        out = []
        for l, h in sorted(rows):
            if out and l <= out[-1][1]:
                out[-1] = out[-1][0], max(out[-1][1], h)
            else:
                out.append((l, h))
        return out

    for (k, s), left in starts[4].items():
        right = starts[6].get((k+1, s+1), [])
        for a, b in merge(left):
            for c, d in merge(right):
                if max(a, c) < min(b, d):
                    yield max(a, c), min(b, d), k


def crosscheck():
    trials = 0
    for r in range(1, 163*3, 2):
        if r % 3 == 0:
            continue
        for n in (23, 24, 25, 26, 27, 38, 89):
            for k in (3, 4, 5):
                top = (r << (n+2*(k-3)))//3**k
                for Y in (top-1, top, top+1):
                    if 81*Y >= r << 25:
                        pair(r, Y)
                        trials += 1
    print('forward checks at grid boundaries', trials)
    for r in (43, 53, 143, 205, 215, 305, 162755):
        tests = [(lo, hi) for _, lo, hi in gaps(r)]
        if r == 162755:
            tests = [(8519539726, 8519539727)]
        for lo, hi in tests:
            rows = list(inverse_intervals(r, hi))
            assert all(k >= 6 or b <= lo or a >= hi for a, b, k in rows)
            assert any(k == 6 and a <= lo and b >= hi for a, b, k in rows)
            if r != 162755:
                assert all(any(k <= 5 and a <= Y < b for a, b, k in rows)
                           for Y in (lo-1, hi))
                for Y in (lo-1, lo, hi-1, hi):
                    assert (pair(r, Y)[2] == 6) == (lo <= Y < hi)
            print('inverse check: depth 6 at r, inclusive Y range', r, lo, hi-1)
    trials = 0
    for r in range(1, 4376, 2):
        if r % 3 == 0:
            continue
        for k, s, c, d in six_rows(r):
            x = ((r << s)-c)//3**k
            hi = 2*(((r << (s+1))-d)//3**(k+1))
            for Y in (x-1, x, hi-1, hi, ((r << 27)+728)//729):
                if 729*Y >= r << 27:
                    assert pair(r, Y)[2] <= 6
                    trials += 1
    print('six: forward checks at interval boundaries', trials)
    for r in (269, 647, 1727, 2105):
        Y = ((r-9) << 27)//729
        last = (((256*r-2059) << 27)-1)//(256*729)
        c = dates(8, 30, 4, 5, True)[(r << 30) % 3**8][0]
        d = dates(9, 31, 6, 5, True)[(r << 31) % 3**9][0]
        witness = make(r, Y, 8, 30, c, d)
        assert witness and witness == make(r, last, 8, 30, c, d)
        rows = list(inverse_intervals(r, last, 8))
        assert all(k == 8 or b <= Y or a > last for a, b, k in rows)
        assert any(k == 8 and a <= Y <= last < b for a, b, k in rows)
        print('inverse check: depth 8 at r, inclusive Y range, starts',
              r, Y, last, *witness[:2])


def eight_step_interval():
    # The upper endpoint plus one is included in the search for both neighbours.
    lo, hi = 44021802, 49519044
    rows = list(inverse_intervals(269, hi+1, 8))
    assert all(k == 8 or b <= lo or a > hi for a, b, k in rows)
    assert any(k == 8 and a <= lo and hi < b for a, b, k in rows)
    def minimum(cap):
        return min(k for a, b, k in rows if a <= cap < b)
    assert (minimum(lo-1), minimum(hi+1)) == (7, 6)
    print('r=269 depth 8 inclusive', lo, hi, 'neighbouring depths 7 6')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    grid_tests()
    certificate()
    six_certificate()
    crosscheck()
    eight_step_interval()
    print('PASS')
