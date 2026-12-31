"""Scalar comparisons in nine.md. No third-party dependencies."""
from fractions import Fraction as F
from shorter import arc, charge, det


def verify(s):
    n = s+69
    u = s+56
    half = n//2

    def w(j):
        return 2972419+(6580868245+arc(max(0,j-50-s),1178508152627) if j>50 else 0)

    def z(j):
        return 90+w(max(0,j-5))

    def d(j):
        return 59+z(max(0,j-7))

    def a(j):
        return 47+z(max(0,j-3))

    def entry(j):
        return 68+z(max(0,j-9))

    # Height is measured on start+1.
    assert 306*43+179*68-305*9 <= 306*74
    assert 3**306<2**(306+179)
    assert 1025**306>2**305*513**306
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
    high(n-7,d,2*star)
    multiple = F(n-7,256)+charge(7)
    assert multiple<2*v

    inc_z = lambda j: 2644+z(max(0,j-1))
    inc_d = lambda j: 2644+min(d(max(0,j-1)),z(max(0,j-1)))
    inc_a = lambda j: 2644+min(a(max(0,j-1)),z(max(0,j-1)))
    assert high(u,inc_z,star)==119
    assert high(s+59,inc_a,star)==72
    assert high(n-6,inc_d,star)==60
    assert star-5288-z(4)-entry(n-5)==51
    assert n-u==13 and n-6>=8 and n-(s+59)==10
    assert charge(3)<=charge(1)+charge(2)
    low = [0,1,2,charge(1)+charge(2),charge(4)]
    costs = [low[k]+F(6-k,32)+F(4,256)+F(3,2048)+F(u,2**26) for k in range(5)]
    single = max(costs)
    assert single < F(2777123,10**6) < F(2782623,10**6) < v

    assert k1==72057431991
    high(n-2,d,k1)
    high(s+63,a,k1)
    high(s+55,z,k1)
    assert entry(n)<k1
    large = F(2,32)+F(4,256)+F(8,2048)+F(s+55,2**36)
    vnext,k4 = det(6186238995107,3903082244717,1193652440098,753110839881)
    assert large < F(82032,10**6) < F(83521,10**6) < vnext
    assert k4==4656193084598 and z(n)<k4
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
