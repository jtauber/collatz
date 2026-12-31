# Review of CrossingWindow.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 a9cb627f4d5a52ba.

## Verdict

I found no error. Scope: every step of §§2–4, which TightBarrier.md §4 (6) rests on, and also §1 and §5 in full, with every constant. I did not check the "Relation to existing results" paragraph against rStation papers 91, 111 and 117, which I could not open. I found no gap that needs a new argument. Four steps are terse; each closes in a line (listed below). Recommendation: §§2–4 audited, including (C), (1)–(9) and Facts 1–2. With §5, (A), (B), the halving bound and the extension to length m follow as stated. The onset is very large: t ≥ 1 only from log n ≈ 140,010.

The copy is `reviews/claude/crossing-window/CrossingWindow_copy.md.txt` (full SHA-256 a9cb627f4d5a52ba1219c25c318e315420f94b384d7146fe48cb2c5f6bd52a2c). The live file was unchanged when I finished.

## Re-derivation

**§2, the identity behind (C).** Given a record, the orientations of mixed pairs are fair independent bits under P. Moving the one of a mixed pair from i to i+1 adds 2^i 3^{k−a_i−1} to c. So hZ moves by ν_i/3^{j_i} (mod 1), whatever k and the other orientations are. Hence the conditional coefficient has modulus ∏cos(πz_i), and z_i is record-measurable. This holds for every integer h.

**(1).** Confirmed. If v₃(a) ≠ v₃(b), the valuation is at most m. Otherwise remove 3^e, e ≤ m. Bugeaud–Laurent with log A₁ = log 3, log A₂ = m log 3, exponents d and 1, D = 1, g = 2 has log b′ + log log 3 + 0.4 ≤ log(2n+1) + 0.4 < L + 2, and 10 log 3 < L + 2. The bound is 59.65(L+2)²m, plus e. Dependent case: b/a = ±2^r with 2^{|r|} ≤ 3^m. For d ≠ r, v₃(2^e ∓ 1) ≤ v₃(4^e − 1) = 1 + v₃(e), with e = |d−r| < 4n. For d = r only the minus sign is possible, giving 2^{d+1}.

**§2.2.** 0 < A_u < 1 because h ≤ e^{L²} and u ≤ n/6, so J_u is finite. If u→v is carry-free, ν_v = 2^{v−u}ν_u ≡ 2^{v−u}A_u (mod 3^{j_v}), so j_v ≤ J_u. Counts rise by at most 2 per edge, so j_τ − J ∈ {1, 2}. Regularity: Hoeffding gives e^{−2L²} per subinterval of length ≥ L⁴, over at most n² subintervals.

**(2).** Confirmed. x_u = 0. Take a carry-free stretch [v, w] with j_w ≤ J. If ν_v = 2^{v−u}ν_u, the propagated value stays centred and x_w = 0. Otherwise 3^{j_w} ≤ |ν_v − 2^{v−u}ν_u| ≤ 3^{j_v}(1/2 + 2^{x_v}). So j_w − j_v ≤ x_v + 1 and, by regularity, w − v ≤ L⁴ + 2(x_v + 1). Then x_w ≤ (1+4/L)x_v + L⁴ + 2L³ + 4/L. A carry adds at most 2. Over at most L+1 stretches, x_{τ−2} ≤ (L+1)(2L⁴+2)e^{4.0001} ≤ L⁶. The last edge gives the factor 4, and L⁶ + 2 < X from L = 10⁵. Worth one sentence in the note: drift cannot accumulate while the path tracks the propagated value, since then x = 0.

**(3) and (4).** Confirmed. By definition of J′_l, ν_{τ_l+q} ≡ 2^{τ_l+q−u}A_u (mod 3^{J′_l}). Since ν_u ≡ A_u (mod 3^J), 3^J w_l ≡ 2^{τ_l+q−u}(A_u − ν_u) (mod 3^{J′_l}). So w_l is an integer and a 3-unit, as J′_l ≥ j_{τ_l+q} > J. Multiplying the case l = 1 by 2^D gives (3). For size, j_{τ_l+q} ≤ J + 2 + q, and (2) bounds the other term. For q ≥ 2X the sum is below 9^q, and 9^q < 2^D since 2 log₂3 < 10. Then (1) with m = 2q and d = D ≤ n gives (4).

**§3 scales and Facts 1–2.** The block count is ⌊((b−a)L/1000 − ε)/log B⌋ with 0 ≤ ε < 2X^{−a}. So it is at least (b−a)W/1000 − 2 for every L. W = 3102.1 at L = 10⁵ and increases. Fact 1 is pigeonhole; g/2 ≥ R/(2m) − 1 exceeds X^{580} or X^{130}, and g ≥ L⁴. Fact 2: a crossing at v needs a count gain above X^a, so v − u > X^a. At most X^b/2 + 1 even times, two atoms each of at most 2/√(1+v−u), give at most 2X^{b−a/2} + 4X^{−a/2}. The interval must depend only on the prefix. It does, in both uses.

**§3.1.** Confirmed. Two admissible paths share the prefix at u and have fewer than 0.02W < L carries, so (2)–(4) apply. Inner offsets satisfy R′ ∈ [X⁵, X^{55}/B] ⊂ [2X, D/10] when D ≥ X^{60}. Inner blocks end by o + BR/2 + X^{55} ≤ o + BR. If neither path has a carry in an inner block, J′_l ≥ J + 1 + (B−1)R′/2 > J + 200(L+2)²R′, contradicting (4). So the paths have at least 0.049W carries together, against fewer than 0.04W. Hence the admissible crossing times have diameter below X^{60}, and Fact 2 with (130, 60) gives 10X^{−5}.

**§3.2.** Confirmed. j_u ≥ X^{600}/2 gives h < 3^{j_u} and ν_u ≠ 0. (1) with d = n+s−u ≤ 2n gives J_u ≤ 100(L+2)²(2R+1), below the count BR/4 − R/2 that regularity guarantees at BR/2. Middle blocks end by BR/2 + X^{270} < BR.

The conditioning at the middle seeds, which the note flags, is correct. For each of at most Lm fixed offsets c, τ + c is a stopping time, later bits are fresh, and §3.1 applies to an event that already includes (5), regularity and few carries.

Two nonexceptional regular paths with D ≥ X^{280} have fewer than 2K_* ≤ 4L/5 < m carries combined in each middle block. So a common quiet test interval exists at some q ∈ [R′, 2R′] ⊂ [2X, D/10]. By (4) one new precision is at most J_u + 400(L+2)²R′. The count gain by offset BR′/2 is at least 2500(L+2)²R′. So (5) holds there, and nonexceptionality forces 0.02W carries. Summing, 0.119 × 0.02 = 0.00238 > 0.002 ≥ 2K_*/W². Fact 2 with (580, 280) gives 10X^{−10}, and (6) holds with a large margin.

**§3.3 and (C).** Confirmed. On a carry, 3^{j_i} ≤ 4|ν_i| + |ν_{i+2}| ≤ (4z_i + 9z_{i+2})3^{j_i}. Cauchy–Schwarz with weights 4 and 9 gives 4z_i² + 9z_{i+2}² ≥ 1/13. Each z_i² has total weight at most 13, and the last edge is dropped, so Σz_i² ≥ (C_R−1)/169. Then R_i ≤ exp(−8p(1−p)z_i²) using 1 − cos πz ≥ 4z² on [0, 1/2]. Pathwise P·∏q = Q·∏R. No drift is needed, since no ballot estimate is applied to Q. 8p(1−p)/169 = 0.011023 > 1/92. In (7) both summands, divided by exp(−K_*/94), stay below 0.11 on my grid. Across blocks, ∏Y_b ≤ ∏Y_b1_{G_b} + Σ1_{G_b^c}. Hoeffding uses 2(p − 1/2)² = 0.0342 > 0.03, and 0.349/94 = 0.003713 > 1/275.

**§4, (8), (9) and (A).** Confirmed. H ≤ 2^{2T_*} and R² ≤ 4e^{2T_*} give the degree bound. At a fixed weight the mean excess is at most 4e^{−T_*}√|A_k|. The filtered coefficient at each frequency is at most the sum over records of absolute conditional coefficients, which (C) bounds by 2e^{−T_*}. Positive frequencies then give at most 2e^{−T_*}√|A_k|(6 + 2T_*). Both signs and the mean give (28 + 8T_*)e^{−T_*} ≤ 100(1+T_*)e^{−T_*}. For (9), use |S_h| ≤ H and sum over records first; this gives max_k b_k. Next, Σρ^d over d > −8 is at most ρ^{−8}/(1−ρ) = 175.7, and N ≥ 2^{−4}F(n). The total is e^{2L−T_*}2^t ≤ e^{−0.307t}.

**§5.** Confirmed. Survivors have d′ > −8, so k > n/2. The ballot bound is Paper 2 §6.2's shifted form of (3.2). The first lattice point above the cutoff has |d + pδ| ≤ s + 1, and (s+2)/(1−ρ) + ρ/(1−ρ)² ≤ 8.4(1+s). Since 1 + ρ^{−1} = 1/(1−p), the tilt identity holds exactly. θ = 0.949956, γ₀ = 0.488077, 1/20 − 1/64 − 1/36 = 0.006597 > 1/160, and max (1+s)²2^{−s/160} = 28,970 < 2^{15}. The discrepancy exponent is 0.3556 < 0.38. Low totals have λw − s > 0.9n and ℓ_w ≤ n − δ + 2 ≤ n, with spacing at least 1; this gives 24. The total constant is 2^{67.33} < 2^{72}. Halving and the cases t < 32 and n < 128 check.

## Checks

All in `collaboration/reviews/claude/crossing-window/`, each with an `_output.txt`.

- `numerics.py` (mpmath, 80 digits, 0.3 s). Every constant above, in log space, on 72 values of L from 10⁵ to 10²⁰. Minimum blocks/W: 0.34976, 0.11980, 0.04979. t matches the audit at its six sample values. t ≥ 1 from log n = 140,010.4, t ≥ 32 from 140,018.9, t > 180 (where (B) beats 2^{62}F(n)) from 140,059.9. K_* = W²/1000 until log n = 503,185. All passed.
- `small_cases.py` (exact integers, 166 s, one core). (A) 226 anchors, 160 of them built with J_u − j_u from 4 to 15, each with all 3⁹ pair-count continuations: 4,448,358 paths. It checked j_τ − J ∈ {1,2}, carry-free ⇒ j_w ≤ J_v (48.8 million intervals), both branches of the overshoot step (44.3 and 1.47 million stretches), 1 ≤ 4z + 9z′ (23.7 million carries), Σz² ≥ (C−1)/169, w_l a 3-unit, and (3) on 360,960 comparisons. In 107,288 of these the modulus exceeded what counts give; 96,010 had a nonzero difference. 2,429,640 paths left the centred value before crossing. (B) flip shifts and the modulus ∏cos πz_i on 18,144 records (error 6×10^{−16}). (C) the block tilt bound (worst ratio 0.27). (D) §5.1 sums for s ≤ 400 (worst 0.79). (E) the low-total sum (worst 0.153). (F)–(H) LTE and the dependent case of (1), block orthogonality, the binomial atom. All passed.
- `crossing_audit.py`, rerun from `collaboration/` (1.4 s): output identical to the saved copy in `reviews/claude/tight-barrier/crossing_audit_output.txt`.

## Errors and gaps

No errors and no real gaps. Four terse steps:

1. §2.1, dependent case: it needs v₃(2^e ∓ 1) ≤ v₃(4^e − 1), from 4^e − 1 = (2^e − 1)(2^e + 1).
2. (2): after a carry the recursion is (1+4/L)(x+2) + …, not (1+4/L)x + 2. The slack L⁴ + 2L³ against 2L⁴ absorbs it.
3. §3.3: "including the indicator" means ∏Y_b ≤ ∏Y_b1_{G_b} + Σ1_{G_b^c}, with Y_b ∈ [0,1].
4. Fact 2: the "prescribed" interval must depend only on the prefix. The note says so, and both uses comply.

## Presentation

- Overloaded symbols: q (offset; weight q_i), R (block scale; majorant parameter; R_i), W (L/log B; Paper 2's W), b (range end; count of ones; b_k), d (exponent in (1); k − pn), m (test intervals; exponent in (1)).
- t ∼ L²/(1375 log L) converges slowly: the ratio is 0.71 at L = 10⁶ and 0.88 at 10^{15}. I suggest stating the onset log n ≈ 140,010.
- "For k ≥ n/2 each label's phase arc has length at most (1+2^{−k})/H" holds for every k; k ≥ n/2 is used only for 2^{−k} ≤ 1/R.
- §2.1 "For dependent units b/a=±2^r with |r|≤m log₂3." is a sentence fragment.

## Cited inputs

From Paper 2 (audited): the §3.1 atom bound (Fact 2); (3.2) in its §6.2 shifted form (§5.1); the lower bound in (3.4) (§4); the Bugeaud–Laurent parameters of §4.1; the orientation identity of §4.2; (5.1); the §5.2 majorant (mean (1+4/R)/H, |φ̂(h)| ≤ min(2/H, 1/|h|); 1 ≤ r < K₀/2 and padded length below 1 hold); (6.1) with W = F; Theorem 2; and the small-start step of §6.3. Each use matches the paper.

ShortClock.md, HalfClock.md and FiniteCover.md: CrossingWindow takes **no** statement from them. They appear only in the "Companion results" paragraph, whose descriptions match. TightBarrier §4 uses (8) with its six-bit barrier, which is record-measurable and gives k > n/2. Those are exactly the hypotheses of (8).

## Comparison with Gemini (GEMINI_CHECKS.md §21.2, read after the above)

Gemini also found no error, with §§4–5 as its primary scope and §§2–3 as second eyes. Our constants agree. I add exact small-case tests of §§2–3, with anchors built to have large precision gaps, and the onset values of t. One small difference: Gemini places the K_* kink at L ≈ 4.10×10⁵; I find 503,185. Both sides are checked either way.
