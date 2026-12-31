# Review of first-drop/onebit/curve.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 4bf5b14db15ac80c.

Full hash 4bf5b14db15ac80cda28981e84ab4f5c53d6697ab9ff084978913e9a3d68095a. The copy is `reviews/claude/curve/curve_copy.md.txt`. The live file still had this hash when I finished. I read `onebit.md` at 07eb4e59e8241b61 and `population.md` at d0cf85b1e3ae5772.

## Verdict

**No error found.** Every stated result holds, with the stated proofs. I found one minor citation gap (G1) and seven presentation points. None changes a statement. I recommend marking the note audited.

**Scope.** The whole note, §§1–7. Most of my time went on the priority items: the limiting curve (§§2–4), the passage from (1) to the limiting distribution at ties (§1), and the §7 cancellation behind (12). The remark in §1 about pairs.md is context only. Nothing here uses it, and I did not check it.

**What it proves.**
- R(x) is finite, x ≤ μR(x) ≤ x+β, qR(1) = 1 and recursion (3). F(x) = βR(x+γ)/R(x) is a fixed point of T, with β ≤ F ≤ U_*.
- (1) with error O_H(m^{−1/2}), proved twice (§3 and §5), and (12) with error O_H(log(2m)/m).
- F is strictly decreasing and left continuous. It is a pure jump function. Its jumps are exactly at the heights βa−d > 0, with the exact jump formula (6).
- On each compact [A,H] in (0,∞) the closure of F's range has Hausdorff dimension at most 2/5. Only an upper bound is claimed.
- At a tie, last-zero over last-one is P_{m,b+1}/P_{m,b}, with m = ⌊γb⌋ and x = {γb} in I = (1−β, 2−2β). Along ties in date order, the empirical law of these ratios converges weakly to the image of uniform measure on I under F. That limit has no atoms and is singular.

**What it reports from computation.** Nothing. The note names no script and quotes no number.

**What it leaves open.** The signs of the label sums, so the one-bit vote itself. Lower bounds for the dimension. Whether the log factor in (12) is needed. The note says all of this plainly.

**What it assumes.** Standard facts (optional stopping, Wald's identity, renewal at ladder epochs, Stirling, Weyl equidistribution, the covering definition of dimension) and three short facts from the unaudited population.md, which I re-proved.

## Re-derivation

**§1, ties.** With k = b+1 and n = m+1, θ = kγ−n = x+β. So 1 < θ < 3−γ is x ∈ I. Since x < 1, m = ⌊γb⌋. Conversely 0 < θ < γ gives k = c_n, and 3−γ < γ. By onebit §1 the populations are P_{n−1,k} (last bit 0) and P_{n−1,k−1} (last bit 1). So the order of (1) is right and w cancels.

**§1, the limit law.** Ratios are bounded by U_*(1−β), and g is uniformly continuous on a compact, so g(ratio) − g(F(x)) → 0 by (1). The phases {γb} are equidistributed on I. g∘F is Riemann integrable since F is monotone. This gives weak convergence. Strict decrease rules out atoms. The §6 cover already has total length O(1/M), so the support is Lebesgue-null.

**§2.** The steps β and −1 have mean pβ−q = 0. Reversal maps records to positive words, so R(x) is the expected number of ladder heights below x. Ladder increases are i.i.d. in (0,β], and Wald gives μR(x) ∈ [x, x+β). The first failure is a down-step from a height in [0,1), so qR(1) = 1. Splitting on the last letter gives (3). Using (3) at x and x+γ, with q = pβ, gives TF = F, including x ≤ β, where F(x) = 1+F(x+1).

**§3.** f_s(γa−s) = P_{s,a}, since the reversed endpoint is a multiple of γ in [0,γ). The value r_0(0) = 0 is really needed (Checks). The numerator for V = β+C/x is exact, and for x ≤ β, V(x)−V(x+1) ≥ C/(βγ) ≥ 1. In the squeeze, heights up to the swapped step rise by γ and later ones are unchanged, so each image has at most b+1 preimages. The stated a and d are right, with d ≥ q (U_s ≥ β) and a ≤ 1−d (r_s nonincreasing). In the chain the mean step is dγ−β ≥ 0 and the second moment is at least q+pβ² = β. So E τ ≤ (h+1)²/β, and the failure probability tends to 1/(50β) ≈ 0.034 < 1/10. The recursion for M_s closes since √2/10 < 1.

**§4.** A jump at y passes to y+β, where both inputs of T are finite and T is strictly monotone in each. It passes to y−1 through the right input. From the jump at β this reaches every βa−d > 0. A mass at x+γ = γa−j gives x = h(j, a−1), again in the set. The variation of F is dominated by that of R(·) and R(·+γ), which is atomic. The mass at x+γ is Aρ/β, and (6) follows by subtraction. Since every height carries a jump, ρ < F(x+).

**§5.** E = DG has constant term 1 and no other coefficient at a positive height, since a positive prefix extends to a positive word there. Logarithmic Euler derivatives give (8). The binomial target satisfies (b−a)−pd = p(x−h(j,a)) ∈ (0, pH]. The induction, (9) and the weight replacement give (7).

**§6.** Removing the gaps with m ≤ M leaves O(M) intervals of total length O(1/M), and Σℓ^s ≤ N^{1−s}L^s.

**§7.** The (10) errors are O(log m/m) from the first half and O(1/m) elsewhere. Both integrals equal 2. In the floor/ceiling formula, ⌈t+y/γ⌉−1−⌊t+h/γ⌋ counts the i with h < γ(i−t) < y. In B_x the ceiling terms give exactly R(x+γ), and Σ_j C_j = 0 removes the term linear in t, giving (11). The window bound min(j,J) and the dyadic partial summation (sup+TV = O(1/(m√S))) hold. Subtracting λ·(10) gives (12). Jumps are then O(m^{−5/2}log m), and M^{1−s}(M^{−3/2}log M)^s → 0 for s > 2/5.

## Checks

My own code is in `reviews/claude/curve/`, with each script next to its `_output.txt`. It shares nothing with the author's code. The note names no script, so there was nothing to rerun.

- **exact_identities.py** (integers and fractions). Height signs are decided exactly, by 3^B against 2^M.
  - (8) as the integer identity mP_{m,b} = Σ P_{j,a}C(m−j, b−a): all 7,519 positive heights with m ≤ 200.
  - T^s r_0 = P_{s,b+1}/P_{s,b}: all 323 lattice heights with s ≤ 40. Without the value r_0(0) = 0 it fails at 35 heights with s ≤ 12.
  - Off-lattice path counts agree with T^s r_0 at 176 pairs. Ratios are nonincreasing in x and nondecreasing in s.
  - Tie dictionary: all 5,237 ties with n ≤ 20,000, both directions.
  - Algebra, each on 300 random rational instances: the V identity, (6), TF = F in both cases, and the Δ recursion. Also pβ = q and q+pβ² = β.
- **curve_numeric.py** (numpy). Q by float DP to j = 40,000, matching exact integers at the 785 ties with m ≤ 3000 (relative difference 4e−16). R is taken from its definition, with the tail beyond J estimated by (7) averaged over phases. F moves by 1e−6 between J = 20,000 and 40,000, and qR(1)−1 = 1e−8.
  - (3), TF = F, (2), (4) and monotonicity hold to 1e−7.
  - F(β) = 2.0952675 = 1+F(β+1), and F(β+) = 1.4697320, matching the §4 formula.
  - Iterating T brackets r_s ≤ F ≤ U_s at four phases up to s = 4000. The squeeze bound holds.
  - At all 10,474 ties with 4 ≤ m ≤ 40,000, F(x) − ratio > 0 and F(x+) − ratio > 0. The mean of m(F−ratio) is 6.68 and its maximum 7.18. So the error is of order 1/m here.
  - (7) holds with relative error about 1.5/m.
  - Along ties, the Wasserstein distance to the limit law falls to 1.5e−3. The KS distance falls only to 0.12. That slowness is expected: the law is singular, and every ratio sits about 7/m below its curve value.
- **cancellation_checks.py**.
  - mΣK_m(j) → −2.1905, bounded.
  - The floor/ceiling formula and (11) hold exactly, to 1e−14, for the truncated objects. There Σ C_j = 0 holds by construction.
  - Centred window sums of B_x are far below the note's bound.
  - The (10) residual times m/log(2m) stays within 0.07–0.19, and ΣK_mB_x times m/log(2m) within 0.45–0.81, for m from 500 to 39,000.

These numerics illustrate the limits. They prove nothing.

## Errors and gaps

**Errors:** none.

**G1 (minor, citation).** §3 takes three facts "as in the finite comparison": r_{s+1} = Tr_s with its conventions, T increasing in both inputs, and r_s monotone in x and s. Population.md is still awaiting its first review. Each fact has a few-line proof. I re-proved them and checked them exactly. Either include the proofs or wait for population.md to be audited.

## Presentation

1. Define "limiting distribution" as the weak limit of the empirical laws of the first N tie ratios. Add that, since the limit has no atoms, the distribution functions then converge uniformly (Pólya), but slowly (Checks).
2. §4: the atoms of R are dense, so "local finiteness" should read "R is the distribution function of a locally finite measure". Left continuity is continuity from below.
3. §3: "In particular 0 ≤ r_s ≤ F" follows from r_0 ≤ F and TF = F, not from monotonicity in s.
4. §1: "the dimension bound implies singularity". The total-length bound O(1/M) of §6 already suffices.
5. §5: the ratio proof of (1) applies (7) at x+γ as well, so with H+γ in place of H.
6. Give a few values: F(β) ≈ 2.09527, F(β+) ≈ 1.46973, and F(I) within [1.38143, 2.11861]. The limit puts mass (2β−1)/(1−β) ≈ 0.4094 above the gap. This ties the curve to population.md's 2.002 and 1.495.
7. Mark the pairs.md sentence in §1 as unreviewed context.

## Cited inputs

**Audited:** none used.

**Unaudited, checked at each use.**
1. *population.md* (first review pending), used in §3: the operator T and r_{s+1} = Tr_s, monotonicity of T, and monotonicity of r_s in x and s. All re-proved and checked exactly (G1).
2. *onebit.md §1* (first review: no error; second review pending), used in §1: the tie condition, positivity as A_j ≥ c_j, and the populations wP_{n−1,k} and wP_{n−1,k−1}. Checked against the definitions and by the tie dictionary.
3. *pairs.md*: mentioned in §1 only and not used. Not checked.

**Outside sources:** only the standard facts listed under the verdict.

## Comparison with Gemini (§38), written after the verdict

I read §38 only after writing the sections above. It audits sharp.md and names curve.md in its dependency chain. Its checks are harmonic functions, the H_6 drift, the Doob identification and empirical total-variation rates. None of them covers this note's own content: R and the fixed point (§2), the bracket argument (§3), the jump structure and (6) (§4), identity (8), the §7 cancellation, or the law at ties. So §38 neither confirms nor conflicts with this review, and this remains the first full review of curve.md.
