"""Exact arithmetic for population.md. No logarithms or floating-point tests."""
from fractions import Fraction as F
from check import barrier, need, tied


def at_beta(steps, shift, right=False):
    # Height after j moves with i down moves is j-1+(1+shift-i)*gamma.
    # Only the first step can land on zero.
    v = [1]
    for j in range(1, steps+1):
        cap = shift + 1 + barrier(j-1) + int(right and j == 1)
        v = [a+b for a, b in zip([0]+v, v+[0])][:cap]
    return v


def compare():
    d, e = (at_beta(72, i)[-1] for i in [0, 1])
    need(1000*e > 2002*d, "lower")
    print("r72(beta)", e, "/", d, "> 2.002")
    lo, hi = F(389, 665), F(568, 971)
    need(3**665 > 2**1054 and 3**971 < 2**1539, "log bounds")

    def estimate(j, upper):
        a = at_beta(7, j, right=True)
        print("right-limit paths", j, a)
        large, small = (hi, lo) if upper else (lo, hi)
        total = 0
        for i, count in enumerate(a):
            b = 1+j-i
            z = 7+j-i + b*(large if b >= 0 else small)
            need(z > 0, "positive endpoint")
            total += count * z * small**(-i)
        return total

    u = hi*estimate(1, True)/estimate(0, False)
    need(u < F(149417, 100000), "upper")
    print("T^7 U(beta+) <", "1.49417 < 1.495")


def pascal(stop):
    row, k, bad, dates = [1], 0, [], 0
    for n in range(1, stop+1):
        if 3**k < 2**n:
            k += 1
        if n >= 5 and 2**(n+1) < 3**k and 3**(k+1) < 2**(n+3):
            dates += 1
            a, b = row[k], row[k-1]
            lower = 3**(k-2) < 2**(n-2)
            if lower and 1000*a <= 2002*b:
                bad.append(n)
            if not lower:
                need(1000*a < 1495*b, ("upper", n))
            if 67 <= n <= 75:
                print(n, "lower" if lower else "upper", a, "/", b)
        row = [a+b if j >= k else 0
               for j, (a, b) in enumerate(zip([0]+row, row+[0]))]
    need(bad == [10, 18, 29, 37, 48, 56, 67], "exceptions")
    need([n for n in range(68, 73) if tied(n)] == [70], "bridge")
    print(dates, "ties through", stop, "lower exceptions", bad)


if __name__ == "__main__":
    compare()
    pascal(1500)
