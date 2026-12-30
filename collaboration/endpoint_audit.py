"""Independent arithmetic for the endpoint argument and its three routes.

The Lean proofs check the full three- and four-run certificates. Here
we check their coverage in the source files and recompute the budgets.
No external cap, FiveCut or 71-bit reachability is discharged by this test.
"""

from fractions import Fraction as Q
import re
from joint_audit import (ROOT, CAPS, P, K, K1, K2, K3, K4, gap, cost,
                         tail_table, prefix, capped, read_rows)


def coverage():
    tests = []
    for p in ROOT.glob('Quad77Part*.lean'):
        tests.extend(map(int, re.findall(r'groupQuadRect 77 98 15 26 87 (\d+) = true', p.read_text())))
    assert sorted(tests) == list(range(26))
    source = (ROOT / 'Quad43Checks.lean').read_text()
    assert 'groupQuadRect 43 60 14 43 53' in source
    assert list(map(int, re.findall(r': test (\d+) = true', source))) == list(range(43))
    tests = []
    for p in (ROOT / 'Exact74').glob('R*.lean'):
        tests.extend(map(int, re.findall(r'groupQuadRect 74 90 20 74 87 (\d+) = true', p.read_text())))
    assert sorted(tests) == list(range(74))
    tests = []
    for p in (ROOT / 'Triple1444').glob('T*.lean'):
        tests.extend(map(int, re.findall(r'groupTop 1444 1482 21 145 1473 (\d+) = true',p.read_text())))
    assert sorted(tests) == list(range(145))
    print('Four-run group counts 26 and 43. Three-run group count 145.')
    tests = []
    for p in ROOT.glob('Dual74Part*.lean'):
        tests.extend(map(int, re.findall(r'groupQuadRect 74 94 15 37 87 (\d+) = true', p.read_text())))
    assert sorted(tests) == list(range(37))
    # Each second run is positive. The third is at least one, and
    # the first is at least 5*i+1 in group i. Their sum is at most 147.
    cases = [[] for _ in range(25)]
    for p in (ROOT / 'Dual125').glob('Q*.lean'):
        for i in re.findall(r'groupQuadRect 125 154 14 25 147 (\d+) = true', p.read_text()):
            cases[int(i)].extend(range(1,146-5*int(i)))
        for row in re.findall(r'groupQuadSlice 125 154 14 25 147 (\d+) (\d+) (\d+) = true', p.read_text()):
            i, start, size = map(int,row)
            cases[i].extend(range(start,start+size))
    for i, group in enumerate(cases):
        assert sorted(group) == list(range(1,146-5*i)), i
    print('Dual route covers 37 and 25 groups,', sum(map(len,cases)), 'second-run lengths across the latter.')


def endpoint(n,z,g):
    f = lambda j: 47 + z(max(0,j-3))
    low = lambda j: 59 + z(max(0,j-4))
    # Both caps feed the same continuation without rounding.
    assert 49*306 + 179*47 - 305*3 <= 74*306
    assert 43*306 + 179*59 - 305*4 <= 74*306
    for d,k,u in [(n-2,72057431991,f),(n-16,72057431991,g),
                  (n,137528045312,f),(n,890638885193,g),(n-8,2*K,f)]:
        capped(n,d,k,u)
    high = 2*2644 + f(n-6) + f(n//2-1)
    ends = 2*2644 + low(4-1) + low(n-4-1)
    assert max(high,ends) < K
    # The old one-height cut fails at precisely this length.
    old = 2*2644 + f(n-5) + f(n//2-1)
    assert old >= K
    assert 2*n <= 3*(n-5)
    price = Q(n-5,2048) + Q(1,32) + cost(4)
    assert price < gap(P,K,38)
    assert cost(8)+Q(n-8,1024) < 2*gap(P,K,38)
    assert cost(2)+Q(14,1024)+Q(n-16,2**39) < gap(114208327604,72057431991,38)
    assert cost(37)+Q(60,2048) < 9*gap(P,K,38)
    assert 8*K <= 65470613321
    print(f'n={n}: old {old:,}, new cuts {high:,} and {ends:,}, '
          f'price {float(price):.9f}, slack {float(gap(P,K,38)-price):.9f}')


def profile(n,z,g,w,t):
    for j,k,u in [(n-9,K1,g),(n,K2,z),(n-1,K2,g),(n-4,K2,w),(n,K3,w)]:
        capped(n,j,k,u)
    assert cost(9)+Q(n-9,64) < gap(123139092617126647266,77692117359936589403,71)
    assert Q(1,8)+Q(3,64)+Q(n-4,2**48) < gap(325919355854421968365,K2,71)
    assert t(11,n) < 2**94 and t(10,n) < K4
    print(f'n={n}: full cap {z(n):,}, margin {K2-z(n):,}')


def short_falls():
    """Reconstruct every lift that survives the ShortFalls 4-run screen."""
    from itertools import combinations
    from continuation_audit import step, trajectory

    def hit(x):
        for i in range(1025):
            if x == 1:
                return i
            x = step(x)
        raise AssertionError('surviving prefix does not reach 1 within 1024 steps')

    starts = set()
    tested = survivors = 0
    assert 179*97 <= 306*46+305*11
    for q in range(3,10):
        assert 179*(82+q) <= 306*46+305*(q+1)
    for i in range(13):
        a,b = i*76//13+1, (i+1)*76//13
        limit = 3**(b-a)*2**(76-b)
        assert limit < 2**(89-b)
        M = 2**(101-b)
        u = [pow(3,-(a+j),M)*2**j % M for j in range(88-a)]
        for t in range(2,len(u)):
            for j in range(1,t):
                for l,d,q in combinations(range(1,10),3):
                    # Signed differences give the residue without any modular padding.
                    z = (u[0]+((u[j]-u[0])<<l)+((u[t]-u[j])<<d)-(u[t]<<q)) % 2**(83+2*q-b)
                    tested += 1
                    if 0 < z <= limit:
                        survivors += 1
                        for k in range(a,b+1):
                            r, rem = divmod(z,3**(k-a))
                            x = (r << k)-1
                            if not rem and x < 2**76:
                                starts.add(x)
    latest = max(map(hit,starts))
    assert (tested,survivors,len(starts),latest) == (1675380,1100,249,906)
    assert {x for x in starts if trajectory(x)[2][3] >= 2**122} == {73852302447220611727359}
    print('Four runs:', tested, 'tests,', survivors, 'residues,', len(starts), 'starts, last hit', latest)


def landing_profile(t):
    """Check the alternative 141 arithmetic, conditional on both height bounds."""
    from continuation_audit import trajectory, first_one
    z = prefix(CAPS,t,14)
    w = prefix(CAPS[1:],t,14)
    g = lambda j: 87+w(max(j-3,0))
    ratio_tests = [(lambda j: 87+w(max(j-3,0)),9,K1),(z,0,K2),(g,1,K2),(w,4,K2),(w,0,K3)]
    for n in (140,141):
        ratios = [max(Q(n*u(i),i*k) for i in range(1,n-r+1)) for u,r,k in ratio_tests]
        print(f'Original profile at {n} runs:', [round(float(r),6) for r in ratios])
    for j,k,u in [(130,K1,g),(127,K1,w),(135,K2,w),(138,K2,g),
                  (139,K2,lambda j:300+w(max(0,j-4))),
                  (140,K2,lambda j:300+w(max(0,j-5))),(140,K3,w)]:
        capped(140,j,k,u)
    price1 = Q(3,64)+Q(127,2**51)+cost(10)
    price2 = Q(135,2**48)+Q(3,64)+Q(1,28)+Q(1,8)
    assert price1 < gap(123139092617126647266,77692117359936589403,71)
    assert price2 < gap(325919355854421968365,K2,71)
    assert 74*306+179*90-305*5 <= 122*306
    assert t(11,140) < 2**94 and t(10,140) < 2**93
    assert prefix(CAPS[-4:],t,14)(140) < K4
    print('Alternative 141 prices:', float(price1), float(price2))
    source = (ROOT / 'HeightProfile.lean').read_text()
    table = source.split('def highFive : List ℕ :=')[1].split(']')[0]
    starts = list(map(int,re.findall(r'\d+',table)))
    assert len(set(starts)) == 5
    for x in starts:
        ks,ds,vs = trajectory(x)
        assert x < 2**74 and sum(ks[:5]) == 91 and vs[4] < 2**122
        assert first_one(x) < 1024
    winner = 16375805296118719578111
    assert winner in starts and sum(trajectory(winner)[0][:4]) == 89
    below,above = 59907013082369465778175,73852302447220611727359
    assert below < 7*2**73 < above < 2**76
    assert trajectory(below)[2][3] < 2**122 <= trajectory(above)[2][3]
    assert trajectory(15316832404679604305919)[2][4] < 2**122


def main():
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    coverage()
    short_falls()
    t = tail_table(True)
    landing_profile(t)
    rows,h = read_rows(False)
    assert (h[7],h[8]) == (442830,705887)
    assert rows[7] == (1448,1474,256)
    base = [(4,77,97),(3,131,147),(3,214,234),(3,348,372),(3,563,589),(3,905,934)]
    extended = base + [(3,1444,1481)]
    for B,path,skip in [(77,base,7),(74,extended,8)]:
        e = 306*B
        for r,b,p in path:
            assert e <= 306*b
            e += 179*p-305*r
        assert e <= h[skip]
        print(f'{B}-bit entry pays {e}/306, spare {h[skip]-e}/306')
    assert e == 705800 and 2306*306 < e
    g = prefix(base,t,7)
    z = prefix(extended,t,8)
    endpoint(84,g,g)
    endpoint(85,z,g)
    profile(127,g,g,prefix(base[1:],t,7),t)
    profile(128,z,g,prefix(extended[1:],t,8),t)
    dual = [(4,74,93),(4,125,153)] + extended[2:]
    e = 74*306
    for r,b,p in dual:
        assert e <= 306*b
        e += 179*p-305*r
    assert e == 705853 and e <= h[8]
    print(f'Two four-run blocks give {e}/306, spare {h[8]-e}/306')
    z = prefix(dual,t,8)
    w = prefix(dual[1:],t,8)
    g = lambda j: 87+w(max(j-3,0))
    endpoint(86,z,g)
    profile(129,z,g,w,t)
    for n,path in [(96,CAPS),(97,[CAPS[0],(5,123,145)]+CAPS[2:])]:
        w = prefix(path[1:],t,14)
        endpoint(n,prefix(path,t,14),lambda j:87+w(max(0,j-3)))


if __name__ == '__main__':
    main()
