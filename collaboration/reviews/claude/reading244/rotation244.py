"""Exact check of the multiplicity bound in the reply to rStation post 244: for every word of
length L and weight k, the numerator N(v) modulo |2^L - 3^k| takes each value at most
L k (1 + 1/(3(1 - exp(-G/k)))) times, G = |L ln 2 - k ln 3|.  Also the two facts the proof uses."""
from collections import Counter
from itertools import combinations
from math import exp, log

def N(word):                        # sum over ones at position j of 3^(ones after j) 2^j
    total, after = 0, 0
    for j in range(len(word) - 1, -1, -1):
        if word[j]: total += 3 ** after << j; after += 1
    return total

worst = (0, None); cases = 0
for L in range(1, 19):
    for k in range(1, L + 1):
        D = abs(2 ** L - 3 ** k); G = abs(L * log(2) - k * log(3))
        bound = L * k * (1 + 1 / (3 * (1 - exp(-G / k))))
        hist, seen = Counter(), set()
        for ones in combinations(range(L), k):
            word = [0] * L
            for j in ones: word[j] = 1
            n = N(word); assert n not in seen; seen.add(n)            # N determines the word
            hist[n % D] += 1
            if L <= 12:                                               # the rotation congruence, every position
                s = 0
                for i in range(L):
                    assert (2 ** i * N(word[i:] + word[:i]) - 3 ** s * n) % D == 0
                    s += word[i]
        top = max(hist.values()); cases += 1
        assert top <= bound, (L, k, top, bound)
        if top / bound > worst[0]: worst = (top / bound, (L, k, D, top, round(bound, 1)))
print(f"{cases} pairs (L, k) with 1 <= k <= L <= 18: the bound holds in all; closest case (L, k, |D|, largest multiplicity, bound) = {worst[1]}")
for L, k in ((12, 7), (16, 10), (17, 10), (18, 11)):
    D = abs(2 ** L - 3 ** k); hist = Counter()
    for ones in combinations(range(L), k):
        word = [0] * L
        for j in ones: word[j] = 1
        hist[N(word) % D] += 1
    G = abs(L * log(2) - k * log(3)); print(f"  ({L}, {k}): |D| = {D}, largest multiplicity {max(hist.values())}, bound {L * k * (1 + 1 / (3 * (1 - exp(-G / k)))):.0f}")
