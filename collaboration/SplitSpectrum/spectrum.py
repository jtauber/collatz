"""Finite checks for exact dimension and high late densities. Standard library."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import fsum, log2


def offset(w):
    # Direct sum, written over the common denominator.
    return sum(3**i << sum(w[i + 1 :]) for i in range(len(w)))


def entropy(c):
    total = sum(c.values())
    return log2(total) - fsum(x * log2(x) for x in c.values()) / total


def inputs(letters, weights, n):
    steps = list(zip(letters, weights))
    vals = Counter()
    pairs = Counter()
    sums = Counter()
    fine = Counter()
    for word in product(steps, repeat=n):
        w, m = zip(*word)
        wt = 1
        for v in m:
            wt *= v
        s = sum(w)
        num = offset(w)
        z = num * pow(2, -s, 3**n) % 3**n
        vals[z] += wt
        pairs[s, z] += wt
        sums[s] += wt
        fine[s, num % 3 ** ((max(letters) + 2) * n)] += wt
    assert len(fine) == len(letters) ** n
    assert sum(vals.values()) == sum(weights) ** n
    hw = n * entropy(Counter(dict(steps)))
    h = entropy(vals)
    hs = entropy(sums)
    joint = entropy(pairs)
    assert abs(entropy(fine) - hw) < 1e-10
    assert h - 1e-10 <= joint <= h + hs + 1e-10
    assert joint <= hw + 1e-10
    return h, F(sum(x * x for x in vals.values()), sum(vals.values()) ** 2)


def nonuniform():
    for letters, weights, N in [
        ((1, 2, 3), (4, 2, 1), 7),
        ((1, 2, 3, 4), (1, 1, 1, 1), 6),
        ((1, 3, 5, 8), (2, 3, 5, 3), 6),
    ]:
        inc = 0
        h = 0
        r = [F(1)]
        for n in range(1, N + 1):
            t, p = inputs(letters, weights, n)
            assert t - h >= inc - 1e-10
            inc = t - h
            h = t
            r.append(p)
            for a in range(1, n):
                assert r[n] <= r[a] * r[n - a]
        print(
            "letters", letters, "weights", weights, "n", N, "last increment %.8f" % inc
        )


def transfer(prob, base):
    n = len(prob) * 3
    P = 2 * len(prob)
    masses = [F(0)] * n
    for e in range(1, P + 1):
        wt = F(base - 1, base**e) / (1 - F(1, base**P))
        for y, v in enumerate(prob):
            masses[(1 + 3 * y) * pow(2, -e, n) % n] += wt * v
    assert sum(masses) == 1
    return masses


def tilt_tests():
    count = 0
    d = {base: [F(1)] for base in (2, 4, 8, 16)}
    for n in range(1, 5):
        d = {base: transfer(prob, base) for base, prob in d.items()}
        for z in range(3**n):
            if z % 3 == 0:
                continue
            t = 3**n * d[4][z]
            f = 3**n * d[2][z]
            assert t <= f * f
            for q in (3, 4):
                # sum A^q <= (sum A^2)^(q/2)
                total = F(3**q, 2**q - 1) ** n * d[2**q][z]
                assert total**2 <= t**q
                count += 1
        lam = F(27, 15)
        assert sum(t * t for t in d[4]) * 3**n >= lam**n
    print("full geometric cell inequalities", count)


def grouping():
    # Spacing and the integral bound, restricted to short words.
    tested = 0
    for n in range(1, 7):
        counts = Counter()
        offsets = {}
        right = F(0)
        for w in product(range(1, 5), repeat=n):
            s = sum(w)
            num = offset(w)
            cell = num * pow(2, -s, 3**n) % 3**n
            key = (cell, s)
            counts[key] += 1
            offsets.setdefault(key, []).append(num)
            a = F(3**n, 2**s)
            right += a**4 * (1 + F(num, 3**n)) ** 2
        left = F(0)
        for key, m in counts.items():
            nums = sorted(offsets[key])
            assert all(y - x >= 3**n for x, y in zip(nums, nums[1:]))
            left += F(3**n, 2 ** key[1]) ** 4 * m**3
            tested += 1
        assert left <= 3 * right
    print("fixed cell and total groups", tested)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    nonuniform()
    tilt_tests()
    grouping()
