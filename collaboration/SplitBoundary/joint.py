"""Exact first losses by prefix cost in joint.md. Python 3.10+."""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import runpy

root = Path(__file__).resolve().parent
lib = runpy.run_path(str(root / 'halves.py'))
cost = [[0]]
old_counts = {}
checks = Counter()
ties = []
fibers = []
for row in (root / 'logtails_scan.txt').read_text().splitlines()[1:]:
    n, t, _, _, _, relaxed, k, _, first, *_ = map(int, row.split())
    if relaxed:
        old_counts[n, t, k] = first


def pack(values, size):
    buf = bytearray((size+7)//8)
    for i in values:
        buf[i//8] |= 1 << (i % 8)
    return int.from_bytes(buf, 'little')


def rotate(mask, offset, size):
    # A bit is set at i iff the input mask is set at (i+offset) mod size.
    offset %= size
    return (mask >> offset) | ((mask & ((1 << offset)-1)) << (size-offset))


@lru_cache(None)
def low(l, d, bound):
    M = 3**l
    return pack((r for r in range(M) if cost[l][(r << d) % M] < bound), M)


def offsets(m, x, limit, M):
    """Enumerate all words reaching x up to total limit, cheapest copy only."""
    c = cost[m][x]
    first = {}

    def visit(i, r, total):
        if i == 0:
            d = total-c
            assert d >= 0
            z = (r * pow(2, -d, M)) % M
            first[z] = min(first.get(z, d), d)
            return
        if not r % 3:
            return
        for e in range(3-r%3, limit-total-i+2, 2):
            a = ((r << e)-1)//3
            if total+e+cost[i-1][a % (3**(i-1))] <= limit:
                visit(i-1, a, total+e)
    visit(m, x, 0)
    return first


def cycle(M):
    r = 0
    values = []
    for _ in range(M):
        values.append(r)
        r = (4*r+1) % M
    assert r == 0 and len(set(values)) == M
    return values


def best_shift(avoid, orbit, target):
    """Max over all powers of T, counting matches for all shifts in parallel."""
    M = len(orbit)
    raw = avoid.to_bytes((M+7)//8, 'little')
    a = pack((i for i, r in enumerate(orbit) if raw[r//8] >> (r % 8) & 1), M)
    digits = []
    # Bit i of plane b counts the b-th binary digit for translation by -i.
    for j in target:
        carry = rotate(a, j, M)
        b = 0
        while carry and b < len(digits):
            digits[b], carry = digits[b] ^ carry, digits[b] & carry
            b += 1
        if carry:
            digits.append(carry)
    options = (1 << M)-1
    score = 0
    for plane in reversed(digits):
        common = plane & options
        score = 2*score+int(bool(common))
        if common:
            options = common
    assert score*M >= len(target)*avoid.bit_count()
    if M <= 243:
        assert score == max(sum((a >> ((j+i) % M)) & 1 for j in target)
                            for i in range(M))
        checks['direct_shift_max'] += 1
    return score


def run(n, j, t, k, do_max):
    m, l = n-j, n+j
    M = 3**l
    all_bits = (1 << M)-1
    _, b = lib['budget'](n)
    L = 2*t-b-k
    xs = [x for x,c in enumerate(cost[m]) if t-4*j <= c < 999]
    ys = [y for y,c in enumerate(cost[l]) if t+j <= c < 999]
    high = [pack(ys, M)]
    for _ in range(2):
        inv = pow(4, -1, M)
        ys = [(v-1)*inv % M for v in ys]
        high.append(pack(ys, M))
    orbit = cycle(M)
    target = [i for i, r in enumerate(orbit) if t+j <= cost[l][r] < 999]
    assert len(target) == len(ys)
    total = len(xs)*len(ys)
    survived = [0]*3
    losses = Counter()
    tie_low = tie_top = offsets_seen = capacity = 0
    best, worst_x, worst_best = 0, len(ys), len(ys)
    for x in xs:
        c = cost[m][x]
        base = lib['prefix'](x, m, cost) % M
        points = offsets(m, x, L-1-l, M)
        if c+l < L:
            assert points[base] == 0
        masks = [0]*max(0, L-c-l)
        for z, d in points.items():
            kill = rotate(low(l, d, L-c-d), z-base, M)
            if (z-base) % 3**(l-min(l-1, k//3-j)) == 0:
                assert not kill & high[0]
                checks['protected_residues'] += 1
            masks[d] |= kill
        avoid = all_bits
        for d, mask in enumerate(masks):
            losses[d] += (avoid & mask & high[0]).bit_count()
            avoid &= ~mask
        if n <= 6:
            # All lifts, independent of the order or number of joining words.
            deep = cost[2*n]
            stride = pow(2, c, M)
            assert avoid == pack(((base+stride*i) % M for i in range(M)
                                  if deep[x+3**m*i] >= L), M)
            checks['direct_lifts'] += M
        counts = [(avoid & bits).bit_count() for bits in high]
        for i, v in enumerate(counts):
            survived[i] += v
        worst_x = min(worst_x, counts[0])
        capacity += min(len(ys), avoid.bit_count())
        if n >= 9 and j == 0 and t == max(lib['rows'][n]):
            assert c+l < L
            # Remainder for the other minimum is r+(z-base).
            tied = [sum((avoid & rotate(h, z-base, M)).bit_count() for h in high)
                    for z, d in points.items() if not d]
            assert min(tied) <= sum(counts) <= max(tied)
            offsets_seen += len(tied)
            tie_low += min(tied)
            tie_top += max(tied)
        if n >= 10:
            raw = avoid.to_bytes((M+7)//8, 'little')
            first_i = next((i for i in range(M) if all(raw[w//8] >> (w % 8) & 1
                            for a0 in target for w in [orbit[(a0-i) % M]])), None)
            fibers.append((n,t,k,x,avoid.bit_count(),first_i if first_i is not None else '-'))
        if do_max:
            a = best_shift(avoid, orbit, target)
            assert max(counts) <= a <= len(target)
            if n >= 10:
                assert (a == len(ys)) == (first_i is not None)
            best += a
            worst_best = min(worst_best, a)
    assert total == survived[0]+sum(losses.values())
    if offsets_seen:
        ties.append((n,t,k,offsets_seen,3*total,tie_low,sum(survived),tie_top,capacity))
        if n == 9:
            row = next(s for s in (root / 'logtails_scan.txt').read_text().splitlines()
                       if s.startswith('9 22 ') and s.split()[5:7] == ['1',str(k)])
            assert (tie_low,tie_top) == (int(row.split()[7]),int(row.split()[-1]))
    if j == 0 and n <= 9:
        assert sum(survived) == old_counts[n,t,k]
        checks['previous_totals'] += 1
    checks['tables'] += 1
    hist = ','.join(str(losses[i]) for i in range(max(losses, default=-1)+1))
    print(n,j,t,k,len(xs),len(ys),total,survived[0],worst_x,
          best if do_max else '-',worst_best if do_max else '-',hist or '-')


if __name__ == '__main__':
    for i, old, new in lib['levels'](12):
        if i == 1:
            cost.append(old)
        cost.append(new)
    for i in range(1,13):
        assert Counter(v for v in cost[i] if v < 999) == lib['rows'][i]
    print('n j t K nx ny pairs survive min_x best_shift_sum min_best first_losses_from_d0')
    for n in range(2,10):
        first, _ = lib['budget'](n)
        last = max(lib['rows'][n])
        for j in range(1+int(n <= 7)):
            for t in range(first,last+1):
                for k in ([3,4,5] if j else [2,3,4,5]):
                    run(n, j, t, k, n+j <= 6 or (j == 0 and t == last))
    for n in range(10,13):
        for k in range(4,9):
            run(n, 0, max(lib['rows'][n]), k, True)
    print('n t K minimum_offsets triples least3 first3 best3 injection_out_of_pairs')
    for details in ties:
        print(*details)
    print('n t K x surviving_lifts first_shift_retaining_all')
    for details in fibers:
        print(*details)
    print(sorted(checks.items()))
