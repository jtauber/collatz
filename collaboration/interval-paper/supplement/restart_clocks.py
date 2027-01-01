"""Exact upper enclosures for the observation times in Part IX, section 4."""
from fractions import Fraction as F


def ceiling(x, digits):
    scale = 10 ** digits
    n = -(-x * scale // 1)
    return f"{n // scale}.{n % scale:0{digits}d}"


def check(label, A, c, Q, targets):
    b, C = F(1), F(0)
    for i in range(1, len(targets)*3+1):
        d = (b-A)/(b+c)
        assert 2 <= d * 2**60 and d < F(1, 20)
        assert b*(1-d) == A+c*d
        # The failure at date j leaves depth at most (1-d)n + 2.
        # Charge both spare bits at rate C and allow a rounded clock.
        assert 2*C+1 < F(2**60, 10**12)
        j = F(4,3) - F(13,3*Q) - d/3
        assert j > 1
        C = j + (1-d)*C + F(1,10**12)
        b = A + c*d + F(1,10**9)
        assert 0 < C < 17 and b < 1
        if i % 3 == 0:
            assert b <= F(targets[i//3-1]) and C < 4*i//3
            print(label, i, ceiling(b, 12), ceiling(C, 4))


if __name__ == "__main__":
    print("depths restarts exponent_upper clock_upper")
    check("9/9", F(".93826"), F(".404"), 2048,
          [".94", ".93831", ".938262"])
    check("9/11", F(".93660"), F(".405"), 2048,
          [".93824", ".93665", ".936602"])
    check("16/25", F(".9334407"), F(".4894"), 2**18,
          [".93598", ".93355", ".933445", ".933441"])
