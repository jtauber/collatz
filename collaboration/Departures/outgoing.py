"""Checks for outgoing.md. Standard-library Python, run with python3 -B outgoing.py."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb, fsum, log


def chi(x):
    return int(x % 3 == 2) - int(x % 3 == 0)


def step(a):
    t = 3*a+1
    d = (t & -t).bit_length()-1
    return t >> d, d


def exact_lift(old, den):
    # rho'(2z) = 2 rho'(z) - 3 [z = 2 mod 3] rho((2z-1)/3).
    q = len(old)
    period = 2*q
    scale = (1 << period)-1
    new = [0]*(3*q)
    z = 1
    value = 0
    for _ in range(period):
        value *= 2
        if z % 3 == 2:
            value += 3*old[(2*z-1)//3 % q]
        z = 2*z % (3*q)
    assert z == 1
    first = value
    visited = set()
    for _ in range(period):
        assert z not in visited
        visited.add(z)
        new[z] = value
        value *= 2
        if z % 3 == 2:
            value -= 3*old[(2*z-1)//3 % q]*scale
        z = 2*z % (3*q)
    assert value == first and z == 1 and min(new) >= 0
    assert sum(new) == 3*q*den*scale
    for z, v in enumerate(old):
        assert sum(new[z::q]) == 3*v*scale
    return new, den*scale


def direct_lift(old):
    # Sum actual valuation probabilities by their full period,
    # including zero on the nonunits. Also acts on signed tables.
    q = len(old)
    p = 2*q
    out = []
    for z in range(3*q):
        total = 0
        for d in range(1, p+1):
            t = (z << d)-1
            if t % 3 == 0:
                total += 3*(1 << (p-d))*old[t//3 % q]
        out.append(Fraction(total, (1 << p)-1))
    return out


def words(n, total):
    for cuts in combinations(range(1, total), n-1):
        yield tuple(b-a for a, b in zip((0,)+cuts, cuts+(total,)))


def check_word_counts(tables):
    # Forward enumeration uses the a <= z*2^d/3^n bound. No inverse recursion.
    cap, last = 13, 31
    records = 0
    for n in range(1, 6):
        actual, expected = Counter(), Counter()
        for a in range(1, (last << cap)//(3**n)+1, 2):
            z, d = a, 0
            for _ in range(n):
                z, step_d = step(z)
                d += step_d
            if z <= last and d <= cap:
                actual[z, d, a % 3] += 1
        for d in range(n, cap+1):
            for word in words(n, d):
                for z in range(1, last+1, 2):
                    a = z
                    for letter in word:
                        t = (a << letter)-1
                        if t % 3:
                            break
                        a = t//3
                    else:
                        expected[z, d, a % 3] += 1
        assert actual == expected
        records += sum(actual.values())
        lo, hi = tables[n:n+2]
        tail = 1-sum(Fraction(comb(d-1, n-1), 1 << d) for d in range(n, cap+1))
        for z in range(1, last+1, 2):
            part = sum(Fraction(actual[z, d, 2]-actual[z, d, 0], 1 << d)
                       for d in range(n, cap+1))
            delta = hi[z % len(hi)]-lo[z % len(lo)]
            assert abs(delta - 3**n*part) <= 3**n*tail
    return records


def digamma(x):
    # Floating diagnostic for periodic sums, separate from the exact checks.
    r = 0.0
    while x < 12:
        r -= 1/x
        x += 1
    v = x**-2
    return (r + log(x) - 0.5/x
            - v*(1/12-v*(1/120-v*(1/252-v*(1/240-v/132)))))


def periodic_sums(rho):
    # Pair residue z with its odd progression of stride 2q.
    p = 2*len(rho)
    k, loss = [], []
    for a in range(1, p, 2):
        v = rho[a % len(rho)]
        d = digamma(a/p)
        k.append((1-v)*d)
        loss.append(v*(digamma((a+1/3)/p)-d))
    return fsum(k)/p, fsum(loss)/p


def float_lift(old):
    q = len(old)
    mod = 3*q
    # Inverse of doubling, sweeping backwards until boundary error < 2^-65.
    new = [0.0]*mod
    z = 1
    value = 0.
    for _ in range(2*q+72):
        z = (z + mod*(z % 2))//2
        value *= 0.5
        if z % 3 == 2:
            value += 1.5*old[(2*z-1)//3 % q]
        new[z] = value
    assert abs(fsum(new)/mod-1) < 1.e-12
    return new


def check_tables():
    nums, den = [1], 1
    tables = [[Fraction(1)]]
    signed = [Fraction(chi(z)) for z in range(3)]
    for n in range(8):
        nums, den = exact_lift(nums, den)
        row = [Fraction(x, den) for x in nums]
        prev = tables[-1]
        if n < 4:
            assert direct_lift(prev) == row
            assert signed == [v-prev[z % len(prev)] for z, v in enumerate(row)]
            if n < 3:
                signed = direct_lift(signed)
        tables.append(row)
    print("exact: normalisation and projections through n=8; direct signed and unsigned through n=4")
    print("exact: forward and inverse records for (40)", check_word_counts(tables))
    return tables


def diagnostics(tables):
    kappa = log(4/3)/2
    print("n argmax max_e signed_to_2^n K_n kappa_minus_loss")
    row = [1.]
    k, loss = periodic_sums(row)
    for n in range(12):
        nxt = float_lift(row)
        if n+1 < len(tables):
            assert max(abs(x-float(y)) for x, y in zip(nxt, tables[n+1])) < 1.e-12
        diff = [(nxt[z % len(nxt)]-row[z % len(row)])/z
                for z in range(1, 2*len(nxt), 2)]
        peak = max(diff)
        pos = 2*diff.index(peak)+1
        nk, nl = periodic_sums(nxt)
        assert abs(nk-k-(kappa-loss)) < 3.e-12
        print(n, pos, *(f"{v:.10f}" for v in
                       [peak, fsum(diff[:((1 << n)+1)//2]), k, kappa-loss]))
        row, k, loss = nxt, nk, nl
    print("floating boundary identity through n=11 within 3e-12")


if __name__ == "__main__":
    diagnostics(check_tables())
