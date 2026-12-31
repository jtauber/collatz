"""Independent integer checks of exits.md, sections 2, 3, 5 and 6.

Written from the statements in exits.md, without reusing exits.py.
Standard library only. Writes nothing; prints results.

Quantities (all starts and exits positive odd):
  first exit of x <= Y: first odd-map iterate above Y (none if a cycle
  is reached first); gain 3^k / 2^s for k odd steps and s halvings.
  e_Y(y) = max gain / y over all starts exiting at y,
  a_Y(y) = same over paths of at most n = floor(log_3 Y) odd steps,
  d_Y(y) = same over eligible starts.
  P_Y = sum e, A_Y = sum a, D_Y = sum d, J_Y(R) = sum (e - R/y)_+.
"""
import sys
import time
from decimal import Decimal, getcontext
from fractions import Fraction as F

getcontext().prec = 50


def odd_step(x):
    """Odd map: (3x+1) / 2^v, returning (image, v)."""
    t = 3 * x + 1
    v = 0
    while t % 2 == 0:
        t //= 2
        v += 1
    return t, v


def eligible(x):
    """Gain strictly above one at every shortcut time 1..floor(log2 x).

    Implemented on the odd-map blocks: within a block of valuation v
    starting at gain g, the shortcut gains are g*3/2, g*3/4, ..., g*3/2^v.
    """
    m = x.bit_length() - 1
    t, k, s, z = 0, 0, 0, x   # t = shortcut time used so far
    if z % 2 == 0:
        return m == 0
    while t < m:
        z, v = odd_step(z)
        for i in range(1, v + 1):
            t += 1
            if t > m:
                return True
            # gain at this shortcut time: 3^(k+1) / 2^(s+i)
            if 3 ** (k + 1) <= 2 ** (s + i):
                return False
        k += 1
        s += v
    return True


def log3floor(Y):
    n, p = 0, 1
    while 3 * p <= Y:
        n += 1
        p *= 3
    return n


def first_exit(x, Y):
    """Return (y, k, s) or None if the orbit repeats before exceeding Y."""
    z, k, s = x, 0, 0
    seen = set()
    while z <= Y:
        if z in seen:
            return None
        seen.add(z)
        z, v = odd_step(z)
        k += 1
        s += v
    return z, k, s


def exits(Y, elig):
    """Maps y -> max gain (Fraction) for all, short, eligible."""
    n = log3floor(Y)
    E, A, Dd = {}, {}, {}
    for x in range(1, Y + 1, 2):
        r = first_exit(x, Y)
        if r is None:
            continue
        y, k, s = r
        g = F(3 ** k, 2 ** s)
        if g > E.get(y, 0):
            E[y] = g
        if k <= n and g > A.get(y, 0):
            A[y] = g
        if elig[x] and g > Dd.get(y, 0):
            Dd[y] = g
    return E, A, Dd


def dsum(d):
    return sum((Decimal(g.numerator) / Decimal(g.denominator * y)
                for y, g in d.items()), Decimal(0))


def check_split_and_merge(Ymax, elig):
    """(5) at every boundary 1..Ymax, and the (9) update, exactly."""
    prev = {}          # eligible exit weights g/y at boundary Y-1, as Fractions
    for Y in range(1, Ymax + 1):
        E, A, Dd = exits(Y, elig)
        for y, g in E.items():
            assert g == max(A.get(y, 0), Dd.get(y, 0)), (Y, y)
            assert g >= F(3, 2)
            assert y > Y and y <= (3 * Y + 1) // 2
        cur = {y: g / y for y, g in Dd.items()}
        # (9): from prev (boundary Y-1) to cur (boundary Y), z = Y.
        z = Y
        if z % 2 == 0:
            assert cur == prev, Y
        else:
            a = prev.get(z, F(0))
            b = F(1, z) if elig[z] else F(0)
            c = max(a, b)
            r = first_exit(z, z)      # first iterate above z
            if r is None:
                q, d, v = F(0), F(0), None
            else:
                v, k, s = r
                q = F(z * 3 ** k, 2 ** s * v)
                d = prev.get(v, F(0))
            assert 0 <= q <= 1
            # the predicted new state
            pred = dict(prev)
            pred.pop(z, None)
            if v is not None and q * c > d:
                pred[v] = q * c
            pred = {key: w for key, w in pred.items() if w > 0}
            assert pred == cur, Y
            loss = min(a, b) + (1 - q) * c + min(q * c, d)
            # change in D restricted to the keys that moved
            keys = {z} | ({v} if v is not None else set())
            before = sum((prev.get(t, F(0)) for t in keys), F(0))
            after = sum((cur.get(t, F(0)) for t in keys), F(0))
            assert before + b - after == loss, Y
            assert min(a, b) >= 0 and (1 - q) * c >= 0 and min(q * c, d) >= 0
        prev = cur
    return True


def main():
    t0 = time.time()
    Ymax_table = 59049
    elig = [False] * (Ymax_table + 1)
    for x in range(1, Ymax_table + 1):
        elig[x] = eligible(x)
    # eligible counts per dyadic shell, to compare with the survival recursion
    shells = {}
    for x in range(1, Ymax_table + 1):
        if elig[x]:
            j = x.bit_length() - 1
            shells[j] = shells.get(j, 0) + 1
    print("eligible counts in [2^j, 2^(j+1)), j=0..14:",
          [shells.get(j, 0) for j in range(15)])
    t1 = time.time()
    check_split_and_merge(5000, elig)
    print(f"(5) and (9) hold exactly at every boundary Y=1..5000 "
          f"({time.time()-t1:.1f} s)")
    print("Y  P_Y  A_Y(short)  D_Y  overlap  sum e^2")
    for Y in (729, 2187, 6561, 19683, 59049):
        E, A, Dd = exits(Y, elig)
        P, Asum, D = dsum(E), dsum(A), dsum(Dd)
        overlap = sum((Decimal(min(A.get(y, 0), Dd.get(y, 0)).numerator) /
                       Decimal(min(A.get(y, 0), Dd.get(y, 0)).denominator * y)
                       for y in E if min(A.get(y, 0), Dd.get(y, 0)) > 0),
                      Decimal(0))
        sq = sum(((Decimal(g.numerator) / Decimal(g.denominator * y)) ** 2
                  for y, g in E.items()), Decimal(0))
        assert abs(P - (Asum + D - overlap)) < Decimal(10) ** -40
        print(Y, f"{P:.10f}", f"{Asum:.10f}", f"{D:.10f}", f"{overlap:.10f}",
              f"{sq:.10f}")
        # (6): J_Y(R) - D_Y between -sum_K min(1/x, R/Y) and 2/R
        for R in (2, 8, 32, 128):
            J = sum((max(Decimal(g.numerator) / Decimal(g.denominator * y)
                         - Decimal(R) / y, Decimal(0)) for y, g in E.items()),
                    Decimal(0))
            low = sum((min(Decimal(1) / x, Decimal(R) / Y)
                       for x in range(1, Y + 1, 2) if elig[x]), Decimal(0))
            assert -low <= J - D <= Decimal(2) / R
            print(f"   R={R:4d}  J={J:.8f}  J-D={J-D:+.8f}  "
                  f"bounds [{-low:.6f}, {Decimal(2)/R:.6f}]")
    print(f"total {time.time()-t0:.1f} s")


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
