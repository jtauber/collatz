"""Claude's check of seven.md §5's arithmetic side (31 Dec 2026), exact integers, n < 60000:
tie (1 < theta < 3 - gamma) <=> c_{n+3} - c_{n+1} = 2; at other dates the last barrier increase
through n+3 is at n+2 or later and no fair three-step drop probability p_3(n, k) equals 1/2;
tie density against 2 log_3 2 - 1; gaps between ties; horizon four adds no new barrier at ties."""
from fractions import Fraction
from itertools import product
from math import log
NMAX = 60000
c, p3, k = [], 1, 0
for t in range(NMAX + 6):           # c_t = least k with 3^k >= 2^t (3^k > 2^t for t >= 1)
    while p3 < (1 << t):
        p3 *= 3; k += 1
    c.append(k)
ties, prev, gaps = [], None, {}
for n in range(10, NMAX):
    kk = c[n]
    tie = 3 ** kk > (1 << (n + 1)) and 3 ** (kk + 1) < (1 << (n + 3))
    assert tie == (c[n + 3] - c[n + 1] == 2), n
    J = max(i for i in range(n + 1, n + 4) if c[i] > c[i - 1]) if c[n + 3] > c[n] else n
    half = []
    for kp in range(c[n], c[n + 3]):          # counts with a nontrivial question
        drops = 0
        for bits in product((0, 1), repeat=3):
            A = kp
            for i, b in enumerate(bits, 1):
                A += b
                if A < c[n + i]:
                    drops += 1
                    break
        if Fraction(drops, 8) == Fraction(1, 2):
            half.append(kp)
    if tie:
        assert half == [kk], (n, half)
        assert c[n + 4] == c[n + 3], n
        ties.append(n)
        if prev is not None:
            gaps[n - prev] = gaps.get(n - prev, 0) + 1
        prev = n
    else:
        assert J >= n + 2 and not half, (n, J, half)
print(f"ok to n={NMAX}: ties <=> c(n+3)-c(n+1)=2; non-ties have J >= n+2 and no p_3 = 1/2; ties have exactly one half count (k) and c(n+4)=c(n+3)")
print(f"tie density {len(ties)/(NMAX-10):.5f} vs 2 log_3 2 - 1 = {2*log(2)/log(3)-1:.5f}; gaps {dict(sorted(gaps.items()))}")
