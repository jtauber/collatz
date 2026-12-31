# Review of first-drop/onebit/controls.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 f7cb4e8b1dd2d5dc.

Full hash f7cb4e8b1dd2d5dc81717e808437dc2639284e9630af1ae6d7faa1feab3b726c. The copy is `reviews/claude/controls/controls_copy.md.txt`. The live file still had this hash when I finished. I read `onebit.md` at SHA-256 07eb4e59e8241b61.

## Verdict

**No errors found.** The theorem and §6 hold as stated, for the stated relaxation. I found two minor gaps and nine presentation points, and none of them changes a statement. I recommend marking the note audited.

**Scope.** I re-derived the whole note: the relaxation, the both-odd remark and §§1–6. Most of my time went on §2 (local freedom, the boundary argument), §4 and §5, including the odd crossing and the flank swaps. I used Paper 4 Theorem 3 and Paper 5 §§1–2 as stated. I did not check the proof of onebit §3.1, which the note uses only to show the theorem is not vacuous.

**What it proves.** Fix L. Let each prefix's mark move within its class mod 2d, keeping its position. At every late enough tie with at least one even population, some assignment changes o(P_{m,u}) prefixes per weight and leaves no strict win at any endpoint or odd width. If both populations are odd, every assignment has a strict win. §6 shows that the same low marks also allow strict disagreement on a fraction 1−o(1) of endpoints.

**What it reports from computation.** Only finite algebra: the Δ tables, the determinants, the knots and the crossing table. All of it is exact, and I re-derived it independently.

**What it leaves open.** The one-bit question for actual trajectories, which the note says plainly. The threshold for "sufficiently late" is ineffective, since Theorem 3 has no rate. Keeping a second future parity is not treated.

**What it assumes.** Paper 4 Theorem 3 and Paper 5 §§1–2, both audited. It also uses elementary facts from the unaudited onebit.md, each re-verified and listed below. Non-vacuity rests on onebit §3.1 (G1).

## Re-derivation

**Relaxation.** By the lift law, the mark at z+tM is y+3^u t. Fixing y mod 2d fixes this mod 2d for every t, which fixes the suffix and b_n. So the cells, populations and parities D_b ≡ P_{n−1,k−b} (mod 2) are unchanged. Take one prefix and one suffix. Its eight lifts with that suffix have states that step by an odd number, so their labels cancel. This gives zero mean, zero column sums, period 8 in w and the complement identities. One endpoint step trades x for x+wB, which has the same residue mod B, so one cell changes by at most 2. The both-odd argument holds as written.

**§1.** At t = c+di, a suffix of weight k−u gives state T^L(y+3^u c)+3^k i, which is g(j+i). The change is v_{i+j+w}−v_{i+j} = Δ^w_{i+j}. The marks y and y+d differ in j by the odd number 3^{−u}, and y+2da adds 2a·3^{−u}. All correct.

**§2.** The rotation bound holds for u ≥ c_m because αm is irrational. The flip inequality bounds P_{m,u}/N_b by at most L factors (v+1)/(m−v). For the arc estimate: the prefixes with weight u, mark y and z/M ∈ I are exactly those with X+M3^{−u}y mod Q in an arc of relative length |I|/(8d). So Theorem 3 at N = n+3, ℓ = u applies uniformly over arcs for any fixed η < (1−α)/2.

*Derivatives in E.* Let S_p be the sum of v^w over rows of parity p. For a mass vector h, Σ_{i even}(Dh)_i = (S_1−S_0)(Σ_{even}h − Σ_{odd}h), and moves by even rows keep both parity totals. This is the computation behind the note's one-line reason.

*Local freedom.* D is a correlation with Δ. It is invertible on E iff the DFT of Δ is nonzero at the frequencies 1, 2, 3, 5, 6 and 7. That holds because |ℓ̂(ξ)|² = 8−8cos(πξ/4) > 0 for ξ ≠ 0. The order of the solution is right: weight k−1 sets bit one, then weight k corrects bit zero without touching bit one.

*Boundary argument.* R_t(1) = R_{t+1}(0) gives e_{t+1} = e_t + o(1) over a fixed 8d steps. Zero column sums then force e_t = o(1). This is correct, and it avoids computing the baseline.

**§3.** I recomputed the zero table, the slopes and the middle vector. The s_* must be distinct because a departure at s affects every translate. Odd denominators give this, with all gaps at least 1/63, also from 0 and 1. For even d the knot θ = 1/2 lands at s = 0.

**§4.** For g = 1, 3 and w = 1, 3, the even entries of Δ^w are exactly {−2, 0}, and the odd entries include 2 and a nonpositive value. So every eligible category has a weakly monotone choice. The dedicated suffix gives a strict one with density 1/(2d), so the slope is at least 1/d. The deviation is O_L(ε²) and the outside slopes are O_L(ε). Non-target margins are of order ε·(separation)/d. Targets reach h/d at the interval edges. Outside the intervals, each coordinate is linear between two values of the same sign.

**§5.** Rounding costs O(√P). Choices in crossing intervals are forced exactly, so the target votes are exactly monotone.

*Odd crossing (down).* Pick z_0 in the odd bit's −2 category near s_*, and cut just before it. After correction the odd vote is +1 at the cut and −1 one step later: at least 1 before and at most −1 after. The even vote is 0 at the cut, at least 0 before and at most 0 after. Steps move one cell, so D_0D_1 ≥ 0 throughout. The up crossing is symmetric. Corrections are even and o(N_b).

*Swaps.* A prefix contributes according to its mark and whether it has departed, nothing else. So swapping the marks of p_1 < p_2 (same weight, same low mark) changes nothing outside (z_1, z_2]. Inside, translate t gains Δ_t(y_2)−Δ_t(y_1): ±2 on bit b alone at the target, and constant across the crossing interval. The spill elsewhere is o(N_b) in total.

**§6.** The zeros for widths 5 and 7 lie at the same s as those for widths 3 and 1. So s-intervals of radius η at every translate cover every odd width, within the 8η bound.

## Checks

**Rerun.** `python3 -B controls.py` in its own folder gives output byte-identical to controls.txt (PASS, 87,040 literal cases); see `controls_rerun_output.txt`.

**My scripts** (`reviews/claude/controls/`, each with `_output.txt`; no code shared with controls.py):

1. `algebra_check.py`, 192 exact checks. It derives ℓ from T, then checks:
   - the Δ tables and the parity sets;
   - determinant −1024 for all four (g, w) in two bases, and D(E) ⊆ E;
   - the Fourier criterion and the zero table;
   - for every L ≤ 20, that the s_* are interior and distinct, on four distinct translates.
2. `model_check.py`, brute force over all residues mod 2^{n+3} at ties 5, 10 and 13 (L ≤ 3) and 18 (L ≤ 2). With true marks it reproduces the direct walk. On random relaxed assignments it checks:
   - that parity words are kept, and vote parity, mean, column sums, complements, period 8 and single-cell steps;
   - the departure formula, the lift law and the rotation (sampled endpoints at n = 18);
   - the exact swap effect at every endpoint.

   At n = 18 both populations are odd, and every assignment tried had a strict win.
3. `growth_check.py`. For m ≤ 420 it checks the flip inequality and the rotation bound. It checks c_{n−1} = k−1 at all 110 ties. For the first 40 ties and L ≤ 4 it checks that weight k−1 admits all weight-one suffixes, of which only 0^{L−1}1 ends in one, and that weight k admits only 0^L. The ratio P_{m,u}/N_b is at most 2, 2, 7, 18, 15.7 and 88 for L = 1, …, 6. Of the 786 ties up to 3000, 228 have both populations odd, 338 exactly one odd and 220 both even.
4. `construction_sim.py` builds §§2–4 with o(1) = 0, using exact eligibility at every weight and exact population ratios. It covers ties 59, 62, 67, 70, 151 and 400 (both g), with L = 1, …, 4. In every case:
   - the local-freedom map has rank 12d (exact, mod 2^61−1);
   - uniform frequencies give zero derivative;
   - target slopes are at least 1/d;
   - outside frequencies are at least 1/(16d) for an ε between 0.05 and 0.01;
   - the deviation is about h;
   - every sign condition holds at every knot.

   20,000 random monotone trials of the §5 cut rule gave no strict disagreement.
5. `equidist_check.py`. The arc discrepancy times 8d falls from 0.23–0.52 at n = 18 to 0.002–0.006 at n = 32. This only illustrates Theorem 3.
6. `search_check.py`. Annealing at n = 10 and 13 found no assignment free of strict wins (best: 8 endpoints at n = 13, L = 1). This is inconclusive at these sizes.

**Comparison with Gemini §38**, read after my verdict. Gemini also found no error. It replayed controls.py byte-exactly and confirmed the determinant and D(E) = E, the crossings for L ≤ 12, the monotone choices with slope at least 1/d, and exact ±2 swaps with no spill outside the flanks. Its one clarity request, on the odd upward crossing, is already in §5 (see point 7). It does not discuss the boundary argument, the both-odd remark, G1 or G2. Nothing conflicts.

## Errors and gaps

**Errors:** none.

**G1 (non-vacuity, minor).** "See §3.1 for infinitely many ties outside the both-odd case" rests on onebit §3.1. That section cites Paper 4's `two.md` §§2–3, which is marked "Independent review pending". I did not check it. The theorem's truth does not depend on it. The counts up to 3000 are consistent with it but cannot prove infinitude.

**G2 (implicit step, minor).** The note never says that eligibility depends on the prefix only through its weight u. That is what makes a low category (u, y mod 2d) well defined, and §4 forces whole categories. It is true, because the barrier tests after date m see only u and the suffix. Checked in growth_check and construction_sim.

## Presentation

1. §1, "0 ≤ x ≤ M": x = M duplicates the next translate's x = 0.
2. §2: say that the matrix rows are i = 0, …, 5 and that the first six coordinates determine a vector of E.
3. §2, "shift rows by even amounts": add the parity-sum line above.
4. §3, "In particular the other width is safely away from zero": this follows from the zero list (rows 3 and 7 for width one, rows 2 and 6 for width three), not from the denominators.
5. §4 table: define "physical row order" (indexing by i+j, state g(i+j)).
6. §4, "≫_L ε": the constant is of order (separation)/d, which explains why ε depends on L.
7. §5: the "different, even-index category" sentence covers only the up crossing. In the down case the departure shares the swap category but lies inside the crossing interval, which the flanks avoid.
8. §6: say that the excluded intervals are s-intervals at every translate. That covers widths 5 and 7.
9. State G2 explicitly, and say that the threshold is ineffective.

## Cited inputs

**Audited, used as stated.**
- *Paper 4, Theorem 3* (`first-drop/paper4/paper4.md`; the folder is audited in QUEUE.md). The statement is identical in `paper/submission/paper4/manuscript.md`, and its hypotheses hold for the relevant weights.
- *Paper 5, §§1–2*: T, the tie, positivity above the cutoff, the lift law, ℓ, and the gain formula. For one bit the gain formula gives "gain iff D_0D_1 < 0".

**From onebit.md (unaudited).** I checked each use against its text and re-verified it.
1. §1: notation, D_b, the gain criterion, and the populations wP_{n−1,k} and wP_{n−1,k−1}. The populations are confirmed by DP and by brute-force vote parity.
2. c_{n−1} = k−1 at ties. This is stated in onebit §§2 and 4, outside the cited §§1, 3–5. It follows from 1 < θ < 3−γ, and I checked it to n = 420.
3. §3, the sliding argument: re-proved in the note for the relaxation, so not relied on.
4. §3.1, infinitely many ties with exactly one odd population: used only for non-vacuity (G1).
5. §4: the mark model, the translation law, equation (2), admissibility at weights k−1 and k, and the rotation bound. All are stated there and re-verified.
6. §5: the source X translated by M3^{−u}y, the application of Theorem 3, and the flip inequality. All are stated there and re-derived.
7. §2, equation (1): mentioned only as not imposed.

**Outside sources:** none.
