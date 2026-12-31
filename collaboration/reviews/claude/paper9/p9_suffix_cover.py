"""Independent check of Paper 9, Section 3.2 (suffix test and interval cover).

Written by Claude for the Paper 9 review. Shares no code with the supplement.

Method.
 * Suffix test: carry the real value of the current q as an affine function
   alpha*d + beta of the top value d, and its known 2-adic residue as an
   integer modulo 2^r.  Strip deepest letters l = v_2(3q+2), truncating at the
   remaining precision.  Each step gives the necessary inequalities
   alpha*d + beta >= 0 and (prefix gain) <= g/R0.
 * Cover: instead of bisection, an exact sweep in d over [0,3].  Every positive
   part (f)_+ of a non-mandatory term is bounded by f itself on a rational inner
   enclosure of its positivity interval, by an exact rational constant on the
   two tiny margins, and by 0 outside a rational outer enclosure.  On each
   elementary interval the bound is one concave quadratic, maximised exactly.
   The mandatory term 1 - s Q(d) is always included with its sign.
 * Tail (10) for classes j >= J with an exact rational upper bound for 1/sqrt(s).
All arithmetic is exact (fractions.Fraction).  Writes the restriction table to
p9_restrictions.txt for a separate comparison with the supplement.
"""
from fractions import Fraction as F
from math import isqrt
import sys
import time


def v2(n):
    return (n & -n).bit_length() - 1


def restriction(j, i, rho, b, R0):
    """None if index (j,i) is impossible for top residue rho mod 2^b; else the
    least d allowed (a Fraction).  Never reads more than b+j bits."""
    h = 1 << j
    r = b + j
    mod = 1 << r
    res = (h * rho + 2 * i) % mod
    alpha, beta = F(h), F(2 * i)          # real q = alpha*d + beta
    lb = -beta / alpha
    ratio = F(1, h)                       # (prefix gain) / g
    letters = 0
    while r > 0:
        z = (3 * res + 2) % (1 << r)
        l = r if z == 0 else v2(z)
        assert 1 <= l <= r
        letters += 1
        alpha = alpha * 3 / (1 << l)
        beta = (3 * beta + 2) / (1 << l) - 1
        ratio = ratio * (1 << l) / 3
        if ratio * R0 > 1:                # prefix gain > g/R0 >= H0
            return None, letters
        lb = max(lb, -beta / alpha)
        if l == r:                        # precision exhausted: stop
            break
        res = ((z >> l) - 1) % (1 << (r - l))
        r -= l
    return lb, letters


def sqrt_bounds(x, bits=80):
    """Rational lo <= sqrt(x) <= hi for a positive Fraction x."""
    scale = 1 << (2 * bits)
    n = x.numerator * scale // x.denominator
    lo = F(isqrt(n), 1 << bits)
    hi = F(isqrt(n) + 2, 1 << bits)
    assert lo * lo <= x <= hi * hi
    return lo, hi


def Qf(x):
    return x * x - x


def tail_bound(J, s):
    a = F(1, 1 << J)
    rlo, _ = sqrt_bounds(s)
    return F(4, 3) * a * a + F(4, 15) * s * a ** 4 + F(4, 3) * a / rlo


def quad_coeffs(h, i, s):
    """f(d) = h^-2 - s h^-4 Q(h d + 2 i) = A d^2 + B d + C."""
    h2, h4 = F(1, h * h), F(1, h ** 4)
    A = -s * h4 * h * h
    B = -s * h4 * (4 * h * i - h)
    C = h2 - s * h4 * (4 * i * i - 2 * i)
    return A, B, C


def cover_residue(rho, b, J, R0, s, dmax=F(3)):
    """Upper bound for sup over d in [0,dmax] of the Section 3.2 bound, for one
    residue; None if the residue is impossible.  Returns (value, argmax d)."""
    th0, _ = restriction(0, 0, rho, b, R0)
    if th0 is None or th0 > dmax:
        return None
    dmin = max(F(0), th0)
    pieces = []      # (lo, hi, (A,B,C,K))
    # mandatory term with its sign
    pieces.append((dmin, dmax, (-s, s, F(1), F(0))))
    for j in range(1, J):
        h = 1 << j
        w2 = F(1, 4) + F(h * h) / s
        wlo, whi = sqrt_bounds(w2)
        margin = s * F(1, h ** 4) * (w2 - wlo * wlo)
        A, B, C = quad_coeffs(h, 0, s)
        for i in range(-(3 * h) // 2, h + 1):
            th, _ = restriction(j, i, rho, b, R0)
            if th is None or th > dmax:
                continue
            A, B, C = quad_coeffs(h, i, s)
            olo = (F(1, 2) - whi - 2 * i) / h
            ohi = (F(1, 2) + whi - 2 * i) / h
            ilo = (F(1, 2) - wlo - 2 * i) / h
            ihi = (F(1, 2) + wlo - 2 * i) / h
            t = max(th, dmin)
            segs = [(max(t, olo), max(t, ilo), (F(0), F(0), F(0), margin)),
                    (max(t, ilo), max(t, ihi), (A, B, C, F(0))),
                    (max(t, ihi), max(t, ohi), (F(0), F(0), F(0), margin))]
            for lo, hi, co in segs:
                lo, hi = max(lo, dmin), min(hi, dmax)
                if lo < hi:
                    pieces.append((lo, hi, co))
    pts = sorted({p for lo, hi, _ in pieces for p in (lo, hi)} | {dmin, dmax})
    idx = {p: n for n, p in enumerate(pts)}
    diff = [[F(0)] * 4 for _ in range(len(pts) + 1)]
    for lo, hi, co in pieces:
        a, z = idx[lo], idx[hi]
        for c in range(4):
            diff[a][c] += co[c]
            diff[z][c] -= co[c]
    run = [F(0)] * 4
    best, arg = None, None
    for n in range(len(pts) - 1):
        for c in range(4):
            run[c] += diff[n][c]
        lo, hi = pts[n], pts[n + 1]
        A, B, C, K = run
        assert A < 0
        d = -B / (2 * A)
        d = min(max(d, lo), hi)
        val = A * d * d + B * d + C + K
        if best is None or val > best:
            best, arg = val, d
    return best, arg


def main():
    t0 = time.time()
    out = []
    # The d >= 3 case: mandatory term <= 1 - 6 s <= -1, all other top words
    # negative, (10) with J = 1 for the rest; must be below both caps.
    for s in (F(1, 3), F(103, 200)):
        val = 1 - 6 * s + tail_bound(1, s)
        out.append(f"d>=3, s={s}: bound {float(val):.9f} (< 1593/1000: {val < F(1593, 1000)})")
        assert val < F(1593, 1000)
    # Restriction table, written for the comparison script.
    count = 0
    with open(sys.argv[1] if len(sys.argv) > 1 else "p9_restrictions.txt", "w") as fh:
        for b, J, R0 in ((2, 7, F(1)), (10, 9, F(36, 25))):
            maxletters = 0
            for rho in range(0, 1 << b, 4):
                for j in range(J):
                    h = 1 << j
                    for i in (range(-(3 * h) // 2, h + 1) if j else (0,)):
                        th, nl = restriction(j, i, rho, b, R0)
                        maxletters = max(maxletters, nl)
                        fh.write(f"{b} {rho} {j} {i} {th}\n")
                        count += 1
            out.append(f"b={b} J={J} R0={R0}: max letters read {maxletters} (<= 18: {maxletters <= 18})")
            assert maxletters <= 18
    out.append(f"restrictions written: {count}")
    caps = {(2, 7): F(33, 20), (10, 9): F(1593, 1000)}
    for b, J, R0, svals in ((2, 7, F(1), (F(1, 3), F(103, 200))),
                            (10, 9, F(36, 25), (F(49, 100), F(103, 200)))):
        for s in svals:
            tb = tail_bound(J, s)
            best, where, live = None, None, 0
            for rho in range(0, 1 << b, 4):
                r = cover_residue(rho, b, J, R0, s)
                if r is None:
                    continue
                live += 1
                if best is None or r[0] > best:
                    best, where = r[0], (rho, r[1])
            total = best + tb
            cap = caps[(b, J)]
            out.append(f"b={b} J={J} R0={R0} s={s}: live residues {live}, "
                       f"sup of finite part {float(best):.10f} at residue {where[0]}, d={float(where[1]):.8f}; "
                       f"tail {float(tb):.10f}; total {float(total):.10f}; cap {cap} "
                       f"margin {float(cap - total):.3e}; below cap: {total < cap}")
            assert total < cap
    out.append(f"elapsed {time.time() - t0:.1f} s")
    out.append("PASS")
    print("\n".join(out))


if __name__ == "__main__":
    main()
