"""Independent arithmetic checks. No external cap is proved by this program.

python3 -B collaboration/joint_audit.py
"""
from fractions import Fraction as Q
from pathlib import Path
import re

from frontier_audit import (P, K, arc, capped, cost, gap, read_rows, step)

ROOT = Path(__file__).parent
K1 = 4640282259296926456
K2 = 205632218873398596256
K3 = 7941964418702608664581
K4 = 5399617844913267584627353565
CAPS = [
    (4,74,89), (4,125,144), (4,203,223), (4,333,354), (4,532,554), (4,852,879),
    (3,1371,1390), (3,2228,2246), (3,3499,3519), (3,5582,5604),
    (3,8903,8929), (3,14197,14227), (3,22633,22660),
]


def descents(B, gain, pair_cap, triple_cap, expected):
    # Keep every suspect, even if it would not realise the assumed lengths.
    # Compute modular inverses directly, independently of FullModulus.inverse.
    cases, starts, longest = [], set(), 0
    for q in range(2, 2+len(expected)):
        limit = (306*gain+305*(q+1))//179 + 1
        assert limit + q > B
        count = 0
        for k in range(1, B+1):
            modulus = 2**(max(0,limit-k)+q)
            inv = pow(3,-k,modulus)
            for m in range(1,pair_cap+1-k):
                c = pow(3,-k-m,modulus)*2**m
                for l in range(1,q):
                    r = (inv*(1-2**l) + c*(2**l-2**q)) % modulus
                    x = 2**k*r-1
                    if x >= 2**B:
                        continue
                    assert x > 0
                    count += 1
                    starts.add(x)
                    for i in range(1025):
                        if x == 1:
                            longest = max(longest,i)
                            break
                        x = (3*x+1)//2 if x%2 else x//2
                    else:
                        raise ValueError((k,m,l,q))
        cases.append(count)
    assert cases == expected and 179*triple_cap <= 306*gain+305*(len(expected)+3)
    print(f'{B} bits, short falls:', cases, 'distinct starts:', len(starts), 'longest to 1:', longest)


def tail_table(narrow=False):
    rows, h = read_rows(False)
    extra = [(58642523,64838980,15), (96571205,147591940,3)]
    if narrow:
        extra += [(182907664,219145558,8), (311100651,475462167,3)]
    else:
        extra += [(182907664,327859001,2)]
    for i, (B,H,G) in enumerate(extra,30):
        assert (h[-1]+305)//306 == B
        name = 'Narrow' if narrow and i >= 32 else 'Row'
        source = (ROOT / f'{name}{i}.lean').read_text()
        assert f'row {B} {H} {G} = true' in source
        if name == 'Narrow':
            width = (B+G-1)//G
            assert H == B + (485*width+305)//306 + 60
            for j in range(G):
                assert f'Huge.fast {B} {H} {G} {j} = true' in source
                a, b = j*B//G+1, (j+1)*B//G
                if 485*b > 306*(H-1-B):
                    assert max(a,H-b,B-b)//16 < 2**24
                    assert H-B-((b-a)*1584962500721156//10**15+1) >= 36
        if i >= 31:
            assert 485*(B//G) <= 306*(H-1-B)
        h.append(h[-1]+179*(H-1)-610)
        rows.append((B,H,G))
    assert [h[i]//306 for i in [2,6,10,11,14]] == [134,905,5847,9322,37692]
    return lambda skipped,j: arc(max(j,0),h[skipped],rows[skipped:])


def compare_tails(old,new):
    # Hold the starting caps, cuts, determinant targets and prices fixed.
    # For 95 runs the second cut asks for 46 runs, within the first 48.
    def tests(t):
        z,w = prefix(CAPS,t,14),prefix(CAPS[1:],t,14)
        f = lambda j: 60+z(max(0,j-3))
        g = lambda j: 87+w(max(0,j-3))
        return [
            2*2644+f(90)+f(46),
            139*g(130),
            z(139),
            139*g(138),
            139*w(135),
            t(10,139),
        ]
    labels = ['two cuts','77 bits at K1','74 bits at K2','77 bits at K2',
              '119 bits at K2','least start at K4']
    targets = [K,130*K1,K2,138*K2,135*K2,K4]
    for label,a,b,goal in zip(labels,tests(old),tests(new),targets):
        assert b < goal <= a
        print(f'{label}: ratio to limit {float(Q(a,goal)):.6f} -> {float(Q(b,goal)):.6f}')


def prefix(caps,tail,skip):
    length = sum(r for r,_,_ in caps)
    total = sum(p for _,_,p in caps)
    return lambda j: total + tail(skip,j-length)


def floors(n,f,g):
    for d,k,u in [(n-2,72057431991,f),(n-16,72057431991,g),
                  (n,137528045312,f),(n,890638885193,g),(n-8,2*K,f)]:
        capped(n,d,k,u)
    incoming,unit = (2644,2048) if n>=94 else (49,1024)
    cuts = 2*incoming + f(n-5) + f(n//2-1)
    assert cuts < K
    charge = cost(4)+Q(n-4,unit)
    assert charge < gap(P,K,38)
    assert cost(8)+Q(n-8,1024) < 2*gap(P,K,38)
    assert cost(2)+Q(14,1024)+Q(n-16,2**39) < gap(114208327604,72057431991,38)
    assert cost(36)+Q(60,2048) < 8*gap(P,K,38)
    print(f'38-bit floor, n={n}: cuts {cuts:,}, slack {K-cuts:,}, '
          f'scaled log margin {float(gap(P,K,38)-charge):.9f}')


def tiers(n,g,v):
    capped(n,n-9,K1,g)
    capped(n,n,K2,g)
    capped(n,n-12,K2,v)
    capped(n,n,K3,v)
    assert cost(9)+Q(n-9,64) < gap(123139092617126647266,77692117359936589403,71)
    assert Q(12,64)+Q(n-12,2**63) < gap(325919355854421968365,K2,71)
    print(f'71-bit floor, n={n}: full cap {g(n):,}, slack {K2-g(n):,}')


def last_step(tail):
    # Independent log enclosures using the positive atanh series.
    def bounds(z,n=80):
        lo = 2*sum(Q(1,(2*k+1)*z**(2*k+1)) for k in range(n))
        return lo,lo+Q(2,(2*n+1)*z**(2*n+1))/(1-Q(1,z*z))
    a,b = bounds(3)  # log 2
    c,d = bounds(2,130)  # log 3
    A,B = 3864812267597295609689840565,2438425051595107335801557824
    C,D = 4693379534815017050757210536,2961192793318160248825795741
    assert A*D-B*C == 1 and B+D == K4
    assert A*a-B*d > Q(140,2**119) and C*b-D*c < 0
    for n,start,middle,top in [(137,105,93,D),(138,106,94,K4),(139,106,94,K4)]:
        if n == 139:
            tail = tail_table(True)
        assert (65**n-41**n)*(231+8+58*(start+1)) <= 24*2**start*41**(n-1)
        assert 2**173*n*2**(58*start) < 2**9322 and tail(11,n)<2**middle
        assert 2**173*n*2**(58*middle) < 2**5847 and tail(10,n)<top
        print(f'n={n}: final odd count at most {tail(10,n):,} < {top:,}')


def revised(tail):
    # These checks assume the classified exception is unique, as does FiveRoute.
    # Compute its actual run lengths, falls and first hit independently.
    from continuation_audit import trajectory, step as shortcut
    x = 6680008571780294605158096375355918107
    assert x % 2 == 1 and x < 2**123
    ks,ds,_ = trajectory(x)
    assert ks[:5] == [2,31,71,28,14] and ds[:5] == [1,2,1,1,1]
    for i in range(1037):
        assert x > 1
        x = shortcut(x)
    assert x == 1
    new = [CAPS[0],(5,123,145)] + CAPS[2:]
    source = (ROOT / 'FiveRoute.lean').read_text().split('def RevisedWith (five : Prop) : Prop :=')[1]
    direct = [tuple(map(int,m)) for m in re.findall(r'Cap (\d+) (\d+) (\d+)',source)]
    assert direct == CAPS[:1] + CAPS[2:]
    assert 2**37355 < (9*2**119)**306 < 6680008571780294605158096375355918107**306
    for start,path in [(74,new),(119,new[1:]),(5582,new[-4:])]:
        h = start*306
        for r,b,p in path:
            assert h <= 306*b
            h += 179*p-305*r
        assert h <= 306*37692
    z,w,d = (prefix(new[k:],tail,14) for k in (0,1,-4))
    g = lambda j:87+w(max(j-3,0))
    floors(96,lambda j:60+z(max(0,j-3)),g)
    for j,k,u in [(131,K1,g),(140,K2,z),(139,K2,g),(136,K2,w),(140,K3,w)]:
        capped(140,j,k,u)
    assert cost(9)+Q(131,64) < gap(123139092617126647266,77692117359936589403,71)
    assert Q(1,8)+Q(3,64)+Q(136,2**48) < gap(325919355854421968365,K2,71)
    assert (65**140-41**140)*(231+8+58*108) <= 24*2**107*41**139
    for bits,height,cap,target in [(107,9322,tail(11,140),2**94),
                                   (94,5847,tail(10,140),2**93),
                                   (93,5582,d(140),K4)]:
        assert 2**173*140*2**(58*bits) < 2**height and cap < target
        print(f'n=140, least start below 2^{height}: odd count at most {cap:,} < {target:,}')
    assert d(140) < K4 <= tail(10,140)


def main():
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    descents(49,25,56,60,[765,164,27,14,5,3,1,0])
    descents(77,42,84,87,[842,220,43,9,8,0])
    tail = tail_table()
    local = [(3,48,60),(3,81,89),(3,131,147),(3,214,234),(3,348,372),(3,563,589)]
    for (_,b,p),t in zip(local,[81,131,214,348,563,905]):
        assert 306*b+179*p <= 306*t+915
    f,g = prefix(local,tail,6),prefix(local[1:],tail,6)
    floors(80,f,g)
    tiers(124,g,lambda j:tail(2,j))

    common = (ROOT / 'JointBounds.lean').read_text().split('def Common : Prop :=')[1].split('private theorem')[0]
    assert [tuple(map(int,m)) for m in re.findall(r'Cap (\d+) (\d+) (\d+)',common)] == CAPS[1:]
    assert step(630118245525664765,397560349370386783,6724555128221608268,
                4242721909926539673,71,cost(138)) == K1
    e = 119
    for r,b,p in CAPS[1:]:
        assert e <= b
        e += (179*p-305*r+305)//306
    assert e == 35611 <= 37692
    w = prefix(CAPS[1:],tail,14)
    v = prefix(CAPS[2:],tail,14)
    g = lambda j: 87 + w(max(0,j-3))
    assert 306*48+179*48-305 <= 306*77
    floors(91,lambda j:48+g(max(0,j-1)),w)
    tiers(137,g,v)

    h = 306*74
    room = []
    for r,b,p in CAPS:
        assert h <= 306*b
        room.append(306*b-h)
        h += 179*p-305*r
    assert h <= 306*37692 and min(room[1:]) == 12
    narrow = tail_table(True)
    compare_tails(tail,narrow)
    floors(81,prefix(local,narrow,6),prefix(local[1:],narrow,6))
    tiers(125,prefix(local[1:],narrow,6),lambda j:narrow(2,j))
    seven = local+[(3,905,934)]
    for path in (seven,seven[1:]):
        e = 306*path[0][1]
        for r,b,p in path:
            assert e <= 306*b
            e += 179*p-305*r
        assert e <= 306*1447
        print(f'{path[0][1]}-bit start leaves {306*1447-e}/306 bit before restart')
    floors(82,prefix(seven,narrow,7),prefix(seven[1:],narrow,7))
    tiers(126,prefix(seven[1:],narrow,7),lambda j:narrow(2,j))
    for n,t in [(138,tail),(139,narrow)]:
        z,w = prefix(CAPS,t,14),prefix(CAPS[1:],t,14)
        g = lambda j:87+w(max(j-3,0))
        floors(n-44,lambda j:60+z(max(0,j-3)),g)
        for j,k,u in [(n-9,K1,g),(n,K2,z),(n-1,K2,g),(n-4,K2,w),(n,K3,w)]:
            capped(n,j,k,u)
        assert cost(9)+Q(n-9,64) < gap(123139092617126647266,77692117359936589403,71)
        charge = Q(1,8)+Q(3,64)+Q(n-4,2**48)
        assert charge < gap(325919355854421968365,K2,71)
        print(f'71-bit floor, n={n}: full cap {z(n):,}, scaled charge {float(charge):.15f}, '
              f'gap lower bound ≈ {float(gap(325919355854421968365,K2,71)):.10f}')
    last_step(tail)
    revised(narrow)


if __name__ == '__main__':
    main()
