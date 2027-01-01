"""Recompute the proposed bounds in returns-532.md. Standard Python, no floats.

The search for a weight and its verification use different formulae.
Run with python3 -B check_532.py. Assertions are required.
"""
from fractions import Fraction
from math import comb

SCALE = 10**16
D = 10
N = 3**D
B = 72


def floor_root(a, b, q):
    """Greatest r with b r^q <= a."""
    lo, hi = 0, 1
    while b * hi**q <= a:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if b * mid**q <= a:
            lo = mid
        else:
            hi = mid
    assert b * lo**q <= a < b * (lo + 1)**q
    return lo


def candidate(p, q, lower):
    """Find a positive integer vector. Its quality is tested from scratch.

    Visit the parents in reverse order of multiplication by 4, so the
    sum at the previous parent is a discounted update of the current
    sum. Use the worst of the three lifts of each weight index.
    """
    u = floor_root(SCALE**q, 4**p, q)
    m = 3*N
    rank = [(pow(4, i, 3*m)-1)//3 for i in range(m)]
    assert len(set(rank)) == m
    old = [10**12]*N
    choose = min if lower else max
    for _ in range(32):
        g = [old[(j-1)//3] if j % 3 == 1 else 0 for j in rank]
        t = 0
        # Warm up on the next period. No accuracy assumption is used.
        for value in reversed(g[:256]):
            t = (u * (t + value)) // SCALE
        new = [None]*N
        for i in range(m-1, -1, -1):
            k = rank[i] % N
            new[k] = t if new[k] is None else choose(new[k], t)
            t = (u * (t + g[i])) // SCALE
        high = max(new)
        old = [10**12 * v // high for v in new]
    return old


def verify(p, q, lower, h):
    """Use every residue y = 1 mod 3 modulo 3^(D+2) directly."""
    assert len(h) == N and min(h) > 0
    weight = [floor_root(SCALE**q * 3**p, 4**(b*p), q)
              for b in range(1, B+2)]
    # For b>B bound even the disallowed terms by a geometric series.
    u = floor_root(SCALE**q, 4**p, q) + 1
    assert 0 < u < SCALE
    tail = ((weight[B] + 1)*max(h)*SCALE + (SCALE-u)-1)//(SCALE-u)
    rows = {r: [(4**b, weight[b-1] + int(not lower))
                for b in range(1, B+1) if 4**b*r % 9 == 4]
            for r in (1, 4, 7)}
    extreme = None
    for i in range(3*N):
        y = 1 + 3*i
        right = SCALE*h[i % N]
        total = 0 if lower else tail
        for power, coeff in rows[y % 9]:
            # Child x = (power*y - 1)/3 has index (x-1)/3.
            a = power*y - 4
            assert a % 9 == 0
            total += coeff*h[(a//9) % N]
        if lower:
            assert total > right
            ratio = total*10**6 // right
        else:
            assert total < right
            ratio = (total*10**6 + right-1) // right
        if extreme is None or (ratio < extreme if lower else ratio > extreme):
            extreme, witness = ratio, y
    print(p, q, 'min_floor' if lower else 'max_ceil', extreme,
          'at representative', witness, 'min_h', min(h), 'max_h', max(h))


def first_return(v):
    x = 6*v-1
    r = 0
    while x != 1:
        x = 3*x+1
        x //= x & -x
        r += 1
        if x % 6 == 5:
            return (x+1)//6, r
    return 0, r


def small_checks():
    from collections import Counter
    from itertools import product
    counts = Counter(first_return(v) for v in range(1, 100001))
    by_depth = sorted((r, n) for (w, r), n in counts.items() if w == 1)
    assert by_depth == list(enumerate((3, 5, 5, 4, 1, 1), 1))
    print("depths at w=1 through V=100000", by_depth)
    words = 0
    for r in range(1, 6):
        for word in product((1, 2, 3), repeat=r):
            ok = []
            for w in range(1, 3**r+1):
                y = 6*w-1
                for i, b in enumerate(word):
                    a = 2*b - int(i == 0)
                    y, rem = divmod((y << a) - 1, 3)
                    if rem or y % 6 != (5 if i == r-1 else 1):
                        break
                else:
                    v = (y+1)//6
                    assert first_return(v) == (w, r)
                    mult = 4**sum(word)
                    assert (2*w-1)*mult <= 4*3**r*v
                    assert 12*3**r*v <= (6*w-1)*mult + 2*3**r
                    ok.append(w)
            assert len(ok) == 1
            words += 1
    print("words checked over a full period of targets", words)


def words_through(x):
    """Weighted and unweighted word counts by the sum of the letters."""
    ans = Fraction(0)
    count = 0
    r = 1
    while 4**r <= 2*x*3**r:
        # If sum(b_i) <= limit there are comb(limit, r) words.
        limit = (int(2*x*3**r).bit_length()-1)//2
        nr = comb(limit, r)
        ans += Fraction(nr, 3**r)
        count += nr
        r += 1
    return ans, count


def mean_checks():
    # Compare independent forward enumeration to both bounds in section 4.
    W = 4096
    for k in (0, 1, 2, 3, 4, 5, 6):
        x = 2**k
        observed = 0
        for v in range(1, 2*W*x+1):
            w, _ = first_return(v)
            observed += W < w <= 2*W and v <= x*w
        low, nl = words_through(x)
        high, nh = words_through(Fraction(2*W*x, 2*W-1))
        assert W*low-nl <= observed <= W*high+nh
        print("W", W, "x", x, "sum of return counts", observed)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O so all checks are enabled.")
    small_checks()
    print("rows per bound", 3*N, "weights", N, "cutoff", B, "ratio scale", 10**6)
    for num, lower in [(263, True), (273, False)]:
        verify(num, 1000, lower, candidate(num, 1000, lower))
    mean_checks()
    for k in (4, 8, 12, 16, 20):
        print('k', k, 'floor(10^6 U(2^k))', (10**6 * words_through(2**k)[0]) // 1)
