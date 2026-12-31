"""Exact checks for AncestorGain.md (7b). Run with python3 -B, no dependencies.

One calculation enumerates cylinders for all words with final gain > 1.
A second uses the first inverse step at each endpoint to count overlaps.
Boundary integrals include the infinite geometric tail of small multipliers.
All integrals printed below include the factor log(4).
"""

from collections import Counter
from fractions import Fraction as F


def cylinders(n):
    """Greatest squared gain for each endpoint modulo 3**n, via (4)."""
    modulus = 3**n
    best = [F(1)] * modulus

    def visit(k, total, offset):
        length = k + 1
        # Even with all remaining letters equal to one, a hit above 1
        # requires 2**(total + letter + n - length) < 3**n.
        for new_total in range(total + 1, modulus.bit_length() - (n - length)):
            new_offset = (offset + 3**k * pow(2, -new_total, modulus)) % modulus
            if 3**length > 2**new_total:
                step = 3**length
                squared = F(step**2, 4**new_total)
                for y in range(new_offset % step, modulus, step):
                    best[y] = max(best[y], squared)
            if length < n:
                visit(length, new_total, new_offset)

    if n:
        visit(0, 0, 0)
    return best


def boundary(squared):
    """log(4) times the boundary integral for a fixed previous M_n**2."""
    # For each l >= 2 the upper endpoint of the integral gives 4**l/9.
    total = F(0)
    power = 16
    while power < 9 * squared:
        total += F(3, power) * (F(power, 9) - 1)
        power *= 4
    return total + F(4, power) * (squared - 1)


def overlap(prev, curr):
    """Integrate the extra first-letter hits above 1 at each endpoint."""
    # All denominators are powers of four. Compare integer numerators
    # at a common scale. There is no rounding, even for discarded hits.
    unit = max(v.denominator for v in prev)
    values = [v.numerator * (unit // v.denominator) for v in prev]
    # Scale by the first 4**l too large to allow a hit above one.
    limit = 9 * max(values)
    powers = []
    power = 2
    while power**2 * unit < limit:
        powers.append(power)
        power *= 2
    scale = unit * power**2
    factors = [(p, 9 * (power // p)**2) for p in powers]
    loss = 0
    for y, expected in enumerate(curr):
        best = scale
        for p, factor in factors:
            ancestor, rem = divmod(p * y - 1, 3)
            if rem == 0:
                value = factor * values[ancestor % len(prev)]
                if value > scale:
                    # Each hit covers (1, value / scale] in the variable 4**t.
                    loss += value - scale
                    best = max(best, value)
        assert best * expected.denominator == expected.numerator * scale, y
        loss -= best - scale
    return F(loss, scale * len(curr))


def energy(table):
    return sum(v * k for v, k in Counter(table).items()) / len(table)


def check():
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks are enabled.")
    prev = cylinders(0)
    last = None
    unions = {8: [987, 159, 27], 11: [27440, 4913, 1015]}
    print("n   E(n+1)-E(n)    log(4) * boundary    log(4) * overlap")
    for n in range(12):
        curr = cylinders(n + 1)
        delta = energy(curr) - energy(prev)
        b = sum(k * boundary(m) for m, k in Counter(prev).items()) / len(prev)
        h = overlap(prev, curr)
        assert delta == F(5, 12) - b - h
        assert delta > 0 and (last is None or delta <= last)
        if n == 1:
            assert (b, h, delta) == (F(43, 576), 0, F(197, 576))
        if n + 1 in unions:
            assert [sum(m >= x*x for m in curr) for x in (2, 4, 8)] == unions[n + 1]
        print(n, delta, b, h, sep="   ")
        prev, last = curr, delta
    assert last == F(14971275719339087, 73040694872113152)
    # v log(4) = (4/3) atanh(11/43). Bound it below by three terms.
    x = F(11, 43)
    lower = F(4, 3) * (x + x**3 / 3 + x**5 / 5)
    assert last / lower < F(588, 1000)
    # 4/[9(1+3/sqrt(7))] > 208/1000 by squaring positive sides.
    assert 7 * (F(4, 9) / F(208, 1000) - 1)**2 > 9
    print("All checks passed, including all six unions and the rational bounds.")


if __name__ == "__main__":
    check()
