# Review of first-drop/onebit/pairs.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 25c9054251c6a3f0.

The copy is `reviews/claude/pairs/pairs_copy.md.txt`, full SHA-256 `25c9054251c6a3f06a5a1ef3cab41b3afc73a639978bbc7a8aec97e08dae2023`. The live note still had this hash when the review ended.

## Verdict

**No error found. No gap that affects a claim.** The scope is the whole note:

- §1: the tail-swap identity (2) and the two quotient identities (3);
- §2: the bound (4), the estimate (5), the uniform O(1/t) hitting bound and W_m(x) ≪ m^(−5/2);
- §§3–4: the harmonic polynomial K, the survival bound (7), the bridge argument and W_m(x) ≫ m^(−5/2);
- §5: jump totals of order M^(−3/2), Hausdorff dimension at most 2/5, and box dimension exactly 2/5.

So claim (1) holds. Fix a compact [A,H] in (0,∞). For m ≥ m_0(A,H,β) and every height x = h(m,b) in [A,H], F(x) − P_(m,b+1)/P_(m,b) ≍ 1/m and F(x) − F(x+) ≍ m^(−5/2). At every late tie the ratio lies below F(x) by order exactly 1/n. The box dimension of the closure of F([A,H]) is 2/5 when A < H. So is the box dimension of the support of the limiting tied-date law.

The note rests on curve.md, which has not been reviewed yet. It uses only these parts: §2 (2) and (3), §4 (6) with pure atomicity, the bounds Q(m,b) ≍ m^(−3/2) from §5, and the §6 cover. I re-derived each as used (see Cited inputs). The rest of curve.md plays no role.

The note is a proof. It reports no computation and names no script, so there was nothing to rerun. It leaves open a Hausdorff lower bound and the signed comparison of label sums. It assumes β irrational in (0,1). The remark that tail swapping "also works with multiplicative edge weights" is not proved, and nothing uses it.

## Re-derivation

**§1.** By reversal, the walk from x = h(m,b) with steps −β, +1 first reaches exactly 0 at time m with probability Q(m,b). R vanishes on (−∞,0] and satisfies R(y) = pR(y−β) + qR(y+1) for y > 0. So R(Y_i)·1{Y positive to i} is a martingale, which gives the first term. The second term is P(Y first reaches 0 at m) times E[R(X_m); X positive to m]. The gap Y−X starts at γ and moves by 0 or ±γ, so every second-term pair meets. Swapping tails at the first meeting preserves the steps, the weight and both positivity conditions. It is an involution between the meeting pairs of the two terms. No pair meets at time m, which would need X_m = Y_m = 0. The survivors keep X < Y, which is S_(m−1). For (3), P_(m,b+1)/P_(m,b) = βQ(m,b+1)/Q(m,b). The second identity also follows directly from R(x+) = R(x) + Q(m,b) and R(x+γ+) = R(x+γ) + Q(m,b+1).

**§2.** μ2 = β and μ3 = β(1−β). The drift of H_4 is μ3(a−c) < 0 inside, where a > 1 and c−a ≥ γ. At exit a lies in (1−β,1] or a = c, so H_4 ≥ 0 there. Optional stopping gives (4) with C = H_4(x+1, x+γ+1). For (5), on the bulk part H_4/c ≥ ε³j^(3/2). On the rest the lower endpoint lies in two intervals of length ε√j, on a lattice of spacing γ with point masses O(j^(−1/2)). c is a martingale for the upper walk and stays positive at exit. The induction closes once 2^(3/2)C′(ε + j^(−1/2)) ≤ 1/4; the factor 2^(3/2) compares (r+1)^(−3/2) with (j+1)^(−3/2). For the hitting bound, survival from 0 for t/2 steps is at most t^(−1/2) + E[τ]/(t/2), with E[τ] = O(√t) by Wald's second identity; the second half adds a point mass O(t^(−1/2)). The upper bound for W follows with R(y) ≤ (y+β)/μ.

**§3.** The cubic XY(Y−X) has drift β(X−Y). K is H_4 in unshifted coordinates minus (1−β)XY(Y−X), so its drift is μ3(X−Y) − (1−β)β(X−Y) = 0. At exit either X = Y and K = 0, or X ∈ (−β,0] and Y−X ≥ γ. Then X+Y > γ−2β = 1−β, so K ≤ 0. Inside, 0 < K ≤ H_4(a,c). So E[H_4;S_j] ≥ K(x,x+γ) = 2γx(x+γ)(x+β), which is bounded below on [A,H]. The H_6 drift formula is right. μ5 > 0 makes its last term negative, so the drift is at most (10β+5μ3)H_4 inside. Each of the three cuts costs at most c_*/4, and the retained region has H_4 ≤ 2D⁴j². This gives (7).

**§4.** Kolmogorov's inequality keeps the upper walk within δ√j/4 with probability at least 1/2 once 16βλ ≤ δ²(1−λ)/2. The number of +β steps in the reversed segment is b + n − j, where n counts the lower walk's +1 steps; it is within pu = O(√m) of pt. For sampling without replacement Z_i/(t−i) is a martingale. Doob's inequality and Chebyshev bound the deviation on each half. In the cycle lemma, marked indices are t-periodic and successive marked heights rise by at most β, so there are at least u/β per period. Rotation invariance gives conditional probability at least u/(2βt). With the endpoint mass c_λ/√t and u ≥ δ√j this is ≫ 1/m. The lower path stays below u + δ√j/2 < v − δ√j/4, so the walks do not meet. The product is j^(−2)·m^(−1)·√m ≍ m^(−5/2).

**§5.** By Weyl, about M(H−A)/γ heights lie in [A,H] with M < m ≤ 2M, and there are O(1) per m. Removing the O(M) gaps with m ≤ M leaves length O(M^(−3/2)). Concavity then gives Σℓ^s = O(M^(1−5s/2)), so the Hausdorff dimension is at most 2/5. At scale ε with M ≍ ε^(−2/5), the cover needs O(M) + O(M^(−3/2)/ε) cells. Below, there are ≫ M upper endpoints F(x) with pairwise gaps over 2ε. Both directions need F nonincreasing with purely atomic variation (curve.md §4). Monotonicity also follows from pure atomicity and W > 0 at every height. Left continuity puts interior upper endpoints in the support.

## Checks

The code is in `reviews/claude/pairs/`, each program with an `_output.txt`. I wrote it without reading any author code. Runs used one core and under 0.5 GB.

1. **exact_checks.py** (exact rationals).
   - The drift identities for H_4, XY(Y−X), K and H_6 hold on an 8×8 grid at 40 rational β. This grid proves them as polynomial identities. There were 0 mismatches.
   - The tail swap holds as an identity of integer path counts. I checked every m ≤ 22, every positive height and every terminal value: 1383 cases, 0 failures. The reversal counts equal P_(m,b).
   - The cycle lemma holds for all 6333 words with t ≤ 14, with equality only for all-ones words (u/β is an integer only then). P_(t,k)/C(t,k) ≥ h(t,k)/(βt) holds for all 29800 pairs with t ≤ 400.
2. **qdp.c** computes Q(m,b) for m ≤ 10^6, and R with a leading-order tail term. R(1) = 1/q is reproduced to 4.7e−10 and the harmonic equation to 7.6e−9. Spitzer's formula gives μ = 0.4571507068, and x ≤ μR(x) ≤ x+β holds at every query point. t·max_b Q(t,b) tends to 0.839, as O(1/t) requires. For m in [1000,3000], m^(3/2)Q(m,b)/(cR(x)) lies in [0.978, 0.99991].
3. **pairbwd.c** evaluates the right side of (2) by backward recursion over pairs. It covers all 9077 heights in [0.2,5] with m ≤ 3000 and matches the left side to 3.2e−6 relative. The bracket E[Y_m;·]/μ ≤ W ≤ (E[Y_m;·] + βP)/μ holds at every height.
4. **pairfwd.c** runs the pair walk from x = 1−β, 1 and 3 to j = 3000. j²P(S_j), j^(3/2)V_j and j²P(region of (7)) settle to constants. E[H_4;S_j] stays between K(x,x+γ) and H_4(x+1,x+γ+1), as (4) and (6) require.
5. **analyse.py** tabulates (1). On the tie interval with m in [2048,3000]:
   - m^(5/2)W lies in [18.7, 56.3];
   - m(F − ratio) lies in [6.26, 7.16];
   - m^(5/2)(F(x) − F(x+)) lies in [5.18, 5.92].

   The dyadic bands are stable from m ≈ 64. F − ratio > 0 at all 9077 heights. M^(3/2) times the total jump over I for M < m ≤ 2M is about 0.62. I also box-counted the closure of F(I) for ε from 10^(−7) to 10^(−1). The least-squares slope on [10^(−7), 10^(−3)] is 0.396. This only illustrates 2/5: it uses finitely many gaps and an approximate R.

## Errors and gaps

**Errors:** none.

**Gaps:** none that affects a claim. The points below are matters of exposition.

## Presentation

1. The opening cites curve.md §§1–4. The proof also uses §5 (Q ≍ m^(−3/2)), §6 (the cover), and from §4 pure atomicity and monotonicity of F. List them.
2. §1, "interchange the terminal tasks": write out the second term as a product. Say that no pair meets at time m.
3. §2: say that H_4 is a nonnegative supermartingale until exit and nonnegative at exit. That is what (4) uses.
4. (5): show the factor 2^(3/2) in the induction and the initial cases. "Recursive coefficient below 1/4" must include it.
5. §3: "(6)" names both the inequality and the expectation. "The part of (6)" means the part of the expectation.
6. §4: "absolute constant C_0 (for fixed β)" contradicts itself; say "depending only on β". "Every such word has at least u/β cyclic cuts" holds for every word.
7. Claim: "as m → ∞" should read "for m ≥ m_0(A,H,β)".
8. §5: name the sets of dimension 2/5. They are the closure of F([A,H]) for 0 < A < H, and the support of the limiting tied-date law. That the law is F pushed forward from uniform measure on I is curve.md §1. With (1) of this note its proof needs only equidistribution and monotonicity.
9. Label the closing remark on multiplicative edge weights as an unproved remark.
10. The proof's constants degenerate as A → 0 through K(x,x+γ). In the numerics m^(5/2)W is still about 14.4 for x in [0.2,0.4). This is an observation only; the note claims nothing there.

## Cited inputs

Every input is from curve.md, which is unaudited. I checked each one as it is used.

- **§2 (3).** R(x) = pR(x−β) + qR(x+1) for x > 0, with R = 0 on (−∞,0]. Re-derived by conditioning on the last step, with qR(1) = 1 from certain failure. Checked numerically to 7.6e−9.
- **§2 (2).** x ≤ μR(x) ≤ x+β, giving 1 ≤ R ≪_H 1 on (0,H], R(y) ≤ (y+β)/μ and R(y) ≥ y/μ. Re-derived from ladder heights and Wald. Checked with an independent μ.
- **§4.** Identity (6), F nonincreasing and left continuous, and pure atomicity of its variation. Re-derived. The variation of F is dominated by that of R and R(·+γ), which are purely atomic.
- **§5.** Q(m,b) ≍ m^(−3/2) uniformly for 0 < x ≤ H. I checked the formal-series identity (8) and the induction. The lower bound already follows from the j = 0 term of (8). pairs.md needs only the two bounds, not the constant.
- **§6.** The cover and the concavity step. Re-derived.
- **§1.** The tie translation x ∈ I = (1−β, 2−2β), checked against the tie definition of onebit.md, and the limiting law F_*(uniform on I). The introduction and §5 use these.

The standard tools are optional stopping, the Kolmogorov and Doob maximal inequalities, binomial local limits, Weyl equidistribution and, in my checks only, Spitzer's formula for μ.

## Comparison with Gemini §38

I read GEMINI_CHECKS §38 only after writing the sections above. It audited sharp.md and touched pairs.md as a dependency. It checked in exact rationals that K is harmonic and the H_6 drift formula, for both walk directions, and found no error. My exact checks agree on both. §38 does not report checks of the tail swap (2), the bound (5), the bridge and cycle-lemma step, the jump sizes or the box dimension. Those parts rest on this review alone.
