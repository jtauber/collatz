"""Test of bound.md §1 on real shortcut paths, in exact arithmetic (written without the note's scripts).
For random starts near 2^70, follow the path while it stays at or above H = 2^38 and check, by the definitions:
  (a) V_i + w_i - V_{i+1} <= R_i and so sum w_i <= K/x_t + sum R_i;
  (b) when t - i >= h_i, x_i R_i is at most the surviving length of z_0 in [0, K] for the word of the next
      h_i parities under the enlarged multiplier 3 + 1/H;
  (c) when t - i < h_i, R_i <= (K + 1)/x_i and x_i >= 2^(t-i+5);
  (d) after the first odd departure no vertex is divisible by three;
  (e) the whole sum of w_i/3 is below 0.147.
Run: python3 -I -B path_check.py"""
import random, sys
from fractions import Fraction as F

K, H = 7, 2**38
QP = F(3 * H + 1, H)
random.seed(20270101)
ok, worst, n_main, n_end = True, F(0), 0, 0
for trial in range(40):
    x = random.randrange(2**70, 2**71)
    xs = [x]
    while len(xs) < 700:
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        if x < H:
            break
        xs.append(x)
    while xs and xs[0] % 2 == 0:            # begin at the first odd departure
        xs.pop(0)
    t = len(xs) - 1
    if t < 1 or len(set(xs)) != len(xs):
        continue
    b = [v % 2 for v in xs]
    w = [F(b[i], xs[i]) for i in range(t + 1)]
    h = [xs[i].bit_length() - 1 - 4 for i in range(t + 1)]
    pre = [F(0)]
    for i in range(t):
        pre.append(pre[-1] + w[i])
    V = [max(F(K, xs[i + l]) - (pre[i + l] - pre[i]) for l in range(min(h[i], t - i) + 1)) for i in range(t + 1)]
    total = F(0)
    for i in range(t):
        R = max(F(K, xs[i]) + w[i] - V[i + 1], F(0))
        ok &= V[i] + w[i] - V[i + 1] <= R
        total += R
        if i >= 1:
            ok &= xs[i] % 3 != 0
        if t - i < h[i]:
            n_end += 1
            ok &= R <= F(K + 1, xs[i]) and xs[i] >= 2 ** (t - i + 5)
        elif i >= 1:
            n_main += 1
            c = F(K)                          # least z_l that survives from l on; work backwards over the word
            for l in range(h[i], 0, -1):
                c = 2 * c / QP - 1 if b[i + l - 1] else 2 * c
                if l > 1:
                    c = max(c, F(K))
            length = max(F(0), K - max(c, F(0)))
            ok &= xs[i] * R <= length
    ok &= pre[t] <= F(K, xs[t]) + total
    worst = max(worst, pre[t] / 3)
ok &= worst < F(147, 1000)
print(f"40 starts near 2^70: {n_main} main terms and {n_end} end terms checked; largest sum of w/3 on a path: {float(worst):.3e}")
print("ALL OK" if ok else "FAILED"); sys.exit(0 if ok else 1)
