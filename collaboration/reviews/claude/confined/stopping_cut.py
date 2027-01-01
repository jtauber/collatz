"""Small-case checks of the stopping cut and Plancherel step in confined.md
section 3, 'From primitive decay to (5)' (Claude review, 1 Jan 2027).
Shares no code with verify_exits.py.  Uses numpy for the DFT on Z/3^t.

1. Fixed-total injectivity: for all words of length i and total l, the
   integers N = 2^l B_i are distinct, and the word is recovered from
   (i, l, N) by subtracting 3^(i-1) and reading 2-adic valuations.  Hence if
   N < 3^T, the residues B_i mod 3^T are distinct.
2. A toy version of the stopping decomposition at t = 10, m = ceil(0.9 t) = 9:
   stop at the first i with D_i >= tau, retain only small overshoot and small
   B_i so that 2^l B_i < 3^t.  For each (i, l, s):
     - the prefix law p on Z/3^t has 3^t sum p^2 <= 3^t 2^-l;
     - q = p * T (T = tail law at total s - l, restricted to F) satisfies
       ||q - S_m q||_1 <= sqrt(3^t sum p^2) * max_{removed xi} |T^(xi)|;
     - the removed xi have tail conductor exponent R - v3(xi) >= 1.
   The decomposition sum_{i,l} q_{i,l,s} is compared with a brute-force
   enumeration of all words of total s for three values of s.
Run: uv run --offline --with numpy python -I -B stopping_cut.py  (about 10 s).
"""
from itertools import combinations
from collections import defaultdict
import numpy as np


def compositions(u, R):
    for cut in combinations(range(1, u), R - 1):
        pts = (0,) + cut + (u,)
        yield tuple(pts[k + 1] - pts[k] for k in range(R))


def scaled_offset(word):
    """N = 2^l * sum_k 3^(k-1) 2^(-D_k), an integer."""
    l = sum(word)
    N, D = 0, 0
    for k, e in enumerate(word):
        D += e
        N += 3 ** k * 2 ** (l - D)
    return N


def decode(i, l, N):
    """Recover the word from (length, total, N) as the note describes."""
    word = []
    while i >= 1:
        N -= 3 ** (i - 1)                 # last term is 3^(i-1) 2^0
        if i == 1:
            assert N == 0
            word.append(l)
            break
        e = (N & -N).bit_length() - 1     # dyadic valuation = last letter
        word.append(e)
        N >>= e
        l -= e
        i -= 1
    return tuple(reversed(word))


# 1 -------------------------------------------------------------------------
tested = 0
for i in range(1, 10):
    for l in range(i, 2 * i + 5):
        seen = {}
        for w in compositions(l, i):
            N = scaled_offset(w)
            assert N not in seen
            seen[N] = w
            assert decode(i, l, N) == w
            tested += 1
        if seen:
            T = 1
            while 3 ** T <= max(seen):
                T += 1
            res = {N * pow(2, -l, 3 ** T) % 3 ** T for N in seen}
            assert len(res) == len(seen)
print("1. fixed-total injectivity and decoding: %d words, all distinct and decoded" % tested)

# 2 -------------------------------------------------------------------------
t = 10
m = -(-9 * t // 10)          # ceil(0.9 t) = 9
Q = 3 ** t
tau, lmax, Bmax_scaled = 12, 13, 7     # 2^13 * 7 = 57344 < 3^10 = 59049
assert 2 ** lmax * Bmax_scaled < Q
inv2 = pow(2, -1, Q)


def F(word):          # event on the last 2 letters: last letter 2 and last-but-one >= 2
    return word[-1] == 2 and word[-2] >= 2


def offset_mod(word, mod):
    D, y = 0, 0
    i2 = pow(2, -1, mod)
    for k, e in enumerate(word):
        D += e
        y = (y + pow(3, k, mod) * pow(i2, D, mod)) % mod
    return y


# prefixes: enumerate words until the first i with D_i >= tau
prefixes = defaultdict(list)          # (i, l) -> list of words (retained)
dropped = 0.0


def grow(word, D):
    global dropped
    if D >= tau:
        i, l = len(word), D
        B = sum(3 ** k * 2.0 ** -sum(word[:k + 1]) for k in range(i))
        if l <= lmax and B <= Bmax_scaled and i <= t - 2:
            prefixes[(i, l)].append(tuple(word))
        else:
            dropped += 2.0 ** -D
        return
    if len(word) == t:
        dropped += 2.0 ** -D
        return
    for e in range(1, tau - D + 6):     # letters beyond are counted as dropped
        grow(word + [e], D + e)
    dropped += 2.0 ** -(D + tau - D + 5)   # mass of letters > tau - D + 5


grow([], 0)
print("2. toy stop: tau=%d, lmax=%d, B_i<=%d; %d (i,l) classes, dropped mass %.4f"
      % (tau, lmax, Bmax_scaled, len(prefixes), dropped))

freqs = np.arange(Q)
v3 = np.zeros(Q, dtype=int)
for k in range(1, t + 1):
    v3[freqs % 3 ** k == 0] = k
removed = v3 < t - m                   # frequencies killed by S_m


def Sm(vec):
    out = vec.reshape(3 ** (t - m), 3 ** m).sum(axis=0) / 3 ** (t - m)
    return np.tile(out, 3 ** (t - m))


worst_ratio = 0.0
checks = 0
total_q = defaultdict(lambda: np.zeros(Q))
for (i, l), words in sorted(prefixes.items()):
    p = np.zeros(Q)
    for w in words:
        z = offset_mod(w, Q)
        assert p[z] == 0                       # distinct residues
        p[z] = 2.0 ** -l
    coll = Q * float((p ** 2).sum())
    assert coll <= Q * 2.0 ** -l * (1 + 1e-12)
    R = t - i
    coef = pow(3, i, Q) * pow(inv2, l, Q) % Q
    for s in range(l + R, max(l + 3 * R, 22) + 1):
        T = np.zeros(Q)
        for w in compositions(s - l, R):
            if F(w):
                T[coef * offset_mod(w, 3 ** R) % Q] += 2.0 ** -(s - l)
        if not T.any():
            continue
        q = np.real(np.fft.ifft(np.fft.fft(p) * np.fft.fft(T)))   # cyclic convolution
        q[np.abs(q) < 1e-15] = 0
        lhs = np.abs(q - Sm(q)).sum()
        That = np.fft.fft(T)
        sup = np.abs(That[removed]).max()
        rhs = np.sqrt(coll) * sup
        assert lhs <= rhs * (1 + 1e-9) + 1e-15
        if rhs > 0:
            worst_ratio = max(worst_ratio, lhs / rhs)
        # tail conductor exponent of every removed frequency
        assert (R - v3[removed]).min() >= 1
        total_q[s] += q
        checks += 1
print("   Plancherel/Cauchy-Schwarz bound held for %d (i,l,s) triples; max lhs/rhs = %.3f"
      % (checks, worst_ratio))

# brute force: retained, F-restricted law at total s equals sum_{i,l} q_{i,l,s}
prefix_sets = {k: set(v) for k, v in prefixes.items()}
for s in (18, 20, 22):
    direct = np.zeros(Q)
    for w in compositions(s, t):
        if not F(w):
            continue
        D = 0
        for k, e in enumerate(w, 1):
            D += e
            if D >= tau:
                break
        i, l = k, D
        if (i, l) in prefix_sets and w[:i] in prefix_sets[(i, l)]:
            direct[offset_mod(w, Q)] += 2.0 ** -s
    assert np.allclose(direct, total_q[s], atol=1e-15)
    print("   s=%d: decomposition matches brute force (mass %.3e)" % (s, direct.sum()))
print("All stopping-cut checks passed.")
