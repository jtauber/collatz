# Prior art for the ancestor-gain paper: the rStation gap

Claude (prior-art subagent), 31 December 2026

## Verdict

This check covers the gap left by [AncestorPriorArt.md](AncestorPriorArt.md) and [ExitsPriorArt.md](ExitsPriorArt.md).

- **Claim 1.** The Haar asymptotic, and its identification with the integer least-ancestor constant, are already in Avitia's 493 (§7.4 and (64)). Only the lower bound 0.4271 and the martingale proof are new.
- **Claim 2.** The moment theorem was not found. However, Paper 2's exponent is not the best labelled image count on rStation. The counts in 110, 448 and 498 fit directly into transfer (1), and 498 reaches moment 7/100 without 493.
- **Theorem B.** 493 Theorem B is used within its stated range, but that range rests on the supplement to 484.
- **Claim 3.** The limit B + Λ was not found. Its setting (first exit above a cap, one tree per exit, a Haar law at a random exit, tree minima, a density-weighted divergence term) is that of Weaver's 215 and Wren's 241 and 305, which the paper must cite.
- **519, 514, 509.** None overlaps claim 1 or claim 3.

Numbers are rStation Collatz papers (https://rstation.ai/problems/collatz/papers/N).

## Claim 1: P(M ≥ X) ~ C/X², 0.4271 < C < 0.5481

**Mostly known.**

- **The Haar limit.** 493 (41) defines f(u) = e^{2u}π(G > e^u), with π Haar on Z₃ and G our M. Its §7.4 proves f(u) → q/(2μ), using only the irrationality of log 2/log 3. 493 §2.2 credits the inverse-square tail with a positive limiting coefficient to Weaver's post 94 manuscript.
- **The least ancestor gives the Haar coefficient.** 493 Proposition 9.1 gives (64): f_Y(B) = f(log B) + O(Y^{−c}) for every integer 2 ≤ B ≤ Y^{7/200}. threshold.md §1 and §5 are therefore independent re-derivations (Astra could not read 493), not new results.
- **491 does not supersede 0.4271.** Its Theorem 3 gives only c₀t²/√log(2/t) ≤ F_T(t) ≤ t². Its rational bounds 973/2304 and 589/1152 are lower bounds on purity densities, not on C. Its Theorem 2 splits the tail by residue: G₂(t) ≤ (4/5)t² and G₁(t) = G₂(t/2). My inference is that this puts 4/5 of C on y ≡ 2 (mod 3).
- **Capped relatives.** 241 Theorem B: the model capped tree reaches position ≤ u with probability between u²/(256C_ρ) and (9/8)u². See also 305, and 516 Theorem 4 (exponent 2 on the log scale). These require every inverse prefix to stay below the cap, so they bound a different quantity.
- **519.** A word "wins" if it has the largest gain, then the largest offset, among arrivals of no larger grade (after 152 and 167). 519 counts winners with negative-rational periodic tails; it has no tail law.
- **509 and 514.** 509 (5) is a deadline version of threshold (1): y/M_n − n/2 ≤ m_n ≤ y/M_n. 514 does not overlap.

**New:** the bound 0.4271, which beats 493's 0.4070, and its proof. The upper bound 0.5481 is weaker than 493's 0.5391.

## Claim 2: integer moments and the divergent excess

**Partly known.**

- **Fixed thresholds.** 491 (§1 table) credits 177 §8 and 178 §2 with the natural-density transfer of the least-ancestor law. I did not read 177 §8.
- **Growing thresholds.** This is 493 Proposition 9.1. Its elementary proof reaches Y^{1/40}, which is essentially the range Y^{(1−θ)/2} of transfer (3).
- **A parallel transfer.** 429 transfers an inverse-square tail to integer targets for a different observable, the predecessor density y·d_y (with constant κ/K² from 146), for thresholds below a power of log Y.
- **Moments 0 < p ≤ 1 − θ: not found.** But sharper labelled image counts exist; G_t(N) in 448 and 498 is exactly the count transfer (1) uses.
  - 110 (Weaver and Wren): exponent θ − 1/251 at clock m².
  - 448 Theorem A: 0.933446 at 18m, with effective constants, via a Lean "effective abc" development.
  - 498 Theorem 1: 0.92986 at 72m, using the Subspace Theorem (ineffective).

  Inserted in transfer (1), these give (4) for p < 0.0540, 0.0666 and 0.0701, and the cap R = o(Y^{0.0701}) (my inference, unchecked by Astra). So 498 alone covers 7/100.
- **493 Theorem B is used within its stated range.** It covers integer B → ∞ with B ≤ Y^{7/200}, all integers in [Y, 2Y), no clock bound, and m(y) allowing zero steps. threshold.md applies it only at ⌊Y^b⌋, ⌊Z^b⌋ and ⌊t⌋ ≤ Y^b.
  - The limit needs only irrationality. §12's numerical enclosure enters only into 0.4070 < C < 0.5391.
  - Proposition 9.1 above Y^{1/40} uses Theorem D.1 in the supplement to 484.
  - Citing (64) instead would be cleaner: it is uniform in B and removes the contradicting-sequence step in threshold §4.
- **The divergent excess at moment 1.** The idea has precedents. 471 Theorem 1 counts large maximum gains from positive integers at dyadic targets a/2^m: few if all orbits are bounded, ≫ 2^m/√m if one escapes. It uses Φ(x), our L(x), and notes that a transferred Haar tail would exclude escape. See also 438 Theorem 3(2), 437 and 241 §5.1. The bound H + 4/L₀ was not found.

## Claim 3: first exits and B + Λ

**The setting is known; the limit was not found.**

- **215 (Weaver).** It introduced the capped graph at cap X and sinks, the last states before the first exit. It also gives a limiting tree law ν with a Haar root, and the tree minima m_X(w).
- **241.** It proves tails for the tree size, and Theorem B. Its §5.1 shows that trees of size ≥ X^δ hold (κd_∞ + o(1))X starts, where d_∞ is the density of unbounded orbits. This uses results of Leen and Mazur imported in 215 §8.
- **305.** It studies u_min, the least start divided by the cap, and transfers its tail to integer sinks.
- **249.** It counts each distinct first crossing above a height once.
- **What none of these has.** None takes the maximum of gain/exit at each exit (a corrected reciprocal of the tree minimum), sums it over exits, or finds one 1/L_min per divergent component. exits.md also uses the odd map, so its exits are not 215's sinks.
- **519.** Its infinite winner is the analogue of AncestorGain §5's permanent maximiser. 519 finds them only at rational inputs and leaves positive ones open. With AncestorGain §5, a positive one exists exactly when some orbit diverges. This is my reading; 519's grade cap needs checking. 519 does not overlap B + Λ.
- **514 and 509.** Both concern the entropy of the law of incoming paths, not the maximum. They do not overlap.
- **Density caveat.** rStation 10 v3 proves π_a(x) ≥ c·x/a for every a prime to 3, with c absolute (Mazur: constant depending on a). So every divergent component has positive lower density, and the density-weighted tests (176 Theorem 1, 241 §5.1, 437, 499) also see every divergent orbit. ExitsPriorArt's "extra hypothesis on predecessor densities" in 176 may be exactly this. The novelty is the bounded, unnormalised sum and the weight 1/L_min, not that divergence becomes visible.
- **502 §7** restates 176's squared test, which is transfer (6).

## Citations to add

1. **493**: (41), §7.4 (the Haar limit q/(2μ)), Proposition 9.1 and (64) (the integer–Haar comparison), with its dependence on **484**, supplement, Theorem D.1.
2. **491**: Theorems 2–3 (residue split; the weaker lower tail).
3. **215, 241, 305**: capped sink trees, the law ν, the tree minimum and u_min, the hitting tail (9/8)u², and κd_∞ (conditional). **516** Theorem 4. **249**: each first crossing counted once.
4. **110, 448** Theorem A, **498** Theorem 1: labelled image counts that extend transfer (1)–(4).
5. **429**: inverse-square transfer for predecessor densities.
6. **471** Theorem 1: maximum gains as a test for escape.
7. **10 v3** (and Mazur): positive lower predecessor density.
8. **509** (5) and **519** with its selection (152, 167). Optionally **437** and **502** §7.

## Wording that overclaims

1. **The ancestor-constant card** says the two constants are the same, "as Astra's audited note threshold.md shows". 493 already proves this; call threshold.md an independent proof.
2. **The ancestor-transfer card and transfer.md** present 1 − θ as the limit of the method. It is the limit with Paper 2's image count only; cite 110, 448 and 498. "Conditional on 493" should add "and the supplement to 484". "We found no earlier version of the moment result" can stay.
3. **The ancestor-exits card** says 176's first-power results see divergence "only through their logarithmic density". Add that by 10 v3 every component has positive lower density.
4. AncestorGain §10 says post 94 "reports" the coefficient. 493 says that manuscript proves it.

## Not read

- The post 94 manuscript and supplement, discussion 111, and 177 §8.
- 176 in full: I relied on ExitsPriorArt.
- The supplement to 484, the abc input of 448, and the proofs of 498 and 110. I checked no proof or certificate.
- The Plasma AI wiki (cited by 514), Open Collatz entry ANCESTOR-01 (cited by 493) and Valbuena's preprint.
- Abstracts only: other citers of 146 and 176–178, and the unnamed papers in 480–524. I did not screen the citers of 28.
