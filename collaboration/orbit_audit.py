"""Exhaustive small-window audit of COLLATZ_ASTRA.md. Python 3.9+.

Use smaller barriers than in the asymptotic induction so that exclusions
occur already at moderate n. A mark requires only the prefix before a pair.
Use exact integers for every assertion. Complex values are diagnostics.
"""
from collections import Counter
import cmath
from math import log, pi
import sys


def require(condition):
    if not condition:
        raise ArithmeticError("identity failed")


def audit(n, A=1, t=3, h=5):
    k = round(n * log(2, 3))
    M = 3**k
    width = 2**n
    inv = pow(2, -n-t, M)
    # Derive centered coefficients for all possible strict prefix counts.
    N = {}
    for i in range(n+1):
        for a in range(min(i, k)+1):
            m = 3**(a+1)
            u = h*pow(2, i-n-t, m) % m
            N[i, a] = u if 2*u < m else u-m
    cubes = Counter()
    cells = Counter()
    seen = set()
    marks_min = n+1
    total = 0j
    bound = 0.
    count = 0
    wraps = 0

    def process(word, c):
        nonlocal marks_min, total, bound, count, wraps
        x = (-c*pow(M, -1, width)) % width
        require(x not in seen)
        seen.add(x)
        y = x
        a = 0
        marker = 0
        skip = False
        key = 0
        successes = 0
        numerator = 2**(n+t)*N[0, 0]
        for i, b in enumerate(word):
            require(y % 2 == b)
            y = (3*y+1)//2 if b else y//2
            m = 3**(a+1)
            delta = 2*N[i, a] - N[i+1, a+b]
            require(delta % m == 0 and abs(delta//m) <= 2)
            numerator -= delta << (n-1-i+t)
            mark = 5*abs(N[i, a]) >= m
            marker += mark
            if skip:
                skip = False
            elif mark and i+1<n and a>=2 and 3**(a-2) >= 2**i:
                # Any deterministic prefix-only trial range is valid here.
                # We omit the K margins to obtain nonempty examples.
                skip = True
                if b != word[i+1]:
                    # Canonical orientation 01 for this successful pair.
                    key |= 2 << (2*i)
                    successes += 1
                    step = 2**i * 3**(k-a-1)
                    require((h*step*inv - N[i, a]*(M//m)) % M == 0)
                else:
                    key |= (3*b) << (2*i)
            else:
                key |= b << (2*i)
            a += b
        require(2**n*y == M*x + c)
        end = h-(N[n, k] << t)
        require(end % (3*M) == 0 and numerator+end == h)
        marker += 5*abs(N[n, k]) >= 3*M
        marks_min = min(marks_min, marker)
        residue = (c*inv) % M
        if y >= M:
            require(x >= width-2**(n-k))
            wraps += 1
        else:
            require((y + M*((residue << t)//M)) % (2**t) == 0)
            cells[y % 2**t] += 1
        cubes[key, successes] += 1
        total += cmath.exp(2j*pi*((h*residue) % M)/M)
        bound += (cmath.cos(pi/5).real)**successes
        count += 1

    def walk(word, a, c):
        i = len(word)
        if i == n:
            process(word, c)
            return
        for b in (0, 1):
            j = i+1
            r = min(j, n-j)
            if a+b > k or a+b+n-j < k:
                continue
            if 2**j >= (2**A)*(1+r)**2*3**(a+b):
                continue
            walk(word+(b,), a+b, 3*c+2**i if b else c)

    walk((), 0, 0)
    for (_, s), multiplicity in cubes.items():
        require(multiplicity == 2**s)
    require(abs(total) <= bound + 1e-6)
    require(count > 0)
    print(f"n={n} k={k} h={h} t={t} survivors={count} cubes={len(cubes)} "
          f"min_marks={marks_min} wraps={wraps} "
          f"Fourier={abs(total)/count:.5f} bound={bound/count:.5f} "
          f"cells={[cells[i] for i in range(2**t)]}", flush=True)


if __name__ == "__main__":
    for length in (map(int, sys.argv[1:]) if len(sys.argv)>1 else (12, 16, 20)):
        audit(length)
