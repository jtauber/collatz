"""Reproduce the two extremal landings using Python integers alone."""
from decimal import Decimal as D, localcontext

LIMIT = 10439860591
BOUND = 2**48
W = 1_000_003  # different chunk boundaries from SharpMasks.lean


def candidates(exponent, bits):
    modulus = 3**exponent
    assert (BOUND << bits) < modulus and bits in (31, 32)
    for begin in range(0, LIMIT, W):
        count = min(W, LIMIT - begin)
        x = pow(2, -(begin + count - 1), modulus)
        word = (x << (bits + count - 1)) // modulus
        # The j-th bit survives exactly when bits j .. j+bits-1 are all ones.
        for shift in (1, 2, 4, 8, bits - 16):
            word &= word >> shift
        while word:
            d = begin + (word & -word).bit_length() - 1
            assert begin <= d < begin + count
            t = (-pow(2, -d, modulus)) % modulus
            if t % 2 and t < BOUND:
                assert (pow(2, d, modulus)*t + 1) % modulus == 0
                yield d, t
            word &= word - 1


def steps(n):
    for i in range(1000):
        if n == 1:
            return i
        n = (3*n+1)//2 if n % 2 else n//2
    raise AssertionError("trajectory failed the witness check")


def comparison():
    # Formula of rStation paper 206, Lemma 4.2, at our parameters.
    # This decimal evaluation is illustrative and is not used in Lean.
    with localcontext() as ctx:
        ctx.prec = 48
        a, c = 48*D(2).ln(), D(3).ln()
        b = max((D(LIMIT)/a + 1/c).ln() + c.ln() + D("0.4"), 10*c)
        print(f"Analytic comparison at 48 bits: {72*a*b**2/c**3:.6f}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    comparison()
    assert not list(candidates(51, 32))
    extrema = [(d,t,steps(t)) for d,t in candidates(50, 31)]
    assert extrema == [(3070318014, 94113436663961, 197),
                       (8448114174, 84925476297089, 297)]
    print("Maximum 50. All (even length, landing, steps to 1):", extrema)
