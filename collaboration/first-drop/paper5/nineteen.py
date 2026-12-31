"""A separate search result. This script is unnecessary for universal.py.

For the shortcut T on rationals with odd denominator, take all x in
(1/64377) Z whose full forward word is positive and whose trajectory
has entered a 19-step, 12-odd cycle by step 10000. No more than six such
x can agree modulo 1. This includes arbitrary entrance times up to that
bound, not just periodicity from the start. See paper4/recurrence.md for
the six-trajectory starting point.

Proof of finite search. Set d = 3**12 - 2**19 = 7153. Every periodic
state is -v/d, with v given by the affine constant of its parity word.
Enumerate all words and maximise the minimum numerator on a cycle.
All predecessors are negative because T preserves nonnegativity.
A candidate -X/D (D = 9*d) must reach a cycle minimum by H+18. At that
time h with weight a, X/D equals the magnitude there times 2**h/3**a
plus the positive-word correction. The first factor is at most one.
Each correction term is at most 1/3 by positivity. This proves the
numerator bound used below. Filter first by the 22 low numerator bits.
Adding 2**22 to X increments the positive numerator after 22 steps by
3**a. Check the surviving lifts to the deadline or earlier entry, then
one period for positivity. Each further period has positive drift.

Python 3.9+, no data files. Only this denominator family and deadline
are covered. No restriction on length-187 returns follows.
"""
from collections import Counter, defaultdict
from itertools import combinations


def check(ok, message):
    if not ok:
        raise ArithmeticError(message)


def numerator(positions):
    c = 0
    for i in positions:
        c = 3*c + (1 << i)
    return c


def step(v, d):
    # T(-v/d) = -step(v,d)/d.
    return (3*v-d)//2 if v % 2 else v//2


def cycles(d):
    fixed = set()
    peak = 0
    for positions in combinations(range(19), 12):
        v = numerator(positions)
        y, low, count = v, v, 0
        for _ in range(19):
            count += y % 2
            y = step(y, d)
            low = min(low, y)
        check(y == v and count == 12, "19-cycle")
        fixed.add(v)
        peak = max(peak, low)
    check(len(fixed) == 50388 and peak == 1568693, "cycle data")
    return fixed, peak


def survivors(d, depth, barrier):
    pool = [(0, 0, 0, 1)]
    for h in range(depth):
        nxt = []
        for x, y, a, p in pool:
            for b in (0, 1):
                z = y+b*p
                c = a+z%2
                if c >= barrier[h+1]:
                    nxt.append((x+(b << h), step(z, d), c, p*3 if z%2 else p))
        pool = nxt
    return pool


def enumerate_returns(H, extra):
    d = 3**12-(1 << 19)
    fixed, peak = cycles(d)
    scale = 3**extra
    D = d*scale
    fixed = {v*scale for v in fixed}
    # The correction up to any time <= H+18 is at most (H+18)/3.
    limit = ((3*peak + (H+18)*d)*scale)//3
    a, p, barrier = 0, 1, [0]
    for h in range(1, H+20):
        if p < 1 << h:
            a += 1
            p *= 3
        barrier.append(a)

    depth = 22
    pool = survivors(D, depth, barrier)
    print("depth, positive residues, numerator bound", depth, len(pool), limit)
    hits = defaultdict(list)

    def test(z, c):
        # If already on a 19-cycle, one more period decides positivity.
        for h in range(depth+1, H+20):
            c += z%2
            if c < barrier[h]:
                return False
            z = step(z, D)
            if z <= 0:
                return False
            if h == H:
                if z not in fixed:
                    return False
                return all_cycle(z, c, h)
            if h%128 == 0 and z in fixed:
                return all_cycle(z, c, h)
        raise ArithmeticError("deadline")

    def all_cycle(z, c, h):
        for r in range(h+1, h+20):
            c += z%2
            if c < barrier[r]:
                return False
            z = step(z, D)
        return True

    for x, y, a, p in pool:
        for X in range(x, limit+1, 1 << depth):
            if test(y+(X >> depth)*p, a):
                hits[X%D].append(X//D)
    hist = Counter(map(len, hits.values()))
    print("H, denominator, hits, multiplicities", H, D, sum(map(len, hits.values())), sorted(hist.items()))
    for u, offsets in sorted(hits.items()):
        if len(offsets) >= 6:
            print("residue and integer parts", u, sorted(offsets))
    return hits


if __name__ == "__main__":
    groups = enumerate_returns(10000, 2)
    check(Counter(map(len, groups.values())) == {1: 22703, 2: 7607, 3: 1668, 4: 254, 5: 38, 6: 4},
          "multiplicities")
    print("PASS. At most six positive starts per common fractional part.")
