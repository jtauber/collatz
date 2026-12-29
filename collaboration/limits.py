"""Reproduce the relaxed two-run budgets and the false matches. No external packages."""
from fractions import Fraction

# Endpoints proved by Cycles.log_two_three_55.
SCALE = 10**55
LO2 = 6931471805599453094172321214581765680755001343602552541
LO3 = 10986122886681096913952452369225257046474905578227494517


def gap(p, q, e):
    """Strict upper enclosure on 2^e (p log 2 - q log 3)."""
    return Fraction((p * (LO2 + 1) - q * LO3) * 2**e, SCALE)


def budget(j, bits, pairs, initial=()):
    """Lowest possible budget if every remaining pair pays just ceil(h/306)."""
    assert len(initial) <= pairs <= j // 2
    h, total, last = 306 * bits, 0, 0
    for i in range(pairs):
        last = (h + 305) // 306
        charge = initial[i] if i < len(initial) else last
        assert last <= charge
        total += charge
        h += 179 * charge - 610
    for _ in range(j - 2 * pairs):
        charge = h // 306
        total += charge
        h += 179 * charge - 305
    return total, last


def relaxed_rows(n, bits, q):
    for pairs in range(n // 2 + 1):
        a, b = budget(n, bits, pairs)
        if a < q:
            return pairs, b, a
    return None


def false_match(B, k, j, ell, r, w):
    assert 0 < k <= B and 0 < r <= 2**(B-k)
    assert 306*j + 305 <= 306*B + 179*k
    assert 3**k * r + 2**ell == 1 + 2**j * w
    assert w % 2 == 1 and ell >= 1
    # In any group a <= k <= b the candidate z = 3^(k-a) r is within T.
    # Thus it defeats every H <= k+j, including the growth shortcut.
    for a in range(1, k+1):
        for b in range(k, B+1):
            z = 3**(k-a) * r
            assert z <= 3**(b-a) << (B-b)
            for H in range(B+1, k+j+1):
                assert 485*b > 306*(H-1-B)
                M = 2**(H-b)
                assert (3**a * z + 2**ell) % M == 1
    return k + j


def singleton_bound(B, full):
    """least P for which the singleton test certifies k+k' <= P"""
    for H in range(B+1, 2*B+2):
        for k in range(1, B+1):
            if 485*k <= 306*(H-1-B):
                continue
            D = H-k
            u = pow(3, -k, 2**(D+2*B))
            if any((u-(u << ell)) % 2**(D+(ell if full else 0)) <= 2**(B-k)
                   for ell in range(1, (2*B if full else D)+1)):
                break
        else:
            return H - 1
    raise AssertionError("no valid certificate")


def main():
    q21, q23, q43 = 6586818670, 137528045312, 205632218873398596256
    assert gap(10439860591, q21, 38) < 3
    assert gap(217976794617, q23, 40) < 1
    assert gap(325919355854421968365, q43, 71) < Fraction(1, 4)
    a, _ = budget(84, 43, 42)
    assert a == 17222719045 > q21
    print("38-bit, 84-run ideal budget", a)
    for n, bits, q in [(88, 47, q23), (129, 81, q43)]:
        print("n, first feasible ideal pair count, last input B, budget", n,
              relaxed_rows(n, bits, q))
    # Under the short modulus these witnesses constrain ANY row starting
    # at or above the indicated B, until H > k+j. Neither is a real pair.
    p1 = false_match(47, 12, 46, 28, 16286577937, 123)
    p2 = false_match(79, 30, 62, 35, 804948020617, 35937325)
    assert (47*306+179*p1-610+305)//306 == 79
    costs = [budget(91, 47, r, (p1, p2)[:r])[0] for r in range(46)]
    assert min(costs) == 138022366058 > q23
    print("40-bit, 91-run minimum after two false matches", min(costs))
    for B in (35, 47, 49, 76, 79, 81):
        print("B, short bound, full bound", B, singleton_bound(B, False), singleton_bound(B, True))


if __name__ == "__main__":
    main()
