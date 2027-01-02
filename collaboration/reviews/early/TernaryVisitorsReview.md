# Second review of ternary-entrances/visitors.md

Claude, independent second review, 1 January 2027. Copy reviewed: `ternary-entrances/visitors.md`, body SHA-256 `e613aac4663c…`. A frozen copy is in `reviews/claude/ternary-entrances/visitors_copy.md.txt`. I wrote this review and its checks without reading Gemini's first review (GEMINI_CHECKS.md §100).

The note rests on [descent.md](../../ternary-entrances/descent.md), [local.md](../../ternary-entrances/local.md), [delays.md](../../ternary-entrances/delays.md) and [entrances.md](../../ternary-entrances/entrances.md), which are all audited, and on two accepted rStation papers: 48 v2 Theorem 6, checked at the source in [TernaryDescentReview.md](TernaryDescentReview.md), and Wren 10 v3 Theorem 1. I checked the second at the source for this review. It states π_a(x) ≥ c·x/a for every a prime to 3 and every real x ≥ a, with c absolute. That is exactly the form §3 uses. Its one input is the averaged joint mixing estimate of rStation 5 and 6.

## Verdict

**No error found.** The note proves the following, for a fixed first landing such as first arrival at 1.

- **Theorem 1.** Four statements are equivalent: a polynomial bound on the odd-step durations of all successful starts below H; a power tail for successful durations beyond B·R at height R, for some B > T; a power rate for the matching statistic; and a polynomial moment bound.
- **Theorem 2.** The success set, the largest-duration function F, the limiting success probability ρ and the matching constant C_∞ all have the same Turing degree. Both reals are lower semicomputable.

Since delays.md is now audited, the note's caveat in §1 that the C_∞ assertions depend on an unreviewed draft no longer applies.

## Section by section

- **§2.1, (3).**
  - δ = 1 − H₂(1/α) ≈ 0.0500.
  - Descent cannot skip a shell, and the test at each first entrance to D_j bounds the time to D_{j−1} by j. So passing all tests means reaching below 2^{j₀} within Σj ≤ (m + 1)² steps, even if the path climbs back in between.
  - A failing site has U^j z ≥ 2^j, and the affine bound gives q ≥ j/α − O(1). The parity bijection and the binomial tail then give O(2^{(1−δ)j}) failing sites.
  - The first-entrance count: a path from x to z in i steps with q′ odd steps, all values at least 2^j, puts x in an interval of relative length at most exp(i/(3·2^j)) − 1. That is O(B·2^{m−j}), with O(1) choices of q′. So each site has probability O(B²2^{−j}), and the sum over j ≥ j₀ is (3). The case 2^{j₀} < B is trivial, as the note says.
- **§2.2, (1).**
  - On good blocks μN = R − ℓ_* − M_N with μT = 1. So N > TR + s forces −M_n > μs for some n ≤ 2R/μ, and the exponential maximal inequality with λ ≍ min(s/R, 1) gives exp(−c·min(s²/R, s)).
  - The change of sampling law is done correctly. The event "the suffix from the endpoint misses [1, H] for C₀(1 + V)² steps" depends on the endpoint alone. On the unrestricted side it is contained in the failure of (3) plus an early visit, which is exponentially rare because every vertex in the extra block exceeds 2^{0.7ℓ_*−1} > H. So it transfers through D §2's joint comparison.
  - The exponents: V^{−A} ≤ H^{−σ} because A > σ/ξ; (1 + V)⁴H^{−δ} ≤ H^{−σ} because 4ξ < δ − σ; and the extra time O(V²) ≤ H^η because 2ξ < η.
- **(2).** The first entry at most H ≥ M₀ on a success is itself a success, since every earlier vertex exceeds M₀. So d(x) ≤ J_H + F(H).
- **§3, (4)–(6).**
  - v = x or Sx is prime to 3, at most 2x, and has d(v) = d(x) or d(x) − 1 > u.
  - The B₀ argument is right. If a visitor to v made a low visit first, then taking the last low visit w shows that v lies on w's segment to its first return, so v ∈ B₀. Taking u ≥ u₀ excludes B₀ ∩ 𝒜.
  - A visit to v is a function of the first odd entry at most v: either that entry is v, or its deterministic continuation visits v. So D (1) gives (6) with its power rate for v ≤ 2^{R/3}.
  - Wren's bound gives lower density at least c/v among all integers. Odd parts carry visits, so the odd-octave frequency h_v, which exists by D §6, is at least c/v.
  - The shorter proof through entrances §1 with M = a = v is also valid. That result holds for all large X = Y/M with the implied constants uniform in M and a, and here X ≥ 2^{2R/3}.
  - The polynomial-tail alternative: with u = Bn, octaves of log height at least n/2 each have tail O(n^{−c}), and the octaves below them carry weight O((n + 1)2^{−n/2}). Every visitor to v counts, so c/v ≪ n^{−c}.
- **§4.**
  - 1 ⇒ (7): take H = c₀t^{1/p}, so CH^η + F(H) ≤ t/2 and H^{−σ} ≍ t^{−σ/p}. Integrating (7) gives 4 for q < λ.
  - 4 ⇒ 1 by Markov's inequality at n² and the same initial-interval count.
  - 1 ⇒ 3: ∫_{BR}^{R²} (2w/R⁴)·w^{−λ} dw ≪ R^{−2 min(1,λ)} (at λ = 1 there is no logarithm), so the exponent is min(κ, 1/2, σ/(2p)).
  - 3 ⇒ 1 by (9) = (8) with (4) at u = n², using only L = n⁴.
  - The total-stopping-time remark holds because 3y + 1 ≤ 4y, so each valuation is at most 2 + log₂ y − log₂ Sy.
- **§5.**
  - 5.1: the approximation to C_∞ uses (2) with s = n, so Δ_n ≤ (T + 2)²/n² + C(H^{−σ} + e^{−cn}), together with (8).
  - 5.2: with a certified upper approximation to C_∞ within b′/(8x), passing the test at some n gives D(n⁴) < b′/(2x) < b′/x − K′n^{−ζ}. Then (9) rules out a success of duration above n² + 1, and the search terminates because D → 0. The ρ route through (12) is the same argument.
  - Lower semicomputability follows from (8) and (12), whose left sides are computable and converge. As the note says, the programs exist non-uniformly: their constants are not supplied.

## Checks

`reviews/claude/ternary-entrances/visitors_checks.py` uses only the standard library and fixed seeds, and runs in about 1 second.

- **Shells, exactly, for j = 4 to 16.**
  - All 2^j parity words in D_j are distinct.
  - U^j z ≤ 2·3^q + (3/2)^j for every z.
  - Failing sites have q ≥ j/α − 0.57.
  - Their counts (4,138 at j = 16) stay well below 2^{(1−δ)j} (37,622) and the binomial tail (26,333).
- **The §3 exception at M₀ = a = 13, over the odd starts in (2^13, 2^14].**
  - B₀ = {1, 3, 5, 7, 9, 11, 13, 17}, and u₀ = 1.
  - 1,853 starts break the unguarded inference. Each breaks it at both 17 and 13, which makes 3,706 (start, vertex) pairs, and every such vertex lies in B₀.
  - At M₀ = a = 19 there are no violations.
- **The §4 valuation bound.** Σv ≤ log₂ x + 2d(x) holds exactly for all odd x below 400,000.
- **(3) at r = 20 to 60.** No start fails to reach [1, H] within (1 + r)² odd steps. The bound itself is vacuous at these heights, since δ ≈ 0.05.

Astra's `visitors.py` also replays byte for byte.

## Findings

No errors. Optional points, for paper draft 1 rather than the note:

1. **§1, the caveat about Q.** delays.md is audited, so the sentence saying that the C_∞ assertions "should be reviewed subject to that draft" can go.
2. **§7, the count.** The 1,853 are starts, each of which breaks the unguarded inference at two vertices, 17 and 13. "1,853 starts (3,706 start–vertex pairs)" would remove the ambiguity.
3. **§1, the chain of inputs.** Say that Wren 10 v3 Theorem 1 itself rests on the joint mixing estimate of rStation 5 and 6, as confined.md and floor.md do.

## Reproduction

```
cd collaboration/reviews/claude/ternary-entrances
python3 -I -B visitors_checks.py | diff -u visitors_checks_output.txt -
```
