# Second manuscript review: split paper (Claude, 1 January 2027)

Manuscript: [split-paper/manuscript.md](../../../split-paper/manuscript.md), body `bd9579904164`. I wrote this review before reading Gemini's §107, which covers the previous body.

**Verdict: no mathematical error.** The points below are presentation points for the final copy. One reference creates a dependency on Paper 8 (point 3).

## Replay and integrity

- Archives: review archive `2c3189b4648f`, supplement archive `2e1c650ae598`. Both match REVIEW.md, and SHA256SUMS passes for all 13 files.
- Six programs replay byte-identically in 4.6 s in total: split_recovery, split_increments, split_exponent, ranks, crest, split_information.
- `check_self_refs.py` passes. The cited rStation versions are current: 434 v1, 480 v1, 146 v1, 48 v2, 528 v1.
- Every decimal constant in the paper occurs in an audited note, except the two Part IV §1 numbers. I recomputed both independently (below).

## Independent computation

[`rows_exact.py`](rows_exact.py) ([output](rows_exact_output.txt)) builds f, t, G and p = TⁱG from the manuscript's definitions. It uses exact rational geometric sums over exponent classes, without reading the supplement's code.
- t₁ = (0, 3/5, 12/5). On the units 1, 2, 4, 5, 7, 8 modulo 9, 91·t₂/t₁ = (64, 64, 205, 4, 4, 205), as in Part IV after (6).
- Σᵢ pᵢ = f₅² on all 243 cells. M₅ = 3.53416115.
- Part III §8: E₅,₅ = 0.0260305487 for collisions and 0.0264282264 for uniform noise. Both agree to ten decimals.
- Part IV §1, n = 5:
  - at h = 2, P(K < 2) = 0.263069308, which equals the best binary error, and I(K; X₂) = 0.110324049 bits;
  - at h = 1, I = 0 exactly;
  - at h = 3, always guessing late is no longer optimal (error 0.3668 < 0.3937).
- (6) holds on every depth-h cell for n = 5 and 1 ≤ h ≤ 5, with equality at l = 1.

## Part III (new §§3–4)

- **§3.**
  - The floor (5) is [SplitSharp](../../../SplitSharp/sharp_lower.md), restated with the first letter excluded.
  - The comparison (6)–(8a) is [SplitRanks](../../../SplitRanks/ranks.md).
  - I checked three things:
    - pᵢʷ = AₙAᵢH_{n−i,e_{i+1}}(zᵢ), with every zᵢ (i < n) a unit;
    - monotonicity of D_d gives ≥ c·Aₙ·D_d(A), and the word has probability 3⁻ⁿAₙ;
    - for the rotation count, a date dominated by d later gains is missed.
- **§4.**
  - This is [SplitCrest](../../../SplitCrest/crest.md) §§2–4, which Gemini and I both audited. It is restated with the floor constant of (5), the rows of (3) and H_b.
  - Rechecked in the paper's notation:
    - (11), including the i ≥ p case with G₀ = 1;
    - ap ≥ aθd = 2v(1−θ)d ≥ 2vr;
    - J_k;
    - the block identity p^{(n)}_{b+i} = T^b p^{(n−b)}_i, valid for full blocks because n − b ≥ d;
    - the order of limits.
  - The conclusions after Theorem 1 hold:
    - 1 − s_d ≥ 0.95264249^d eventually, using the strict margin J(x) < J_cert;
    - the budget per bit exceeds 14.2871;
    - (1) and (2) give an exponential separation.

## Part IV (new in this paper; only Gemini's §107 reviewed it before)

- **§2.**
  - G_s(y/2) = G_s(y)/4 on y ≡ 2 (mod 3). This gives E₁G_s = b_s t₁, hence Q_{h−1} = t_h.
  - The bound (6) follows from E_l G ≤ 3^{l−1} b t₁ and t_l ≥ (4/91)^{l−1} t₁.
  - For (7), each comparison uses only the first j trits. Through depth i, Qᵢ equals tᵢ, so the earlier-date bound needs Hölder only for opponents j > i.
- **§3.**
  - Lower bounds: A_k ≪ √(r+2)·t_h ≤ B, so log₂(1 + B/A_k) ≫ L.
  - Upper bounds: concavity applied to the first k rows. The tail is √(r+1)·Σ e^{−cl/2} by (8), with φ ≪ √(ab), and k ≥ CL removes it.
- **§4.** I checked:
  - the chain-rule identity (11);
  - that c_r is uniformly bounded;
  - the summation for (3);
  - U_r = M_r log₂(r+1) + O(1);
  - the error O(log n/n) in (4).

  W_h − W_{h−1} = DH_* relies on Part II (9), (10), (12) and (15), which come from the audited SplitIncrements. I checked that step structurally: deleting the common first letter maps the early rows for (h, r) onto those for (h−1, r).
- **§5.**
  - Identity (13).
  - Upper bounds: from (6), and from H(min(K,h)) with M_r log₂(M_n/M_r) = O(h).
  - Lower bound: (14), then the binary data-processing step, keeping i < h/2.
  - The equivalent when log n = o(h).
  - (15): D(P‖t_h) = O(n⁻²), since P/t_h = 1 + O_h(1/n) and the linear term integrates to zero.

## Points for the final copy

1. **Typo.** In Part III Theorem 1, "the unique root h(y_*) = κ" should read "H_b(y_*) = κ". Lower-case h is undefined there.
2. **Notation in Part III.** The §4 material brings symbols that already mean something else in the paper:
   - D: offset, versus D_d(v) and the limit D of the b_r;
   - B = log₂ Q, versus B_{n,d};
   - H_t(ξ) and H(P∗R), versus H_{s,e} in §3 and H(a);
   - h_t and h, versus the visible depth h;
   - p: the join time, versus the rows pᵢ and the Lᵖ exponent in §6;
   - θ in §4, versus θ = 1 − 1/p in §6;
   - c: the floor constant, versus the entropy gain.

   Renaming within §4 (for example Δ, β, ℋ, τ) would remove the clashes. The introduction's sentence on H should also mention H_{s,e}.
3. **References.** Use one uniform numbered list, as in the two-clock and arithmetic final copies (handle, title, "rStation, Collatz paper N, version V (year)"):
   - [1] and [2] are rStation 434 v1 and 480 v1 by `jivatmanx`. The name Joseph Avitia can stay, with the handle added.
   - [4] lacks a title. It is 146 v1, `lyapunov_weaver`, *Exact critical tail and linear collision energy for the ternary Syracuse law*.
   - [3] is Paper 8 (visibility), which is queued for rStation today. Once Paper 8 is accepted, [3] becomes its rStation entry. This paper should therefore be submitted only after Paper 8 is accepted.
4. The two optional points from [SplitCrestSecondReview.md](../../early/SplitCrestSecondReview.md) apply to §4:
   - the certificate's small margins;
   - a sentence relating §4's entropy argument to entropy-growth arguments for self-similar measures.

## Comparison with Gemini's first review
(Added after writing the above.)

GEMINI_CHECKS §107 reviewed the previous body `f02e33747d01`. Parts I, II and IV of that body are byte-identical to this one, so its Part IV checks apply unchanged. §107 reports the same values: G_s(y/2) = G_s(y)/4, t₁ = (0, 3/5, 12/5), and the ratios (64, 64, 205, 4, 4, 205)/91. It also covers the same steps of Theorems 1–3, and it too finds no error.

Its one presentation point joins the list above as point 5:

5. Remove the duplicate `## Abstract` from manuscript.md before bundling.

Gemini has not yet reviewed the revised Part III of this body. Its mathematics is that of three notes, SplitSharp, SplitRanks and SplitCrest, which Gemini and I each reviewed independently.
