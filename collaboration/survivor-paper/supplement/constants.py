"""Numerics for Part V, standard library only. Not a proof by intervals."""
from math import exp, factorial, fsum, isclose, pi, prod, sqrt


def weight(x):
    return x**1.5 * exp(-x/2)


def equations(roots):
    coeff = [1.]
    for x in roots:
        coeff = [a-x*b for a,b in zip([0.]+coeff, coeff+[0.])]
    moments = [1.]
    for i in range(len(roots)):
        moments.append(moments[-1]*(2*i+3))
    v = [(-1)**(i+1)*weight(x) for i,x in enumerate(roots)]
    return [fsum(a*x**k for a,x in zip(v, roots))/moments[k]
            for k in range(len(roots)-1)] + [fsum(a*m for a,m in zip(coeff,moments))/moments[-1]]


def solve(roots):
    d = len(roots)
    for _ in range(25):
        f = equations(roots)
        if max(map(abs, f)) < 2e-14:
            return roots
        h = 1e-5
        cols = []
        for i in range(d):
            plus, minus = roots[:], roots[:]
            plus[i] += h
            minus[i] -= h
            cols.append([(u-v)/(2*h) for u,v in zip(equations(plus), equations(minus))])
        matrix = [list(row)+[-a] for row,a in zip(zip(*cols),f)]
        for i in range(d):
            k = max(range(i,d), key=lambda k: abs(matrix[k][i]))
            matrix[i], matrix[k] = matrix[k], matrix[i]
            matrix[i] = [x/matrix[i][i] for x in matrix[i]]
            for j in range(d):
                if i != j:
                    matrix[j] = [x-matrix[j][i]*y for x,y in zip(matrix[j],matrix[i])]
        roots = [x+row[-1] for x,row in zip(roots,matrix)]
    raise ArithmeticError("Newton failed")


def integrate(roots):
    # Composite Simpson split at the sign changes, up to 12 in radius.
    def density(u):
        x = u*u
        return sqrt(2/pi)*x*exp(-x/2)*abs(prod(x-r for r in roots))
    cuts = [0.] + [sqrt(r) for r in roots] + [12.]
    total = 0.
    for a,b in zip(cuts,cuts[1:]):
        h = (b-a)/8192
        total += h/3*(density(a)+density(b)+fsum(
            (4 if i%2 else 2)*density(a+i*h) for i in range(1,8192)))
    return total


def simultaneous(d):
    # Monic Laguerre recurrence for the law of chi-square(3).
    def polynomial(n, x):
        a, b = 0., 1.
        for k in range(n):
            a, b = b, (x-4*k-3)*b - 2*k*(2*k+1)*a
        return b

    roots = []
    for n in range(1, d+1):
        edges = [0.] + roots + [100.]
        roots = []
        for lo, hi in zip(edges, edges[1:]):
            sign = polynomial(n, lo)
            assert sign * polynomial(n, hi) < 0
            for _ in range(60):
                mid = (lo+hi)/2
                if sign * polynomial(n, mid) > 0:
                    lo = mid
                else:
                    hi = mid
            roots.append((lo+hi)/2)
    assert isclose(sum(roots), d*(2*d+1), rel_tol=1e-12)
    return factorial(d+1)/factorial(2*d+1)*integrate(roots)/2


def check(guess):
    roots = solve(guess)
    d = len(roots)
    assert 0 < roots[0] and all(x<y for x,y in zip(roots,roots[1:]))
    c = factorial(d+1)/factorial(2*d+1)
    value = 2*c/sqrt(2*pi)*fsum((-1)**(i+1)*weight(x)*x**(d-1)
                                 for i,x in enumerate(roots))
    for x in roots:
        alt = 2*c*weight(x)*abs(prod(x-y for y in roots if x!=y))/sqrt(2*pi)
        assert isclose(value, alt, rel_tol=1e-10)
    quad = c*integrate(roots)/2
    assert isclose(quad,value,rel_tol=1e-10)
    print(f"b={d//2} optimal roots", *(f"{x:.11f}" for x in roots))
    print(f"simultaneous TV={simultaneous(d):.12g}")
    print(f"stationary TV={value:.12g}, quadrature={quad:.12g}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    for start in ([1.,6.], [.6,3.,7.,13.], [.4,1.9,4.,8.,13.,21.]):
        check(start)
    print("PASS")
