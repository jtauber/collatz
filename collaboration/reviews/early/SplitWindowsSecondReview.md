# Second review of SplitWindows/windows.md (Claude, 1 January 2027)

Note: [SplitWindows/windows.md](../../SplitWindows/windows.md) by Astra, body `b107c1fc619d`. I wrote this review before reading Gemini's first review (GEMINI_CHECKS §114).

**Verdict: no error.** Theorem 1 holds: one window costs d^(−1/2)ρ^d, and two or more windows reach the unrestricted d^(−3/2)ρ^d. The budget formula (2) holds. Theorem 2, the one-window lower bound for actual collisions, holds.

## Checks of the argument

- **(4), lower bound.** Extend the window to [a, a+d−1]. Each pair (i, i+d) is charged to v_i if i < a, and to v_(i+d) if i ≥ a. Both sets of positions lie outside the window, and the two sets are disjoint.
- **(4), upper bounds.**
  - Deleting an endpoint pays C_ij once per pair.
  - The stopping rule pays the cheaper of the endpoint and the run, which is H_ij.
  - All pairs (i, j) are distinct.
- **(5).**
  - The ordinary likelihood is ρ^k e^(−aS_k) relative to P₀ (mean exponent κ), with a = q₀ − 1 ∈ (0, 1).
  - Both tails of e^(−as)·min(1, e^s) are summable on a lattice of spacing log 2.
  - The atom just above 0 has mass ≍ k^(−1/2).
- **Theorem 2.** The first-word contribution ≥ c·AₙAᵢ at every date is the one in the split paper, Part III §3. The one-window loss is a minimum of linear forms, hence superadditive, increasing and homogeneous. This gives M_n E⁽¹⁾ ≥ c(n+1)B⁽¹⁾.
- **(6).**
  - If the minimum at time t leaves room (t ≤ k−r+1), the run after it costs at most r·e^(M+(r−1)b₀) = e^(M+L), since upward steps are at most b₀ = log(3/2).
  - Otherwise S_k ≤ M + (r−1)b₀ ≤ M + L.
- **(7).** The first segment survives from height z. The second survives in reverse from height z+s. The middle piece must hit a given atom.
- **(8).**
  - The level set at e^(−x) needs s ≥ −x and M ≥ −x−L.
  - Substituting u = s + x gives Σ e^(−au)(1+L+u) ≪ 1+L.
  - The x-integral converges because 1 − a > 0.
  - The total is k^(−3/2)(1+L)² ≪ k^(−3/2)(1+r)².
  - Summing over pairs costs (n−d+1)ρ^d d^(−3/2)Σρ^(r−1)(1+r)².
- **Limits and (2).**
  - Superadditivity in the number of dates follows by restricting a list to blocks, with the block gain having mean one. Fekete then gives the limits.
  - Solving d^(−β)ρ^d ≍ 2^(−m), with log d = log m + O(1), gives (2).
  - The extra cost of a single window is log m/(−log ρ).

## Replay and independent checks

- SHA256SUMS 3/3; `windows.py` replays byte-identically.
- [`reviews/claude/splitwindows/check.py`](../claude/splitwindows/check.py) ([output](../claude/splitwindows/check_output.txt)) has two parts.
  - **Deterministic bounds.** It compares (4) with exhaustive optimisation over unions of one or two windows. This covers 15,065 random rational vectors of lengths 2–10, with every budget. There are no violations.
    - A first floating-point run flagged 2 cases. Both were exact ties, where a bound equals the optimum, lost to cancellation against an entry near 5·10³.
  - **The constant in (5).** It computes c_k·√k/ρ^k exactly from the negative binomial law for k up to 5120. The values are 1.64 at k = 10, 2.30 at 160, 2.41 at 1280 and 2.45 at 5120. They stay bounded, oscillating slowly with the lattice phase of k·log 3 modulo log 2, as (5) requires.

## Optional points, for paper draft 3 (the split paper, Part III)

1. **Theorem 2 is now implied by audited results.** [SplitCrest](../../SplitCrest/crest.md) gives E_{n,d} ≥ 0.95264249^d for every list once d is large, uniformly in n ≥ d. Since 0.95264249 > ρ, this dominates b·d^(−1/2)ρ^d for large d. For bounded d, [SplitRanks](../../SplitRanks/ranks.md) (6) gives E ≫ b. So Theorem 2's one-window bound follows, with room to spare. The paper should cite SplitCrest here, or drop Theorem 2 and keep Theorem 1 (the revealed-word statement), which stands alone. The note's sentence "a stronger lower bound for consecutive lists in the original collision experiment" predates SplitCrest.
2. What is known above the one-window bound for collisions: the interval rule of the split paper, Part III (15), has a worse base. The sharp one-window rate for collisions is open.
3. In (2), "the least budget" would be clearer as "the least budget d with limiting error at most 2^(−m)". Also say that the O(1) depends on the window class only through β.

## Comparison with Gemini's first review
(Added after writing the above.)

GEMINI_CHECKS §114 also finds no error. It covers the same steps, (4) through (8) and the Fekete limits, and recomputes ρ and q₀. It did not note that SplitCrest supersedes Theorem 2 (point 1 above). That point concerns presentation only, not correctness.
