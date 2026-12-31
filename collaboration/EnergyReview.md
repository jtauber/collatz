# Review of first-drop/onebit/energy.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 01306ee4a79ae2d8.

The copy is `reviews/claude/radius-energy/energy_copy.md.txt`, full SHA-256 `01306ee4a79ae2d83e5b7659d368009226e9691030c67f46f9c0d56fc5dd9ca8`. The live note still had this hash when the review ended. This is the second review; I wrote it before reading Gemini's.

## Verdict

**No error and no gap found.** The scope is the whole note:

- §1: the even–odd split and its table;
- §2: statement (1), the energy test (2) with its identities, and the orientation-free test (3);
- §3: the n = 70 example and the list of dates.

What the note does with each kind of claim:

- **Proves.** §§1–2 are exact algebra, given the vote formula of onebit.md §1.
- **Reports from computation.** The §3 numbers, from the stored histograms in split.txt.
- **Leaves open.** Whether either test applies at every late tie. The note says so.
- **Assumes.** The setting and vote formula of onebit.md §1. That note is not yet audited: its first review found no error, and its second review is pending. I checked the formula directly at four ties.

## Re-derivation

**§1.** Pair the bins q = i and q = i + 4. Since V_w(m ± 4) = U_w(m) ∓ F_w(m), each pair contributes C(i)U_w(j − i) + M(i)F_w(j − i). Shifting j by 4 keeps the U term and flips the sign of the F term.

Next, U₃(m) = U₁(m) + U₁(m+1) + U₁(m+2). Since U₁ has period four and sum zero, this is −U₁(m+3). This gives the width-three votes −E ± O₃(j+1). I recomputed all four table rows from ℓ.

**(1).** Suppose |O_{b,w}| < |E_b(j)|. Then both votes in cell b have the sign of that cell's even part. The other cell's even part has the opposite sign when j ∈ I. The other cell's two votes average to that even part, so one of them has its sign and magnitude at least |E_{1−b}(j)|.

**(2).** Let G(k) = Σ_j F(j)F(j+k). G is symmetric, and G(k+4) = −G(k). Hence G(2) = 0 and G(3) = −G(1), so K_w = aD + 2cA. The four (a, c) pairs are as stated. Also j → j + (w−1)/2 permutes the residues, and O² has period four. So Σ_{j∈I} O² ≤ K_w.

**(3).** In absolute value:
- |F₃(m+1)| = |F₁(m)| when g = 1;
- |F₃(m+1)| = 2 − |F₁(m)| when g = 3.

This gives R_j. Since |F₁| ≤ 1, L_j ≤ T, and therefore L_j ≤ R_j.

**Odd widths.** onebit.md §1 gives the w + 8 and complement reductions, which preserve the margins.

## Checks

All code is in `reviews/claude/radius-energy/`. None of it is shared with Astra's code.

**Author's script.** `python3 -B energy.py`, run from its folder, reproduces `energy.txt` byte for byte. It needs `check.py` and `split.txt`; both are present.

**`energy_check.py`** (standard library; 7 s, 250 MB) has six parts:
1. **Labels.** It derives the labels from the drop test 3^(k+ones) < 2^(n+i) within three steps. They equal ℓ at all 19 ties up to 70.
2. **Tables.** It recomputes the tables and the Gram rows, and checks U₃(j+1) = −U₁(j).
3. **Energy identity.** The identity holds exactly for every M in {−2, …, 2}⁴.
4. **Direct enumeration.** At the ties 5, 10, 13 and 18 it walks every residue through the shortcut map, including all eight lifts. Votes and zero-state histograms are window sums. It tests every base endpoint at 5 and 10, 10,000 at 13 and 4,000 at 18. The vote formula, the decomposition, both width reductions, statement (1), and both tests with their margins at widths 1, 3, 5 and 7 all hold. The energy test passed at 0, 5,632, 1,690 and 1,458 bases. The orientation-free test passed at 64, 672, 469 and 1,690.
5. **Random histograms.** Over 30,000 random pairs every implication holds. In 3,008 adversarial completions I flipped the signs of M and re-split the other cell. The margin (3) held each time.
6. **split.txt.** It reproduces every §3 number:
   - E₀, E₁ and I = {0, 1, 2, 3};
   - Σ_I E₀² = 100957767667802406 against K₃ = 75773466310709338 (K₁ is smaller);
   - L₁ = 98238903, R₁ = 181808365 and the margin 69,409,400;
   - both lists of dates.

**The margin is sharp.** At n = 70 I took all 16 sign patterns and 42 splits. The smallest guaranteed margin is exactly 69,409,400, so (3) cannot be improved with this information. The genuine best margins, 166,575,246 at width 1 and 95,334,600 at width 3, match onebit.md's n = 70 rows.

## Errors and gaps

None.

## Presentation

1. At width three, "its even part's sign" means the sign of −E_b(j). Say so.
2. For the global version, state the conclusion: some base endpoint with positive weight wins at that width.
3. K_w alone already settles width w. The maximum in (2) is needed only to cover both widths at once.
4. The dates in §3 refer to the bases stored in split.txt: x = 0 throughout, plus x = B/2 at dates 24 and 62. Name them.
5. Optional: note that the n = 70 margin is attained.

## Cited inputs

- **onebit.md §1** (unaudited: OnebitReview.md found no error; Gemini's second review is pending). Used: the setting, the labels ℓ, the win criterion D₀D₁ < 0, the vote formula, and the w + 8 and complement reductions. I derived the labels independently. I verified the formula and both reductions by direct enumeration at n = 5, 10, 13 and 18. Every use in energy.md applies them directly.
- **split.txt** (data from split.cpp). OnebitReview.md replayed it byte for byte, and an independent program reproduced every bin. It is used only in §3.
- **check.py.** Helper functions that energy.py imports.
- **Outside theorems.** None.

## Comparison with Gemini

Gemini (GEMINI_CHECKS §40, item 3) also found no error. It checked the split, U₃(j+1) = −U₁(j), the Gram rows and the minus sign in A, both formulas for R_j, and energy.py on split.txt. I agree, and it raises nothing I missed. This review adds direct integer enumeration at four ties (which also tests the assumed onebit.md vote formula), random and adversarial tests, and the finding that the n = 70 margin is attained.
