"""Exact scalar comparisons in shorter.md. Python 3.10+, no input files."""
from fractions import Fraction as F

N = 2**38
SCALE = 10**55
L2 = 6931471805599453094172321214581765680755001343602552541
L3 = 10986122886681096913952452369225257046474905578227494517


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

    def d(j):
        return 59+z(max(0, j-r))

    def high(length, envelope, k):
        # Suffix.high_arc. Shift the start back one for incoming bounds.
        assert 0 < length <= n and 2*n <= 3*length
        delta = k-envelope(length)-envelope(n//2)
        assert delta > 0
        return delta

    # A single long run and all its predecessors through 55+r positions.
    v0, k0 = det(272500658, 171928773, 357638239, 225644606)
    assert n < v0 and k0 == 397573379
    kstar = 6586818670
    v, k1 = det(10439860591, kstar, 103768467013, 65470613321)
    assert 9*kstar <= 65470613321
    t = 55+r
    unit = F(1, 2**(bits-38))
    assert n*d(t) < k0 and d(t) == 2972568
    first = t*unit+charge(n-t)
    assert first < 10*v

    # Multiples other than one.
    high(n-5, d, 2*kstar)
    multiple = (n-5)*unit+charge(5)
    assert multiple < 2*v

    # For p=P, a low landing below 2**64 costs at most 2644 incoming.
    # The high arcs can have different starting positions.
    u = s+56
    assert bits < 64 <= 74 and u <= n-4
    zcut = high(u, lambda j: 2644+z(max(0,j-1)), kstar)
    dcut = high(n-4, lambda j: 2644+d(max(0,j-1)), kstar)
    assert (zcut,dcut) == (119,1)
    cost = F(u, 2**26)+(n-u)*unit+charge(4)
    assert cost < F(2775657236, 10**9) < F(2782623, 10**6) < v

    # Three ordinary determinant comparisons for the large branch.
    v3, k4 = det(2605281674813, 1643749725074, 1193652440098, 753110839881)
    assert k1 == 72057431991 and d(n) < k1
    high(s+55, z, k1)
    large = F(s+55, 2**36)+(n-s-55)*unit
    assert large < v3
    v4, k5 = det(630118245525664765, 397560349370386783,
                 6724555128221608268, 4242721909926539673)
    assert k4 == 2396860564955 and z(n) < k4
    assert F(n, 2**36) < v4
    v5, top = det(550543198726409845420360681, 347354084702895683704606156,
                  828567267217721441067369971, 522767741723052913024237917)
    assert k5 == 4640282259296926456 and w(n) < k5
    assert F(n, 2**84) < v5
    assert top == 870121826425948596728844073 and top < 2**90 and n <= 2**7
    assert (65**n-41**n)*(231+7+58*90) <= 24*top*41**(n-1)
    print(f"s={s}, r={r}, n={n}, first={float(first):.8f}, mult={float(multiple):.8f}, "
          f"cuts={zcut},{dcut}, single={float(cost):.10f}, large={float(large):.10f}, "
          f"target={n+1}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    for r in (6, 7):
        for s in range(33, 37):
            verify(s, r)
    print("PASS")
