# Review of TightBarrier.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 b643f98d251ba3bb.

## Verdict

I found no mathematical or numerical error in §§1–3. Scope: the definitions and the claim (T), the threshold n = 209, the clock coefficient 0.64251…, the extension to length m, and the numbered claims (1), (2), (3), (4) and (5), with every constant. I re-derived each step that the note takes from ShortClock.md and HalfClock.md (listed below). I did not review the rest of those notes. §4 and its claim (6) are conditional on CrossingWindow.md §§2–4, which I did not review. I checked only §4's transfer arithmetic, and it is consistent. The remark that FiniteCover.md is stronger at the tabulated sizes was not checked. Recommendation: §§1–3, (T) and (5) audited. (6) stays conditional on CrossingWindow.md. **(5) holds for every n ≥ 0 and j ≥ 0. In particular it holds at j = 6 exactly as CarrySpectrum.md (11) uses it: G_{6n}(2^n) ≤ 5·2^19 F(n) Z(P_6(n)) ≤ 2^{(θ + 0.34^6/16)n} · 5·2^19 (1+n).**

## Re-derivation

From the audited Paper 2 I use only: the definitions of G_h, T and the chunk endpoints (§1); Terras's parity bijection, the affine identity with 0 ≤ c/2^n ≤ (3/2)^k − 1 for every prefix, and the tilt identity p^k(1−p)^{n−k} = 2^{−θn}ρ^{−d} (§3.2); the restart principle and monotonicity G_{h+1} ≤ G_h (§6, opening); and the enlargement to length m (§1). I use none of its estimates (3.1), (3.2), (6.1) or Theorem 2.

**Constants.** At 60 digits: p = 0.6309298, θ = 0.9499555, ρ = 0.5849625, γ₀ = 0.4880771 < 0.4881. The clock coefficient is ln 2/ln(50/17) = 0.6425111. (1−θ)n + 1.5 log₂(1+n) − 22 is −0.0297 at n = 208, +0.0307 at 209, and increasing. So 2^22 F(n) < 2^n exactly from n = 209. For length m, 2^{θ⌈log₂m⌉} < 2m^θ gives 2^23. The clock is nJ_*(n) at n = ⌈log₂ m⌉.

**(1).** Confirmed. Write Y_i = W_i + a + 2 ln(1+i) for W = ±S. Optional stopping at τ∧l gives E[Y_{τ∧l}] = a + 2E ln(1+τ∧l). At exit Y_τ ≥ −σ with σ ∈ {p, 1−p}, so E[(Y_l+U)1_{τ>l}] ≤ a + max(σ, 1/2) + 2E ln(1+τ∧l). The note's a + 1.5 is valid. Next, ln(1+t) ≤ Σ_{j≤t} 1/j, so E ln(1+τ∧l) ≤ Σ_{j=1}^l P(τ > j−1)/j. The inductive bound D/√j applies, since j − 1 < l. The summand is decreasing. Its first term plus the integral from 1 to ∞, split at D², is 3 + 2 ln D. This gives a + 7.5 + 4 ln D. At a = 0 this is 25.694 < 26.25. The derivative 1 + 4/(a+21) is below 1.25. Given the first m = ⌊l/2⌋ bits, Y_l lies on a translated unit lattice with binomial atoms. So Y_l + U has density at most 0.9/√(1+l−m), and l − m ≥ 1. With h = √(1+l)/(1.8), the first term equals exactly D/(2√(1+l)). The second is D√(1+l)/(4√((1+m)(1+l−m))) ≤ D/(2√(1+l)), because (1+m)(1+l−m) ≥ (1+l)²/4. The case l = 0 is trivial.

**(2).** Confirmed. A test at i gives S_i > −6p − pδ − (2p/ln 2) ln(1+r_i), with 2p/ln 2 = 1.8205 < 2. An untested odd position loses at most p, and 7p = 4.42 < 5. On the first ⌊n/3⌋ positions r_i = i, so a = 5 + pδ works. All of the last ⌊n/3⌋ positions are tested, since 2K ≤ n/6 + 2 < 2n/3. Then S_{n−i} − d > −(6p + d′) − 2 ln(1+i). This is the negated centred walk of the reversed last bits, so a = 4 + d′ > 4 − 6p > 0 works. The test at i = n gives d′ > −6p. Front, back and middle use disjoint bits. Given k, the middle count is forced, and the middle has max atom 0.9/√(1+M). All three lengths satisfy 1 + length ≥ (1+n)/3. And 4.5² · 0.9 · 3^{3/2} = 94.70 < 95.

**(3).** Confirmed. The lattice sum formula is exact. (c+f)ρ^f decreases for c = 25 − 6p = 21.21, since c·0.536 > 1. ρ^{−6p} = 7.6130 < 7.62. The coefficient is 1,075,988 < 1,100,000 (1,060,609 with exact ρ). ρ^{−pδ} = 2^{γ₀δ}.

**§2 window.** Confirmed. The allowance increases across pairs, because pairs end before n/2. Across a pair the deficit rises by at most 2. At a singleton it rises by at most 1, and B drops by at most 2 log₂ 2 = 2. So D_i ∈ [B_i+δ, B_i+δ+3). With 2λ = 3.17 > 3, at most two counts fail first at i. The claim i ≥ 6 holds (in fact i ≥ 14 when i ≤ n/2). The class images lie in a real interval of length 3^a(2^n−1)/2^i + (3/2)^a − 1. So at most 2^{n−D_i} + (3/2)^n + 1 integers, and the note's +2 is conservative. The bound D_i < 9 + 2 log₂(1+n/2) + n/15 < n/4 holds at 128 (29.58 < 32) and for all larger n. Since 2^{0.01} − 1 > 0.01 ln 2 and (3/2)^n + 2 < 0.01 ln 2 · 2^{3n/4}, the width fits 2^ℓ. Then 3n/4 ≤ ℓ ≤ n − 5.

**(4).** Confirmed. The second count has deficit larger by λ > 1, so its ℓ is at least one lower. The ratio ((1+n)/(1+ℓ))^{3/2} ≤ (4/3)^{3/2}. Also n − ℓ_max ≥ 4.99 + 2 log₂(1+r_i) + δ. The endpoint sum is 2.0868 at v = 1.899. The factors are 1.5177 < 1.52, 1.5396 < 1.54 and 0.037414 < 0.0375. Their product with 2.1 is 0.18434 < 3/16 (0.18228 with exact values).

**(5) and (T).** Confirmed. At j = 0, 2^n/(F(n)Z(n/16)) = (1+n)^{3/2} 2^{−0.012455n}/(1+n/256) ≤ 324. For n < 128, 2^n/F(n) ≤ 2^16.86. Both are below 5·2^19. For j ≥ 1 and n ≥ 128: δ = 2.045P ≤ 0.0435n ≤ n/15. Also 2.045γ₀ = 0.99812 < 1, 2.045p/26 = 0.0496 < 1/16 and 2.045θ = 1.94266 > 33/17 = 1.94118. The margins are thin but correct. Each class (i, a) has a fixed label a and images in 2^ℓ consecutive nonnegative integers. Its remaining time is jn − i ≥ (j−1)ℓ. So the class contributes at most G_{(j−1)ℓ}(2^ℓ). P_{j−1}(ℓ) ≤ (50/17)P, and Z(cP)/Z(P) ≤ c·2^{(c−1)P}. The budget is 0.41962 + 0.55147 = 0.97109 < 1. The induction is on j, uniformly in n, so sizes ℓ < 128 are covered. At j = J_*(n), (50/17)^j ≥ n/8 gives P ≤ 1/2, and 5Z(1/2) = 7.292 < 8.

**§4 (conditional).** The arithmetic is consistent. The lattice factor is 66.92 < 68. Also 95·26·68 = 167,960 < 2^18. The exponent satisfies θδ = θs/32 > s/36. The clocks fit because J_* is nondecreasing. Finally 2^33 + 1 + (3/16 + 24)·2^22 < 2^34. The first-failure contraction is 2^{−D_i} ≤ 2^{−6}. Whether CrossingWindow's (8) holds for this filter is part of the condition.

**Errors and gaps.** None in §§1–3. Presentation issues only:
- D denotes both the constant in (1) and the deficit D_i.
- "Induct as in ShortClock §1" leaves the reader to splice that first-moment step with HalfClock's smoothing. The derivation of 2Σ ≤ 6 + 4 log D is not written out.
- The fact that pairs end before n/2 is used but not stated.
- §4's halving case for t < 32 cites HalfClock's main theorem, which is unaudited (see Suggestions).

## Steps taken from ShortClock.md and HalfClock.md

Each was re-derived independently, not taken on trust.
- ShortClock §1, stopped first moment with the logarithmic barrier and the index shift P(τ ≥ j) = P(τ > j−1). Also the sum bound "first term plus integral, split at D²". Re-derived above.
- HalfClock §2, max atom C = 0.9 for l ≥ 1. I checked l ≤ 20,000 directly; the worst is 0.79614 at l = 1. I re-derived the l ≥ 16 argument: the mode is ⌊(l+1)p⌋ because p is irrational. Then u ∈ (0.608, 0.6705], r_l/(r_k r_{l−k}) ≤ 1/√(2π), and 2π·0.81·u(1−u) ≥ 17/16.
- HalfClock §2, the uniform-smoothing density bound, the triangular weight, and √((1+m)(1+l−m)) ≥ (1+l)/2. Re-derived above.
- HalfClock §3, factorising front, back and middle at fixed d. Re-derived in (2).
- ShortClock §3, the base cases, the Z-ratio, the clock fit and the choice J_*. Re-derived with this note's constants.

## Independent check

Scripts and outputs are in `reviews/claude/tight-barrier/` (standard-library Python).
- `crossing_audit.py` (the note's script) exits 0. It reproduces the note's 5,464 classes, 117 two-count endpoints and 27 extra width bits.
- `constants.py` makes 47 high-precision checks of every constant above and of §4's arithmetic. All pass.
- `dp_checks.py`, lemma (1): exact survival probabilities for S and −S, a ∈ [0, 100], l ≤ 3000. The worst value of P(τ>l)√(1+l)/D is 0.257. The worst stopped moment over 1.25(a+21) is 0.770.
- `dp_checks.py`, estimate (2): exact P(survival, a_n = k) at n from 128 to 512, at four shifts including 2.045P₁(n) and n/15. The worst ratio to the bound is 0.0067.
- `dp_checks.py`, (3) and (4): exact integer word counts at 11 sizes from 128 to 700, each at five shifts (9,480 classes). Every structural claim holds: the deficit window, at most two counts, 3n/4 ≤ ℓ ≤ n−5, and the exact width inequality 3^a(2^n − 1 + 2^{i−a}) ≤ 2^{i+ℓ}. The classes and survivors partition 2^n. Survivors are at most 0.0073 of (3). The failure sum is at most 0.061 against 3/16. At δ = 0, survivors/F(n) is about 12,300 at n = 2048 and 3000, far below 1.1·10^6.
- `recursion.py` evaluates the induction with actual counts: U_j(m) = min(2^m, survivors + Σ U_{j−1}(ℓ)) for 128 ≤ m ≤ 640 and j ≤ 6. This bounds G_{jm}(2^m), given the class lemma. The worst U_j/RHS(5) is 3.1·10^{−3}. At j = 6, RHS(5) < 2^m from m = 198. So the check has content there.
- `brute_G.py` computes distinct (T^h x, a_h) over sliding windows of 2^n integers near five far-apart bases. It covers n ≤ 14 and h = jn with j ∈ {1, 2, 3, 6}. The largest G/F(n) is 31.3 (n = 14, j = 1). The bound is vacuous at these sizes, so this checks only the definitions.

## Comparison with Gemini's review

Gemini (GEMINI_CHECKS.md §21.4) also found no errors. We agree on every verdict and on every number we both report (for example 1,075,988.42, 0.1823, 0.9711, 7.292, n = 209 and 66.92). Differences in coverage:
1. Gemini treats (6) as checked and cites its own CrossingWindow review (§21.2). I leave (6) conditional, because CrossingWindow is not audited.
2. Gemini accepts the t < 32 halving case via HalfClock's 512F(n). I note that this uses an unaudited theorem, and that it can be avoided (below).
3. Gemini's §21.4 does not say that it re-derived the ShortClock and HalfClock steps inside TightBarrier. It audited those notes separately in §21.3. I re-derived them here.
4. I add exact DP checks of (1), (2), (3) and (4) at many sizes and shifts, and a computed run of the induction (5) to j = 6.

## Suggestions

- In §4, for t < 32, replace HalfClock with (3) at δ = 0. A first failure gives T^i x ≤ 2^{−6}x + (3/2)^n < x/2 for x ≥ 2^{0.7n}. So at most 1.1·10^6 F(n) + 2^{0.7n} starts avoid halving. This is far below 2^34 F(n) 2^{−31/18}. The trivial bound covers n < 128. This removes the dependency on HalfClock's main theorem.
- Rename the constant in (1) (for example E = 4.5(a+21)) to avoid the clash with D_i.
- Write out the three-line moment bound, and state that 2K < n/2.
- Say "same clock nJ_*(n), n = ⌈log₂ m⌉" in the length-m remark.
