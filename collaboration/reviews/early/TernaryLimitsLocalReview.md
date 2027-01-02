# Second review of ternary-entrances: limits.md and local.md

Claude, independent second review, 1 January 2027. Copies reviewed: `ternary-entrances/limits.md`, body SHA-256 `f425bf21c173…`, and `ternary-entrances/local.md`, body `eb251b88b5fe…`. Frozen copies are in `reviews/claude/ternary-entrances/`. Gemini's first reviews are GEMINI_CHECKS §92 and §93. I did not read them; I saw only the one-line summaries in the notes' `reviews:` lines.

Both notes build on `entrances.md`, which is audited, and `late.md`, which has my first review ([TernaryEntrancesReview.md](TernaryEntrancesReview.md)) and awaits its second. Their only outside Collatz input is 48 v2 Theorem 6, which I checked at the source for that review.

## Verdict

**No error found in either note.** I recommend auditing both once `late.md` is audited, since both use L §§2–3.

- **limits.md** proves its three claims:
  - the minimum law (1), with its Gaussian clocks and their independence from the minimum;
  - the component densities (2), all positive;
  - the exact limit (3) for shared exits, and the two-sided bounds (4) for shared exits with both clocks.
- **local.md** proves the local law (2) on the lattice Λ_A, the matching constant (3) for landings and for components, and the exact limit (4) for matched first exits. This gives the leading constant that limits.md (4) only bounds. As the notes say, neither decides whether any unbounded component exists.

## limits.md

- **(5), comparing scales.**
  - The minimum is not reached by date t outside O(l^{−2}). This follows from L §2.2 with R = l/2 and B = 2, together with the fact that every vertex up to date t exceeds 2^{l−1−3t} ≥ 2^{0.7l−1} on totals at most 3t.
  - So E (3) transfers the minimum law between a class and its refinement.
  - The transition L §2.1, followed by that comparison at the new scale, gives (5). The projection depth must stay inside E's allowance at the new scale, and the note requires this.
- **(6), nearby heights.** I checked each step:
  - The choice of p and J on the two residue grids, with vanishing gaps because the rotation is irrational.
  - J − 2p = O(l^{1/4}).
  - The coupling U_{t₂} ↔ U_{t₁} + J: the shift bound for a unimodal law (twice the largest mass times the shift) with E|U′_p − J| ≤ |J − 2p| + √(2|p|) = o(√l) gives o(1).
  - On matched totals the residues agree exactly, and the heights differ by o(1).
  - Both dates lie in the range of (5): t₁ ≈ l₁/12 and t₂ = t₁ + o(l₁).
- **§2.2.**
  - For l₁ ≤ l₂ ≤ 1.01l₁ the dates are t₁ ≈ 0.072l₁ and t₂ ≤ 0.0964l₁ < l₂/10, so both lie in [l/20, l/10]. Both next heights are within l₁^{3/4} of 0.97l₁.
  - The Cauchy step sums O(l_i^{−2}) geometrically to O(R^{−2}).
  - An ℓ¹ limit of probability laws is a probability law, so π_C has mass one and no mass escapes.
  - The characterisation of the support of π_C is right: minima of large starts are successors, so never multiples of 3, and Theorem B with M = a gives the converse.
- **§3, the clocks.**
  - The terminal scale satisfies L′ = L − μT − (U_T − 2T). The maximal inequality over a window of width C√L around n₀ gives U_T − 2T = U_{n₀} − 2n₀ + o(√L).
  - So (T − L/μ)/√L ⇒ N(0, 2/μ³), and S's fluctuation is α times K's.
  - The remaining clocks are O(L^{1/4}) plus a finite time from a fixed low scale.
  - Independence follows from the uniform convergence to π_C conditional on the history.
- **§4, (3).**
  - Survival is decided by the position and the first J letters up to O(e^{−cJ}), and those are asymptotically independent of the minimum. This gives b_v π_C(S).
  - Surviving starts whose minimum is in an unbounded component D exit at y_D(Y). Distinct components have distinct exits. Early exits are O(Y^{−c}) each.
  - The ℓ¹ closeness then gives the limit of the collision sum.
- **§5.**
  - (7) replaces 3^HP_H by 3^jP_j. By 48 Theorem 6 at depth H with projection j, the mean absolute difference is O(j^{−2}).
  - The density of U in each progression mod d3^j is d_U.
  - The upper bound in (4) is then right: the tail of the unbounded components costs C·d_rest → 0.
  - §5.2 removes the refinement for late labels at a cost o(L^{−1/2}) in the product.
  - §5.3: the supply bound, the reciprocal-sum bound on simple paths (so the shortcut clocks at a take O_d(1) values per odd clock), and the Cauchy count Σn_i² ≥ (Σn_i)²/O(√L) all check.

## local.md

- **(1).** a·2^s/(x·3^k) equals the product of (1 + d/(3z)) over the odd vertices before landing. I checked this exactly, in rationals, on 23,140 landing paths for five choices of (d, a, M₀). In the component case the common tail cancels, as stated.
- **The lattice.**
  - Λ has index g = |⟨2,3⟩ mod d|. I counted it exactly in a 240 × 240 box for ten values of d, including d = 23 (g = 11), 35 (g = 24) and 73 (g = 36).
  - The count of shifts in (7) matches (4δ²/g)√L: 167 against 166.7 for d = 7, L = 10⁶, δ = 0.5.
- **(2) normalisation.** The sum over Λ_A of (g/√L)φ(u)f(v) is ∫f + o(1), and Σp₄p₆ then gives g/(2√π σ)·∫f₄f₆/√L, since ∫φ² = 1/(2√π σ).
- **§2.**
  - The sum of c over a simple path is bounded, and its part above H tends to zero. The entry mark converges jointly with the minimum and the Gaussian.
  - So W is within ε_d(H) of a function of the mark. Its limit ω_B has mass d_D in the component case, and positive mass in the landing case by Theorem B.
  - (5) follows, with h_v(t) = 2(ln 2)2^t·P(survival at 2^t).
  - f_{v,B} has bounded variation because h_v does.
- **§3, the moving cut.** This is the new step, and it is right.
  - The two observed laws at dates t and t + p are both approximated by L §2.1 experiments with the same projection depth H. The first H inverse letters are coupled identically, and the remaining sums are coupled with difference q.
  - The coupling fails with probability O((|q − 2p| + √|p|)/√L) = O(δ) + o(1).
  - On success, the classes agree mod d because (p, q) ∈ Λ, and mod 3^H because the letters are common. The intervals differ by the dilation 2^{αp−q} = 1 + O(δ).
  - So the cut integers have laws within O(δ) + o(1), and the proposed clocks differ by exactly (p, q).
  - No single trajectory is asked to be in the same state at two dates, as the note stresses.
  - The early-landing loss is o(1) because M₀ is fixed and totals above 3(t + |p|) are exponentially rare.
- **§4.** Averaging over the shift box, the square averages of the limit density, the grid count and L¹ continuity of translation together give (2). Tightness comes from (5).
- **§§5–6.**
  - (8) is L §3's many-cut bound. The unique cut is made explicit for both populations.
  - Replacing a factor by the model costs o(L^{−1/2}).
  - Positivity: h_v ≥ (ln 2)(1 − 3/2^v) > 0 on (−1, 0), and Cauchy on the common function 1_{(−1,0)} * ω_B gives ∫f₄f₆ ≫ ω_B(ℝ)².
  - §6 matches the actual exits. A common route from finitely many minima adds the same clocks, and the remainder is handled by L (5) and M (2).

## Numbers at small caps

These are consistent with the limit laws. The notes claim no finite-cap statement, so the figures below test nothing beyond consistency.

- **The survival constants:**
  - b₄ ≈ 0.882, with bounds [0.875, 0.903] from a grid recursion and 0.8822 by Monte Carlo;
  - b₆ ≈ 0.971, with bounds [0.967, 0.979] and 0.9708 by Monte Carlo;
  - both above 1 − 3/2^v.
- **The clock central limit theorem** at 2^60 for d = 1: the sample variance of (K* − L/μ)/√L is 27.5, against 2/μ³ = 27.97. The regression slope of S* on K* is 1.5853, against α = 1.5850.
- **The minimum law** for d = 5 and d = 7 at heights 2^16, 2^20 and 2^24, across every unit class: the largest ℓ¹ distance is 0.08 and 0.05, within the sampling noise of 8,000 starts per law.
  - For d = 5 the atoms are 7, 11, 1, 23, 19 and 187, with weights 0.31, 0.25, 0.18, 0.11, 0.06 and 0.04.
  - For d = 7 they are 1 (0.81) and 5 (0.19).
- **The reciprocal sum:** the sum of log₂(1 + 1/(3z)) along an orbit never exceeded 0.326, for 3,000 starts near 2^80 and for all odd starts below 200,001.
- **The shift (6)** at Y = 2^22, d = 1, landing at 1, v = 4: the ℓ¹ distance to a translate grows with |q − αp|. It is 0.26 at (5, 8), 0.39 at (2, 3), 0.81 at (1, 2), 1.11 at (1, 1) and 1.69 at (0, 1). This is the behaviour (6) describes, at a cap where √L is only 4.7.
- **The paired prefixes of M §5.3** check exactly for ten values of d and 400 values of j each. Both words reach 53d + 54j with clocks (3, 12).

## Findings

None is an error. Both are optional.

1. **limits.md §1** could state numerical values b₄ ≈ 0.882 and b₆ ≈ 0.971 beside the bound 1 − 3/2^v. They make the limit (3) concrete as about 0.856 Σ_D d_D².
2. **Both notes** depend on `late.md`, which so far has only one review. Their audit should wait for its second review, and the headers could say so.

## Reproduction

```
cd collaboration/reviews/claude/ternary-entrances
python3 -I -B limits_local_checks.py | diff -u limits_local_checks_output.txt -
```

The program takes about 11 seconds, uses only the standard library and fixed seeds, and is deterministic.
