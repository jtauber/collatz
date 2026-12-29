"""Recompute the mixed run-bound inequalities and the two-cut test.

Run audit.py too for the original 63 rows. This checks both added rows via
binary substrings. The triple bounds are inputs, proved in TripleMax.lean.
"""
from pathlib import Path
import re

from audit import arc, check_row
from limits import LO2, LO3, SCALE

HERE = Path(__file__).parent
ORIGINAL = (HERE / "Adaptive.lean").read_text()
EXTRA = (HERE / "LongRows.lean").read_text()
MIXED = (HERE / "Mixed.lean").read_text()


def charge(r):
    assert r >= 0
    return 97*r + 49 + 16*(r % 2) if r else 0


def rows_for(e):
    section = ORIGINAL.split(f"private theorem r{e}_1 :", 1)[1].split("#print axioms", 1)[0]
    rows = [tuple(map(int, row)) for row in re.findall(r'row (\d+) (\d+) (\d+) = true', section)]
    assert len(rows) == 21
    h = 306*rows[0][0] + sum(179*(H-1)-610 for _, H, _ in rows)
    for row in re.findall(fr'more{e}_\d+ : row (\d+) (\d+) (\d+) = true', EXTRA):
        b, H, G = map(int, row)
        assert b == (h+305)//306
        check_row(b, H, G)
        h += 179*(H-1)-610
        rows.append((b, H, G))
    return rows


def envelope(b, triples, rows):
    h = 306*rows[0][0]
    for _, H, _ in rows[:len(triples)]:
        h += 179*(H-1)-610
    start = b
    for i, P in enumerate(triples):
        assert (start, P) in ((35, 43), (48, 60), (81, 89))
        target = 81*306 if i+1 < len(triples) else h
        assert start*306 + 179*P - 915 <= target
        start = target//306

    def cap(j):
        return sum(triples) + arc(max(0, j-3*len(triples)), h, rows[len(triples):])
    return cap


def verify(e, b, triples):
    rows = rows_for(e)
    normal = envelope(b, triples, rows)
    s = MIXED.split(f"_at_{e} ", 1)[1].split("#print axioms", 1)[0]
    n, a, z, top = map(int, re.search(r'\(n:=(\d+)\) (\d+) (\d+) (\d+) hN', s).groups())
    steps = re.findall(r'hn k(\d+) (env|\(restart table\))\s+(\d+) (\d+) (\d+) (\d+) (\d+)', s)
    assert len(steps) == (4 if e == 71 else 5)
    K = 1
    N = 2**e
    for i, (prev, kind, *params) in enumerate(steps):
        d, A, B, C, D = map(int, params)
        assert int(prev) == i and A*D == B*C+1 and C*(LO2+1) < D*LO3
        if kind == "env":
            U, cap = 2**b, normal
            mult, cost = 162, charge(n-d)
        else:
            assert d == n
            h = 306*rows[0][0]+179*(rows[0][1]-1)-610
            U, cap = 2**(h//306), lambda j: arc(j, h, rows[1:])
            mult, cost = 4, 0
        assert all(n*cap(j) < j*K for j in range(1, d+1))
        assert (d*mult*N+U*cost)*SCALE < (A*LO2-B*(LO3+1))*U*mult*N
        K = B+D
    assert K == top and 2*n <= N and n <= 2**a and K < 2**z
    assert (65**n-41**n)*(231+a+58*z) <= 24*K*41**(n-1)
    print(f"2^{e}: {len(steps)} comparisons, minimum {n+1} runs")
    if e == 38:
        A, B = 10439860591, 6586818670
        assert 3*66 >= 2*88 and normal(66) + normal(44) < 5*B
        assert (66*162*N + 2**b*charge(22))*SCALE < 5*(A*LO2-B*(LO3+1))*2**b*162*N
        print(f"Two cuts: {normal(66):,} + {normal(44):,} < {5*B:,}")
        print(f"Average test fails: 88 * {normal(66):,} >= 66 * {5*B:,}")
        assert 88*normal(66) >= 66*5*B
        for r in range(1, 5):
            d = max(j for j in range(59, 89) if normal(j)+normal(44) < r*B)
            print(f"x={r}: {d} consecutive high starts if m >= {d}, at most {88-d} outside")

        tiered(normal, cap)


def tiered(normal, restarted):
    # The next determinant step after q21 has gap just over 1.5 / N.
    n, N = 69, 2**38
    p, q = 10439860591, 6586818670
    C, D = 103768467013, 65470613321
    A, B = p+C, q+D
    assert A*D == B*C+1 and C*(LO2+1) < D*LO3
    assert all(n*normal(j) < j*B for j in range(1, 68))
    assert all(n*restarted(j) < j*B for j in range(1, 64))
    from fractions import Fraction
    lo = Fraction((A*LO2-B*(LO3+1))*N, SCALE)
    hi = Fraction((A*(LO2+1)-B*LO3)*N, SCALE)
    two = Fraction(charge(2), 162)
    bound = two + Fraction(4, 2**10) + Fraction(63, 2**44)
    assert bound < lo < hi < two + Fraction(67, 2**10)
    print(f"Mediant: {float(bound):.10f} < {float(lo):.10f} < {float(two+Fraction(67, 2**10)):.10f}")
    K = B+D
    for A, B, C, D, cap, bits in [
        (217976794617, 137528045312, 1193652440098, 753110839881, normal, 48),
        (630118245525664765, 397560349370386783, 6724555128221608268,
         4242721909926539673, restarted, 82),
    ]:
        assert A*D == B*C+1 and C*(LO2+1) < D*LO3
        assert all(n*cap(j) < j*K for j in range(1, n+1))
        assert n*SCALE < (A*LO2-B*(LO3+1))*2**bits
        K = B+D
    assert K == 4640282259296926456 < 2**63
    assert (65**n-41**n)*(231+7+58*63) <= 24*K*41**(n-1)
    assert all(n*normal(j) < j*2*q for j in range(1, 65))
    assert Fraction(64, 2**10)+Fraction(charge(5), 162) < Fraction(2*(p*LO2-q*(LO3+1))*N, SCALE)
    print(f"Only possible pair through {n} runs: ({p:,}, {q:,})")


if __name__ == "__main__":
    verify(28, 35, [43])
    verify(38, 48, [60, 89])
    verify(71, 81, [89])
