"""Independent exact check of the energies, increments, cap masses,
interaction densities and moments in collision/manuscript.md.

Written from the manuscript's statements, not from supplement/energy.py.

Method for rho_n: the prepend recursion rho_{n+1}(y) = sum_e 3*2^-e rho_n((2^e y-1)/3)
over e with 2^e y = 1 mod 3.  The argument depends on e only through
2^e mod 3^{n+1}, which has period P = 2*3^n, so the infinite sum over e is
grouped into P classes with factor 1/(1-2^-P).  Everything is kept as
integer numerators over one common integer denominator.
"""
from fractions import Fraction as Q
import math
import sys
import time


def next_density(num, den, n):
    """num/den is rho_n on residues mod 3^n.  Return rho_{n+1}."""
    M = 3 ** (n + 1)
    m = 3 ** n
    P = 2 * m  # order of 2 modulo 3^(n+1)
    out = [0] * M
    for y in range(M):
        if y % 3 == 0:
            continue
        acc = 0
        z = y
        for _ in range(P):           # e = 1..P, Horner for sum 2^(P-e) x_e
            z = (2 * z) % M
            acc <<= 1
            if z % 3 == 1:
                acc += num[(z - 1) // 3 % m]
        out[y] = 3 * acc
    return out, den * (2 ** P - 1)


def branch_square_sum(num, den, n):
    """Pointwise sum_e (L_e rho_{n})^2 on residues mod 3^{n+1}, exact.

    Squares are summed before grouping: within one class e = e0 mod P the
    weights are 4^-e, giving 4^-e0/(1-4^-P)."""
    M = 3 ** (n + 1)
    m = 3 ** n
    P = 2 * m
    out = []
    for y in range(M):
        if y % 3 == 0:
            out.append(Q(0))
            continue
        acc = 0
        z = y
        for _ in range(P):
            z = (2 * z) % M
            acc <<= 2
            if z % 3 == 1:
                acc += num[(z - 1) // 3 % m] ** 2
        out.append(Q(9 * acc, (4 ** P - 1) * den * den))
    return out


def cap_mass(j):
    """P(A_i <= 1 for all i <= j) under letters 2^-e, i.e. 2^{d_i} >= 3^i."""
    # exact thresholds: smallest d with 2^d >= 3^i
    need = [0] + [next(d for d in range(2 * i + 2) if 2 ** d >= 3 ** i)
                  for i in range(1, j + 1)]
    top = need[j]
    states = {0: Q(1)}  # d values below top; 'safe' lumps d >= top
    safe = Q(0)
    for i in range(1, j + 1):
        new = {}
        for d, p in states.items():
            # letters taking d to d+e; e >= top-d lands in safe
            for e in range(1, top - d):
                dd = d + e
                if dd >= need[i]:
                    new[dd] = new.get(dd, Q(0)) + p * Q(1, 2 ** e)
            safe_e = top - d  # e >= safe_e gives d+e >= top >= need[i]
            safe += p * Q(1, 2 ** (safe_e - 1))
        states = new
    return safe + sum(states.values(), Q(0))


def main(N):
    t0 = time.time()
    num, den = [1], 1
    rhos = [(num, den)]
    E = [Q(1)]
    print('n  E_n (exact -> 9 places)  D_{n-1}  cap mass P(max A_i<=1, i<=n)')
    for n in range(1, N + 1):
        num, den = next_density(num, den, n - 1)
        rhos.append((num, den))
        m = 3 ** n
        assert sum(num) == m * den, 'mass'
        # projection: summing over the top digit gives 3 rho_{n-1}
        pn, pd = rhos[n - 1]
        for y in range(3 ** (n - 1)):
            assert Q(sum(num[y::3 ** (n - 1)]), den) == 3 * Q(pn[y], pd), 'projection'
        En = Q(sum(x * x for x in num), m * den * den)
        E.append(En)
        print(n, format(float(En), '.9f'), format(float(En - E[n - 1]), '.9f'),
              cap_mass(n), f'  [{time.time() - t0:.1f}s]')
        sys.stdout.flush()
    assert E[1] == Q(5, 3) and E[2] == Q(15, 7)
    print('E_1 = 5/3 and E_2 = 15/7 exactly')
    D = [E[n + 1] - E[n] for n in range(N)]
    print('increments fall then rise:', D[0] > D[1] > D[2] < D[3])

    # Martingale orthogonality: ||rho_n - rho_{n-1}||^2 = D_{n-1}
    for n in range(1, N + 1):
        num, den = rhos[n]
        pn, pd = rhos[n - 1]
        m = 3 ** n
        s = sum((Q(num[y], den) - Q(pn[y % 3 ** (n - 1)], pd)) ** 2 for y in range(m)) / m
        assert s == D[n - 1], ('orth', n)
    print('orthogonality ||rho_n - rho_{n-1}||_2^2 = D_{n-1} exact for n <= %d' % N)

    # Pointwise interaction J_n = rho_n^2 - sum_e (L_e rho_{n-1})^2 >= 0, int J_n = D_{n-1}
    J = {}
    for n in range(1, min(N, 6) + 1):
        pn, pd = rhos[n - 1]
        sq = branch_square_sum(pn, pd, n - 1)
        num, den = rhos[n]
        Jn = [Q(num[y], den) ** 2 - sq[y] for y in range(3 ** n)]
        assert min(Jn) >= 0
        assert sum(Jn) / 3 ** n == D[n - 1], ('J', n)
        # each branch square is at most rho^2, and the diagonal is the tilted mass of E_{n-1}
        assert sum(sq) / 3 ** n == E[n - 1]
        J[n] = Jn
    print('J_n >= 0 pointwise and int J_n = D_{n-1} exact for n <= %d' % min(N, 6))

    # Split law (20) as unconditional masses: P(K_n=k, C_n) for k<n is
    # sum_{|w|=k} P(w)^2 * P(suffixes collide mod 3^{n-k} with distinct first letters)
    # = 3^-k * 3^-(n-k) D_{n-k-1}  (sum_e 4^-e = 1/3 per shared letter).
    for n in range(1, N + 1):
        tot = Q(0)
        for k in range(n):
            tot += Q(1, 3 ** k) * Q(1, 3 ** (n - k)) * D[n - k - 1]
        tot += Q(1, 3 ** n)  # K_n = n: all n letters shared
        assert tot == E[n] / 3 ** n, ('split total', n)
    print('sum over k of the split masses equals P(C_n) = 3^-n E_n for n <= %d' % N)

    # Normalised moments lambda_p^-n int rho_n^p increase from 1 (section 7)
    for p in (3, 4, 5):
        lam = Q(3 ** (p - 1), 2 ** p - 1)
        prev = Q(1)
        row = []
        for n in range(1, N + 1):
            num, den = rhos[n]
            mom = Q(sum(x ** p for x in num), 3 ** n * den ** p) / lam ** n
            assert mom > prev
            prev = mom
            row.append(format(float(mom), '.6f'))
        print(f'p={p} normalised moments:', *row)
    for p in (2.25, 2.5):
        lam = 3 ** (p - 1) / (2 ** p - 1)
        row = []
        prev = 1.0
        for n in range(1, N + 1):
            num, den = rhos[n]
            vals = [x / den for x in num]
            mom = sum(v ** p for v in vals) / 3 ** n / lam ** n
            assert mom >= prev * (1 - 1e-12)
            prev = mom
            row.append(format(mom, '.6f'))
        print(f'p={p} normalised moments (float):', *row)
    print(f'energy_check PASS  [{time.time() - t0:.1f}s]')
    return rhos, E, J


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
