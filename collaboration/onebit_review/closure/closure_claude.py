"""Claude's independent check of closure.md, written from the text (not from closure.py).

1. Tie facts: c_{n-3} = k-2 and c_{n-1} = k-1 at every tie up to 3000.
2. Incidence (section 1), exhaustively over the suffixes that actually occur, at every tie 10 <= n <= 44 and
   every cutoff 3 <= L <= n-k+1: T = 0^(L-3)110 is a column and meets every row; H = 0^(L-1)1 is a row and
   meets every column except 0^L; no row meets 0^L; 0^L occurs exactly when P_{n-L,k} > 0.
3. Reconstruction (1) and the sharp bound (2) with exact arithmetic, on enumerated histories at ties
   10 <= n <= 24, with random odd votes per history and the singleton split for even populations.
4. The decay (3): max over L of (P_{n-L,k}/N_0) / ((1+L) q^(L-1)) stays bounded at ties up to 1200.
"""
import math, random
from fractions import Fraction

ALPHA = math.log(2) / math.log(3)
KAPPA = math.log2(3)

def cbar(i):
    c = max(0, int(i * ALPHA) - 2)
    p, t = 3 ** c, 1 << i
    while p < t:
        p *= 3
        c += 1
    return c

def is_tie(n):
    k = cbar(n)
    return 2 ** (n + 1) < 3 ** k and 3 ** (k + 1) < 2 ** (n + 3)

# 1. tie facts
ties3000 = [n for n in range(5, 3001) if is_tie(n)]
assert all(cbar(n - 3) == cbar(n) - 2 and cbar(n - 1) == cbar(n) - 1 for n in ties3000)
print(f"1. c(n-3) = k-2 and c(n-1) = k-1 at all {len(ties3000)} ties up to 3000")

# counts of positive prefixes P[m][a] (A_j >= c_j for all j <= m), small m exact
def prefix_counts(nmax):
    cs = [cbar(j) for j in range(nmax + 1)]
    rows = [{0: 1}]
    for j in range(nmax):
        new = {}
        for a, v in rows[-1].items():
            for b in (0, 1):
                if a + b >= cs[j + 1]:
                    new[a + b] = new.get(a + b, 0) + v
        rows.append(new)
    return cs, rows

cs, PR = prefix_counts(60)

def suffix_ok(n, k, s):
    """Suffix s (tuple of bits, length L) occurs in some positive history of length n and weight k."""
    L = len(s)
    a = k - sum(s)
    if PR[n - L].get(a, 0) == 0:
        return False
    for i, b in enumerate(s):
        a += b
        if a < cs[n - L + i + 1]:
            return False
    return True

def meets(s, t):
    L = len(s)
    return any(sum(s[L - r:]) == sum(t[L - r:]) for r in range(1, L + 1))

# 2. incidence
cases = 0
for n in [m for m in range(10, 45) if is_tie(m)]:
    k = cbar(n)
    for L in range(3, n - k + 2):
        rows, cols = [], []
        for v in range(1 << L):
            s = tuple((v >> (L - 1 - i)) & 1 for i in range(L))
            if suffix_ok(n, k, s):
                (rows if s[-1] == 1 else cols).append(s)
        T = (0,) * (L - 3) + (1, 1, 0)
        Hs = (0,) * (L - 1) + (1,)
        Z0 = (0,) * L
        assert T in cols and Hs in rows, (n, L)
        assert all(meets(r, T) for r in rows), (n, L, "T")
        assert all(meets(Hs, c) for c in cols if c != Z0), (n, L, "H")
        assert not any(meets(r, Z0) for r in rows), (n, L, "0^L")
        assert (Z0 in cols) == (PR[n - L].get(k, 0) > 0), (n, L, "0^L occurs")
        cases += 1
print(f"2. incidence holds in all {cases} (tie, cutoff) cases with 10 <= n <= 44")

# 3. reconstruction on enumerated histories
rng = random.Random(31)
def histories(n, k):
    out = []
    def go(i, a, w):
        if i == n:
            if a == k:
                out.append(w)
            return
        for b in (1, 0):
            if a + b >= cs[i + 1] and a + b <= k:
                go(i + 1, a + b, w + (b,))
    go(0, 0, ())
    return out

checked = 0
split_used = 0
for n in [m for m in range(10, 25) if is_tie(m)]:
    k = cbar(n)
    H_all = histories(n, k)
    for trial in range(6):
        vote = {w: rng.choice([1, -1, 3, -3]) for w in H_all}   # any odd votes
        for L in range(3, n - k + 2):
            T = (0,) * (L - 3) + (1, 1, 0)
            Hs = (0,) * (L - 1) + (1,)
            Z0 = (0,) * L
            groups = {}
            for w in H_all:
                groups.setdefault(w[-L:], []).append(w)
            # pieces: split one fixed history off a distinguished suffix with even population
            pieces = {}
            for s, ws in groups.items():
                if s in (T, Hs) and len(ws) % 2 == 0:
                    pieces[(s, 0)] = ws[:1]
                    pieces[(s, 1)] = ws[1:]
                    split_used += 1
                else:
                    pieces[(s, 0)] = ws
            pv = {key: sum(vote[w] for w in ws) for key, ws in pieces.items()}
            rowk = [key for key in pieces if key[0][-1] == 1]
            colk = [key for key in pieces if key[0][-1] == 0]
            A = sum(pv[r] for r in rowk)
            D0 = sum(pv[c] for c in colk)
            R = sum(pv[c] for c in colk if c[0] == Z0)
            Y = D0 - R
            Tk, Hk = (T, 0), (Hs, 0)        # the odd piece of each distinguished suffix
            t, h = pv[Tk], pv[Hk]
            assert t % 2 != 0 and h % 2 != 0
            # observed products only
            obs = {(r, c): pv[r] * pv[c] for r in rowk for c in colk if meets(r[0], c[0])}
            U = sum(obs[(r, Tk)] for r in rowk)
            V = sum(obs[(Hk, c)] for c in colk if c[0] != Z0)
            W = obs[(Hk, Tk)]
            Zr = Fraction(U * V, W)
            assert Zr == A * Y and A * D0 == Zr + A * R
            # sharp bound: |A| from |U|/|t|, |R| from magnitudes
            assert abs(A) == Fraction(abs(U), abs(t))
            assert A * D0 <= Zr + abs(A) * abs(R)
            assert {Zr + abs(A * R), Zr - abs(A * R)} >= {A * D0}
            checked += 1
print(f"3. reconstruction exact and bound (2) holds in {checked} cases at ties 10..24 ({split_used} singleton splits)")

# 4. decay (3)
q = 1 - 1 / KAPPA
csL, PL = prefix_counts(1200)
worst = []
for n in [m for m in range(40, 1201) if is_tie(m)]:
    k = csL[n]
    N0 = PL[n - 1].get(k, 0)
    best = 0.0
    for L in range(3, n - k + 2):
        num = PL[n - L].get(k, 0)
        if num:
            ratio = (num / N0) / ((1 + L) * q ** (L - 1))
            best = max(best, ratio)
    worst.append((n, best))
print(f"4. max over L of (P(n-L,k)/N0) / ((1+L) q^(L-1)) at ties 40..1200: from {min(b for _, b in worst):.3f} to {max(b for _, b in worst):.3f}")
print("PASS")
