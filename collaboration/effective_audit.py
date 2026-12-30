"""Arithmetic and finite independent checks for EffectiveWindow.md (v3).

Python 3.9+. No floating point decisions. This is a diagnostic program,
not a formal proof of the limiting estimates or the two-logarithm theorem.
"""
from fractions import Fraction as Q
from functools import lru_cache


def check(ok, name):
    if not ok:
        raise AssertionError(name)


@lru_cache(None)
def log_bounds(x):
    """Enclose ln(x) for rational 1 <= x <= 3 by the atanh series."""
    check(1 <= x <= 3, x)
    y = (Q(x)-1)/(x+1)
    terms = 48
    lo = 2*sum(y**j/j for j in range(1, 2*terms, 2))
    tail = 2*y**(2*terms+1)/((2*terms+1)*(1-y*y))
    return lo, lo+tail


def constants():
    a, b = log_bounds(2)
    c, d = log_bounds(3)
    p0, p1 = Q(63, 100), Q(631, 1000)
    th = Q(94, 100)
    check(p0 < a/d < b/c < p1, "tilt")
    check(Q(1584, 1000) < c/b < d/a < Q(1585, 1000), "slope, odds")
    # H(p) decreases on [1/2,1].
    check((p1*log_bounds(1/p1)[0]+(1-p1)*log_bounds(1/(1-p1))[0])/b > th,
          "entropy")
    check(2*(41*1025)**2 < 2**32 and 2*31**2 < 64**2, "stopping")
    check(12*p1 < 8 and 2*p1/a < 2 and 8+2*b < 10, "barrier")
    check(48*(12*10*4)**2 < 2**28, "three pieces")
    # exp(-1/10) <= 10/11, by exp(x) >= 1+x.
    check(log_bounds(Q(100, 59))[0] > Q(1, 2), "geometric decay")
    r = Q(10, 11)
    geom = 2/(1-r) + r/(1-r)**2
    check(geom < 256 and 72/Q(58, 100)**8 + geom < 2**14, "tails")
    check(72/c**2 < 60 and d+Q(2, 5) < 2, "valuation constants")
    check(13*(8000+2) < 2**17 and 17*b < 80, "log loss at L=8000")
    check(4**2+9**2 == 97 and 4*(1-p1)*Q(99, 100)/97 > Q(1, 70),
          "separated carries")
    check(4*(1-p0)/97 < a, "one missing edge")
    check((p0*(2-2*p1))**2 > Q(1, 5), "pair variance")
    check(b/50 < Q(1, 70) and 2*Q(4, 50)**2 > Q(1, 80), "bins")
    check(3*(2**46 + 2**47)*2**14 + 2**54 < 2**66, "exceptions")
    check(4*c > 6*b and 32*(1+1/(2*th-1))/2**9 < Q(1, 4), "recurrence")
    check((Q(1, 32)+Q(29, 50))*d/a < Q(39, 40), "second window")
    check(th*a/40 > Q(1, 62) and th*a > log_bounds(Q(3, 2))[1], "total count")
    check(36*2**62 + 2**66 < 2**68, "survivor cost")
    check(12+2*log_bounds(Q(65,64))[1]/a+12 < Q(128,5), "barrier at n=128")
    check(1/(33*a) < Q(1,5), "barrier derivative")
    check(Q(1, 10)*Q(4, 9)*Q(3, 2) <= Q(1, 15), "maximum shift")
    check(th*Q(3, 2) > Q(5, 4) and p1*Q(3, 2) < 1, "shift covers depth")
    check(Q(58,100)**5 > Q(1,16) and Q(1,12) < a/5, "shifted tilt")
    check(1/b-1/log_bounds(Q(9,4))[0] > Q(1,5), "clock slack")
    check(Q(1,80) < log_bounds(Q(3,2))[0], "rounding the window")
    check(Q(1,70)-b/50 > Q(2,5000), "averaged label bound")
    check(Q(1,70)-b/52 > Q(1,2080)+Q(1,2500), "compression exponent")
    check(8000 < 2080*6*a, "small U branch")
    check(68*80 < 96*79, "loss at the floor")
    check(5*2**60+25*2**62+2**54 < 2**67, "joint exceptions")
    print("Scalar inequalities passed using rational enclosures.")


def endpoints(n):
    k = n//12+1
    return [*range(2, 2*k+1, 2), *range(2*k+1, n+1)]


def passes(n, i, power3):
    return 2**i < 4096*(1+min(i, n-i))**2*power3


def phase_test(n, t):
    """Check the single arc and swap identities for each parity word."""
    H = 2**t
    tests = set(endpoints(n))
    seen = set()
    kept = [0]*(n+1)
    for s in range(2**n):
        y, k, word, c, keep = s, 0, 0, 0, True
        for i in range(n):
            if y % 2:
                k += 1
                word += 1 << i
                c = 3*c + (1 << i)
                y = (3*y + 1)//2
            else:
                y //= 2
            if i+1 in tests:
                keep &= passes(n, i+1, 3**k)
        seen.add(word)
        m = 3**k
        check((y << n) == m*s+c, (s, "identity"))
        if not keep:
            continue
        kept[k] += 1
        z = c*pow(2, -n-t, m) % m
        for block in (0, 1, 2**50+7):
            x = s + (block << n)
            v = (y+block*m) % H
            gamma = v*pow(m, -1, H) % H
            check(((H*z+gamma*m) << n) % (H*m << n) ==
                  (x*m+c) % (H*m << n), (s, block, "arc"))
        for i in range(0, 2*(n//12+1), 2):
            pair = (word >> i) & 3
            if pair not in (1, 2):
                continue
            j = bin(word % (1 << i)).count("1")+1
            c2 = c+(1 if pair == 1 else -1)*(1 << i)*3**(k-j)
            dz = (c2-c)*pow(2, -n-t, m) % m
            check(dz == (1 if pair == 1 else -1)*pow(2, i-n-t, 3**j)*3**(k-j) % m,
                  (s, i, "phase"))
    check(len(seen) == 2**n, "parity bijection")
    check(kept == envelope(n, t, 0), "transfer operator at frequency zero")
    print(f"n={n} t={t}: {sum(kept)} survivors, all phases checked.")


def envelope(n, t, h):
    """Integer upper bounds by final weight for an absolute Fourier sum.

    With h=0 this counts the paired-barrier survivors exactly. Otherwise use
    cos(pi*z) <= 1-4*z*z and round each total mixed contribution upwards.
    """
    powers = [3**k for k in range(n+2)]
    base = h*pow(2, -n-t, powers[-1]) % powers[-1]
    row = [1]
    i = 0
    for end in endpoints(n):
        nxt = [0]*(end+1)
        for k, count in enumerate(row):
            if not count:
                continue
            nxt[k] += count
            nxt[k+end-i] += count
            if end-i == 2:
                m = powers[k+1]
                residue = (base << i) % m
                u = min(residue, m-residue)
                nxt[k+1] += 2*count - (8*count*u*u)//(m*m)
        row = [v if v and passes(n, end, powers[k]) else 0 for k, v in enumerate(nxt)]
        i = end
    return row


def finite_estimate(n, t):
    """Bound the most crowded bin over all classes, summed over weights.

    Each weight can select a different bin. The arc bound in (8) applies
    for k >= 7. Use the full count for smaller weights. All ceilings are upwards.
    """
    H = 2**t
    sizes = envelope(n, t, 0)
    majorant = [H*v for v in sizes]
    for h in range(1, H):
        for k, v in enumerate(envelope(n, t, h)):
            majorant[k] += 2*(H-h)*v
    peak = sum(min(v, (3*w+H*H-1)//(H*H)) if k >= 7 else v
               for k, (v, w) in enumerate(zip(sizes, majorant)))
    total = sum(sizes)
    print(f"n={n} t={t}: one selected continuation per weight in any translate"
          f" takes <= {(10**6*peak+total-1)//total} ppm of survivors.")
    return peak, total


if __name__ == "__main__":
    constants()
    for n, t in [(9, 3), (16, 5)]:
        phase_test(n, t)
    for n, t in [(128, 3), (256, 4), (512, 5)]:
        finite_estimate(n, t)
