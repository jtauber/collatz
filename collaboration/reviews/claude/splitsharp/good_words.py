"""Independent check of SplitSharp (10) (Claude, 1 Jan 2027): count good words (s_l = floor(kappa l), 2^{s_i} <= 3^i
for every prefix) exactly by dynamic programming, compare with the cycle-lemma bound C(S-1,l-1)/l, and show that
sum_{good} 3^{-l} A_w divided by l^{-3/2} R^l stays bounded away from zero."""
from fractions import Fraction as F
from math import comb, log, exp
k = log(3) / log(2); R = exp(k * log(k) - (k - 1) * log(k - 1)) / 3
for l in (5, 10, 20, 40, 80, 120):
    S = 0
    while 2 ** (S + 1) <= 3 ** l:
        S += 1                                   # S = floor(kappa*l), exactly
    ways = {0: 1}                                # prefix sum -> number of admissible prefixes
    for i in range(1, l + 1):
        new = {}
        for s, c in ways.items():
            for e in range(1, S - s - (l - i) + 1):
                t = s + e
                if 2 ** t <= 3 ** i:
                    new[t] = new.get(t, 0) + c
        ways = new
    good = ways.get(S, 0)
    bound = F(comb(S - 1, l - 1), l)
    mass = F(good * 3 ** l, 2 ** S) / 3 ** l     # every good word has A_w = 3^l 2^-S
    ratio = float(mass) / (l ** -1.5 * R ** l)
    print(f"l={l:3d} S={S:3d} good={good} >= C(S-1,l-1)/l={float(bound):.6g}: {good >= bound}; "
          f"sum 3^-l A_w / (l^-1.5 R^l) = {ratio:.4f}")
