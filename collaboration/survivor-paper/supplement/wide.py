"""Independent high-precision check of both window expansions for one band.

The objective is scaled by sqrt(2*pi)/(2*c). We divide it back out
for display. All roots and optima are located by decimal bisection.
"""
from decimal import Decimal as D, localcontext


def require(test, name):
    if not test:
        raise ArithmeticError(name)


def roots(a):
    s = ((a-4)**2 + 24).sqrt()
    return (10-a-s)/2, (10-a+s)/2


def w(x):
    return x*x.sqrt()*(-x/2).exp()


def cost(a):
    x, y = roots(a)
    require(0 < x < y, "positive roots")
    return w(y)*(y+a-5) - w(x)*(x+a-5)


def grad(a):
    x, y = roots(a)
    return w(y)-w(x)


def hess(a):
    x, y = roots(a)
    return sum(w(z)*(z-3)**2/z for z in (x, y))/(2*(y-x))


def locate(f, lo, hi):
    require(f(lo) <= 0 <= f(hi), "bracket")
    for _ in range(220):
        mid = (lo+hi)/2
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def test():
    zero = D(0)
    opt = locate(grad, zero, D(4))
    end = locate(lambda a: cost(a)-cost(zero), opt, D("4.999"))
    g = grad(zero)
    slope = -g*end
    price = -g/grad(end)
    wide = price*slope + hess(zero)*end**2/2
    narrow = hess(opt)*opt**2/8
    pi = D("3.1415926535897932384626433832795028841971693993751058209749445923")
    scale = D("0.1")/(2*pi).sqrt()
    print("b=1, wide slope, wide quadratic, narrow quadratic and cubic")
    print(*(f"{v*scale:.12f}" for v in (slope, wide, narrow)))
    print("delta  wide quadratic  narrow cubic")
    for k in (3, 5, 7, 9):
        delta = D(10)**(-k)
        def value(rho):
            a = locate(lambda t: cost(t)-cost(t*rho), opt, end)
            require(abs(cost(a)-cost(a*rho)) < D("1e-59"), "equal costs")
            return cost(a)
        w2 = (value(delta) - cost(zero) + slope*delta)/delta**2
        n3 = (value(1-delta) - cost(opt) - narrow*delta**2)/delta**3
        require(abs(w2-wide) < 1000*delta, "wide")
        require(abs(n3-narrow) < 1000*delta, "narrow")
        print(f"1e-{k}   {w2*scale:.12f}  {n3*scale:.12f}")
    print("PASS")


if __name__ == "__main__":
    with localcontext() as ctx:
        ctx.prec = 78
        test()
