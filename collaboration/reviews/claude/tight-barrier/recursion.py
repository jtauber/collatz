"""Computed version of the depth induction (5) in TightBarrier.md. Claude review.

Run: python3 -B recursion.py   (standard library only, single core)

U_0(m) = 2^m, U_j(m) = 2^m for m < 128, and for m >= 128, j >= 1
  U_j(m) = min(2^m, Surv(m, d) + sum over nonempty first-failure classes U_{j-1}(l)),
with d = 2.045 P_j(m). Given the class lemma of TightBarrier §2 (images of a class
lie in 2^l consecutive integers, clock i + (j-1)l <= jm), U_j(m) >= G_{jm}(2^m).
We compare U_j(m) with the right side of (5), 5*2^19 F(m) Z(P_j(m)), for
128 <= m <= MMAX and 1 <= j <= 6. Word counts are floats (exact enough here);
failure tests use floats, so this is a sanity check, not a proof.
A second part tracks survivors/(1.1e6 F(n)) at delta=0 for larger n.
"""
from math import log, log2, ceil

p = log(2) / log(3)
lam = 1 / p
theta = -(p * log2(p) + (1 - p) * log2(1 - p))
MMAX = 640


def F(n):
    return 2.0 ** (theta * n) / (1 + n) ** 1.5


def Pj(n, j):
    return n / 16 * (17 / 50) ** j


def Z(P):
    return (1 + P / 16) * 2 ** P


def decompose(n, delta):
    K = n // 12 + 1
    row = [1.0]
    ells = []
    for i in range(1, n + 1):
        row = [row[0] / 2] + [(x + y) / 2 for x, y in zip(row, row[1:])] + [row[-1] / 2]
        if i < 2 * K and i % 2:
            continue
        A = 6 + 2 * log2(1 + min(i, n - i)) + delta
        for c in range(i + 1):
            Dv = i - lam * c
            if Dv < A:
                break
            if row[c]:
                ells.append(ceil(n - Dv + 0.01))
                row[c] = 0.0
    return sum(row), ells  # survivor fraction of 2^n


U = {0: {m: 2.0 ** m for m in range(MMAX + 1)}}
for j in range(1, 7):
    U[j] = {}
    worst = (0, 0.0)
    for m in range(MMAX + 1):
        if m < 128:
            U[j][m] = 2.0 ** m
            continue
        frac, ells = decompose(m, 2.045 * Pj(m, j))
        val = min(2.0 ** m, frac * 2.0 ** m + sum(U[j - 1][l] for l in ells))
        U[j][m] = val
        rhs = 5 * 2 ** 19 * F(m) * Z(Pj(m, j))
        r = val / rhs
        if r > worst[1]:
            worst = (m, r)
    nontriv = [m for m in range(128, MMAX + 1) if 5 * 2 ** 19 * F(m) * Z(Pj(m, j)) < 2.0 ** m]
    first = nontriv[0] if nontriv else None
    last = U[j][MMAX] / (5 * 2 ** 19 * F(MMAX) * Z(Pj(MMAX, j)))
    print(f"j={j}: max_m U_j(m)/RHS(5) = {worst[1]:.4e} at m={worst[0]}; "
          f"RHS(5) < 2^m from m={first}; at m={MMAX}: {last:.3e} "
          f"(log2 U = {log2(U[j][MMAX]):.2f}, log2 RHS = {log2(5*2**19*F(MMAX)*Z(Pj(MMAX, j))):.2f})")

print("Survivors at delta=0 against 1.1e6 F(n):")
for n in (128, 256, 512, 1024, 2048, 3000):
    frac, _ = decompose(n, 0.0)
    ratio = 2.0 ** (log2(frac) + n - theta * n + 1.5 * log2(1 + n))  # survivors / F(n)
    print(f"  n={n:>5}: survivors/(1.1e6 F(n)) = {ratio / 1.1e6:.4e}, survivors/F(n) = {ratio:.2f}")
