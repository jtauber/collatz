# Ruling out the points Hercher's route leaves, by run patterns

Map T(n) = n/2 (n even), (3n + 1)/2 (n odd). A cycle has p steps, K of them odd, and m runs
(maximal blocks of consecutive odd steps, taken cyclically). Index the runs from the cycle's
minimum s_1: run j starts at the odd number s_j, has k_j >= 1 odd steps, then l_j >= 1 halvings,
and s_{m+1} = s_1.

## Facts

1. **Run arithmetic.** s_j + 1 = 2^{k_j} a_j with a_j odd; after the run, 3^{k_j} a_j - 1 has
   exactly l_j factors 2 and s_{j+1} = (3^{k_j} a_j - 1)/2^{l_j}.
2. **Identity.** Lam := p ln 2 - K ln 3 = sum_j ln(1 + x_j), x_j = (1 - u_j)/s_j,
   u_j = (2/3)^{k_j}. (Each odd step n -> (3n+1)/2 contributes ln(3/2) + ln(1 + 1/(3n)); the
   product of (1 + 1/(3n)) over one run telescopes to 1 + (1 - u)/s.) So Lam > 0 for any cycle.
3. **Minimum.** s_1 is odd and a run start, and s_j >= s_1 for all j.
4. **Lemma 8.** k_j <= Y_j := log2(s_j + 1).
5. **Growth.** s_{j+1} + 1 <= (3^{k_j} a_j + 1)/2 <= (3^{Y_j} + 1)/2, so
   Y_{j+1} <= f(Y_j) := log2(3^{Y_j}/2 + 1/2).
6. **Budget.** M(Y, r) := y_0 + ... + y_{r-1}, y_0 = Y, y_{i+1} = f(y_i), bounds the odd steps of r
   consecutive runs whose first start has height <= Y (f is increasing). Hence for every j,
   K <= M(Y_1, j - 1) + M(Y_j, m + 1 - j), which gives a lower bound g_j(Y_1max) on Y_j.
   This also holds for a cycle with fewer than m runs (M increases with r).
7. **Where s_1 lies.** From 2: Lam >= ln(1 + x_1) >= ln(1 + 1/(3 s_1)), so
   s_1 >= 1/(3(e^Lam - 1)); and Lam <= sum x_j <= sum_j 1/s_j <= sum_j 1/max(s_1, 2^{g_j} - 1).
   Iterating (Y_1max -> g_j -> Y_1max) converges. At K = q43 (Lam = 2^-73.25) and m = 92:
   Y_1 in [71.67, 73.34], g_2 = 77.3, g_3 = 121.5, g_4 = 191.6, ..., g_92 ~ 1.08e19.
8. **Parity classes.** The parities of T^0(s), ..., T^{n-1}(s) depend only on s mod 2^n, and each
   of the 2^n parity vectors occurs for exactly one class. Fixing the run pattern
   (k_1, l_1, k_2, ...) fixes s_1 mod 2^n.
9. **The pin.** With runs 1..J fixed, s_j + 1 = mu_j (s_1 + 1)(1 + O(j/s_1)) with
   mu_j = 3^{h}/2^{n} (h, n the odd steps and steps before run j), so
   sum_{j<=J} x_j = pin/s_1 (1 + O(2^-60)), pin = sum (1 - u_j)/mu_j, and
   pin/s_1 <= Lam (1 + tiny) and Lam <= (pin + near)/s_1 + far, where `near` counts the later runs
   that may start as low as s_1 and `far` = sum 2^{1 - g_i} over the others.
   So s_1 lies in [pin/Lam, (pin + near)/(Lam - far)] (with relative margin 1e-9).

## Search

Depth-first over run patterns from s_1. A node is pruned when any of: some Y_j upper bound
< g_j; the budget ksum + M(Y_j max, m - j + 1) < K; mu_j < 1 (s_j < s_1); the pin interval is
empty. When the pin interval has fewer than 2^n integers, the at most one member of the class
is taken and its trajectory is followed until it drops below itself (then it is not a cycle
minimum) or returns (a cycle).

## Claim

For each (K, p) that Hercher's route with quads (`cycles/lean_hcert.py`, `hokQ`) leaves at
floor 2^71 for n = 92, 93, 94, 95, a search with m = n (cycles with exactly n runs) finds no
cycle minimum, or Lam <= 0, or the budget alone fails (M(Y_1max, m) < K). A cycle with exactly
n runs lies in the strip for n, so with the kills of the other strip points this would mean:
if every n < 2^71 reaches 1 (Barina), every nontrivial cycle has at least 96 runs.

Caveats (from the review): Hercher's route needs Unreachable(N - 1) (his Lemma 9), not just
"every member >= N", hence Barina's form of the hypothesis. The quads kills at n = 92..95 at
2^71 are checked in Python only (Lean has QCert43At38 but no certificate at 2^71). The search
uses g_{j+1} for the run after the last; for a cycle with fewer than m runs that run is s_1,
so each m is searched on its own (m = n), not one search for all m' <= m.
