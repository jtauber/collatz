"""Exact endgame arithmetic. This file checks inequalities, not Lean proofs."""
from fractions import Fraction as F
from pathlib import Path
import re

N = 2**38
SCALE = 10**55
L2 = 6931471805599453094172321214581765680755001343602552541
L3 = 10986122886681096913952452369225257046474905578227494517
source = (Path(__file__).resolve().parents[1] / "SinglePair.lean").read_text()
rows = source.split("theorem deepRows")[1].split("= true")[0]
prices = [int(x)-1 for x in re.findall(r"\((\d+),\d+\)", rows)] + [64838979]
assert len(prices) == 30


def det(a, b, c, d):
    assert a*d - b*c == 1
    assert c*(L2+1) < d*L3
    assert a*L2 > b*(L3+1)
    return F(N*(a*L2 - b*(L3+1)), SCALE), b+d


def arc(j, height):
    cost = 0
    for _ in range(j):
        price = height//306
        cost += price
        height += 179*price - 305
    return cost


def table(j, skip=0):
    h = 306*49
    spent = 0
    for i, p in enumerate(prices):
        if i >= skip:
            if j < 2:
                break
            spent += p
            j -= 2
        h += 179*p-610
    return spent + arc(j, h)


def charge(u):
    return F(97*u+49+16*(u%2), 162) if u else F(0)


def verify(s, r):
    # s is the shift of the existing 122-bit envelope, r is the new prefix.
    n = s+60+r
    bits = 39+r
    assert 306*bits+179*59-305*r <= 306*74

    def w(j):
        return 2972419+(6580868245+arc(max(0, j-50-s), 1178508152627) if j>50 else 0)

    def z(j):
        return 90+w(max(0, j-5))

    def a(j):
        return 47+z(max(0, j-3))

    def d(j):
        return 59+z(max(0, j-r))

    def profile(k, tiers, gap):
        last, total = 0, F(0)
        for end, b, f in tiers:
            assert last < end <= n
            for j in range(1, end+1):
                assert n*f(j) < j*k, (s, r, k, j, f(j))
            total += F(end-last, 2**(b-38))
            last = end
        total += charge(n-last)
        assert total < gap, (s, r, k, total, gap)
        return gap-total

    # First comparison from the floor alone. Charge one per run.
    v0, k0 = det(272500658, 171928773, 357638239, 225644606)
    assert n < v0
    kstar = 6586818670
    v, k1 = det(10439860591, kstar, 103768467013, 65470613321)
    assert 9*kstar <= 65470613321
    profile(k0, [(60, 49, table)], 10*v)
    profile(2*kstar, [(n-8, 49, a)], 2*v)

    # Single multiple, first cut, and every possible pair separation.
    u = n-r-1
    assert 2*n <= 3*u
    cut = kstar - 2*2644 - a(u-1) - a(n//2-1)
    assert cut > 0
    gaps = [kstar - 2*2644 - d(j-1) - d(n-j-1) for j in range(4, r+1)]
    assert min(gaps) > 0
    cost = F(u, 2048) + charge(4) + F(r-3, 2**(bits-38))
    assert cost < v

    # Large K. All profiles use the same centred maximum within one test.
    v1, k2 = det(114208327604, 72057431991, 103768467013, 65470613321)
    assert k1 == 72057431991
    profile(k1, [(n-4, 49, a), (n-1, bits, d)], v1)
    v2, k3 = det(217976794617, 137528045312, 1193652440098, 753110839881)
    assert k2 == 137528045312
    profile(k2, [(n-4, 49, a), (n, bits, d)], v2)
    v3, k4 = det(2605281674813, 1643749725074, 1193652440098, 753110839881)
    assert k3 == 890638885193
    profile(k3, [(n, 49, a)], v3)
    v4, k5 = det(630118245525664765, 397560349370386783,
                 6724555128221608268, 4242721909926539673)
    assert k4 == 2396860564955
    profile(k4, [(n, 74, z)], v4)
    v5, top = det(550543198726409845420360681, 347354084702895683704606156,
                  828567267217721441067369971, 522767741723052913024237917)
    assert k5 == 4640282259296926456
    assert (306*49+179*sum(prices[:2])-1220)//306 == 134
    profile(k5, [(n, 134, lambda j: table(j, 2))], v5)
    assert top == 870121826425948596728844073 and top < 2**90 and n <= 2**7
    assert (65**n-41**n)*(231+7+58*90) <= 24*top*41**(n-1)
    print(f"s={s}, r={r}, n={n}, cut gaps={cut},{min(gaps)}, "
          f"charge={float(cost):.9f}, target={n+1}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    for r in (6, 7):
        for s in range(33, 37):
            verify(s, r)
    print("PASS")
