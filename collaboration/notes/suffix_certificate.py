"""Pointwise finite suffix refinement of the Paper 2 certificate.

Run python3 -B collaboration/suffix_certificate.py. No sampling. Retain the
per-a contributions before the last sum in finite_window.frequency.
"""
from fractions import Fraction as R
from itertools import product
from math import isqrt
from finite_window import S, ERR, data, mul, phase, frequency, check
from effective_audit import endpoints, passes


def check_lifts():
    """Verify the common translation, the sign of the correction, and bins."""
    def affine(w):
        c = 0
        for i, bit in enumerate(w):
            c = (1+2*bit)*c+bit*2**i
        return c

    def source(w):
        m = 2**len(w)
        return -affine(w)*pow(3, -sum(w), m) % m

    cases = 0
    for L, M, s in [(4, 3, 2), (6, 2, 3), (8, 3, 1)]:
        n = L+M
        H, mod = 2**s, 2**(n+s)
        for u in product((0, 1), repeat=L):
            A, C = 3**sum(u), affine(u)
            X = -C*pow(A, -1, mod) % mod
            z = C*pow(mod, -1, A) % A
            check((z*mod-A*X-C) % (A*mod) == 0, "CRT phase sign")
            check(0 <= C < A*2**L, "correction width")
            for w in product((0, 1), repeat=M):
                B = A*3**sum(w)
                base = (X+2**L*pow(A, -1, mod)*source(w+(0,)*s)) % mod
                bins = set()
                for v in product((0, 1), repeat=s):
                    label = source(v)*pow(B, -1, H) % H
                    check((base+2**n*label) % mod == source(u+w+v), "shift")
                    bins.add(label)
                    cases += 1
                check(len(bins) == H, "permutation")
    print(cases, "exact suffix shifts and phase corrections")


def column(h, units, lower, prefixes):
    row = [(S, 0)]
    for i, factors in enumerate(units):
        nxt = row+[(0, 0)]
        for k, z in enumerate(row):
            if z == (0, 0):
                continue
            u, m = factors[k]
            x, y = mul(z, phase(h*u % m, m))
            a, b = nxt[k+1]
            nxt[k+1] = a+x, b+y
        nxt[:lower[i+1]] = [(0, 0)]*lower[i+1]
        row = nxt
    return [isqrt(x*x+y*y)+1+ERR*v for (x, y), v in zip(row, prefixes)]


def enclose():
    units, lower, P, D, N, kmin = data(512, 5)
    check(len(units) == 86 and kmin == 316, "cut")
    active = [a for a in range(len(P)) if P[a]*D[a]]
    check(active == list(range(39, 87)), "active counts")
    cap = 65536
    scale = 2**80
    weighted = [0]*len(P)
    peak = 0
    for h in range(1, cap):
        col = column(h, units, lower, P)
        total = sum(v*w for v, w in zip(col, D))
        if h in (1, 2, 31, 32, 8190, 63423, cap-1):
            check(total == frequency(h, units, lower, P, D), ("old sum", h))
        peak = max(peak, total)
        # 2*(1/(3h) + 1/65536), rounded up, covers both frequency signs.
        coeff = (2*scale+3*h-1)//(3*h)+2*scale//cap
        for a in active:
            weighted[a] += col[a]*coeff
        if h % 8192 == 0:
            print("Checked", h, flush=True)
    check(R(peak, S*N) < R("0.000000000265045"), "aggregate peak")
    # Use the binary-source arc of exact length 1/32, shifted by at
    # most 2^-431 by the prefix affine intercept.
    masses = {a: R(P[a]*D[a], N) for a in active}
    errors = {a: R(1, cap)+R(1, 2**431)+R(weighted[a], scale*S*P[a])
              for a in active}
    return masses, errors


def survivor_masses(n):
    """Distribution of a = J86 for the actual paired barrier at length n."""
    check(504 <= n <= 516, "common paired region")
    _, _, P, _, _, _ = data(512, 5)
    steps = set(endpoints(n))
    check(sorted(j for j in steps if j <= 86) == list(range(2, 87, 2)), "cuts")
    D = [1]*(n+1)
    powers = [3**a for a in range(n+1)]
    for j in range(n, 86, -1):
        if j in steps:
            D = [val if passes(n, j, powers[i]) else 0 for i, val in enumerate(D)]
        D = [x+y for x, y in zip(D, D[1:])]
    N = sum(x*y for x, y in zip(P, D))
    return {i: R(P[i]*D[i], N) for i in range(len(P)) if P[i]*D[i]}


def report(masses, errors):
    check(masses == survivor_masses(512), "independent suffix tally")
    avg = sum(masses[a]*errors[a] for a in errors)
    check(avg <= R(15259372, 10**12), "mean bound")
    for stop, err, omitted in [(71, 15292354, 1988671), (73, 15441504, 116852),
                               (75, 16662514, 4588), (78, 42556618, 15)]:
        check(all(errors[a] <= R(err, 10**12) for a in range(39, stop+1)),
              ("pointwise error", stop))
        check(sum(v for i, v in masses.items() if i > stop) <= R(omitted, 10**12),
              ("omitted mass", stop))
    print("Mean error upper in 1e-12 units", -(-avg*10**12//1))
    print("a, per-label error upper and omitted mass above a in 1e-12 units")
    for a in errors:
        bad = sum(v for i, v in masses.items() if i > a)
        print(a, -(-errors[a]*10**12//1), -(-bad*10**12//1))
    for tv in ("0.000245", "0.00025", "0.0003", "0.001", "0.01", "0.05"):
        end = min((a for a in errors if 16*errors[a] > R(tv)), default=87)-1
        bad = sum(v for i, v in masses.items() if i > end)
        print("TV <=", tv, "through", end, "tail above in 1e-12 units", -(-bad*10**12//1))
    for n in range(504, 517):
        law = survivor_masses(n)
        err = sum(law[a]*errors[a] for a in law)
        check(err <= R(15259372, 10**12), ("common mean", n))
        check(sum(v for i, v in law.items() if i > 73) <= R(126, 10**9),
              ("common omitted mass", n))
        print("n", n, "mean label error, mean TV in 1e-12 units",
              -(-err*10**12//1), -(-err*2**(516-n)*10**12//1))


if __name__ == "__main__":
    check_lifts()
    report(*enclose())
