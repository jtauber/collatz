"""Independent exact counts for window-finite.md, Section 2.4 and Corollary 1.

Written from the statements in the draft, not from its scripts.
Python 3 standard library, exact integers and fractions.

Survival test at date i with odd count J (n >= 128):
    i - log2(3) J < 12 + 2 log2(1 + min(i, n - i))
which is equivalent to 2^i < 4096 (1 + r)^2 3^J  (exact integer test).
Test dates: 2, 4, ..., 2K (K = n//12 + 1), then every date 2K+1, ..., n.
"""
from fractions import Fraction as Fr
import math
import sys

CUT = 86


def passes(n, i, J):
    r = min(i, n - i)
    return 2**i < 4096 * (1 + r)**2 * 3**J


def dates(n):
    K = n // 12 + 1
    return set(range(2, 2 * K + 1, 2)) | set(range(2 * K + 1, n + 1))


def prefix_counts(n):
    """P[a] = number of u in {0,1}^86 with weight a passing all tests <= 86."""
    ds = dates(n)
    row = {0: 1}
    for i in range(1, CUT + 1):
        new = {}
        for J, c in row.items():
            new[J] = new.get(J, 0) + c
            new[J + 1] = new.get(J + 1, 0) + c
        if i in ds:
            new = {J: c for J, c in new.items() if passes(n, i, J)}
        row = new
    return row


def suffix_counts(n):
    """D[a] = number of w in {0,1}^(n-86) such that, starting from count a at
    date 86, all tests at dates 87..n pass.  Computed forwards from each a,
    by a different route from the draft (which runs backwards)."""
    ds = dates(n)
    D = {}
    for a in range(0, CUT + 1):
        row = {a: 1}
        for i in range(CUT + 1, n + 1):
            new = {}
            for J, c in row.items():
                new[J] = new.get(J, 0) + c
                new[J + 1] = new.get(J + 1, 0) + c
            if i in ds:
                new = {J: c for J, c in new.items() if passes(n, i, J)}
            row = new
            if not row:
                break
        D[a] = sum(row.values())
    return D


def brute_small(n=128):
    """Cross-check the DP survivor count against an independent DP over all
    dates for the same n (no prefix/suffix split)."""
    ds = dates(n)
    row = {0: 1}
    for i in range(1, n + 1):
        new = {}
        for J, c in row.items():
            new[J] = new.get(J, 0) + c
            new[J + 1] = new.get(J + 1, 0) + c
        if i in ds:
            new = {J: c for J, c in new.items() if passes(n, i, J)}
        row = new
    return sum(row.values())


def main():
    out = []
    pr = out.append
    P = prefix_counts(512)
    pr("P_a nonzero for a in [%d, %d]" % (min(P), max(P)))
    pr("P_86 = %d" % P.get(86, 0))
    for n in (504, 512, 516):
        assert all(prefix_counts(n)[a] == P[a] for a in P), n
    pr("prefix counts identical for n = 504, 512, 516")
    full = brute_small(512)
    Ds = {}
    for n in range(504, 517):
        Ds[n] = suffix_counts(n)
    D = Ds[512]
    N512 = sum(P[a] * D[a] for a in P)
    assert N512 == full, "split count disagrees with full DP"
    pr("survivors at n=512 (split == unsplit DP): %d" % N512)
    pr("digits: %d" % len(str(N512)))
    ratio = Fr(N512, 2**512)
    pr("survivors / 2^512 = %.6e" % float(ratio))
    # F(n) comparison with (3.4)
    p = 1 / math.log2(3)
    theta = -p * math.log2(p) - (1 - p) * math.log2(1 - p)
    log2F = theta * 512 - 1.5 * math.log2(513)
    pr("log2 N512 = %.4f, log2 F(512) = %.4f, log2(N/F) = %.4f"
       % (math.log2(N512), log2F, math.log2(N512) - log2F))
    active = sorted(a for a in P if P[a] * D[a])
    pr("active a at n=512: %d..%d" % (active[0], active[-1]))
    m = {a: Fr(P[a] * D[a], N512) for a in active}
    for stop in (71, 73, 75, 78):
        tail = sum(v for a, v in m.items() if a > stop)
        pr("n=512 mass above %d: %.6e  (exact upper in 1e-12 units: %d)"
           % (stop, float(tail), -(-tail * 10**12 // 1)))
    worst = 0
    for n in range(504, 517):
        Dn = Ds[n]
        Nn = sum(P[a] * Dn[a] for a in P)
        tail = Fr(sum(P[a] * Dn[a] for a in P if a > 73), Nn)
        worst = max(worst, tail)
        lo = min(a for a in P if P[a] * Dn[a])
        pr("n=%d survivors=%.6e  min a=%d  mass a>73 = %.6e"
           % (n, Nn, lo, float(tail)))
    pr("max over 504..516 of mass a>73: %.6e (< 1.26e-7: %s)"
       % (float(worst), worst < Fr(126, 10**9)))
    # write masses for the C/Fourier stage
    with open("wf_masses.txt", "w") as f:
        for n in range(504, 517):
            Dn = Ds[n]
            Nn = sum(P[a] * Dn[a] for a in P)
            for a in sorted(P):
                if P[a] * Dn[a]:
                    f.write("%d %d %d %d %d\n" % (n, a, P[a], P[a] * Dn[a], Nn))
    print("\n".join(out))


if __name__ == "__main__":
    main()
