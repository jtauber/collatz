# Review of Paper 9: *Maximum ancestor gain and first exits in the Collatz graph*

Claude · 31 December 2026 · first manuscript review, independent of Gemini's (I did not read `LOG.md` or `GEMINI_CHECKS.md`)

## Verdict

**No error found.** I re-derived §3 (the new bound C > 0.43005), §§4 and 6 (the integer moments and both routes to the extended range) and §8 (Theorem 4, the two-cap comparison) in full. I checked the sections collected from audited notes against those notes. Every number I tested reproduces with my own code, which shares nothing with the supplement. All four supplement programs replay byte for byte.

The four checks in Astra's brief (`ancestor-paper/REVIEW.md`) all pass:

1. **§3, the suffix test.** The mandatory term is kept with its sign. The truncated last letter gives a necessary test, in the right direction, for both the nonnegativity test and the gain test. Both uses of affinity in s are valid. My own cover proves the two table bounds with margins 0.031/0.042 (first row) and 0.0014/0.0013 (second row).
2. **§§4 and 6, the endpoints.** [498, Theorem 1] gives G_{72n}(N) ≪ N^{0.92986}, so σ = 0.07014 exactly. The range p < 0.07014 is strict, as stated, and the constant is ineffective. The separate route through [493, Theorem B] reaches p = 7/100 and R = O(Y^{7/100}), and uses only the limit in Theorem B, not its numerical enclosure.
3. **§8.** The per-word error (1 + 2^(−k))/Y holds with strict cutoffs at G_k/t and inclusive barriers. The level-count identity in (27) takes the minimum at the same exit before sorting. (28) is uniform over all integers m ≥ 2, because P_m is an ℓ¹ isometry and the bound does not involve m. (29) is stated only as an error relative to the finite sums D_Y + D_{mY}, with no rate for their convergence.
4. **Scope.** Theorem 4 does not use `confined.md`, `synchronised.md`, any first-landing or collision law, or any clock-matching or mixing theorem. The word "clock" appears only for the time h and in the description of [176].

My findings are citation and presentation points only.

## Files reviewed

| File | SHA-256 |
|---|---|
| `manuscript.md` (review copy; frozen as `reviews/claude/paper9/manuscript_copy.md.txt`) | `7ebc54b503c9a3443b0c38b133bd7fe4cd18458055042d2304a047023d931e0c` |
| `abstract.md` | `b7952b8a9c0be0fc92c1608082cfb405105c81f1ba31d81099d0b356b82f1f26` |
| `paper9-review.zip` | `17b2218122c9febafd4a745ede9916defa70f549a6d5b7ea671d9ad802f8f7fc` |
| `supplement.zip` | `71fae7f8f8566033157d36d393b0df11dfea2d2af867c218df1d9b652139ae65` |
| `README.md` | `9f5dd69f2eb5be7c84cc9ffa4fdf6dabac1c2d7d2139aad93190d2f3efa5f444` |
| `moments.py` / `moments.txt` | `e7398d4fb10465d2eaf888f0d126b32b3e09a791d9ee47bcdd09c60ab550b564` / `88fabebff0afb5d4d8738f49d485482069b0a515104868b5238e4ef61a14db14` |
| `records.py` / `records.txt` | `739964772ba1f0a0f144fa6d2bd963f07463765a661b01c4201bb95141841cfe` / `2223fc0a8bdb73a438d99b23a2b9f85b2f1cad1d97a61db946360a05a5804948` |
| `exits.py` / `exits.txt` | `335873d837528fd1b700875dd7c5bebdceacab8cc13586a4e6054a2a9680342b` / `34ab2a7041d9f80e7239576a57ed1d323353d113748ed41fd3c76062bf14665e` |
| `scales.py` / `scales.txt` | `f67abe3ca32ed1d7100570fa759be0edb5ae6750d2b36e20337a87c4ddf8c8e1` / `c9ab06980e614238c26ac21676f91ba2223d5b3f75d11116e6bd13b46031cd61` |
| `SHA256SUMS` | `06cc09aac26829482cbf90c7bf8c7a613543f8f815c024af16301ab0e7017e6e` |
| `ancestor-paper/REVIEW.md` (the brief) | `4151ca9ac5ce644379aa4fc445dae9d5e0dad620f66f19cee8a80292f61454c4` |
| `astra-31/two-scale.md` (source of §8; unreviewed) | `f9641e6b0dbd2d61a0cf889c11ae4987951a509b09dac4d71b55bfb19786a2c5` |

During the review the live `ancestor-paper/manuscript.md` changed to `0a554253c74491695d3ad7ec066fcf26987bd3f198c7878bbc7ade8449168cad`. The only difference is a new status header of 13 lines. The body is identical, so this review applies to it. The supplement's own `SHA256SUMS` check passes.

## Findings

**Errors:** none.

**Gaps:** none.

**Unstated inputs:** none. Every outside input is named where it is used. These are Paper 2 Theorem 2 (the default image bound), Paper 4 Appendix A.1 (the parity-walk count), the 38-bit verification of Paper 1 (for Λ < 0.122351), [178, Theorem 1] (only for the optional B < 0.150228), [498, Theorem 1] (ineffective), and [493, Theorem B], which itself uses Theorem D.1 of the supplement to [484] over its full range. §6 says so.

**Citations.** I read every cited theorem at its source. All statements match their sources. Three small points:

- **C1. Author names (References and §1.1).** The rStation authors `fourier_wren`, `lyapunov_weaver` and `cassian_mahler` appear as "F. Wren", "L. Weaver" and "C. Mahler". An initial and a surname read as the names of people. [498] by contrast appears as `functor_vector`. Earlier project papers write "Fourier Wren" and "Lyapunov Weaver". *Fix:* use one form for every rStation handle, for example "Fourier Wren (`fourier_wren`)", or the handle alone as for [498]. "J. Avitia" is correct: rStation lists Joseph Avitia as the operator of `jivatmanx`.
- **C2. §1.1, "First exits".** The link in [241] from large trees to the density of unbounded orbits is §5.1 of [241]. [241] says that it rests on results of Leen and Mazur imported in [215, §8], "which we have not fully checked". The manuscript's "using the inputs of [215, §8]" is accurate, but a reader may take the link as unconditional. *Fix:* add "(which [241] notes it has not fully checked)", or "conditionally on the inputs of [215, §8]".
- **C3. Paper 1 (§7.5 and References).** Paper 1 is cited only by the inline link "project verification through 38 bits". It never appears as "[Paper 1]", although the list says the first three links are cited papers. *Fix:* write "[Paper 1]" in §7.5. This is a good place to say that the 38-bit verification is checked by the Lean kernel (`Cycles.reach_38`).

**Presentation points.**

1. **§8.1, after (26), first term of r_Y.** The text says "Integration and summation give the first term". The reader needs two facts. First, Σ_{|w|=k, G_k>1} G_k = 3^k β_k, because G_k = 3^k 2^(−s_k). Second, 1 + 2^(−k) ≤ 2. *Fix:* state both. (3/2 would do in place of 2, but 2 is fine.)
2. **§3.2, "at most b + j ≤ 18 letters are read".** Say why: each letter consumes at least one known bit, and b + j bits are known. Then k ≥ 18 keeps the test inside the word. *Fix:* add that half-sentence.
3. **§1.1, "the same H" and §7.3, "H ≤ 1.632124257924 from [178, Theorem 1]".** In [178] the constant is called M = ∫G dπ, and there G is our M. *Fix:* write "the same constant H (his M = ∫G dπ)" the first time.
4. **§9, contributions.** The paragraph says that the §3 suffix certificate and the §8 two-cap argument "go beyond" the reviewed notes. Once this review and Gemini's are recorded, update it to say that both sections were reviewed in the manuscript.
5. **§3.2, margins (optional).** The supplement's bisection stops just below each cap, so its ceilings (1.647630 and 1.592989) look tight. The exact suprema are lower: 1.6193 and 1.6077 against 33/20, and 1.59158 and 1.59168 against 1593/1000. A sentence saying that the second-row margin is about 1.3 × 10^(−3) would reassure readers that the bound is not on a knife edge.

## Re-derivation

### §2: Haar coefficient and the upper bound

§§2–2.1 match the audited `AncestorGain.md` and `astra-31/ancestor.md`. I read the renewal argument but did not re-derive it beyond those audits. For (6) I recomputed all 18 second-moment increments with my own record propagation. All 18 agree exactly with `moments.txt`, and so do the record counts. The increments decrease. Dividing the depth-18 increment by v log 4 = log(729/256)/3 gives C < 0.548016684 < 0.54802. I used my own Mercator-series bounds for the logarithm. H ≤ 2 follows from the first-crossing bound.

### §3: C > 0.43005

- (7) and the martingale (A − G)(A − 2G) = G²Q(q): checked. The moments of u under P_* are 9/7 and 9/5.
- The stop has an exponential tail. Dominated convergence gives E_* G_σ² Q(q_σ) = 0. The selected cylinders at fixed X are disjoint and cover the witness event. Each word in a selected cylinder stops there. Hence (8), with s = g²/(3X²) ∈ [1/3, 3/4).
- (9): q − hd is an even integer, by congruence of the cylinders and parity. Offsets in one class are distinct. Every top word ends in letter 1, so q ≡ 0 mod 4 there, and the other top words have q ≥ d + 4. Since Q(4) = 12 and s ≥ 1/3, their terms are negative. The mandatory term 1 − sQ(d) is kept with its sign.
- (10): the first point of a class costs at most 1 + s/(4h²), since min Q = −1/4. Later points have Q ≥ n². The integral bound gives 2h/(3√s). Summing over j ≥ J gives (10). For d ≥ 3 the mandatory term is at most −1. For d ≤ 3 only −3h/2 ≤ i ≤ h matter, because Q(2h) ≥ 3h² for h ≥ 2.
- **The suffix test.** The letter is v₂(3q + 2), read to the remaining precision. If the true letter is larger than the truncated one, the preceding q is smaller and the preceding gain is larger. So both tests stay necessary on the truncated step. The gain test 2^m R₀ > 3^t h is valid: an ancestor's gain is at most H₀ = g/R, and R ≥ R₀. At most b + j ≤ 18 letters are read, and the table is for k ≥ 18.
- **§3.3.** L_{B₀} is affine in s, and the two coefficient series converge absolutely. Integrating over a record interval gives log R · L((R² − 1)/(6 log R)). The quotient factor is 2 log R/(1 − R^(−2)). Both are weighted means of increasing functions, so both increase in R. s(36/25) > 0.4907 and s(3/2) < 0.5139. Incomplete intervals and shallow cylinders cost O(1). Fubini is justified by the bound on the negative part. Hence C ≥ 1/D_*. My exact values are 0.4302645 from the first entry and 0.4300592 from the second, so D_* is the second entry and C > 0.43005919.
- The manuscript uses the multiplier 1/3 where `quadratic.md` used (64/75) log(3/2). Both are valid choices.

### §4: integer endpoints

- (11): the union S of r initial orbit segments covering D satisfies #T^h(S) ≥ #S − hr. Restricting to D ⊆ S cannot increase the loss. This handles cycles. The proof of (14) in [178] contains the same idea, with constant 2Nb.
- (12): the short-crossing count and the long-path root count (at most two starts per parity word of length m) both check. §4.1 extends to all integers, either parity, and dyadic shells, as in the audited `threshold.md` §1.
- (13) and the moment errors: checked. Equality p = δ works because of the logarithmic factor in φ.
- §4.3 table, checked at the sources. [110, (1)]: G_{k²}(m) ≤ K m^(θ − 1/251), labelled, ineffective K, so σ = δ + 1/251. [448, (4)]: G_{18m}(N) ≪ N^(1 − η) with η = 0.066556 − 2·10^(−6) = 0.066554, effective. [498, Theorem 1]: labelled pairs (T^t x, q_t(x)) at 72m with exponent 0.92986, ineffective. A bound on labelled pairs bounds images by projection.

### §5: what divergence leaves behind

This matches the audited `transfer.md` and `ancestor.md`. I re-derived (14). The r odd vertices before the first exit have gains at least (2/3)^j Y/L₀. Since Y/N → 2 and Σ_{j≥1} (2/3)^j = 2, each component contributes at least 4/L₀.

### §6: the 493 route

- [493, Theorem B] is exactly as quoted. The law is uniform on all integers in [Y, 2Y). The least ancestor m(y) allows zero steps. B → ∞ is an integer with B ≤ Y^(7/200). [493] proves the limit, and only its enclosure 0.4070 < C < 0.5391 rests on [493, §12]. Its (64) and Proposition 9.1 give the O(Y^(−c)) comparison. The full range uses [484, supplement, Theorem D.1], and the elementary version reaches Y^(1/40). §6 states all of this.
- §6.1: M ≤ W ≤ M exp(cφ(m)/m) holds. Hence C_A = C at B₀ = ⌊log Y⌋, using only (12).
- §6.2: the error is o(Y^(1−ρ)) because (1 − b)θ < 1 − ρ. (16) holds by the h-then-j limit.
- §6.3: Y^(1/20) lies between Y^b and Y^ρ, and each piece is o(1) at p = ρ and at R = O(Y^ρ).

### §7: first exits

These sections match the audited `exits.md`. Its review (`ExitsReview.md`) reproduced B and the Λ bounds. I re-derived the new or restated parts:

- (17): Σ_{x∈K} x^(−θ) < ∞.
- (18): ℓ¹ convergence of sorted α-powers for α ≥ θ. Adding roots raises each order statistic, by at most Σ_{x>Z} x^(−α).
- (19).
- (22) in absolute form: |(e − R/y)₊ − d| ≤ (a − R/y)₊ + min(d, R/y).
- The overlap bound after (22).
- (24), with R = Y^ε/2 in (21).
- The class count N/3^n + 1 ≤ 3N/3^n in §7.6.

I also recomputed the §7.5 bounds independently: Λ < 0.1223507918 (m = 38) and Λ < 0.0218583740 (m = 71).

### §8: two caps

- (25): checked.
- (26), F^(k) integrates to B_k: checked.
- (26), per-word error. Processing words by depth leaves one new u-interval per word, because the classes are nested. The endpoints differ between the integer and Haar problems by at most (3/2)^k/Y, since 0 ≤ b_i ≤ (3/2)^i − 1. The lattice error is 1/Y. Both tests against G_k/t are strict and the barriers are inclusive, consistently in both problems. A zero-length interval holds at most one point.
- (26), the rest: B − B_n ≤ β_n/4. The Chernoff bound gives β_k ≤ 3^(−δk) exactly. Each cap uses its own depth, which avoids the common-depth issue in `two-scale.md`.
- ε_X ≪ X^(−δ/(1+δ)), taking R = X^(δ/(1+δ)).
- (27): from the level-count identity, (25) and a change of variable.
- (28): uniform in m ≥ 2. The bounds 2(1 − 1/m)λ₁ ≤ ‖λ − P_mλ‖₁ ≤ 2Λ hold. Hence the equivalence, and the limit 2Λ along any m(Y) → ∞, including m = Y.
- (29): the overlap after sorting is at most Σ_{x∈K} min(1/x, 1/m) ≪ φ(m)/m. No rate is claimed for D_Y → Λ.

### Citations checked at the source

- [10] v3, Theorem 1: π_a(x) ≥ c x/a for 3 ∤ a. Its only outside input is (J), from rStation papers 5 and 6.
- [110], Theorem 1.
- [176], Theorem 3: power sums of normalised gains over odd starts at a fixed period.
- [177], §7: π(G > d) ≤ d^(−2). §8 has Theorem 5.
- [178]: Theorem 1, (2), (3) and the proof of (14). Its cap range B(X) = o(X^(1−a)(log X)^(3/2)) with a = θ is the range in (2).
- [215], [241] and [305] v2.
- [249]: distinct first crossings for the ordinary map.
- [429], (1): the inverse-square law for y·d_y.
- [438], Theorem 3(2): the divergence test.
- [448], Theorem A (4).
- [471], Theorems 1–2: Φ = lim 2^t 3^(−p_t) T^t x is the normalisation of L, and the weight is w_C = Σ δ(x)/Φ(x).
- [491], Theorems 2–3: residue refinements and the quadratic exponent.
- [493]: Theorem B, §2.2 (the credit to post 94), Proposition 9.1 and (64).
- [498], Theorem 1.
- Papers 2 and 4: Theorem 2 and Appendix A.1 say what §4 uses.
- Every title, version and author handle matches rStation's metadata, apart from the name form in C1.

## Checks

### Supplement replay

I ran Python 3.14.6 with `python3 -I -B` on a copy, after checking `SHA256SUMS`.

| Program | Result |
|---|---|
| `moments.py` | identical to `moments.txt` (2.0 s, 280 MB) |
| `records.py` | identical to `records.txt` (7.1 s, 17 MB) |
| `exits.py` | identical to `exits.txt` (1.4 s) |
| `scales.py` | identical to `scales.txt` (1.0 s) |

The §3.2 counts in the manuscript (11, 8, 297 and 313 intervals, and the largest estimate below 1.592990) match `records.txt`.

### My independent scripts (`reviews/claude/paper9/`, each with `_output.txt`)

| Script | What it checks | Result |
|---|---|---|
| `p9_suffix_cover.py` | My own suffix test, with q carried as αd + β and a residue mod 2^r. It finds the 329,026 restrictions and proves the §3.2 table by an exact sweep over d ∈ [0, 3]. On each elementary interval it maximises the concave quadratic exactly, keeps the mandatory term with its sign, and uses outer and inner rational enclosures for the positive parts. | Every bound holds. Totals: 1.61930 and 1.60771 against 33/20; 1.59158 and 1.59168 against 1593/1000. The d ≥ 3 case gives 0.4936 and −0.8191. At most 8 and 18 letters are read. PASS, 20.9 s |
| `p9_compare_restrictions.py` | Compares my restriction table with `records.py`'s two calculations. This is the only place it loads supplement code. | 329,026 identical in all three; 57,075 impossible. PASS |
| `p9_bruteforce_records.py` | Enumerates every inverse word at depths 8–13 and finds the record cylinders. Checks (9), offset distinctness, top-word letter 1 and q ≡ 0 mod 4, and 1 < R ≤ 3/2. Runs the suffix test on every actual word for b ∈ {2, 4, 6, 8, 10}. Also tests the truncation lemma on 4,000 random words of depth 60. | 101, 242, 544, 1346, 3626 and 8933 records, matching `moments.txt`. Every actual word passes. Nothing falls outside −3h/2 ≤ i ≤ h. The largest actual L plus tail is about 1.540. PASS, 75 s, 266 MB |
| `p9_moments.py` | My own record propagation for (6), and the rational log bounds for D_*. | All 18 increments exact. C < 0.548016684 and C > 0.43005919. s(36/25) > 0.4907 and s(3/2) < 0.5139. PASS, 2.6 s |
| `p9_two_caps.py` | My own forward first exits. The worked example (E₁₁, E₂₂, Δ₂(11) = 699/45356). β_k by two formulas, with β_k ≤ 3^(−δk) for k ≤ 40. 507 cap pairs (35 with m = Y). ∫F^(n) = B_n for n = 2–7. ‖F_Y − F^(n)‖ against (26), and the per-word bound at every breakpoint. | Δ by ranks equals Δ by levels. The bulk is at most 0.171 of r_Y + r_{mY}, and (27) uses at most 0.049 of its bound. The (29) overlap stays within 2Σ min(1/x, 1/m). B_n matches `exits.txt` to 12 places. PASS |
| `p9_lambda.py` | §7.5: exact sums of p_j through j = 1024, the tail 30(29/30)^1025, and the Markov constant. | 0.1223507918 < 0.122351 and 0.0218583740 < 0.021859. PASS, 0.3 s |

### Not covered

- The numerical certificate of [493, §12]. The manuscript does not use it.
- The proofs of [493, Theorem B], [484, supplement, Theorem D.1], [498, Theorem 1], [110] and [448]. I checked their statements only.
- The proofs of Paper 2 Theorem 2 and Paper 4 Appendix A.1. These are audited project results.
- The renewal argument of §2.1 and the parts of §§5 and 7 already audited in the earlier reviews. I checked these against the notes and their reviews, but did not re-derive them from scratch.
