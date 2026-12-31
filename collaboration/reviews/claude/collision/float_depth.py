"""Floating-point extension of energy_check.py to larger depth.

rho_{n+1}(y) = sum_{e>=1} 3*2^-e rho_n((2^e y - 1)/3 mod 3^n), truncated at
e <= 90 (relative error below 2^-88).  Reports E_n, D_{n-1}, and the
normalised moments lambda_p^-n int rho_n^p for p = 2.25, 2.5, 3, to see
whether they level off as Theorem 3 (5) asserts.  Exploratory only.
"""
import sys
import time

EMAX = 90


def step(rho, n):
    M = 3 ** (n + 1)
    m = 3 ** n
    w = [3.0 * 2.0 ** -e for e in range(EMAX + 1)]
    out = [0.0] * M
    for y in range(1, M):
        if y % 3 == 0:
            continue
        acc = 0.0
        z = y
        for e in range(1, EMAX + 1):
            z = (z << 1) % M
            if z % 3 == 1:
                acc += w[e] * rho[(z - 1) // 3 % m]
        out[y] = acc
    return out


def main(N):
    t0 = time.time()
    rho = [1.0]
    E_prev = 1.0
    ps = (2.25, 2.5, 3.0)
    lam = {p: 3 ** (p - 1) / (2 ** p - 1) for p in ps}
    print('n  E_n  D_{n-1}  normalised moments p=2.25, 2.5, 3')
    for n in range(1, N + 1):
        rho = step(rho, n - 1)
        m = 3 ** n
        mass = sum(rho) / m
        E = sum(x * x for x in rho) / m
        moms = [sum(x ** p for x in rho) / m / lam[p] ** n for p in ps]
        print(n, format(E, '.9f'), format(E - E_prev, '.9f'),
              *(format(x, '.5f') for x in moms), f'mass {mass:.12f}  [{time.time() - t0:.0f}s]')
        sys.stdout.flush()
        E_prev = E


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 12)
