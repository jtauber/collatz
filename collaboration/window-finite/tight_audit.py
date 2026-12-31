"""Standalone arithmetic and partition checks for Theorem 3 of Paper 2 v3.

Extracted from collaboration/crossing_audit.py. Exact integers and rational
logarithm enclosures. These checks do not prove the induction over all n.
"""
from collections import Counter
from fractions import Fraction as Q
from math import comb


def check(ok, where):
    if not ok:
        raise ValueError(where)


def log_bounds(q):
    """Enclose ln(q) by range reduction and the positive atanh series."""
    q = Q(q)
    check(q > 0, q)
    k = q.numerator.bit_length() - q.denominator.bit_length()
    x = q / Q(2)**k
    if x < 1:
        x *= 2
        k -= 1

    def series(v):
        z = (v - 1) / (v + 1)
        lo = 2 * sum(z**i / i for i in range(1, 65, 2))
        return lo, lo + 2*z**65 / (65*(1-z*z))

    a, b = series(x)
    c, d = series(Q(2))
    return a + min(k*c, k*d), b + max(k*c, k*d)


def constants():
    a, b = log_bounds(2)
    c, d = log_bounds(3)
    p0, p1 = Q("0.630929"), Q("0.630930")
    check(p0 < a/d < b/c < p1, "tilt")
    # Entropy decreases on (1/2,1).
    ent = lambda p, i: p*log_bounds(1/p)[i] + (1-p)*log_bounds(1/(1-p))[i]
    theta0, theta1 = ent(p1, 0)/b, ent(p0, 1)/a
    check(Q("0.9499") < theta0 < theta1 < Q("0.95"), "entropy")
    g0 = p0*log_bounds(p0/(1-p0))[0]/b
    g1 = p1*log_bounds(p1/(1-p1))[1]/a
    check(Q("0.48") < g0 < g1 < Q("0.4881"), "gamma")
    check(Q("0.3394") < g0/(g0+theta1) < g1/(g1+theta0) < Q("0.3395"), "ratio")
    for base, digits in ((Q(50, 17), 64251),):
        lo, hi = log_bounds(base)
        check(digits < 100000*a/hi < 100000*b/lo < digits+1, "leading clock")
    for power, n in ((22, 209),):
        check((1-theta0)*(n-1)+Q(3, 2)*log_bounds(n)[1]/a < power
              < (1-theta1)*n+Q(3, 2)*log_bounds(n+1)[0]/b, ("threshold", power))
    z = Q("0.41")
    check(128**3 * 2**13 < 2**38, "n < 128")
    # Max of (1+x)^1.5 * 2^(-0.0124 x) occurs below 174.
    check(Q(3, 2)/(Q("0.0124")*a)-1 < 174 and 175**3 < 3000**2, "initial depth")
    check(Q("0.000015259372") - Q(1,65536) < Q("5.83e-10"), "degree allowance")
    check(-log_bounds(Q("0.585"))[1] > Q("0.53"), "slope of lattice weights")
    slope = Q(409, 200)
    check(slope*g1 < 1 and slope*p1/26 < Q(1, 16) and slope*theta0 > Q(33, 17)
          and slope*Q(17, 50)/16 <= Q(1, 15), "depth budget")
    C = Q(9, 10)
    for l in range(1, 16):
        atom = max(comb(l,k)*p1**k*(1-p0)**(l-k) for k in range(l+1))
        check(atom**2*(1+l) < C**2, ("atom", l))
    u = Q("0.631")*17/16
    check(p0-(1-p0)/16 > Q(1, 2) and
          Q(17, 16) < C**2*2*Q("3.14")*u*(1-u), "large atom")
    check(Q("0.584") < (1-p1)/p1 < (1-p0)/p0 < Q("0.585"), "flat ratio")
    # Six-bit barrier and sharpened first-failure sum.
    check(Q("7.5")+4*log_bounds(Q("94.5"))[1] < Q("26.25") and
          1+Q(4, 21) < Q(5, 4), "smoothed moment")
    check((Q("4.5")**2*C)**2*27 < 95**2 and 5*C == Q("4.5"), "smoothed budget")
    check(6*g1*b < log_bounds(Q("7.62"))[0], "six-bit tilt")
    check(95*26*Q("7.62")*(22/z+Q("0.59")/z**2) < 1100000, "six-bit mass")
    check(9+2*log_bounds(65)[1]/a+Q(128, 15) < 32 and
          1/(65*a)+Q(1, 15) < Q(1, 4), "lower width")
    check(Q(3, 2)**128+2 < a*2**96/100, "rounding margin")
    check(-theta0*a < log_bounds(Q("0.52"))[0] and
          -Q("4.99")*theta0*a < log_bounds(Q("0.0375"))[0], "width factors")
    check(Q(4, 3)**3 < Q("1.54")**2, "polynomial ratio")
    check(-Q("1.899")*a < log_bounds(Q("0.269"))[0] and
          -Q("0.899")*log_bounds(6)[0] < log_bounds(Q("0.2"))[0], "endpoint tails")
    check(1+Q("0.269")*(1+2/Q("0.899"))+Q("0.2")/Q("0.899") < Q("2.1"),
          "sum along barrier")
    check(Q("1.52")*Q("1.54")*Q("2.1")*Q("0.0375") < Q(3, 16), "failure sum")
    check(slope*p1/26 < Q(1, 16) and
          Q(1100000, 5*2**19)+Q(3, 16)*Q(50, 17) < 1 and
          (5*(1+Q(1, 32)))**2*2 < 8**2, "new depth")
    print("Six-bit barrier and Theorem 3 constants checked, threshold 209")


def barrier():
    """Exact first-failure counts under the six-bit paired barrier."""
    shifts = classes = doubles = rounded = 0
    sizes = (128, 129, 160, 209, 255, 256, 329, 512, 1024)
    cube = [3**a for a in range(max(sizes)+1)]
    # ceil(log2(3^a) + 1/100), including the extra bit near a power of two.
    width = [z.bit_length() + int(2*z**100 > 1 << (100*z.bit_length())) for z in cube]
    for n in sizes:
        for delta in (0, 1, n//15):
            shifts += 1
            row, dropped, loss = [1], 0, Counter()
            for i in range(1, n+1):
                row = [row[0]] + [x+y for x,y in zip(row, row[1:])] + [row[-1]]
                if i < 2*(n//12+1) and i % 2:
                    continue
                price = ((1+min(i,n-i))**2) << (6+delta)
                exponents = []
                for a, count in enumerate(row):
                    if cube[a]*price > 1 << i:
                        break
                    if not count:
                        continue
                    check(i >= 6 and 8*cube[a]*price > 1 << i, "deficit")
                    ell = n-i+width[a]
                    check(3*n <= 4*ell and ell <= n-5, "range")
                    check((((cube[a] << (n-i))+2) << n)+cube[n] <= 1 << (n+ell),
                          "affine rounding")
                    check(n-ell-delta >= 4, "net width")
                    loss[n-ell-delta] += 1
                    exponents.append(ell)
                    rounded += width[a] > cube[a].bit_length()
                    classes += 1
                    dropped += count << (n-i)
                    row[a] = 0
                check(len(exponents) <= 2 and len(set(exponents)) == len(exponents),
                      "first counts")
                doubles += len(exponents) == 2
            check(dropped+sum(row) == 1 << n, "partition")
            check(Q("1.54")*sum(m*Q("0.52")**d for d,m in loss.items()) < Q(3, 16),
                  "failure price")
            # 0.9499 < theta, 0.48 < gamma. Drop the favourable linear factor.
            check(sum(row)**2*(n+1)**3 < 1100000**2 << ((9499*n+4800*delta)*2//10000),
                  "survivor price")
    check(doubles and rounded, "barrier coverage")
    print(f"{shifts} six-bit barriers, {classes} failure classes, "
          f"{doubles} double failures, {rounded} extra width bits")


if __name__ == "__main__":
    constants()
    barrier()
