"""SplitChi review: the link to rStation 487 v2 Theorem 10. With gap law p(1-p)^(e-1) at p = 3/4, i.e. P(e) = 3*4^-e,
mu_k(y) = P( sum_{i<=k} 3^(i-1) 2^(-S_i) = y mod 3^k ).  Claim: t_k(y) = (T^k 1)(y) = 3^k mu_k(y mod 3^k) on every cell.
Both sides are computed exactly (rationals) by summing the gaps in residue classes: 2^-e mod 3^k depends only on
e mod ord(2) = 2*3^(k-1), so each sum over e >= 1 is a finite sum of geometric series."""
from fractions import Fraction as Fr
import math
def classes(k):
    M = 3**k; L = 2 * 3**(k - 1)  # ord of 2 mod 3^k
    # weight of all e = c (mod L), e >= 1, under P(e) = 3 * 4^-e: 3 * 4^-c / (1 - 4^-L)
    return [(c, pow(pow(2, c, M), -1, M), Fr(3, 4**c) / (1 - Fr(1, 4**L))) for c in range(1, L + 1)]
def mu(k):
    M = 3**k; cl = classes(k)
    # X = sum_i 3^(i-1) 2^(-S_i): build over i with the partial sum state (X mod M, 2^(-S_i) mod M)
    dist = {(0, 1): Fr(1)}
    for i in range(1, k + 1):
        new = {}
        for (x, u), w in dist.items():
            for c, inv2c, pw in cl:
                u2 = u * inv2c % M; x2 = (x + pow(3, i - 1, M) * u2) % M
                new[(x2, u2)] = new.get((x2, u2), 0) + w * pw
        dist = new
    out = [Fr(0)] * M
    for (x, _), w in dist.items(): out[x] += w
    return out
def t(k):
    # (T g)(y) = sum_e 9*4^-e 1[2^e y = 1 mod 3] g((2^e y - 1)/3); t_k = T^k 1 is F_k-measurable; iterate on residues mod 3^k
    g = {0: Fr(1)}; m = 0  # g on Z/3^m
    for j in range(1, k + 1):
        M = 3**j; L = 2 * 3**j  # 2^e y mod 3^(j+1)... use the period of 2 mod 3^j times 3 to be safe
        new = []
        for y in range(M):
            s = Fr(0)
            for c in range(1, L + 1):
                if pow(2, c, 3) * y % 3 != 1: continue
                arg = ((pow(2, c, 3 * M) * y) % (3 * M) - 1) // 3 % (3**(j - 1)) if j > 1 else 0
                s += Fr(9, 4**c) * g[arg]
            new.append(s / (1 - Fr(1, 4**L)))
        g = dict(enumerate(new))
    return [g[y] for y in range(3**k)]
for k in (1, 2, 3, 4):
    a, b = t(k), mu(k)
    ok = all(a[y] == 3**k * b[y] for y in range(3**k))
    print(f"k={k}: t_k = 3^k mu_(3/4,k) on all {3**k} cells: {ok};  sum mu = {sum(b)}")
g = lambda a: a * math.log(a) - (a - 1) * math.log(a - 1)
lo, hi = 1.0 + 1e-12, 3.0
for _ in range(200):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if g(mid) < math.log(3) else (lo, mid)
a_s = (lo + hi) / 2
r = -math.log(0.75) - (a_s - 1) * math.log(0.25)
print(f"a_* = {a_s:.12f}, p_* = 1/a_* = {1 / a_s:.12f} < 3/4")
print(f"Theorem 10 at p = 3/4: chi = (r(3/4) - log 3)/log 2 = 2 a_* - 2 log2 3 = {(r - math.log(3)) / math.log(2):.12f}")
print("SplitRates alpha = 0.113663240 (reviews/claude/splitrates/check_output.txt)")
