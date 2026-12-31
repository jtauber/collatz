"""Certificate for the record-cylinder bound. Python 3.10+, integers and rationals."""
from fractions import Fraction as F
from math import isqrt


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def log_bounds(r):
    x = (r-1)/(r+1)
    lo = 2*sum(x**i/i for i in range(1,40,2))
    return lo, lo + 2*x**41/(41*(1-x*x))


def lower(j, i, residue, bits, ratio):
    """Minimum d allowed by backtracking a suffix. None means impossible."""
    h = 2**j
    q = h*residue+2*i
    r = bits+j
    # Current real coordinate = (a*(h*d+2*i)+b)/c, a=3^length, c=2^total.
    a,b,c = 1,0,1
    threshold = F(-2*i,h)
    while r:
        z = 3*q+2
        ell = min(r, (z & -z).bit_length()-1)
        check(ell>0, "odd predecessor")
        t = 2**ell
        a,b,c = 3*a,3*b+(2-t)*c,t*c
        if c*ratio > a*h:
            return None
        threshold = max(threshold,F(-b-2*i*a,a*h))
        q = z//t-1
        r -= ell
    return threshold


def alternate_lower(j, i, residue, bits, ratio):
    """Cross-check with Z = q+1, keeping the original precision throughout.

    After t removals the reconstructed Z is (B*Z_initial-A)/D, B=3**t.
    The next numerator determines the new total power of two directly.
    """
    h = 1 << j
    z = 1 + h*residue + 2*i
    modulus = 1 << (bits+j)
    denom, B, A = 1, 1, 0
    bound = F(-2*i, h)
    while denom < modulus:
        A, B = 3*A+denom, 3*B
        u = B*z-A
        power = min(abs(u) & -abs(u), modulus) if u else modulus
        check(power > denom, "no letter consumed")
        denom = power
        if denom*ratio.numerator > h*B*ratio.denominator:
            return None
        bound = max(bound, F(denom+A-B*(1+2*i), B*h))
    return bound


def crosscheck(bits, J, ratio):
    count = 0
    for residue in range(0, 1 << bits, 4):
        for j in range(J):
            h = 2**j
            for i in (range(-3*h//2, h+1) if j else (0,)):
                args = (j, i, residue, bits, ratio)
                check(lower(*args) == alternate_lower(*args), args)
                count += 1
    print("bits", bits, "suffix restrictions checked both ways", count)


def offsets(residue,bits,ratio,J):
    # Return scaled lower thresholds (rounded down), multipliers and shifts.
    terms = []
    for j in range(J):
        h = 2**j
        for i in (range(-3*h//2,h+1) if j else (0,)):
            bound = lower(j,i,residue,bits,ratio)
            if bound is None or bound>3:
                if not j:
                    return []
                continue
            terms.append((bound.numerator*D//bound.denominator,h,2*i*D,(2**J//h)**4))
    return terms


D = 1 << 16


def verify(bits,J,ratio,s,cap):
    a = F(1,2**J)
    root = isqrt(s.numerator*10**16//s.denominator)
    tail = 4*a*a/3+4*s*a**4/15+4*a*10**8/(3*root)
    # All finite terms share a denominator. The first term is mandatory.
    den = s.denominator*D*D*2**(4*J+2)
    limit = (cap-tail)*den
    check(s>=F(1,3) and s<=F(103,200), "parameter")
    cells = 0
    best = None
    for residue in range(0,2**bits,4):
        terms = offsets(residue,bits,ratio,J)
        if not terms:
            continue
        def cover(lo,hi):
            nonlocal cells,best
            if terms[0][0] > hi:
                return
            total = 0
            for threshold,h,shift,mult in terms:
                if threshold>hi:
                    continue
                # q is in [(h*lo+shift)/D,(h*hi+shift)/D].
                dist = max(0,2*(h*lo+shift)-D,D-2*(h*hi+shift))
                val = (4*D*D*h*h*s.denominator-s.numerator*(dist*dist-D*D))*mult
                if h==1 or val>0:
                    total += val
            if total < limit:
                cells += 1
                if best is None or total>best:
                    best=total
                return
            mid = (lo+hi)//2
            check(lo<mid, (residue,lo,hi,float(F(total,den)+tail)))
            cover(lo,mid)
            cover(mid,hi)
        cover(0,3*D)
    check(cells>0 and F(best,den)+tail<cap, "cover")
    print("bits", bits, "J",J,"s",s,"accepted intervals",cells,
          "ceiling in billionths", -(-(F(best,den)+tail)*10**9//1), "cap",cap)


def main():
    # For d >= 3 the mandatory term is at most -1. In (10) take
    # J=1, s <= 103/200 in the numerator and sqrt(s) > 1/2 below.
    check(-1 + F(1,3) + F(103,12000) + F(4,3) < F(1593,1000), "large d")
    for bits,J,r,s0,cap in [(2,7,F(1),F(1,3),F(33,20)),(10,9,F(36,25),F(49,100),F(1593,1000))]:
        crosscheck(bits,J,r)
        for s in (s0,F(103,200)):
            check(bits+J-1<=18, "maximum suffix length")
            verify(bits,J,r,s,cap)
        R = F(36,25) if r==1 else F(3,2)
        lo,hi = log_bounds(R)
        check((R*R-1)/(6*lo) < F(103,200),"upper s")
        if r==1:
            check((R*R-1)/(6*hi)>F(49,100), "lower s")
        bound = (1-1/R**2)/(2*hi*cap)
        check(bound>F(43005,100000),"final lower bound")
        print("R",R,"reciprocal exceeds",bound.numerator*10**9//bound.denominator,"billionths")
    print("PASS")


if __name__ == "__main__":
    main()
