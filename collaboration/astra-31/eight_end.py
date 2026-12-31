"""Scalar comparisons in eight.md. No third-party dependencies."""
from fractions import Fraction as F
from shorter import arc, charge, det


def verify(s):
    n = s+68
    u = s+56
    half = n//2

    def w(j):
        return 2972419+(6580868245+arc(max(0,j-50-s),1178508152627) if j>50 else 0)

    def z(j):
        return 90+w(max(0,j-5))

    def d(j):
        return 59+z(max(0,j-7))

    def e(j):
        return 68+z(max(0,j-8))

    # Height is measured on start+1.
    assert (18*2**38)**306 < 2**12906
    assert 12906+179*8-305 <= 306*46
    assert 12906+179*68-305*8 <= 306*74
    assert 306*46+179*59-305*7 <= 306*74

    def high(t, f, K):
        assert 2*n <= 3*t and t <= n
        delta = K-f(t)-f(half)
        assert delta>0
        return delta

    v0,k0 = det(272500658,171928773,357638239,225644606)
    assert n < v0 and n*d(62)<k0
    star = 6586818670
    v,k1 = det(10439860591,star,103768467013,65470613321)
    assert 9*star <= 65470613321
    assert F(62,256)+charge(n-62)<10*v
    high(n-6,d,2*star)
    multiple = F(n-6,256)+charge(6)
    assert multiple<2*v

    inc_z = lambda j: 2644+z(max(0,j-1))
    inc_d = lambda j: 2644+min(d(max(0,j-1)),z(max(0,j-1)))
    assert high(u,inc_z,star)==119
    assert high(n-5,inc_d,star)==60
    inc_e = lambda j: 2644+min(e(max(0,j-1)),z(max(0,j-1)))
    assert high(n-4,inc_e,star)==51
    assert n-u==12
    a = F(1,2**26)
    # k low starts fit in an arc of four. Three can split into 1+2.
    assert charge(3)<=charge(1)+charge(2)
    low = [0,1,2,charge(1)+charge(2),charge(4)]
    costs = [low[k]+F(5-k,18)+F(7,256)+u*a for k in range(5)]
    single = max(costs)
    assert single < F(2780432,10**6) < F(2782623,10**6) < v

    assert k1==72057431991
    high(n-1,d,k1)
    high(s+55,z,k1)
    assert e(n)<k1
    v3,k4 = det(3798934114911,2396860564955,1193652440098,753110839881)
    large = F(13,256)+F(1,18)+F(s+55,2**36)
    assert large<v3 and k4==3149971404836 and z(n)<k4
    v4,k5 = det(630118245525664765,397560349370386783,
                6724555128221608268,4242721909926539673)
    assert F(n,2**36)<v4 and w(n)<k5 and k5==4640282259296926456
    v5,top = det(550543198726409845420360681,347354084702895683704606156,
                 828567267217721441067369971,522767741723052913024237917)
    assert F(n,2**84)<v5 and top==870121826425948596728844073
    assert top<2**90 and n<=2**7
    assert (65**n-41**n)*(231+7+58*90) <= 24*top*41**(n-1)
    print(f"s={s}, multiple={float(multiple):.8f}, single={float(single):.10f}, "
          f"large={float(large):.9f}, Z(n)={z(n)}, target={n+1}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    for s in range(33,37):
        verify(s)
    print("PASS")
