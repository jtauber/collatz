"""Peaks of signed first-visit forecasts. Rational certificate, then diagnostics."""
from fractions import Fraction as Q
from math import erfc, exp, factorial, log, pi, sqrt


def alternating(term):
    a = sum(term(i) for i in range(16))
    b = a + term(16)
    return min(a, b), max(a, b)


def arctan(x):
    return alternating(lambda j: (-1)**j * x**(2*j+1)/(2*j+1))


l, u = arctan(Q(1, 5))
s, t = arctan(Q(1, 239))
pi_lo, pi_hi = 16*l - 4*t, 16*u - 4*s
c, d = Q("1.253314137"), Q("1.253314138")
assert 2*c*c < pi_lo < pi_hi < 2*d*d


def gaussian(x):
    assert abs(x) < Q("1.5")
    return alternating(lambda j: (-x*x/2)**j / factorial(j))


def certify(decimal):
    x = Q(decimal)
    low, high = gaussian(x)
    a, b = alternating(lambda j: x * (-x*x/2)**j / ((2*j+1)*factorial(j)))
    assert c+a > 0
    lo, hi = low/(d+b), high/(c+a)
    assert 0 < x+lo < x+hi
    bot, top = lo*(x+lo), hi*(x+hi)
    # U^2 = exp(-b^2) / r. Square the Gaussian at b.
    m0, m1 = gaussian(x+hi)[0]**2 / hi, gaussian(x+lo)[1]**2 / lo
    print(f"x={decimal:>7}  r={float(lo):.8f}  rb={float(bot):.8f}  U={sqrt(float(m0)):.8f}")
    return lo, hi, bot, top, m0, m1


left = certify("1.2930")
mid = certify("0.5506")
right = certify("-0.5327")
assert left[3] < Q(1, 2) < right[2]
assert right[1] < Q(468, 77)*left[0]
assert mid[4] > Q(111, 100)**2*max(left[5], right[5])
print("Rational comparisons passed. Decimal displays rounded for orientation.")


def at(x):
    r = sqrt(2/pi)*exp(-x*x/2)/erfc(-x/sqrt(2))
    b = x+r
    return r, r*b, exp(-b*b/2)/sqrt(r)


def invert(target, index=0):
    lo, hi = -7., 8.
    assert at(lo)[index] > target > at(hi)[index]
    for _ in range(60):
        x = (lo+hi)/2
        if at(x)[index] > target:
            lo = x
        else:
            hi = x
    return at(x)


peak, _, top = invert(.5, 1)
print(f"Numerical peak {peak:.9f}  value {top:.9f}")
for gap in ((3+sqrt(5))/2, 3+2*sqrt(2), 468/77, 9.):
    lo, hi = peak/gap, peak
    for _ in range(55):
        r = (lo+hi)/2
        a, b = invert(r)[2], invert(gap*r)[2]
        if a < b:
            lo = r
        else:
            hi = r
    assert abs(a-b) < 1e-12
    print(f"gap {gap:.9f}   r {r:.9f}   oscillation factor {top/a:.9f}")


# Exact nearest integer to q log_2(3), also its strict record test.
def signed_error(q):
    y = 3**q
    p = y.bit_length()-1
    if y*y > 2**(2*p+1):
        p += 1
    return p, max(Q(y, 2**p), Q(2**p, y))


best = Q(2)
records = []
for q in range(1, 1025):
    p, e = signed_error(q)
    if e < best:
        best = e
        records.append((p, q))
# The first comparison q=1 uses the nearest integer 2, the second convergent.
p0, q0 = 1, 1
p1, q1 = records[0]
for p, q in records[1:]:
    assert abs(p*q1-q*p1) == 1
    a, rem = divmod(q-q0, q1)
    assert rem == 0 and a >= 1 and p == a*p1+p0
    p0, q0, p1, q1 = p1, q1, p, q
print("Nearest-integer records through 1024:", " ".join(f"{p}/{q}" for p, q in records))
