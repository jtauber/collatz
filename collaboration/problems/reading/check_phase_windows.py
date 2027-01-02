"""Finite integer and rational checks of the moving-bin inequalities, Q1."""
from bisect import bisect_right
from fractions import Fraction
from math import gcd


def segment(y, h):
    out = []
    for _ in range(h):
        out.append(y)
        y = (3*y + 1)//2 if y % 2 else y//2
    return out


def check(p, q, k):
    assert gcd(p, q) == 1 and 3**(p*q-1) <= 2**(q*q) <= 3**(p*q+1)
    # Half-open phase bins follow from floor(log_3(y**k)) modulo k.
    powers = [1]
    def phase(y):
        z = y**k
        while powers[-1] <= z:
            powers.append(3*powers[-1])
        return (bisect_right(powers, z)-1) % k

    for j in range(10):
        assert phase(3**j) == 0
        if j >= k:
            assert phase(3**j - 1) == k-1

    counts = [0]*4
    for start in [1, 3, 7, 27, 97, 871, 6171, 77031, 837799, 2**(4*q)-1, 2**(4*q)]:
        path = segment(start, 4*q)
        for offset in (0, 1, q//2, q):
            for blocks in (1, 2, 3):
                xs = path[offset:offset+blocks*q]
                labels = [phase(y) for y in xs]
                # Integer cross-multiplication would work too. Count only odd drift.
                loss = sum((Fraction(1, max(k, y)) for y in xs if y % 2), Fraction())
                bound = Fraction(len(xs), k) - 4*blocks - 2*q*loss
                counts[0] += 1
                counts[1] += len(set(xs)) == len(xs)
                for H in (k, 2*q, q*q, 3**q):
                    for i in range(k):
                        low = sum(y <= H and j == i for y, j in zip(xs, labels))
                        high = sum(y > H and j == i for y, j in zip(xs, labels))
                        assert high >= bound - low
                        counts[2] += 1
                        counts[3] += bound > low
    print(f"{p}/{q} K={k} windows={counts[0]} simple={counts[1]} "
          f"inequalities={counts[2]} positive_bounds={counts[3]}")


if __name__ == "__main__":
    for triple in [(12, 19, 3), (41, 65, 4), (53, 84, 5)]:
        check(*triple)
