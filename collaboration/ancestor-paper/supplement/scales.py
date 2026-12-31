"""Finite checks for §8. Python 3.10+, standard library only."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, zip_longest
from math import comb
from pathlib import Path
from runpy import run_path


# Load the sibling file even when Python runs in isolated mode.
exits = run_path(str(Path(__file__).with_name("exits.py")))
depth, forward, best_at = (exits[name] for name in ("depth", "forward", "best_at"))


def beta(k):
    """Probability that the kth fair success has arrived by floor(k log_2 3)."""
    bits = (3**k).bit_length()-1
    return Q(sum(comb(bits, j) for j in range(k, bits+1)), 2**bits)


@lru_cache(None)
def words(n):
    """Enumerate all words of final gain > 1, including low intermediate gains."""
    out = []
    for k in range(1, n+1):
        p = 3**k
        row = Q(0)
        for times in combinations(range(1, p.bit_length()), k):
            gains = [Q(3**i, 1 << s) for i, s in enumerate(times, 1)]
            b, barriers = Q(0), []
            for g in gains:
                b += g/3
                barriers.append((g, b))
            residue = b.numerator*pow(b.denominator, -1, p) % p
            if residue % 2 == 0:
                residue += p
            row += gains[-1]/p
            out.append((p, residue, gains[-1], tuple(barriers)))
        assert row == beta(k)
    return out


def layers(Y, t):
    """Count newly included points and integrate the new Haar intervals at level t."""
    digital, haar = 0, Q(0)
    old, covered = [], set()
    for p, r, g, barriers in words(depth(Y)):
        if t >= g:
            continue
        lo_int = lo_real = Q(1)
        for d, a, end_int, end_real in old:
            if (r-a) % (2*d) == 0:
                lo_int = max(lo_int, end_int)
                lo_real = max(lo_real, end_real)
        hi_int = min(f+b/Y for f, b in barriers)
        hi_real = min(f for f, _ in barriers)
        if t:
            hi_int = min(hi_int, g/t)
            hi_real = min(hi_real, g/t)
        old.append((p, r, hi_int, hi_real))

        # Reconstruct the union on the lattice directly. In particular a
        # strict earlier cutoff can leave a single point for this word.
        points = {y for y in range(r, (3*Y+1)//2+1, 2*p)
                  if Y < y <= Y*hi_int and y*t < Y*g}
        fresh = points - covered
        covered.update(points)
        assert all(lo_int*Y <= y <= hi_int*Y for y in fresh)
        mass = max(Q(0), hi_real-lo_real)/(2*p)
        assert abs(Q(len(fresh), Y)-mass) <= Q(1, Y)+Q(1, Y*(1 << len(barriers)))
        digital += len(fresh)
        haar += mass
    return digital, haar


@lru_cache(None)
def bands(n):
    """Alternative Haar calculation by removing the first inverse letter."""
    cuts = {Q(1), Q(3, 2)}
    for j in range(1, n+1):
        v = 3**j
        u = Q(v, 1 << (v.bit_length()-1))
        if u < Q(3, 2):
            cuts.add(u)
    cuts = sorted(cuts)
    return [(lo, hi, Counter(best_at(n, hi))) for lo, hi in zip(cuts, cuts[1:])]


def continuous(n, t):
    total = Q(0)
    for lo, hi, freq in bands(n):
        for g, count in freq.items():
            if g:
                end = min(hi, g/t) if t else hi
                total += count*max(Q(0), end-lo)
    return total/(2*3**n)


def check_layers():
    caps = [*range(3, 101), 242, 243, 244, 728, 729, 730]
    cases = 0
    for Y in caps:
        n = depth(Y)
        short = scores(forward(Y)[1])
        levels = {Q(0), Q(1), Q(3, 2), Q(2), Q(9, 4), Q(10)}
        levels.update(Y*w for w in short.values())
        for t in sorted(levels):
            count, prob = layers(Y, t)
            assert count == sum(Y*w > t for w in short.values())
            assert prob == continuous(n, t)
            cases += 1
    print("Short lists and Haar profiles:", len(caps), "caps,", cases, "levels")


def scores(table):
    return {y: g/y for y, g in table.items()}


def split(xs, m):
    return [x/m for x in xs for _ in range(m)]


def distance(xs, ys):
    pairs = zip_longest(sorted(xs, reverse=True), sorted(ys, reverse=True),
                        fillvalue=Q(0))
    return sum((abs(x-y) for x, y in pairs), Q(0))


def by_levels(xs, ys, m):
    """Integral in (25), using multiplicities instead of sorted lists."""
    changes = Counter(xs)
    for y in ys:
        changes[y/m] -= m
    balance, total = 0, Q(0)
    levels = sorted(changes, reverse=True)
    for t, u in zip(levels, levels[1:]+[Q(0)]):
        balance += changes[t]
        total += abs(balance)*(t-u)
    return total


@lru_cache(32)
def tables(Y):
    full, short, eligible, _ = forward(Y)
    E, a, d = (scores(t) for t in (full, short, eligible))
    overlap = sum((min(a[y], d[y]) for y in a.keys() & d.keys()), Q(0))
    assert sum(E.values()) == sum(a.values()) + sum(d.values()) - overlap
    n = depth(Y)
    r = Q(2, Y)*sum(3**k*beta(k) for k in range(1, n+1)) + beta(n)/4
    return tuple(E.values()), tuple(a.values()), tuple(d.values()), overlap, r


def compare(Y, m):
    E, a, d, overlap, r = tables(Y)
    F, b, e, overlap2, s = tables(m*Y)
    delta = distance(F, split(E, m))
    assert delta == by_levels(F, E, m)
    bulk = distance(b, split(a, m))
    seeds = distance(e, split(d, m))
    assert bulk <= r+s
    assert abs(delta-seeds) <= overlap+overlap2+bulk
    assert abs(delta-seeds) <= overlap+overlap2+r+s
    common = sum(min(x, Q(1, m)) for x in e)
    assert 0 <= sum(d)+sum(e)-seeds <= 2*common
    assert abs(delta-sum(d)-sum(e)) <= overlap+overlap2+r+s+2*common
    return delta


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_layers()
    assert tables(11)[0] == (Q(9, 68),)
    assert sorted(tables(22)[0], reverse=True) == [Q(3, 46), Q(3, 58)]
    assert compare(11, 2) == Q(699, 45356)
    print("Delta_2(11) =", compare(11, 2))
    pairs = {(Y, m) for Y in range(3, 161) for m in (2, 3, 7)}
    pairs.update((Y, Y) for Y in [*range(3, 33), 40, 64, 81, 100, 128])
    for Y, m in sorted(pairs):
        compare(Y, m)
    print("Two-cap comparisons:", len(pairs), "including",
          sum(Y == m for Y, m in pairs), "with caps Y and Y^2")
    print("PASS")


if __name__ == "__main__":
    main()
