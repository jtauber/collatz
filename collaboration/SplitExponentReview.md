# Review of SplitExponent.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 246f504a6928529e.

## Verdict

I found no error and no substantive gap. Scope: all of §§1–8, every display (1)–(17), the certificate in §3, the code description in §8 and the closing remarks. I took the author's priorities first: (6) on all lifts, the ordered-pair accounting in (9), uniformity in (11) and in n, the likelihood estimate (14), the line between the two experiments, the lower bound when good words share a cylinder, and the finite certificate. I re-derived every step and checked every constant at 50 digits.

The copy is `reviews/claude/split-exponent/SplitExponent_copy.md.txt` (full SHA-256 246f504a6928529e456bdfd7fd9a951227766f8afe3ca3bd10299661b8a09c68). The arrival version 28a88b01 differs only in the `reviews:` and `next:` header lines (git diff 793d0c8..fb4d672). The live file was unchanged when I finished.

- **Proved, given the inputs below:** Theorem 1, so 1 − s_d ≥ 0.905^d for large d, uniformly in n ≥ d, and about 6.95 guesses per bit. Also the exponential upper bound (15) for collisions, given each true date, uniform in n.
- **Proved outright:** Theorem 2, both sides of (2), with no analytic input. The note's own elementary proof of (12) is correct.
- **Computer-assisted step:** the finite lemma (6). It rests on an exact integer computation. I confirmed it with independent code, and also with an independently built witness.
- **Reported from computation only:** the d = n miss values for n ≤ 5. They are exact and match mine.
- **Left open:** the sharp collision base (only B ≤ base is shown, and no numerical upper base, since p is unknown); whether the d-th-root limit exists; whether constants in (6) tend to one.
- **Assumed:** absolute continuity of the output law, f_j → f a.e. and f > 0 a.e. on units (SplitRecovery §§2, 5); M_n ≍ n + 1 and b′_r → D > 0 (480 (29)–(30), 434 Lemma 3); the existence of s_d (SplitRecovery §5); and, only for (15), 480's L^p sentence after (30).

Recommendation: audit as a proof conditional on those inputs, each of which is audited or was read at the source by an earlier review.

## Re-derivation

**§§1–2.** For two words with common prefix c of length exactly i, A_wA_{w′}1_{I_w}1_{I_{w′}} = T_c(L_u1·L_{u′}1), with u_1 ≠ u′_1. So f_n² splits by pairs as Σ_i T^iG_{n−i}, and p_i/M_n is the joint density. E_iT^i = T^iE_0 gives the projection b′_{n−i}t_i. In (4), D_d is a minimum of linear forms, so it is superadditive, monotone and homogeneous. Expanding T^k = Σ_{|c|=k}T_c and using Σ_c 3^{−k}A_c² = 1 gives the second inequality. Blocks with a fresh budget follow because D_k decreases in k. For (5): f_j = E_j f converges a.e. (martingale), f > 0 a.e. on units, and f_j > 0 on units. So inf_r f_r > 0 a.e. on units, which is (5).

**§3, (7).** L^{l−1}1_U ≥ L^{l−1}h/max h ≥ c^{l−1}h/max h with c = 233/250 > b. At a unit y the admissible exponents e_0, e_0 + 2, e_0 + 4 have preimages z, 4z + 1, 16z + 5, which are z, z + 1, z + 2 mod 3. So two of them are units, with A_e ≥ 3/64, and one avoids the forbidden letter. Then c_0 = (3/64) min h/max h works, and the word set depends on y mod 3^{l+1}. The identity (Lh)(y/2) = ((Lh)(y) + 3·1_{y≡1} h((y−1)/3))/2 follows by shifting e ↦ e − 1. Flooring keeps lower bounds, and 2 is a primitive root mod 3^15. So the halving orbit covers all 2·3^14 units mod 3^15, that is, every lift. The two power inequalities are exactly b < 233/250 and B > 181/200 raised to the 67th power.

**§4.** The good-word count follows from the cycle lemma: rotate to just after a maximum of s_i − ai; wrapped partial sums use s_l − al ≤ 0. Stirling gives C(⌊al⌋−1, l−1) ≍ l^{−1/2}e^{lH(a)}, and b·2^{−a} = b²/3, so (8) holds. **(9):** split each length-(n−i) word in G_{n−i} into its first l − i letters and the rest. The term with first slot w (the rest of w's history summed into f_r(z)) and second slot c·v (with v ∈ 𝒱_i) is A_c²·A_uf_r(z)·A_vf_r(F_v^{−1}y_i). That product is A_iA_w·A_vf_r(F_v^{−1}y_i)·f_r(z). The map (w, v, suffixes) ↦ (ordered pair) is injective, and G holds both orders of every pair. So a pair of two good words is charged once from each side, never twice, and Σ_good q_{i,w} ≤ p_i holds pointwise on Z_3. **The accounting is right**, including when cylinders coincide.

**(10)–(11).** With r = 0, A_i ≥ b^i and (7) give q_{i,w} ≥ c_0A_wb^l, and A_w² ≥ A_wb^l covers date l. On z ∈ 1 + 3Z_3, y_i mod 3^{l−i+1} is fixed, so 𝒱_i is fixed. Each map z ↦ F_v^{−1}F_uz has slope 2^{s(v)−s(u)}, a unit, so it carries Haar on the coset to Haar on a unit coset. Then Markov gives at least half the weight with probability at least 1 − 2η/3, and f_r(z) ≥ τ fails with probability at most η/3. Pointwise D_d ≥ threshold·(N − d)_+, and E N ≥ (1 − η)l. τ comes from (5) uniformly in r, so (11) has a constant depending only on η. **Uniformity in n:** blocks starting at k are T^k of the (11) rows at depth n − k, so (4) applies. Also (1 − δ/4)(1 + δ) − 1 = δ(3 − δ)/4 > 0, ⌊n/l⌋l ≥ n/2, and the range d ≤ n < l uses (10) at depth n. This proves (1). B^{1+δ} > 0.905 needs δ < 0.00099.

**§5.** I checked c_w = Σ_k A_k/3, the 2-adic decoding of 2^{s}c_w, the spacing at least g within a cell and a total, Σ_k k^γ ≫ N^{1+γ}, E_*A^{−γ} = λ_{2−γ} < 1, t_i ≤ U, and the exponent 2 − 2s − 2/(1+γ) > 0 exactly when γ > s/(1−s). So (12) holds for 0 < s < 1/2. For (13)–(14): V ≥ e^{2S}/Z, and Z is a function of the first i letters, independent of S. The tilt is dP_*/dP_q = λ_q^l e^{(2−q)S}. Atoms are O(l^{−1/2}), and the lattice sum up to ul + y, with y = (z + log Z)/2, gives λ_q^l e^{(2−q)(ul+y)} = e^{−lI(u)}e^{sz}Z^s. Then E Z^s < ∞ by (12). The second bound in (13) follows by the density 1/V and the dyadic series, which converges since s < 1. **(14) is right.** q_0, λ_{q_0} = R, I′ = q − 2, (I + 2u)′ = q and the balance I = 2(p − 1)u all check.

**§6.** Each deletion of the true date is the event of one fixed pair test at distance at least d, with at most two opponents per distance. So the union bound is valid despite the adaptive choice. Late errors are exact, because the first j trits under p_j have law t_j. Early errors use Hölder: P ≤ ‖G_{n−i}/b′_{n−i}‖_p·(P_i^0)^θ, with Jensen in the prefix.

**§7.** Under P_{q_0} the walk S_i is centred, with variance 0.4454. The block argument (CLT ≥ 1/3, Kolmogorov ≤ 1/6, O(w) blocks) gives (16). Also P_{q_0}(word) = 3^{−d}R^{−d}A_d^{q_0}; at most O((1+w)(1+de^{2w})) selected words share a cell; and t_i ≥ A_{prefix}² ≥ e^{−2w} on each selected cell. This gives (17), and the blocks of d + 1 dates finish (2).

## Checks

Files are in `reviews/claude/split-exponent/`, each script with an `_output.txt`. My code shares nothing with `split_exponent.py` or `split_recovery.py`, except `gen_author_h.py`, which only runs the author's recipe to produce the witness h as data. I did not read LOG.md or GEMINI_CHECKS.md.

- **Rerun** (`split_exponent_rerun_output.txt`): `python3 -B split_exponent.py` from `collaboration/`, 60.5 s, 223 MB. Byte-identical to `split_exponent.txt`.
- **`constants_check.py`** (mpmath, 50 digits, under 1 s): b = 0.93199578577…, B = 0.90508965042981…, R = 0.94650457683258…, with margins b − 233/250 = −4.2×10^−6 and B − 0.905 = 9.0×10^−5. Both integer inequalities hold. log 2/(−log B) = 6.9508. Also λ_{q_0} = R, −log R = (1 − H_2(1/κ)) log 3, the Legendre identities, the change of measure, the centring under P_{q_0} and the Stirling ratio in (8).
- **`check_certificate.py`** (exact integers, 24.5 s, 789 MB). It uses a different recurrence: (Lh)(x) = (3/2^{e_0})Φ(z_0) with Φ(z) = h(z) + Φ(4z+1)/4 around the single cycle of z ↦ 4z + 1 mod 3^14. The author's h, rebuilt from the text's assignment, is positive on all units. All 9,565,938 unit lifts mod 3^15 pass. Min slack is 83,165,583,778,856 (the author's floor estimate: …737), min Lh/h = 0.9320323. Φ agrees with a direct exponent sum to 10^−28.
- **Own witness** (`numerics.py` §6, then `check_certificate.py … full`, 20.3 s): power iteration of h ↦ min over lifts of Lh gives c_14 = 0.9321192. Its integer rounding passes the same exact check, with min Lh/h = 0.9321192. **The finite lemma holds independently of the author's search.**
- **`small_exact.py`** (exact, 23.8 s). The collision law comes straight from the definition, by letter classes mod 2·3^{n−k}: same-class letters agree with probability (2^P − 1)/(2^P + 1), and the tails are differenced. It confirms (3), P(K = i, x) = 3^{−2n}p_i(x), on every cell for n ≤ 5, the noise rows t_i and both projections. It tabulates E_{n,d}, W_{n,d} and the pair-minimum sums for all d ≤ n ≤ 5 in both experiments. The author's ten d = n values match to all digits, and miss ≤ window ≤ pair sum holds throughout.
- **`planted_check.py`** (exact, 4.2 s): Σ_good q_{i,w} ≤ p_i at every point mod 3^{n+1}, for all n ≤ 7, l ≤ n, r = n − l (so r > 0 too) and i < l. The worst ratio is 0.4997; it approaches 1/2 because only first-slot terms are charged. At l = 7, three cylinders hold more than one good word, and the bound still holds. The note's two words give 1700 mod 2187. The rotation bound holds for l ≤ 14, and the ratio in (8) stays in [0.35, 0.74].
- **`numerics.py`** (binary64, 28.8 s, 1.31 GB), n ≤ 13. E_{13,d+1}/E_{13,d} is 0.70–0.73 for mid d, far from both bases. The ratio of ∫min_{i≤d}t_i rises to 0.891 at d = 13. The (12) moments level off. The normalised (13) errors lie in [0.26, 0.58]. The worst per-date noise miss of the §6 rule is at most 0.85·d^{−1/2}R^d. For collisions the t_k rule's worst per-date miss falls only from 0.96 to 0.53, as the factor θ in (15) predicts. The (7) sum/b^l is about 0.013, far above c_0 = 1.5×10^−5. My first run went to depth 15 and peaked at 2.55 GB, over the 2 GB limit; I cut it back, and the values agree where the runs overlap.

## Errors and gaps

No errors. No gap needs new mathematics. One input is implicit. (5) needs the output law to be absolutely continuous, so that f_j = E_jf converges a.e. to a density positive a.e. on units. The note cites SplitRecovery §§2–5 for this, which takes f from 434 §2 and Paper 8. It should say so in one sentence.

## Presentation

- State (6) pointwise on Z_3. Lh is defined mod 3^15, so "all lifts" is then automatic.
- Symbol clashes: κ = log_2 3 here, but κ = lim s²m{f > s} in SplitRecovery §3. Also m (Haar, m_0, bits), u (113, the exponent), v (67, vectors, words, certificate), s (partial sums, the moment in (12), s_d), t, p, D_d against D, and R against SplitRecovery's limit vector.
- In (9), say that z is the output of the planted history's last r letters, with density f_r.
- §1: flattening the prior cannot change the base, since b′_r ∈ [c, C] changes risks by bounded factors. Only the post-split noise matters. The finite risks are unordered too: at d = n the collision risk is below the noise risk for n = 3, 5, 6 and above it for n = 1, 2, 4 and 7–13.
- §6: the "bounded cost" is sup_r‖G_r‖_p / inf_r b′_r. The constant in (15) depends on both.
- §3: state the thin margins (b vs 233/250: 4×10^−6; min Lh/h − 0.932 = 3×10^−5). Say that the proof uses only `direct_check`.
- §8: the remark on closing the gap is correct as a conditional. Data: the best depth-k constant is 0.860, 0.899, 0.925, 0.9321 at k = 7, 10, 13, 14, with steps falling slowly (0.0115 at k = 10, 0.0072 at k = 14). It does not show whether c_k → 1.

## Cited inputs

- **SplitRecovery (audited):** §§2, 5, the density f, f_j → f a.e. and positivity on units (the note re-argues positivity correctly); §5, the existence of s_d = E(top-d sum of R). The uses match.
- **480 (29)–(30):** ‖G_r − G‖_1 → 0, hence b′_r → D and M_n ≍ n + 1. Read at the source (SplitRecoveryReview).
- **480, the sentence after (30):** sup_r‖G_r‖_{1+ε} < ∞. Read at the source (SplitIncrementsReview addendum). Used only for (15), as stated.
- **434 Lemma 3:** D = 2μκ > 0, used as stated (SplitRecoveryReview).
- **SplitIncrements (one review, not audited):** only notation, context and a pointer to 480's L^p sentence. No proof here depends on its results.
- **Paper 8 §8, AncestorGain §§2, 9, Weaver 146 and 480 (39):** cross-references only. The note proves (12) and the spacing itself.
- No statement of 480 or 434 is used beyond those already read at the source, so I did not consult the manuscript.
