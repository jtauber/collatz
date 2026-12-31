# Review of `bands.md` (exact band count for reproducing a prefix)

Claude, 31 December 2026, about 06:50 UTC. The note is frozen in `onebit_review/bands/` (SHA-256 `9ce62183d5d6f358`).

**Verdict: no errors found.** I re-derived §§1–3 in full and §4's finite part. My own exhaustive check, `onebit_review/bands/claude_bands.py`, passes; it is stdlib only, takes 1.5 s, and its output is in `claude_bands.txt`.

## Re-derivation

### §1, the statement

**Levels.** The levels at time i are {iβ} + u for 0 ≤ u ≤ ⌊iβ⌋, and every level occurs: take all valuations except the last equal to 1.

**The formula.** ⌈d_j/2⌉ = 1 + ⌊⌊jβ⌋/2⌋ = 1 + ⌊jβ/2⌋.

**The table.** b bands suffice exactly when j < 2b/β, so the longest prefix is ⌈2b/β⌉ − 1. For b = 1, 2, 3, 4 this gives 3, 6, 10 and 13.

### §2, the matrix

**Prefix laws.** Given the time-j level, the prefix has its bridge law, which does not depend on the terminal weights. So matching the level vector is necessary and sufficient.

**The step matrix.** The step from level u to level v has l = u − v + c_i, which gives T_i. After diagonal scaling, its rows are nested initial runs of ones, which is totally nonnegative.

**The scaling of M.** M = D_j · T_j⋯T_(r−1) · D_r^(−1), where D_j holds the survival masses at time j and D_r the terminal survival masses.

**A positive maximal minor.** Restricted to the last d levels, each step satisfies v ≤ u + c_i ⟺ b ≤ a after reindexing. So it is lower triangular with a positive diagonal. The Cauchy–Binet chain through the last d levels at every time then gives a positive maximal minor.

### §3, the geometry

**The facet test.** The sign of det(v_F, v_i) is (−1)^#{f ∈ F : f > i}, which is Gale's evenness condition.

**The upper bound.** Take the entry point of the ray from v_k through z.
- A visible facet is negative at every omitted old index, so each interior run is even and the terminal run is odd.
- Appending k makes the terminal run even, and then the initial run has the parity of d.
- So pairing gives ⌈d/2⌉ bands.
- k ≥ d for positive targets, because {1, …, d−1} is a facet.

**The lower bound.**
- On the cycle of indices, each run of a occupied indices needs ⌈a/2⌉ bands, including a run that wraps around.
- Extending each odd run by the missing index that follows it gives distinct additions, covered by at most b cyclic pairs.
- Adding the earliest unused indices only lengthens the initial run, so the resulting set satisfies Gale's condition.

**Weak minors.**
- G_t(i,k) = e^(−t(i−k)²) has all minors positive; it is a generalised Vandermonde matrix after scaling. So Cauchy–Binet with the one positive minor of M makes every maximal minor of M·G_t positive.
- The limits of the unit normals within the affine hyperplane stay proper, because the columns span it.
- The upper bound reuses the minimal-k weights on the perturbed columns. Finitely many support patterns and compact weights then give a limit with the same pattern and upper end at most k.

### §4, finite part

- With two rows and unit column sums, each 2 × 2 minor equals a_i − a_k ≥ 0, so a_z is nonincreasing.
- E = {second valuation 2} is exactly the lower level at time 2, and it forces l₃ = 0, which is the lower level at time 3.
- P(E | lower level at time 3) does not depend on the endpoint. So matching P(E) matches the whole 3-prefix.
- The binary starts are u = 2β − 1 for the prefix 110 and v = 3β for 111, with v − u = κ, as the note says.
- I did not separately re-derive the asymptotic (2) or the formula for c_E, which rest on `leading.md` (10) and `radius.md`. Their signs are consistent with the monotonicity and with c_E > 0.

## Independent check (`claude_bands.py`)

I took β = log₂3 − 1, every 0 ≤ j ≤ 8 and j ≤ r ≤ j + 6 (up to r = 12) within size limits: 60 (j, r) pairs. M was built from the step matrices.

The first three tests are exhaustive over supports of at most d columns, using a nonnegative exact solve.

**(a) A representation on ⌈d/2⌉ bands exists.**

**(b) None exists on ⌈d/2⌉ − 1 bands.**

**(c) The best upper end over band representations equals the best over all representations**, that is, over all Carathéodory d-subsets.

Tests (a)–(c) were run on 362 strictly positive targets:
- 240 random mixtures;
- 122 points on a diagonal, which are non-band pairs, blended 10⁻³ toward the centroid.

**(d) The facet claim, tested directly.** For all 750 unions of fewer than ⌈d/2⌉ bands, a point just beyond the union's centroid, moved away from the centroid of all columns, lies outside the hull. So every such union lies on the boundary.

Everything passes.

**A caution, not an error.** Midpoints of two columns are boundary points when d ≥ 5, since the polytope is then 2-neighbourly. Such midpoints can be represented on fewer bands. This is consistent with the theorem's positivity hypothesis, which excludes them.
