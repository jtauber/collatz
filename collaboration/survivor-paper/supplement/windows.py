"""One-band minimax constants. Floating point checks independent of the proof."""
from math import sqrt,pi,exp,isclose
from constants import integrate, weight

c = 1/20
norm = 2*c/sqrt(2*pi)


def roots(a):
    s = sqrt((a-4)**2+24)
    return (10-a-s)/2, (10-a+s)/2


def cost(a):
    x,y = roots(a)
    assert 0 < x < y
    return norm*(weight(y)*(y+a-5)-weight(x)*(x+a-5))


def derivative(a):
    x,y = roots(a)
    return norm*(weight(y)-weight(x))


def curvature(a):
    x,y = roots(a)
    return c*sum(sqrt(z/(2*pi))*exp(-z/2)*(z-3)**2 for z in [x,y])/(y-x)


def solve(f,l,r):
    assert f(l) <= 0 <= f(r)
    for _ in range(60):
        m = (l+r)/2
        if f(m) < 0:
            l = m
        else:
            r = m
    return (l+r)/2


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    opt = solve(derivative,0,4)
    endpoint = solve(lambda a:cost(a)-cost(0),opt,4.9999)
    A = -endpoint*derivative(0)
    B = curvature(opt)*opt**2/8
    print("single, boundary, wide slope, narrow coefficient", *(f"{v:.12f}" for v in (opt,endpoint,A,B)))
    for rho in [0,.001,.1,.25,.5,.75,.9,.999,1.]:
        a = opt if rho==1 else solve(lambda t: cost(t)-cost(t*rho),opt,4.9999)
        result = cost(a)
        assert abs(cost(rho*a)-result)<1e-13
        assert isclose(result,c*integrate(roots(a))/2,rel_tol=1e-10)
        assert isclose(result,c*integrate(roots(rho*a))/2,rel_tol=1e-10)
        if rho==.001:
            assert isclose((cost(0)-result)/rho,A,rel_tol=.005)
        if rho==.999:
            assert isclose((result-cost(opt))/(1-rho)**2,B,rel_tol=.005)
        print(f"{rho:.3f} {a:.12f} {rho*a:.12f} {result:.12f}")
    print("PASS")
