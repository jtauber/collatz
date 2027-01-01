"""Finite indexing checks for short-votes.md. Run from the checkout root."""
from math import comb, isqrt


def step(x):
    y = 3*x + 1
    v = (y & -y).bit_length() - 1
    return y >> v, v


def trace(x, steps):
    seen = set()
    for i in range(steps + 1):
        if x in seen:
            return i
        seen.add(x)
        x, _ = step(x)
    return steps + 1


def index_check(m):
    t = 0
    while 4**(t+1) <= 3**(t+1) << (2*m):
        t += 1
    q = (m - 1 - isqrt(m*(m-1).bit_length()-1)) // 2
    n = t//2 - q
    count = wins = 0
    for start in range(1, 2**m + 1):
        x, ones = start, 0
        for _ in range(m):
            ones += x % 2
            x = (3*x+1)//2 if x%2 else x//2
        if ones != q:
            continue
        count += 1
        j = (x & -x).bit_length() - 1
        a, total = x >> j, 0
        for _ in range(n):
            a, v = step(a)
            total += v
        for _ in range(m, t):
            ones += x % 2
            x = (3*x+1)//2 if x%2 else x//2
        assert (2*ones > t) == (total < t-m-j)
        wins += 2*ones > t
    assert count == comb(m, q)
    return count, wins


def compressed(r):
    R, h = 3*r, 2**r
    k = 3*R
    simple = flagged = 0
    for x in range(2**(R-1)+1, 2**R, 2):
        late = trace(x, k) > k
        simple += late
        # Paths still above h when stopped are left unclassified.
        for _ in range(k):
            if x <= h:
                break
            x, _ = step(x)
        if x <= h and trace(x, k) > k:
            assert late
            flagged += 1
    return 2**(R-2), simple, flagged


if __name__ == '__main__':
    print("m slice wins")
    for m in range(12, 19):
        print(m, *index_check(m))
    print("r auxiliary_starts simple_through_9r reached_by_9r_and_simple_for_9r_more_from_entry")
    for r in range(3, 7):
        print(r, *compressed(r))
