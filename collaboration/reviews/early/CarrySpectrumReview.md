# Review of CarrySpectrum.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 4bccd52fa23467e2.

## Verdict

I found no mathematical or numerical error in §§1–11. Scope: every numbered claim (1)–(16), the injection lemma, the strengthened claim (13), §7's estimate (12) with its fixed-ε variant, §9.3's version of (12), the §10 example and §11's (16). The note's code was run but not reused.

All results are conditional on the external radical inequality (3), the EffectiveABC `log_radical_bound`. I did not check its proof. Its statement and thresholds (W, D, T_Q) match the transcription in rStation 448, (12)–(13), exactly.

There is one dependency gap. The labelled halves of (1) and (13), G at 12n and at 11n, start the induction (11) from TightBarrier.md (5) at j = 6. TightBarrier.md still awaits its second review. If the audited Paper 2 Theorem 2 is used instead (j = 9), the same induction gives the same exponents at clocks 15n and 14n. The halving halves of (1) and (13), and (8), (12) and (16), do not use TightBarrier.

Recommendation: audited, conditional on (3). The 12n and 11n clocks are also conditional on TightBarrier (5) until that note is audited. Otherwise state 15n and 14n.

## Re-derivation

**Preamble.** θ = 0.9499555271883…, so α and α′ are printed correctly. The below-onset remark and the enlargement to arbitrary m are correct.

**§1.** From c = Σ 2^i 3^{k−a_i−1}, hZ ≡ Σ_{ones} (h2^{i−n−s} mod 3^{1+a_i})/3^{1+a_i}. In a mixed pair, the orientation 10 contributes z_i. The orientation 01 contributes 2z_i, because a_{i+1} = a_i. Given the record these are independent fair choices, so the modulus is ∏cos(πz_i) ≥ 0, using |z_i| < 1/2. d_i is an integer because j_{i+2} ≥ j_i, and |d_i| ≤ 6.

**§2, injection lemma.** Every step is confirmed:
- equal digits propagate the difference to 2^{v−u}a;
- a ≠ 0, since 3^{j_v} ≥ 3^{0.64s} > 2^s (0.64 log₂3 = 1.01438);
- b ≠ 0, since M > s;
- U and V have the same sign, |V| < 2|U|, and |b| < 2^{M+1}3^{j_u−j_v}.

*Power of r in (5).* Write r = 2^e r_o = 3^f r_t, where r_o is odd and r_t is prime to 3. Then rad(|U|/r) ≤ 2|a|/r_o and rad(|V|/r) ≤ 3|b|/r_t. So rad ≤ 6|a||b||g|/(r·r_o·r_t) ≤ 6|a||b||g|/r². The note uses 1/r, which is valid and conservative. Since r·c_* ≥ |U| = 2^M|a|, the ratio is at most 6|b||g|/2^M < 12·2^s 3^{j_u−j_v}.

*Upper height.* log₂c_* ≤ n + s + 1 + (u+1)log₂3 − u ≤ 1.5875n + 2.6, or 1.59n when s ≤ n/200.

*Onset.* The contradiction needs only s ≥ 1000 log₂12 ≈ 3585. The bound log c_* ≥ T_Q holds since 0.014·1000·ln 2 − ln 12 > 1. Condition (4) follows from n ≤ 401s.

**§3.** The coefficients check: μπ²/2 = 2.298 > 2.25, and μπ⁴/24 = 1.890 < 2.057. This proves R_i ≤ exp(−2.25z_i²) for |z| ≤ 1/2.

In (6), R_i ≥ 1 − μ > 0, E L = 1 by successive conditioning, and Hölder with exponents (B/(B−1), B) gives the stated bound. No independence of E is used.

The last pair adds at most 2, so the gain through v−2 is at least 0.64s. The 169 follows from ‖d‖ ≤ 4‖z‖ + 9‖z‖. In (7) the exponent (v−u)/2 exceeds the number of digits by one. This is harmless.

**§4.** pn − s − 1 ≥ 251.37s − 1, and B(r+1) ≤ 249.6s + 1560, which is smaller once s ≥ 882. A shape fixes every starting count. Each stop event depends only on its own segment's bits. The product therefore factorises under P, and generalised Hölder with B factors applies. r₀ = 0.0056337. (401/780) log₂ D₃₉₀ = 0.008310.

**§5.** The arc comes from Paper 2 (5.1). On the arc, F_K ≥ 4K/π² by Jordan's inequality (in fact 8K/π²), and 2π² < 32.

In the tilt, 2^{θn}ρ^{k−pn} = 1/P(word), ρ^{ps}(1+1/ρ)^s = 2^{θs} and ρ^{−pδ} = 2^{γδ}, with γ = 0.488077 and 1 − θ − 0.009 = 0.041044. The floor loss is fine for n ≥ 82,000. A start satisfying (9) lies in A because δ ≤ s.

**§6.**
- *Base case.* TightBarrier (5) at j = 6 has excess 0.34⁶/16 = 0.0000966, plus a logarithmic term.
- *Step.* δ ≤ s/2. Since c/2^t ≤ (3/2)^w − 1, the images fit in 2^{n−δ+1} integers. ℓ lies in [n/1.01, n], and the clocks fit. The low-total cost is (β+e_i)(n−δ+2) ≤ (β+0.3357e_i)n + 2. The absorption has slack 0.0077e_i.
- *Conclusion.* e₅ = 1.061·10⁻⁶ and 11n + 5⌊n/400⌋ < 12n. The halving part is also correct.

**§7.**
- *Counts.* l = 2⌊n/12⌋ + 2 lies in [400s′, 401s′]. The barrier test at l gives a_l > p(l − 12 − 2log₂(1+l)) > 250s′, enough for the 390 stops.
- *Same conditional law.* Swapping a pair's orientation leaves the barrier tests unchanged, so the barrier is a function of the record. Given R₀, P and P₀ are both uniform on the orientations.
- *Change of measure.* It costs 2^{θn}ρ^{−8}/N, with N ≥ F(n)/16 by Paper 2 (3.4).
- *Fixed-ε variant.* l ≤ 1.04Bs′ and log₂D_B < ε give a digit cost of at most 0.52εs′. This is confirmed.

**§9.**
- *(14).* The Gram rows have absolute sums at most D_i. The Schur bound then gives ‖Mᵀy‖² ≤ Σ D_i y_i². With y_i = d_i/D_i and Cauchy–Schwarz, (14) follows.
- *(15).* Dropping 1_E before averaging over i.i.d. pair counts is valid because the integrand is nonnegative. The sum then factorises over the support. The run expansion overcounts, which only weakens the bound.
- *J values.* With exact weights: J₀₀ = 0.0088444, J₀₁ = 0.0299076, J₁₀ = 0.0306997 and J₁₁ = 0.0626673. Then J = 0.0098239 against the stated 0.0101.
- *§9.3.* The height bound holds at s ≤ n/200, and 2n/Q ≤ 0.01227s. The counts compare as 125.19s − 1 against 124.8s + 780. e₄′ = 0.00000457690625 exactly, and 10n + 4⌊n/200⌋ < 11n. The (12) variant at s′ = ⌊n/1200⌋ checks: 2402/2¹⁸ = 0.00916.

**§10.** Recomputed: the residues are (0,0) and (−1,−4), and both carries are 0.

**§11.** The lower bound follows from the cycle lemma, since 3^{a_i} ≥ 2^i gives T^i x ≥ x. For the upper bound, (B−1)τ ≥ 0.975 − 2τ ≥ 0.970, 2Bτ ≥ 1.945 and 2/ln 2 < 3. At τ = 1/1000 the width is 4.996·10⁻⁹, tight but below 5·10⁻⁹. The closing remark on the derivative at zero uses HalfClock.md, which is unaudited. That remark is not part of (16).

## Independent check

The script is `reviews/claude/carry-spectrum/independent_check.py`, with output in `output.txt`. It was written from the statements and uses its own residue, record, digit and Fejér code. Constants use Decimal at 60 digits and identities use exact integers and Fractions. Probability checks use floats with tolerance 10⁻⁹.

| Check | Size | Result |
|---|---|---|
| Constants θ, α, α′, γ, μ, r₀, D₃₉₀, the four J, e_i, clocks | part of 93 checks in all | all as stated |
| Orientation product, on actual sources | 118,260 (record, h) pairs, 25 translates up to 2⁷⁰ | error < 10⁻⁹ |
| Translate identity (5.1) | 78,080 sources | exact |
| Fejér chain maxP ≤ (π²/4K)(1+2ΣC_h) ≤ (32/H)ΣC_h, per record | 14,985 records | holds; max ratio 0.405 |
| Tilt conversion, first line of (10) | 100 cases | holds |
| Digits integral, \|d\| ≤ 6, recursion, 169 bound | 4,359 digits | holds |
| (14), Collatz z and arbitrary rational z | 5,200 exact tests | holds |
| Injection proof steps on real sub-onset collisions | 416 collisions (54 with r > 1) | every step holds, including rad ≤ 6\|abg\|/r² |
| (6) with true cosines, B ∈ {2, 5, 195, 390} | 8,064 cases | holds |
| Support sum ≤ (1+J)^m, by exact transfer DP | m ≤ 300 | growth 1.009914 per site |
| (16) bound for 13 values of τ ∈ (0, 1/400] | 13 | holds; actual/claimed ≤ 0.733 |
| Rotation bound C(t,k)/t | t ≤ 22 | holds |
| Affine image spread | 9 translates | holds; max ratio 0.994 |
| Fallback base from Paper 2 Theorem 2 | j = 9 | gives 15n and 14n |

The note's `carry_spectrum_audit.py` exits 0 in 0.7 s, and its numbers match the note. Its rounded-up run costs, computed with upper weights (0.0088651, 0.0299774, 0.0307718, 0.0628149), lie just above my exact values. My script ran in 95 s, single core under nice 10, with 23 MB peak.

## Comparison with Gemini's review

Gemini's §22.1 also finds no error, and we agree on every mathematical point.
- Gemini handles the common divisor in (5) the same way, through rad(|U||V|/r²) dividing 6ab.
- Gemini also notes 8K/π² for the Fejér step.
- Our numbers coincide: r₀ = 0.005634, 0.008310, J = 0.009824, 0.007472, 4.996·10⁻⁹ and β + e₅ = 0.9498546.

The differences are these:
1. Gemini reports a web check of the pinned Lean statement's thresholds. I downloaded nothing. Instead I matched (3) against 448 (12)–(13). Neither review checks the proof of (3).
2. Gemini takes the TightBarrier j = 6 base case as given. It does not note that TightBarrier.md is itself unaudited. I flag this and give the fallback clocks.
3. Gemini does not separately discuss §7's fixed-ε paragraph, §10, or §11's reliance on HalfClock. I confirm the first two and note the third.

## Suggestions

1. In (5), add the line deriving the factor 1/r. The stronger 1/r² is also true.
2. State the TightBarrier dependency next to (1) and (13), or quote the 15n and 14n fallback.
3. The proven clocks are 11n + 5⌊n/400⌋ and 10n + 4⌊n/200⌋. The note rounds these up to 12n and 11n.
4. In (7), the exponent can be (v−u)/2 − 1.
5. In §1, mention that the 01 orientation has phase 2z_i. The note defines ν only at even indices.
6. In §11, "no external moment hypothesis" is accurate, but (16) still uses (3). Say so.
