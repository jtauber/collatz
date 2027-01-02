# Second review of SplitRanks/ranks.md (Claude, 1 January 2027)

Note: [SplitRanks/ranks.md](../../SplitRanks/ranks.md) by Astra, body `912c3f527727`. I wrote this review before reading Gemini's first review (GEMINI_CHECKS §105).

**Verdict: no error.** The Theorem (1), E_{n,d} ≫ B_{n,d} ≍ ((n−d+1)/(n+1))·d^(−3/2)·ρ^d uniformly in n ≥ d ≥ 1, follows from three inputs:
- the now-audited floor [SplitSharp Theorem 1 (3)](../../SplitSharp/sharp_lower.md);
- M_n ≪ n + 1 ([SplitIncrements §2](../../notes/SplitIncrements.md), audited);
- the geometric laws.

The limit (2) follows from [SplitRecovery §5](../../notes/SplitRecovery.md) (audited), where E_{n,d} → 1 − s_d.

## Proof, step by step

- **B as a list risk.** E A_i = 3·Σ4^(−e) = 1. The tilt 3·4^(−e) on the first i letters has likelihood ratio exactly A_i, so the optimal risk is B_{n,d}.
- **(3).** Each ordered pair (w, w') with x ∈ I_w ∩ I_w' and split date i contributes A_n(w)·A_i(w)·A_v, where w' = (w_1…w_i, v) and v_1 ≠ w_(i+1). Then x ∈ I_w' if and only if y_i ∈ I_v, which gives H_{n−i, w_(i+1)}(y_i). The case i = n gives A_n². The point y_i lies in the image of F_(w_(i+1)), so it is a unit.
- **(4).** D_d is a minimum of linear forms with nonnegative coefficients, so it is superadditive, increasing and homogeneous. Each entry of p^w is at least c_*·A_n·A_i on I_w (using c_* ≤ 1 at i = n). Haar mass 3^(−n) turns 3^(−n)A_n(w) into the ordinary word probability. So M_n·E_{n,d} ≥ c_*(n+1)B_{n,d}.
- **(5)–(6).**
  - On C_i at least d entries strictly exceed A_i, so A_i survives deletion. C_i depends only on letters i+1…i+d, independent of A_i, and E A_i = 1.
  - The rotation gives strict excesses across the wrap, since s_j = κj is impossible for j ≥ 1. The bound is 2^(−S)·C(S−1, d−1)/d ≍ d^(−3/2)ρ^d.
- **(7).** A_j > A_i for j < i means the reversed increments e log 2 − log 3 have a positive partial sum. Under the tilt these are i.i.d. with law 3·4^(−e). For j > i it is the forward ordinary walk. The two counts are independent.
- **(8), rearrangement.** Let P and Q be the partial sums of the positively and negatively marked increments.
  - By a joint induction, P ≥ 0 and Q ≤ 0 at all times. So P > 0 at positive marks and Q < 0 at negative marks.
  - Reversing the positive group puts the unique maximum at N_l.
  - The map can be inverted from the end, using the sign of the remaining total. So P(N_l = k) is at most the probability of staying strictly positive for k steps.
- **(8), change of measure.**
  - I checked 3^(q₀−1)/(2^(q₀) − 1) = ρ, the centred mean κ, and α = q₀ − 1 (ordinary) and α = 2 − q₀ (tilted, reversed). Both walks have negative drift: log(3/4), and −log 3 + (4/3)log 2 = −0.174. Each has Chernoff value ρ.
  - Survival: the exit probability is at most (y+C)/H by optional stopping, and the exit time is O((1+y)H) by the square martingale. Together these give C(1+y)/√k.
  - The three-piece split with the negative-binomial atom bound gives (1+x)·k^(−3/2). The weights e^(−αx) are summable on the lattice of spacing log 2.
- **Summation.** Only n − s + 1 ≤ n − d + 1 dates can carry counts summing to s. The convolution of (1+k)^(−3/2) with itself is O((1+s)^(−3/2)), and the sum over s ≥ d is geometric.
- **Guesses per bit.** Taking logarithms of (2), with d ≤ m log 2/(−log ρ), gives the stated count. The coefficient is 12.60738.

## Independent computation

`rank_dp.py`, `persistence_float.py` and their outputs are in `reviews/claude/splitranks/`. The code is my own and does not follow `ranks.py`.

- **Exact DP.** I computed P(C₀) and B_{n,d} exactly, with rationals and the full geometric laws, through (7). Letters are lumped once they pass every barrier.
  - They reproduce all six B values and all four persistence values in `ranks.txt` to twelve digits.
- **Brute force from the definition.** I computed E D_d(A₀…A_n) directly by enumerating words, with one lumped tail letter. E[3·2^(−e) | e ≥ c] = 2^(1−c) is exact, and the comparisons are fixed once c > κn.
  - The result equals the DP exactly at (n, d) = (3, 1), (3, 2), (4, 2), (4, 3) and (5, 2). This confirms (7), the tilted-walk identity, with no truncation.
- **Ratios.**
  - B/((n−d+1)/(n+1)·d^(−3/2)ρ^d) rises from 2.1 to 42 over n ≤ 60.
  - P(C₀)·d^(3/2)/ρ^d rises slowly: 5.17 at d = 20, 8.12 at 80, 9.98 at 320 and 10.27 at 640 (double precision). Extrapolating with a d^(−1/2) correction gives a constant near 11–12.
  - This is the expected slow approach for a negative-drift walk, and it matches the two-sided form. For B at n = d, the constant is C₊Σq⁻ᵢρ^(−i) + C₋Σq⁺ⱼρ^(−j), and these sums converge like i^(−1/2). Numbers at this range cannot prove boundedness. The proof supplies it.

## Replay

SHA256SUMS verifies (2/2), and `ranks.py` replays byte-identically (0.4 s).

## Optional points

1. §2 repeats SplitSharp's derivation of the floor. Now that SplitSharp is audited, a citation would do, keeping the remark that dropping the unit-preimage restriction only enlarges H.
2. The constants in (1) converge slowly (above). If the split paper gives numbers, quote the exact values of B at moderate n and d, not the asymptotic form.

## Comparison with Gemini's first review
(Added after writing the above.)

GEMINI_CHECKS §105 also finds no error, and it covers the same steps. Gemini checked the floor both through SplitSharp and through the note's own derivation with the Chebyshev window. My additions are exact: the independent DP, the brute force from the definition confirming (7), and the slow-convergence ratios.
