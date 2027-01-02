"""Independent arithmetic checks for the proposed bound on Cheng's T_d."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import factorial

if not __debug__:
    raise RuntimeError("Enable assertions")

checks = Counter()


def v2(x):
    assert x
    return (x & -x).bit_length()-1


def v3(x):
    assert x
    if isinstance(x, Fraction):
        return v3(x.numerator)-v3(x.denominator)
    power = 0
    while x % 3 == 0:
        power += 1
        x //= 3
    return power


def rational(d):
    # Step one digit at a time, retaining reduced rational states.
    y = Fraction(1-9**d, 8*9**d)
    t = odd = 0
    result = []
    while odd < 2*d:
        assert y.denominator % 2 == 1
        digit = y.numerator % 2
        y = (3*y+1)/2 if digit else y/2
        t += 1
        if digit:
            odd += 1
            assert y > 0 and y.denominator == 3**(2*d-odd)
            result.append((t, int(y*9**d)))
    return result


def fast(d):
    power = 9**d
    y = (1-power)//8
    t = 0
    yield t, y
    for j in range(2*d):
        gap = 1+v2(y)
        assert 1 <= gap <= 5*d and abs(y) < 1 << (5*d)
        # Clear the denominator only once. Skip all even inputs.
        y = (3*(y >> (gap-1))+power)//2
        t += gap
        yield t, y


def trajectories():
    given = [(2, 1), (8, 1), (10, 4), (14, 4), (26, 1), (20, 10),
             (33, 3), (45, 3), (28, 7)]
    max_ratio = (Fraction(0), 0)
    for d in range(1, 401):
        tab = list(fast(d))
        T, P = tab[-1]
        assert P > 0 and P % 9**d == 0 and T <= 10*d*d
        max_ratio = max(max_ratio, (Fraction(T, d), d))
        if d <= len(given):
            assert (T, P//9**d) == given[d-1]
        if d in (12, 13):
            assert (T, P//9**d) == (60, 1)
        if d <= 80:
            assert tab[1:] == rational(d)
            checks["rational odd steps"] += len(tab)-1
            for j, (t, y) in enumerate(tab[:-1]):
                assert v3(y) == j
                left = y
                for h in range(1, min(8, 2*d-j)+1):
                    end, z = tab[j+h]
                    S = end-t
                    left += (3**(2*d-h)) << (S-1)
                    assert left % (1 << S) == 0
                    assert 3**h*left == z << S
                    checks["block identities"] += 1
        if d in (1, 2, 9, 12, 13, 50, 100, 200, 400):
            print("d", d, "T", T, "P bits", (P//9**d).bit_length())
    print("max T/d through 400", *max_ratio)


def determinant(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1)**i * row[0]*determinant([s[1:] for s in rows[:i]+rows[i+1:]])
               for i, row in enumerate(rows))


def minor_controls():
    # Deliberately dependent third column. The rational basis change
    # requires division by two when columns 0 and 1 are retained.
    rows = []
    for i, j in product(range(3), repeat=2):
        a, b = 1 << i, 1 << (j+1)
        z = b//2
        offset = 11*a+7*b+5*z
        y = -offset
        rows.append((a, b, z, y))
    for triple in combinations(rows, 3):
        for basis in combinations(range(3), 2):
            orig, after = [], []
            for a, b, z, y in triple:
                vals = (a, b, z)
                row = [vals[i] for i in basis]
                orig.append(row+[y])
                after.append(row+[y+11*a+7*b+(5+2**50)*z])
            if 0 in basis:
                assert determinant(orig) == determinant(after) == 0
                checks["dependent-column minors"] += 1
    # Algebraic controls for the induction constants and valuation sets.
    for r in range(2, 65):
        assert r*r+2*r+4**(r-1)*2**((r-1)**2) <= 2**(r*r)
        assert 1-factorial(r)//factorial(r-1)+r-1 == 0
    for r, L in [(2, 48), (3, 10), (4, 6)]:
        largest = 0
        for cs in product((-9, -1, 0, 1, 3), repeat=r):
            if not any(cs):
                continue
            c = [Fraction(x, 3**v3(next(y for y in cs if y))) for x in cs]
            vals = set()
            for exps in product(range(L+1), repeat=r):
                # Remove the common power of two, retaining one zero.
                if min(exps):
                    continue
                total = sum(x*2**e for x, e in zip(c, exps))
                if total:
                    vals.add(v3(total))
            largest = max(largest, len(vals))
            assert len(vals)**factorial(r) <= (2**(r*r))**factorial(r)*L**(factorial(r)-1)
            checks["coefficient lists"] += 1
        print("r", r, "L", L, "max valuation count on sample", largest)


if __name__ == "__main__":
    trajectories()
    minor_controls()
    print(dict(sorted(checks.items())))
