"""Cross-check the fourth triple by ordinary scalar residues and exact budgets.

Lean does not use this script or either 96-bit search. Run from any directory
with python3 -B collaboration/packed_audit.py.
"""
from fractions import Fraction
from pathlib import Path
import re

from frontier_audit import K, P, arc, capped, cost, gap, read_rows, step
from grouped import obstruction

HERE = Path(__file__).parent


def pair(B, H):
    # Every even shift is retained at full precision.
    for k in range(1, B+1):
        inv = pow(3, -k, 2**(H-k+2*B))
        for ell in range(1, 2*B+1):
            z = (inv*(1-2**ell)) % 2**(H-k+ell)
            assert z > 2**(B-k), (k, ell, z)


def check_table():
    text = (HERE / 'PackedTable.lean').read_text()
    params = re.findall(r'check (\d+) (\d+) (\d+) (\d+) (\d+) (\d+) = true', text)
    B, H, L, G, bound = 217, 235, 16, 55, 223
    assert [tuple(map(int, row)) for row in params] == [
        (B,H,L,G,bound,j) for j in range(G)]
    assert f'checkPair {B} {bound+1} = true' in text
    pair(B, bound+1)
    # This unpacks both nested loops, without a carry mask or an XOR.
    hit = obstruction(B, H, L, G, bound)
    assert hit is None, hit
    blocks = cells = 0
    for j in range(G):
        a,b = j*B//G+1, (j+1)*B//G
        p = H-b+L
        for m in range(1,bound-a+1):
            blocks += 1
            r = max(0,p-m-2)
            cells += p + r*(r+1)//2
    print(f'{blocks:,} grouped middle lengths, {cells:,} scalar comparisons passed.')


def budgets():
    rows,h = read_rows(False)
    rows.append((58642523,64838980,15))
    assert h[4]//306 == 351
    for b,k,c in [(48,60,81), (81,89,131), (131,152,217),
                  (79,89,129), (129,152,217), (217,234,351)]:
        assert 306*b+179*k-915 <= 306*c
    tail = lambda j: arc(max(0,j), h[4], rows[4:])
    a = lambda j: 535 + tail(j-12)
    assert (a(72),a(37)) == (6574739235,258974)
    bound = 2644+a(72)+2644+a(37)
    assert 77*2 <= 3*73 and bound < K
    charge = cost(4)+Fraction(73,1024)
    assert charge < gap(P,K,38)
    print(f'At 77 runs: {bound:,} < {K:,}, slack {K-bound:,}.')
    print(f'Scaled charge {float(charge):.12f} < {float(gap(P,K,38)):.12f}.')

    # Independently check the determinant steps at the conditional floor.
    n = 121
    g = lambda j: 475 + tail(j-9)
    e = lambda j: arc(j,h[2],rows[2:])
    k1 = step(630118245525664765,397560349370386783,6724555128221608268,
              4242721909926539673,71,cost(n))
    capped(n,110,k1,g)
    k2 = step(123139092617126647266,77692117359936589403,202780263237295321099,
              127940101513462006853,71,cost(11)+Fraction(110,256))
    capped(n,n,k2,g)
    capped(n,100,k2,e)
    k3 = step(325919355854421968365,205632218873398596256,12261796429850908150604,
              7736332199829210068325,71,Fraction(21,256)+Fraction(100,2**63))
    capped(n,n,k3,e)
    k4 = step(550543198726409845420360681,347354084702895683704606156,
              828567267217721441067369971,522767741723052913024237917,71,Fraction(n,2**63))
    assert (65**n-41**n)*(231+7+58*95) <= 24*2**94*41**(n-1)
    assert 2**173*n*(2**94)**58 < 2**5847
    assert h[10]//306 == 5847 and arc(n,h[10],rows[10:]) < k4
    print(f'At 121 runs under the reachability hypothesis: {g(n):,} < {k2:,}.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    budgets()
    check_table()
