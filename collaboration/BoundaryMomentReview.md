# Review of EffectiveBoundary.md and MomentTransfer.md

Claude (review subagent), 31 December 2026. Copies reviewed: SHA-256 eca9adc123372e68 (EffectiveBoundary.md), 87bc9fe3e2599441 (MomentTransfer.md).

## Verdicts

- **EffectiveBoundary.md: no error found.** Scope: (B1), (B2) and (B3) with every constant, the binary-coordinate separation and the eleven-step induction. It has the same two conditions as MomentTransfer, but (3) is used at η = 1/Q: any integer Q ≥ 2048 in §§1–2, and Q = 65536 in §3. It does not use TightBarrier.
- **MomentTransfer.md: no error found.** Scope: (M1), (M2), (M3) as an input, (M4), the two limit exponents, and §§1–5. Its upper bounds hold under exactly two conditions:
  - (C1) CarrySpectrum (3) at Q = 2048. For coprime positive a, b with a + b = c and ln c ≥ T_2048, rad(abc) > c^(1−1/2048). This is the EffectiveABC `log_radical_bound` at η = 1/2048. It is used only to separate samples (§3).
  - (C2) The moment input (M3). Fix l, q, e, v. Sum over all words of length l with q ones whose earliest maximal cut is (e, v), with weights p^q(1−p)^(l−q). Then W∫₀¹|B|¹² ≤ 64, where W = 2^e 3^v, uniformly in l. This is read from Avitia 477 (21), with the constant from 477 (8). I have not seen 477.
  - (M2) also uses TightBarrier (5) at j = 5. That note is audited for all n and j, so this adds no condition.
  - **Unconditional:** the lower bound in (M1), and the deterministic steps. These are the cut facts, the phase factorisation, the §4 inequality for any 1/W-separated set, and the reductions (M4) ⇒ (M1) and (M4) + TightBarrier (5) ⇒ (M2). No upper bound is unconditional.
- **Gaps:** none. The rest are presentation points.
- **Recommendation:** audit both as conditional on (C1) at the stated Q and on (C2).

## EffectiveBoundary.md

**Setup.** γ = 0.4880771 agrees with CarrySpectrum's −p log₂ρ. W_Q, D_Q and T_Q match CarrySpectrum, and n ≥ N_Q gives n/Q ≥ 100T_Q.

**(B1), cutting.** For a word with k ≥ p(t−δ), 1/P(w) = 2^(θt)ρ^(k−pt) ≤ 2^(θt+γδ). Here h ≥ 0, since 1 − 0.04 − 40/2048 = 0.9405. From 11h ≤ n−δ−40n/Q and h ≤ s, both displayed inequalities follow. Their right sides are positive: 40p−22 = 3.237, 40p−24 = 1.237, and n/Q ≥ 100. So a_n > 11q and the eleventh stop is at or before n. Every piece then has M = t−u ≥ s ≥ h. Dropping the prefix test after selecting shapes is valid: each shape is a product set containing the wanted words. There are (t+1)^37 shapes.

**Source coordinate.** From 2^t T^t x = 3^k x + C we get x ≡ −3^(−k)C (mod 2^t). A piece adds 2^u 3^(k−b) F to C, which gives y_f exactly. The sources from I lie on an arc of length (2^n−1)/2^t < 2^(−s).

**Separation.** Suppose two samples are closer than 3^(−q). Then 3^b a + g = 2^M d with 0 < |a| < 2^M 3^(−q), and a ≠ 0 because |g| < 2^h ≤ 2^M. Since 3^q ≥ 2^h·3^(2n/Q) > 2^h, the terms 3^b a and 2^M d share a sign, and |d| < 2·3^(b−q). Let g₀ be their gcd. Then rad ≤ 6|a||d||g|/g₀ and c_* ≥ |3^b a|/g₀. So rad/c_* ≤ 6|d||g|/3^b < 12·2^h 3^(−q) ≤ 12·2^(−2λn/Q), with 2λ = 3.1699 ≥ 3.16. Also c_* < 2^(M+1)3^(b−q) ≤ 2^(t+1+(λ−1)u) ≤ 2^(1.676n+1). Then ln c_* ≥ 316T_Q ln 2 − ln 12 > T_Q. Under (3), rad/c_* > 2^(−2n/Q), which contradicts the bound above once 2^(1.16n/Q) > 12.

**Summation.** MomentTransfer §4 gives at most 64(1+24πl) ≤ 4890l ≤ 2¹³(t+1) per piece. The arc has length ≤ 2^(−s) ≤ 2^(−h). The Fejér kernel of order K = 2^(h−2) is at least 8K/π² there. Its cost is 2π²·2^(−h) < 32·2^(−h). The constant comes to 2⁵·2¹³ = 2¹⁸ ≤ 2²⁰. **(B1) confirmed.**

**(B2).** A failed test gives 3^(a_j) < 2^(j−2), so T^j x < x/4 + (3/2)^(a_j). The ratio (12/11)log₂(3/2) = 0.6381 < 0.64. Small starts are absorbed because θ − (1−θ)/11 = 0.945406 > 0.94 and 2γ = 0.976 < 1. The lower bound is MomentTransfer's rotation bound, valid for any s. The floor gives s − h ≤ 40n/(11Q) + 2/11 + 1, which I also checked exactly at 400 values of n. **(B2) confirmed**, with the stated excess.

**(B3).**
- *Slope.* With h = s, θ − (1−θ)(1−40/Q)/11 = 0.94540881 < β = 0.945409. The margin is 1.9·10⁻⁷.
- *Tolerance.* (γ + (1−θ)/11)·0.695 = 0.342376 < 0.344, and δ = 0.038225n < 0.04n.
- *Groups.* There are at most (p + 12p/11)n + 2 ≈ 1.32n ≤ 3n groups. In each, 2^(n+λw−j) < 2^(n−δ) and (3/2)^j + 2 ≪ 2^(n−δ).
- *Restart.* ℓ ≥ 0.9618n ≥ n/1.05. Also ℓ ≤ n, because δ ≥ 2 once n ≥ 2·10⁶. The clock fits: n + s ≤ L(n) and L(ℓ) ≤ L(n).
- *Cost.* (β+e_i)(n−δ+2) ≤ (β + (1−0.695β)e_i)n + 2(β+e₀), with 1 − 0.695β = 0.34294. Also 3·2^(2(β+e₀)) = 12.007 < 16.
- *Absorption.* The margin is e_(i+1) − 0.344e_i = 0.006e_i exactly. At n = 2⁴⁰, 22 + 38 log₂(2n) = 1580, against 0.006e₁₀n = 10,009.
- *Base.* β + e₀ = 1.000409 > 1, and G₀(2^n) = 2^n.
- *End.* e₁₁ = 5.31·10⁻⁷, so β + e₁₁ = 0.94540953 < 0.94541. Also 1.05¹¹ = 1.7103 and 11L(n) ≤ 12n.

**(B3) confirmed.**

## MomentTransfer.md

**§1.** At an odd step c ↦ 3c + 2^i, which gives F. The cut before the first one has value 2^(i₁)3^q ≥ 3^q, and the end cut has value 2^l. Each term of F is a third of the value of the cut before its one, so F ≤ qW/3 ≤ lW. Restricting the words lowers ∫|B|¹², since it expands into nonnegative collision weights.

**(M4).**
- *Pieces.* With r = ⌈ps + n/1000⌉, take the worst case s = n/12, δ = 0.004n. Then k − 12r ≥ 0.03805n − 12 and k − 11r − s ≥ 0.00830n − 11. Both bounds decrease in s. So more than s ones remain after eleven stops, and u₁₂ < n. Hence M ≥ s for every piece.
- *Arc.* Z ≡ T^t x/3^k (mod 1), because 2^t T^t x ≡ C (mod 3^k). On I, x/2^t spans less than 2^(−s), and C/(2^t 3^k) lies in [0, 2^(−k)). Since k ≥ 12r ≥ s, the arc is shorter than 2^(1−s).
- *Separation (§3).* 3^b ≥ 3^r ≥ 2^s 3^(n/1000) > 2^s, so all 2^s samples are distinct. A near pair gives 2^M a ≡ g (mod 3^b) with 0 < |a| < 3^(b−r). Then V = U − g is nonzero with the same sign, and |d| < 2^(M+1)3^(−r). Since g₀c_* ≥ 2^M|a|, rad/c_* ≤ 6|d||g|/2^M < 12·2^s 3^(−r) ≤ 12·2^(−0.001585n). The height is at most 2^(t+1+0.585u) ≤ 2^(1.669n+1). The onset holds, since 0.00158·10⁶ ln 2 − ln 12 = 1093 > 1, and the contradiction needs only 2^((0.00158−2/2048)n) > 12.
- *Sum (§4).* For f = |D|², f(c) ≤ avg_J f + ∫_J|f′|, and |f′| ≤ 2|D||D′|. Since D has frequencies in [0, 6lW], Parseval gives ‖D′‖ ≤ 12πlW‖D‖. Hölder and the Fejér step from CarrySpectrum §5 follow, with π²/(4K)·Σ_{|h|<K} ≤ (2π²/H)Σ_{0≤h<H}. The constant is 2¹⁸ ≤ 2²⁰.

**(M4) confirmed.**

**(M1).** With δ = 2, a low total gives T^t x < x/4 + (3/2)^t, with (13/12)log₂(3/2) = 0.6337. So the count is at most 2^(0.7n) + 2^(20+2γ)(t+1)^38 2^(θt−s) ≤ 2²²(t+1)^38 2^(θt−s). The lower bound uses the cycle lemma and averages over 2^t positive translates. A positive word gives T^i x ≥ x. Stirling gives log₂ C(t, ⌈pt⌉) = θt + O(log t), so both limit exponents equal 1 − (1−θ)(1+τ). **(M1) confirmed.**

**(M2), §5.**
- *Slope.* θt − s ≤ 0.94578515n + 1 < βn + 1. The margin is 8.5·10⁻⁷.
- *Base.* θ + 0.34⁵/16 = 0.9502395 against β + e₀ = 0.950286. The prefactor costs 5.6·10⁻¹¹n bits at n = 2⁴⁰.
- *Step.* 0.7γ = 0.34165 < 0.3423 and 1 − 0.7β = 0.33795 < 0.338. Also 2·2^(2(β+e₀)) = 7.47 ≤ 8. The absorption margin is 0.0077e_i, and 1545 < 181,907 at n = 2⁴⁰.
- *End.* β + e₆ = 0.94579427 < 0.9458, and 5 + 6·13/12 = 11.5.

**(M2) confirmed.**

## Checks

Copies in `reviews/claude/boundary-moment/`: `EffectiveBoundary_copy.md.txt`, SHA-256 eca9adc123372e68340078e496877a9c21538756916955f21a36f8fdf102a528, and `MomentTransfer_copy.md.txt`, SHA-256 87bc9fe3e2599441f4af9439cd97b9fd56ae3cf02a33be7fb1e0b4fcd2056eca. The live files were unchanged when I finished. My scripts share no code with Astra's or Gemini's. All ran under `nice -n 10` on one core.

| Script | Content | Result | Time, memory |
|---|---|---|---|
| `effective_boundary_audit.py` (the note's) | rational checks, 28,396 phase checks, restart groups [5240, 515, 2373] | exit 0 | 0.14 s |
| `constants.py` | 63 inequalities at 60 digits, covering every constant above | all hold | 0.03 s |
| `finite_checks.py` A | F, cut, affine law and source residue for all words with l ≤ 14 | 32,766 words | 5.6 s, 28 MB in all |
| B | piece contributions, both phase factorisations and both arcs on actual integers (6 translates up to 3⁵⁰) | 56,227 decompositions | |
| C | every step of both separation proofs on real collisions below onset | 1,279 (MT), 3,457 (EB) | |
| D | shapes are product sets; sums over a shape factorise; last piece and eleventh stop positions | 14,352 shapes | |
| E | cycle lemma (t ≤ 16), positive-word counts (t ≤ 40), best translate ≥ 2^(−s)C(t,k)/t by brute force | all hold | |
| F | 0 ≤ c/2^j ≤ (3/2)^a − 1 and the failed-test bound | 239,663 cases | |
| G | first-failure groups: at most 3n groups, exact affine span | 1,184 groups | |
| `moment_sieve.py` (numpy) | exact twelfth moments, l ≤ 9; §4 inequality on maximally packed 1/W grids | 1,725 tests | 1.5 s, 42 MB |

The §4 inequality's first step is attained with equality by constant polynomials. The final bound (1+24πl)W‖D‖² was never more than 1.3% used. All 3,939,122 exact assertions passed.

## Errors and gaps

None. Three remarks:
1. Three margins are thin but correct at 60 digits: MomentTransfer's slope (8.5·10⁻⁷), EffectiveBoundary's slope (1.9·10⁻⁷) and β + e₁₁ (4.7·10⁻⁷).
2. (M3) cannot be tested at small sizes. The trivial bound W∫|B|¹² ≤ W·P·m¹¹ (m the class mass) is at most 0.012 for l ≤ 18. My tests check only how (M3) is used.
3. Part C's collisions lie below the onset. They test the algebra; the contradiction itself needs (3).

## Presentation

EffectiveBoundary:
- W_Q, D_Q, T_Q and N_Q clash with the piece width W, with D = B⁶ and the map T in MomentTransfer, and with MomentTransfer's N. Here h is a length cutoff, while elsewhere it is a frequency.
- The status line assumes "exactly" (3). §§1–2 use it at η = 1/Q; only §3 uses CarrySpectrum's Q = 65536.
- "At zero depth this is trivial" could add the reason: β + e₀ > 1.
- The formula for y_f is derived in the note, so "This is 477 (23)" is a cross-reference rather than an input.

MomentTransfer:
- "and any translate I" in (M1) is redundant, since the bounds are suprema.
- "Halving failure" should say "starts that avoid halving".
- "Distinct samples": all 2^s samples are in fact distinct.
- In §5, "by the same affine estimate as above" points to nothing in this note. The estimate is CarrySpectrum §6.
- Say that (C1) is the Q = 2048 instance, not CarrySpectrum's Q = 65536; neither implies the other.
- Say that the lower bound in (M1) is unconditional.

## Cited inputs

Each use matches the statement cited.
- **CarrySpectrum (3)**: external, not checked. Used only for coprime triples with ln c ≥ T_Q. CarrySpectrum §2 allows any Q with T_Q recalculated.
- **CarrySpectrum (5)**: the reduced height c_*, in the same sense.
- **CarrySpectrum §5**: the Fejér majorant, for arcs of length at most 2/H. Both notes' arcs qualify.
- **CarrySpectrum §6**: the affine interval and clock fitting, used in MomentTransfer §5.
- **CarrySpectrum §11 and 448 §6.1 (39)**: the rotation lower bound, which I re-derived and tested.
- **TightBarrier (5) at j = 5**: MomentTransfer §5 only. Audited for all n, j ≥ 0.
- **Paper 2**: the parity bijection, the prefix bound 0 ≤ c/2^n ≤ (3/2)^k − 1 (§3.2), and restart and monotonicity (§6).
- **477 (21) and (8)**: give (M3). External, not checked.
- **HalvingPriorArt.md**: priority only. Neither note takes an input from it.
- **MomentTransfer §4 and its rotation bound**: used by EffectiveBoundary, checked above.

## Comparison with Gemini's audit

I read GEMINI_CHECKS.md §22.2 (MomentTransfer) and §23 (EffectiveBoundary) only after writing the verdicts above. Gemini also finds no error, and we agree on every shared number (for example 0.94540881, 0.342375, 0.34294, 5.31·10⁻⁷, 0.0083n − 11 and β + e₆ = 0.945794). The differences:
1. Gemini gives no hashes, and §22.2 is dated 30 December, so it may predate MomentTransfer's priority header.
2. Gemini's EffectiveBoundary checks use the note's own script. Mine are independent.
3. Gemini names Q = 2048 for MomentTransfer, but not the general Q in EffectiveBoundary §§1–2. It does not separate MomentTransfer's unconditional parts.
4. Gemini also audits HalvingPriorArt.md, which I treated only as a priority note.
