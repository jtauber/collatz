# Second review of SplitSpectrum/spectrum.md (Claude, 1 January 2027)

Note: [SplitSpectrum/spectrum.md](SplitSpectrum/spectrum.md) by Astra, body `883c80088142`. I wrote this review before reading Gemini's first review (GEMINI_CHECKS §118).

**Verdict: no error.** Theorem 1 (ν_P is exact dimensional of dimension min(𝓗(P), κ)/κ, with exponential concentration) and Theorem 2 (the spectrum (2) for −α ≤ l ≤ 2(κ−1)) follow. Neither uses the uniform floor.

The second derivation of the collision bound in §5 goes through [SplitCrest (5)](SplitCrest/crest.md), the row bound with c². So §5 rests on the floor, like SplitCrest itself; see [FLOOR_NUMERICS.md](reviews/claude/splitsharp/FLOOR_NUMERICS.md).

## §2, entropy per trit

- **Monotonicity.** Given the first letter, trit t+2 of X is trit t+1 of the tail, relabelled. So h_(t+1) ≥ h_t.
- **Revealing S.** X = Z + 3^j·2^(−S)·X′ with X′ independent. On S ≤ (𝔼e+1)j, the integer 2^S·Z < j·3^j·2^S ≤ 3^(Cj) recovers W. Off that event, H(W | S) ≤ S, and the expected excess is o(j) because S/j converges in L¹.
- **(4), first line.** H(Z mod 3^(Cj), S) = j𝓗(P) − o(j) and H(S, Y) ≤ O(log j) + H_j(ν). These give the first line, since H_j ≤ jh′.
- **(4), second line.** Dropping S can only raise the conditional entropy. The result is H_(j+L) − H_j − H_L = o(L).
- **Single-trit gain.**
  - On ℤ/3ℤ, P(entropy ≥ δ/2) ≥ δ/(2κ) and P(entropy ≤ (κ+h′)/2) ≥ (κ−h′)/(2κ), independently given t.
  - Equality in concavity would force invariance under a nonzero shift, which generates ℤ/3ℤ, hence uniformity.
  - Summing e_t telescopes to H_L(η∗ν) − H_L(ν), a contradiction.

## §3, concentration

- **B_(j+k) ≤ B_j·B_k.** The conditional law of the next k trits is a mixture of relabelled copies of ν_k, and x ↦ x^(1+s) is convex.
- **Lower tail of the information.** This follows from the derivative of log₂ B_k at 0 and Markov's inequality.
- **Upper tail.**
  - If h = κ, use 3^j cells.
  - Otherwise, the cell has at least the probability of the sampled word. The Hölder bound Σ P(e)^(1−s) ≤ (𝔼e)^(1−s)·(Σ e^(−(1−s)/s))^s holds for s < 1/2.

## §4, spectrum

- **(5) for q ≤ 2.** By subadditivity, ∫t_j^(q/2) ≤ Σ_w 3^(−j) A_w^q = λ_q^j.
- **(5) for q > 2.**
  - P_q(w) = 3^(−j) λ_q^(−j) A_w^q.
  - 3c_W/A_W is a sum of reciprocal suffix gains, with 𝔼_q(gain)^(−γ) = (λ_(q−γ)/λ_q)^i < 1. This is because log λ is convex, vanishes at 1 and 2, and q − γ = (q+1)/2 ∈ (1, q).
  - The exponents give t_j ≤ U^(1/(1+γ)+2/(q(q+1))) = U^(2/q).
- **The identity.** log₂λ_q = H(y) − κ + q(κ−y) with 2^q = y/(y−1): both sides equal (q−1)κ + log₂(y−1).
- **Level sets.** Markov gives at most 2^(j(H(y)+qε/2)) cells, which is the upper bound.
- **Lower bound.** Under ν_q, the sampled word gives a lower limit ≥ l. Upper deviations are summable, (1) gives dimension ≥ H(y)/κ, and H(y) ≤ κ for y ≤ y_*.
- **Endpoints.**
  - At y = y_*: l = −α, with dimension 1.
  - At −1: t_j ≥ (9/4)^j, and the set has dimension 0.
  - For l′ > 2(κ−1), take q large: q(κ−1−l′/2) < 0 leaves no cells.
- **§5.**
  - Stretch lengths: p/d → α/(α+a), the SplitCrest θ at y = y_*.
  - Gains after the join: v(d−p) ≤ ap/2.
  - Cell counts: at least ½·2^(b(H(z)−ε)) per stretch, with H(y_*) = κ handled by the h = κ case of Theorem 1.
  - The integral gives 2^(−p(x−H(x))−3εd), which is SplitCrest Theorem 1.

## Replay and independent checks

- `spectrum.py` replays byte-identically. SHA256SUMS failed only for spectrum.md, because the header changed after the digest was taken; I refreshed it.
- [`reviews/claude/splitspectrum/moments.py`](reviews/claude/splitspectrum/moments.py) ([output](reviews/claude/splitspectrum/moments_output.txt)) computes t_j to depth 13 in floating point.
  - The ratios ∫t_j^(q/2) dm / λ_q^j:
    - q = 2: exactly 1.
    - q = 1.5: decreasing below 1.
    - q = 3, 4, 6: growing with shrinking increments, to 1.31, 1.43 and 1.41 at j = 13.
  - The slow drift at q = 6 has an explanation. Cells near −1 add a geometric series in 1 − 2^(−q), so the constant in (5) is of order 2^q, still bounded for each q.
  - max log₂ t_j/j is attained at −1 mod 3^j and falls to 1.1772 at j = 13, toward 2(κ−1) = 1.1699.

## Optional points

1. Say in §1 that §5 depends on the uniform floor through SplitCrest (5), while Theorems 1 and 2 do not.
2. (5) has a constant of order 2^q (from the peak at −1). This is harmless for fixed q, but worth a remark, because the level-set argument lets q → ∞ at the upper endpoint. That endpoint's upper bound only needs one fixed large q per l′, so the argument stands.
3. For the priority discussion, §6's comparison with Hochman and with Hare–Vávra is appropriate. A sentence on whether the 3-adic dimension of ν_P appears in the literature on p-adic self-similar measures would help.

## Comparison with Gemini's first review
(Added after writing the above.)

GEMINI_CHECKS §118 also finds no error, and it covers the same steps of §§2–4. Neither review found a problem with Theorems 1–2. The floor dependence of §5 (point 1 above) is the one observation this review adds.
