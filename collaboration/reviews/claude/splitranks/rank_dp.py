"""Independent check of SplitRanks (Claude, 1 Jan 2027).
Computes exactly, with rationals and without the note's code:
  P(C_0) = P(s_j < kappa j for 1 <= j <= d) under letters P(e) = 2^-e, and
  (n+1) B_{n,d} = E D_d(A_0..A_n) directly from the definition: D_d keeps A_i iff at least d other gains exceed it.
The direct route conditions on the whole word through a DP over (i, s_i) and, for each date i, tracks separately
  the number of earlier j with A_j > A_i  (s_i - s_j > kappa (i - j)) and the number of later j with A_j > A_i.
E[A_i 1{...}] is evaluated as P under the tilt 3*4^-e on letters 1..i (exact likelihood ratio A_i), which is the
identity the note uses; so as a cross-check of that identity we also evaluate small cases by brute force over
words with a letter cap, with the cap's tail mass carried as one letter 'cap or more' whose comparisons are exact
when the cap exceeds every barrier."""
from fractions import Fraction as F
from functools import lru_cache
from math import log, exp

def floor_k(j):                       # floor(kappa*j) exactly: largest s with 2^s <= 3^j
    s = 0
    while 2 ** (s + 1) <= 3 ** j:
        s += 1
    return s

def pos_counts(L, law, above):
    """Distribution of #{1<=j<=L : s_j > kappa j} (above=True) or #{... s_j < kappa j} (above=False),
    letters i.i.d. with P(e) = law(e) (a function with tail(E)=P(e>=E) given by law('tail', E))."""
    if L == 0:
        return {0: F(1)}
    cap = floor_k(L) + 1               # once s >= cap, s_j > kappa j for all later j <= L (and never <)
    dist = {(0, 0): F(1)}              # (s, count) -> prob
    for j in range(1, L + 1):
        new = {}
        for (s, c), p in dist.items():
            if s >= cap:                # absorbed: every remaining comparison is "above"
                key = (s, c + (1 if above else 0))
                new[key] = new.get(key, 0) + p
                continue
            for e in range(1, cap - s):
                t = s + e
                hit = (2 ** t > 3 ** j) if above else (2 ** t < 3 ** j)
                key = (t, c + hit)
                new[key] = new.get(key, 0) + p * law(e)
            t = cap                     # all e >= cap - s lumped
            key = (t, c + (1 if above else 0))
            new[key] = new.get(key, 0) + p * law('tail', cap - s)
        dist = new
    out = {}
    for (s, c), p in dist.items():
        out[c] = out.get(c, 0) + p
    return out

def ordinary(e, E=None):
    return F(1, 2 ** (E - 1)) if e == 'tail' else F(1, 2 ** e)
def tilted(e, E=None):
    return F(1, 4 ** (E - 1)) if e == 'tail' else F(3, 4 ** e)

def persistence(d):
    return pos_counts(d, ordinary, above=False).get(d, F(0))

def risk(n, d):
    tot = F(0)
    for i in range(n + 1):
        a = pos_counts(i, tilted, above=True)       # earlier gains above A_i (reversed tilted walk)
        b = pos_counts(n - i, ordinary, above=False)  # later gains above A_i (ordinary walk)
        tot += sum(pa * pb for ka, pa in a.items() for kb, pb in b.items() if ka + kb >= d)
    return tot / (n + 1)

def brute(n, d, cap):
    """E D_d(A) by brute force over words with letters 1..cap-1 plus a lumped letter 'cap' carrying P(e>=cap);
    valid when the lumped letter makes every comparison it enters come out the same for all e >= cap."""
    from itertools import product
    tot = F(0)
    for w in product(range(1, cap + 1), repeat=n):
        p = F(1)
        for e in w:
            p *= ordinary(e) if e < cap else ordinary('tail', cap)
        # A_i for the lumped letter: use E[A | e >= cap] along with exact comparisons; we only accept caps where
        # comparisons are determined, so the expectation of A_i factorizes letter by letter.
        s = [0]
        for e in w:
            s.append(s[-1] + e)
        keep = [i for i in range(n + 1) if sum(1 for j in range(n + 1) if j != i and F(2) ** (s[i] - s[j]) * F(3) ** (j - i) > 1) >= d]
        # expected A_i given the word pattern: product over letters of E[3*2^-e | e == letter or e >= cap]
        for i in keep:
            a = F(1)
            for e in w[:i]:
                a *= F(3, 2 ** e) if e < cap else F(2, 2 ** cap)     # E[3*2^-e | e>=cap] = 2^(1-cap)
            tot += p * a
    return tot / (n + 1)

k = log(3) / log(2); rho = exp(k * log(k) - (k - 1) * log(k - 1)) / 3
print("persistence P(C_0):")
for d in (2, 5, 10, 20, 40, 60):
    p = persistence(d)
    print(f"  d={d:2d} {float(p):.12f}  ratio to d^-1.5 rho^d: {float(p) / (d ** -1.5 * rho ** d):.4f}")
print("risk B_{n,d} (tilted-walk route):")
for n, d in ((5, 2), (5, 5), (10, 5), (10, 10), (20, 10), (20, 20), (40, 10), (40, 20), (60, 30)):
    b = risk(n, d)
    print(f"  n={n:2d} d={d:2d} {float(b):.12f}  ratio to (n-d+1)/(n+1) d^-1.5 rho^d: {float(b) / ((n - d + 1) / (n + 1) * d ** -1.5 * rho ** d):.4f}")
# brute force needs the lumped letter to decide every comparison: with cap > kappa*n + 1 any letter >= cap makes
# the later partial sums exceed every barrier, so comparisons involving it are fixed.
for n, d in ((3, 1), (3, 2), (4, 2), (4, 3), (5, 2)):
    cap = floor_k(n) + 2
    bb, rr = brute(n, d, cap), risk(n, d)
    print(f"  brute force n={n} d={d} cap={cap}: {float(bb):.12f}  equals DP: {bb == rr}")
