"""Finite controls for visitors.md and clock.md. Run with python3 -B bounds.py."""
from collections import Counter
from math import log2, ceil, isqrt
from random import Random

from check import T, survives


def simple_path(x):
    seen = set()
    a = []
    while x not in seen:
        seen.add(x)
        a.append(x)
        x = T(x)
    return a, a.index(x)


def departure(u, H, r, distinct):
    future = []
    for _ in range(r):
        u = T(u)
        if u <= H:
            return False
        future.append(u)
    return not distinct or len(set(future)) == r


def small(m, r, distinct):
    H = 1 << m
    B = {u for u in range(1, H+1) if departure(u, H, r, distinct)}
    first = {}
    counts = Counter()
    overlaps = Counter()
    late = above = turns = dipped = fast = 0
    for x in range(1, H+1):
        a, loop = simple_path(x)
        # A trailing repeated site on the known 1,2 cycle cannot be a new hit.
        assert set(a[loop:]) == {1, 2}
        hits = [i for i, u in enumerate(a) if u in B]
        if not hits:
            assert max(a+[x])+1 <= ((H+1)*3**r)//(1 << r)
            assert all(i == 0 or any(v <= H for v in a[i:i+r])
                       for i in range(1, len(a)-r+1) if a[i-1] <= H)
            if len(a) > H:
                assert r*sum(y <= H for y in a[:H+1]) >= H+1
            continue
        i = hits[0]
        u = a[i]
        first[x] = u
        low = [j for j in range(i+1) if a[j] <= H]
        assert i <= r*(len(low)-1)
        if distinct:
            assert len(a) >= r
        if i <= H:
            counts[u] += 1
        else:
            late += 1
        for t in hits:
            v = a[t]
            if t <= H:
                overlaps[v] += 1
            if max(a[:t+1]) > H:
                above += 1
            if min(a[:t+1]) < H//4:
                dipped += 1
            if t <= (6528*m)//1000:
                fast += 1
            # Reconstruct the multiplicative identity underlying (19)
            # from an actual first downward crossing before every hit.
            for J in range(1, m):
                ell = next((h for h in range(t+1) if a[h] < 1<<J), None)
                if ell is None or a[ell] < 1 << (J-1):
                    continue
                segment = a[ell:t]
                odd = [w for w in segment if w & 1]
                E = len(segment)-len(odd)
                num = den = 1
                for w in odd:
                    num *= 3*w+1
                    den *= 3*w
                assert v*(1 << (t-ell))*den == a[ell]*3**(t-ell-E)*num
                assert (v+1)*(1 << (t-ell)) <= (a[ell]+1)*3**(t-ell)
                turns += 1
    assert max(counts.values(), default=0) <= max(overlaps.values(), default=0)
    if first:
        b = min(first)
        assert b % 2 == 1
        if 2*b <= H:
            y = T(b)
            assert y & 1 and y % 3 and first[y] == first[b]
    else:
        b = 0
    return (len(B), b, len(first), max(counts.values(), default=0),
            max(overlaps.values(), default=0), late, above, dipped, fast, turns)


def big(m, trials, rng):
    # s = 1. Check all the blocks used in the deterministic implication.
    H = 1 << m
    J = 400 + (12*m-1).bit_length()
    assert 2*J <= m
    valid = checked = segments = 0
    for _ in range(trials):
        x = 1+rng.randrange(H)
        z = x
        a = 0
        sumroot = 0
        if x < H >> J:
            continue
        while z >= 1 << J:
            j = z.bit_length()-1
            y = z
            q = 0
            low, time = z, 0
            good = True
            for k in range(1, j+1):
                q += y & 1
                y = T(y)
                checked += 1
                if (2*q-k)**2 > 4*j:
                    good = False
                if y < low:
                    low, time = y, k
                    if y < 1 << J:
                        break
            scaled = z*3**q
            assert scaled <= y << k < 2*scaled
            if not good:
                break
            segments += 1
            sumroot += isqrt(j)+1
            if low >= 1 << J:
                assert (low.bit_length()-1)*100 <= 91*j
            z, a = low, a+time
            assert a <= 12*m
        else:
            assert (1 << (J-1)) <= z < 1 << J
            # Use d > 0.2075, d < 0.208 and alpha < 1.585.
            assert 208*a >= 1000*(m-2*J)-22*1585*(isqrt(m)+1)
            assert sumroot <= 22*(isqrt(m)+1)
            valid += 1
    assert valid > 0
    return valid, segments, checked


if __name__ == "__main__":
    print("m r simple sites b union peak_first peak_any late overshoots "
          "dip_below_quarter by_6.528m identities")
    for m in range(3, 15):
        for r, distinct in [(m, False), (4*m, True), (2, True)]:
            # ceil(2**(m/25)) = 2 at all the small scales here.
            print(m, r, int(distinct), *small(m, r, distinct))
    print("m trials completed blocks prefix_tests")
    rng = Random(534536)
    for m in (1024, 2048, 4096):
        trials = 128
        print(m, trials, *big(m, trials, rng))
    d = 1-log2(3)/2
    beta = log2(3)-1
    print("1/d %.10f 1/beta %.10f total %.10f" % (1/d, 1/beta, 1/d+1/beta))
