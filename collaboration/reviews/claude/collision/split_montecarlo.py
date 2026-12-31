"""Monte Carlo check of the split law (20), the tilted prefix law, and the
residual density (21) of collision/manuscript.md, sampled from the model
itself: two independent words with letters 2^-e, compared modulo 3^n.

Exact targets come from energy_check.py (sibling module).
"""
import random
import sys
import time
from fractions import Fraction as Q
from collections import Counter

import energy_check

N_DEPTH = 5
PAIRS = int(sys.argv[1]) if len(sys.argv) > 1 else 4_000_000
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 20261231


def letter(rng):
    x = rng.getrandbits(64)
    while x == 0:
        x = rng.getrandbits(64)
    return (x & -x).bit_length()   # P(e = k) = 2^-k


def offset(word, M, inv2pow):
    """B_n mod M = sum_i 3^{i-1} 2^{-d_i} mod M."""
    s, t, p3 = 0, 1, 1
    for e in word:
        t = t * inv2pow[e] % M
        s = (s + p3 * t) % M
        p3 *= 3
    return s


def main():
    t0 = time.time()
    n = N_DEPTH
    M = 3 ** n
    inv2 = pow(2, -1, 3 ** n)
    inv2pow = [pow(inv2, e, M) for e in range(70)]
    rhos, E, J = energy_check.main(n)
    print(f'---- Monte Carlo (seed {SEED}) ----')
    rng = random.Random(SEED)
    K = Counter()
    first = Counter()
    r_target = 2
    resid = Counter()
    coll = 0
    for _ in range(PAIRS):
        a = [letter(rng) for _ in range(n)]
        b = [letter(rng) for _ in range(n)]
        if offset(a, M, inv2pow) != offset(b, M, inv2pow):
            continue
        coll += 1
        k = 0
        while k < n and a[k] == b[k]:
            k += 1
        K[k] += 1
        if k >= 1:
            first[a[0]] += 1
        if n - k == r_target:
            resid[offset(a[k:], 3 ** r_target, [pow(pow(2, -1, 9), e, 9) for e in range(70)])] += 1
    pc = float(E[n]) / 3 ** n
    se = (pc * (1 - pc) / PAIRS) ** 0.5
    print(f'n={n}, pairs={PAIRS}, collisions={coll}; P(C_n) observed {coll / PAIRS:.6f}'
          f' vs 3^-n E_n = {pc:.6f} (z = {(coll / PAIRS - pc) / se:+.2f})')
    D = [E[j + 1] - E[j] for j in range(n)]
    chi = 0.0
    print('k  observed  expected D_{n-k-1}/E_n (k<n), 1/E_n (k=n)')
    for k in range(n + 1):
        p = float(D[n - k - 1] / E[n]) if k < n else float(1 / E[n])
        exp = p * coll
        chi += (K[k] - exp) ** 2 / exp
        print(k, K[k], f'{exp:.1f}')
    print(f'chi-square {chi:.2f} on {n} degrees of freedom')
    tot = sum(first.values())
    chi2 = 0.0
    print('first shared letter given K>=1: observed frequency vs 3*4^-e')
    for e in range(1, 5):
        p = 3 * 4.0 ** -e
        chi2 += (first[e] - p * tot) ** 2 / (p * tot)
        print(e, f'{first[e] / tot:.4f}', f'{p:.4f}')
    rest = tot - sum(first[e] for e in range(1, 5))
    p = 4.0 ** -4
    chi2 += (rest - p * tot) ** 2 / (p * tot)
    print(f'chi-square {chi2:.2f} on 4 degrees of freedom (letters 1..4 and >=5)')
    # residual density (21) at r = 2: cell probabilities 3^-r J_r / D_{r-1}
    r = r_target
    Jr = J[r]
    tot = sum(resid.values())
    chi3 = 0.0
    df = -1
    print(f'residual cell law at r={r}: observed vs 3^-r J_r/D_(r-1)')
    for y in range(3 ** r):
        p = float(Jr[y] / 3 ** r / D[r - 1])
        if p > 0:
            chi3 += (resid[y] - p * tot) ** 2 / (p * tot)
            df += 1
        else:
            assert resid[y] == 0
        print(y, f'{resid[y] / tot if tot else 0:.4f}', f'{p:.4f}')
    print(f'chi-square {chi3:.2f} on {df} degrees of freedom; [{time.time() - t0:.0f}s]')


if __name__ == '__main__':
    main()
