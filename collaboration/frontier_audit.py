"""Audit the final budget comparisons using exact integers and fractions.

The default mode reads the Lean parameters and checks the triple reductions,
height transitions, both reachability regimes and the exceptional-pair tests.
Use --rows as well to recompute the pair exclusions by binary substring search.
That independent search can take much longer than the Lean kernel on large rows.
"""
from fractions import Fraction as Q
from pathlib import Path
import argparse
import re

from audit import arc, check_row
from grouped import obstruction
from limits import LO2, LO3, SCALE

ROOT = Path(__file__).parent
P, K = 10439860591, 6586818670


def read_rows(full):
    text = (ROOT / 'SinglePair.lean').read_text().split('theorem deepRows', 1)[1].split(' := by', 1)[0]
    pairs = [tuple(map(int, t)) for t in re.findall(r'\((\d+),(\d+)\)', text)]
    assert len(pairs) == 29
    rows, heights = [], [306*49]
    for i, (H, G) in enumerate(pairs, 1):
        B = (heights[-1]+305)//306
        rows.append((B, H, G))
        file = 'Adaptive' if i <= 21 else 'LongRows' if i == 22 else f'Row{i}'
        assert f'row {B} {H} {G} = true' in (ROOT / (file+'.lean')).read_text()
        if full:
            check_row(B, H, G)
            print(f"row {i}: B={B:,} H={H:,} G={G}", flush=True)
        heights.append(heights[-1] + 179*(H-1) - 610)
    return rows, heights


def cost(r):
    assert r >= 0
    return Q(97*r + 49 + 16*(r % 2), 162) if r else Q(0)


def gap(A, B, e):
    return Q((A*LO2-B*(LO3+1))*2**e, SCALE)


def step(A, B, C, D, e, charge):
    assert A*D == B*C+1 and C*(LO2+1) < D*LO3
    assert charge < gap(A, B, e)
    return B+D


def capped(n, d, k, f):
    assert all(n*f(j) < j*k for j in range(1, d+1))


def main(full):
    rows, h = read_rows(full)
    assert h[3]//306 == 217 and h[2]//306 == 134 and h[10]//306 == 5847
    assert obstruction(131, 153, 9, 22, 145) is None
    for start, bound, end in [(48, 60, 81), (81, 89, 131), (131, 152, 217),
                              (79, 89, 129), (129, 152, 217)]:
        assert 306*start + 179*bound - 915 <= 306*end

    def tail(j, i, count):
        return arc(max(j, 0), h[i], rows[i:count])

    # The fourth multiple falls with just 27 rows.
    A = lambda j: 301+tail(j-9, 3, 27)
    B = lambda j: tail(j, 2, 27)
    assert 4*gap(P, K, 38) > cost(18)+Q(7, 1024)+Q(63, 2**96)
    capped(88, 70, 4*K, A)
    capped(88, 63, 4*K, B)
    print("Fourth multiple excluded with scaled charge", float(cost(18)+Q(7, 1024)+Q(63, 2**96)))
    # SinglePair checks one shape through 76, now using all 29 rows.
    F = lambda j: 301+tail(j-9, 3, 29)
    E = lambda j: tail(j, 2, 29)
    middle = lambda j: 89+tail(j-3, 2, 29)
    capped(76, 68, 2*K, F)
    assert 2*gap(P, K, 38) > cost(8)+Q(68, 1024)
    start = 72057431991
    capped(76, 74, start, F)
    capped(76, 63, start, E)
    k1 = step(114208327604, 72057431991, 103768467013, 65470613321, 38,
              cost(2)+Q(11, 1024)+Q(63, 2**96))
    capped(76, 76, k1, F)
    k2 = step(217976794617, 137528045312, 1193652440098, 753110839881, 38, Q(76, 1024))
    capped(76, 76, k2, middle)
    k3 = step(630118245525664765, 397560349370386783, 6724555128221608268,
              4242721909926539673, 38, Q(76, 2**43))
    capped(76, 76, k3, E)
    def final(e, n):
        return step(550543198726409845420360681, 347354084702895683704606156,
                    828567267217721441067369971, 522767741723052913024237917, e, Q(n, 2**(134-e)))
    top = final(38, 76)
    assert top < 2**90 and (65**76-41**76)*(231+7+58*90) <= 24*top*41**75

    # Last landing and two cuts at the 29-row depth.
    bound = 2644 + F(70) + 2644 + F(36)
    assert bound < K and cost(4)+Q(71, 1024) < gap(P, K, 38)
    assert 3*71 >= 2*75
    print(f"Two cuts at 75: {2644+F(70):,} + {2644+F(36):,} = {bound:,} < {K:,}")
    print("Scaled gap at 75:", float(cost(4)+Q(71, 1024)), "<", float(gap(P, K, 38)))
    assert 2644 + F(70) + 2644 + F(37) < K and 3*71 >= 2*76
    assert cost(4)+Q(71, 1024)+Q(1, 128) < gap(P, K, 38)
    assert K-F(70)-50-F(4) == 258856747
    assert 258856747*LO3 > 410278237*(LO2+1)
    print(f"76 runs would force an odd length of at least {K-F(70)-50-F(4):,}")

    # At the 71-bit floor, start from 79 bits and use the same fourth row.
    D = lambda j: 241+tail(j-6, 3, 29)
    k1 = step(630118245525664765, 397560349370386783, 6724555128221608268,
              4242721909926539673, 71, cost(119))
    capped(119, 109, k1, D)
    k2 = step(123139092617126647266, 77692117359936589403, 202780263237295321099,
              127940101513462006853, 71, cost(10)+Q(109, 256))
    capped(119, 119, k2, D)
    capped(119, 100, k2, E)
    k3 = step(325919355854421968365, 205632218873398596256, 12261796429850908150604,
              7736332199829210068325, 71, Q(19, 256)+Q(100, 2**63))
    capped(119, 119, k3, E)
    assert final(71, 119) == top
    assert (65**119-41**119)*(231+7+58*95) <= 24*2**94*41**118
    assert 2**173*119*(2**94)**58 < 2**5847
    assert tail(119, 10, 29) < top
    print(f"At 119 runs: {D(119):,} < {k2:,}")
    print(f"Second pass: {tail(119, 10, 29):,} < {top:,}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rows', action='store_true', help='also recompute every pair mask')
    main(parser.parse_args().rows)
