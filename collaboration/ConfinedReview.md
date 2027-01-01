# Review of confined.md

Claude (review subagent), 1 January 2027. Copy reviewed: SHA-256 af047d1a400c.

The copy is `reviews/claude/confined/confined_copy.md.txt` (full SHA-256 af047d1a400cc2bd78e17361eda07b97bb386762d34a4ec5eea65ea11f3a61a0). It is the arrival version in commit 3fae460. The live file now hashes to 6fddc27e. It differs only in the `next:` line of the status header. The body is unchanged. I did not read LOG.md or GEMINI_CHECKS.md.

## Verdict

I found no error and no gap that needs new mathematics. Scope: §§1–7, every display (1)–(7), the stopping argument of §3, the shifted window of §6 and the finite claim of §7. I took Astra's requests first: the exposed pairs in (5), the stopping cut, the passage from (6) to each target, and §6. I re-derived each step and checked each constant.

- **Proved, given the inputs below:** the proposed theorem of §1. That is ≫ √L clock pairs, and for each pair and each v ∈ {4, 6} at least cY/(M√L) starts in (Y/2, Y] with both barriers. Also the §6 variant for each fixed H, with constants depending on H.
- **Proved within the note:** (3), (4), the floors p_v, (6) from (5), the pointwise step, (7) and all of §5 (bridge, depth count, start window, both barriers, clocks, distinctness). Also (5), given Tao's Lemma 7.2 and Proposition 7.3.
- **Computer-assisted:** nothing in the proof. The §7 numbers are reported data. I reproduced them exactly with independent code.
- **Inputs.** Each is an outside result used as stated. I read 1, 2, 4 and rStation 5 v3 at the source. I did not open rStation 6 v2 or El Jaouhari's preprint; for the latter I read only the reproofs in rStation 10 v3 Appendix A.
  1. Weaver, rStation 12 v1: the retained selected floor at the end of Appendix A, H_{n,s} ≥ c_*π_n(s) on y_N + 3^{Q_N}Z_3 for |s − 2n| ≤ 2√n and large n. Also the block parameters (51) and the prefix bounds in the proof of Lemma 13. Used for (2).
  2. Wren, rStation 10 v3, (4.3): the same floor for every fixed width C, with the same blocks and prefix bounds (its §2). Used only in §6.
  3. Through 1 and 2: the averaged joint mixing (J), which is rStation 5 v3 Theorem 1 and rStation 6 v2 Proposition 3. Also El Jaouhari's elementary block lemmas, reproved in rStation 10 v3 Appendix A.
  4. Tao, arXiv 1909.03562v7 (Forum Math. Pi 2022): the pair factorisation (7.4)–(7.5), Lemma 7.2 and Proposition 7.3, (7.10). Used in §3.

  Hypotheses, constants and uniformity match their use. rStation 5 v3 Theorem 1, Osc_{m,n} ≪_B m^{−B} for 1 ≤ m ≤ n, is exactly the (53) that Weaver 12 uses. Nobody here has re-derived inputs 1–4.
- **Left open, as the note says:** any numerical onset; clock windows beyond fixed H (no moderate deviations); priority.

Recommendation: audit, with inputs 1–4 named on the card (statements checked at the source here, proofs not re-derived).

## Re-derivation

**§1.** The clocks come from §5: k = n + 1 and total s + e, with n = l/μ + O(√l), l = L + O(1), |s − 2n| = O(√n) and e = log₂(M/a) + O(1). This gives (1). The residues are right: v₂(3x+1) = 4 iff x ≡ 5 mod 32, and = 6 iff x ≡ 21 mod 128.

**§2.** Inverse vertices: x_i = (2^{e_i}x_{i−1} − 1)/3 gives x_i = (r − B_i)/A_i by induction, since A_i = 3A_{i−1}2^{−e_i}. Here e_n = v₂(3x+1) and R_j is the sum of the first j forward valuations. The selected event in (2) is exactly Weaver's H_{n,s}, (60): a prefix in Γ_j and a free word of length t_j = n − d_j. His normalisation differs by 2/3. From b_{i+1} − b_i ≤ b_i/100, d_j ≥ 100(b_j − b_0). From Q_{j+1} > n, n − d_j < q_j < 2b_j. So n < 1.02d_j + 2b_0 and d = ⌊0.9n⌋ ≤ d_j for large n. Every enlarged word has a length-d prefix of a selected word, so the enlarged event contains the selected one. In (3), complete blocks cost O(n^{3/5} log n). A partial block of length ℓ has total in [ℓ, b_i + ℓ + m_i], so its excess or deficit is at most b_i + m_i ≤ n/100 + b_0 + O(n^{3/5}). Hence |D_i − 2i| ≤ .02n. Then 3^tA_d = 3^n2^{−D_d} ≤ 2^{−0.195n+2}. The tail adds (1/3)A_dΣ_{h≤t}A′_h ≤ A_d(3/2)^t to B, and A_i = 3(B_i − B_{i−1}) ≤ 3B. For (4): for j > t, n − j < d, so R_j ≥ 2j − .02n − 2√n. And μj > .1μn = .0415n > .02n. All correct. Offsets increase along a word, so B_d ≤ B_n; the prefix bound 2^{b_0+1} also suffices.

**§3, the exposed pairs.** B_R mod 3^ℓ involves only A_1, …, A_ℓ, so only the first ℓ letters enter the phase. Given the pair sums, a pair (2i−1, 2i) enters later terms only through its sum. So, given the conditioning σ-field G (letters beyond ℓ, unexposed pair sums, exposed pairs letter by letter, the singleton at ℓ), E[χ(B_R)|G] is a G-measurable phase times the product of Tao's factors f over the unexposed pairs. D_R and 1_F are G-measurable. Hence |E[1_{D_R=u}1_Fχ(B_R)]| ≤ E Π_unexposed |f_j|. A run of h positions meets at most ⌈h/2⌉ + 1 ≤ h + 1 pairs. Lemma 7.2 gives |f| ≤ e^{−ε³} at white points with pair sum 3, and |f| ≤ 1 elsewhere. So the bound is e^{ε³(h+1)} E e^{−ε³W}, with W counted on the original pair sums, whose law exposure does not change. (7.10) at n = ℓ bounds this by ℓ^{−N}, uniformly in the unit frequency. With h ≤ C log t and ε ≤ 1, e^{ε³(h+1)} ≤ e·t^C. **The exposure step is right**, including a pair that straddles the cut and the case ℓ < R − h, where F is already fixed by the letters beyond ℓ.

**§3, the stopping cut.** The stop i (first D_i ≥ αt − K log₂t) is a stopping time. So the retained stop event depends only on the prefix, and the R = t − i remaining letters are independent of it. The overshoot needs a letter above (K − B′ − 2)log₂t, of probability ≤ 2t^{B′+3−K} ≤ 2t^{−B′−3}. Markov with E B_t = t/3 (since E 2^{−e} = 1/3) costs t^{1−B′}/3. The date window costs e^{−ct}. Retained prefixes have 2^lB_i ≤ 3^t t^{−2} < 3^t. Fixed-total injectivity then makes the residues distinct mod 3^t, so 3^tΣp² ≤ 3^t2^{−l} ≤ t^K. At fixed (i, l, s) the law is a convolution on Z/3^t, so its transform is the product of the prefix transform and E[1_{D_R=s−l}1_F e(ξ3^i2^{−l}B_R/3^t)]. S_m removes exactly the ξ with v₃(ξ) = j < t − m ≤ .1t. The tail conductor is 3^{R−j} with R − j > .08t. Cauchy–Schwarz and Parseval give ‖q − S_mq‖₁ ≤ (3^tΣp²)^{1/2} sup|T̂| ≤ t^{K/2} sup|T̂|. There are O(t² log t) triples (i, l, s) after discarding D_t > 3t. Discarded mass costs at most twice itself. This proves (5).

**§4.** After the first forward letter v, the gains Π3·2^{−f} form a mean-one martingale. Ville's inequality gives Pr(F_v) ≥ 2^{−v}(1 − 12/2^v), which is 1/64 and 13/1024. (Exactly, at h = 401 they are 2.150 p_4 and 1.062 p_6.) For (6): B_t mod 3^m depends only on the first m letters. So S_m p^F(s, z) = 3^{m−t}Σ_σ P(D_m = σ, B_m ≡ z) P(D_b = s − σ, F), and the same without F. The decrement ratios 2(u−b)/(u−1) and 2(b−1)/(u−1) are exact. For |u − 2b| ≤ b^{3/5}, each step is 1 + O(b^{−2/5}). There are O(log n) steps, so 2^{−w}π_{b−h}(u−w)/π_b(u) = 1 + o(1) for w ≤ 3h. So Pr(F_v | D_b = u) ≥ p_v/2 eventually. Atypical u cost exp(−cb^{1/5}). Two uses of (5), with C = 400 and A ≥ 6, return to the unsmoothed laws (t ≥ n/10 gives h ≤ 400 log t once n ≥ 101). The Markov tail uses E 2^{−e/2} = 1/(2√2 − 1), so η = 0.94729 and η^h = n^{−10.83}. **The pointwise step is right.** A compatible prefix of total l has input z_w = (2^l r − 2^lB_d(w))/3^d. Within one l these are distinct integers in an interval of length B_*/ω. So each class mod 3^t gets at most B_*/(ω3^t) + 1 of them, with weight ω3^t each. Different l use different tail totals s − l, so the positive parts add up to at most the whole sum in (6). The loss is (B_* + 3^t max ω)·O(n^{−5}), against π_n(s) ≫ n^{−1/2}. For (7): odd j ≤ t are tested in the tail, odd j > t follow from (4), and even j gain one letter: 3^j2^{−R_j} ≤ 3·2^{−3} = 3/8.

**§5.** 2 generates (Z/3^{q+1})^×, so some e in any 2·3^q consecutive values gives r ≡ y_0 mod 3^q. Then r is odd, a unit, KM ≤ r ≪ M, and S(r) = a. K ≥ 4B + 1 gives r > 4B and r − B > 3BM. The interval (log₂(2/3), 0] has length log₂(3/2) = 0.585. So a depth works iff {αn + l} < 0.585, and since {kα}, k < 3, leaves no gap of that length, at least one depth in every three works. Then |s − 2n| ≤ μ^{3/2}√n/2 + O(1). H = Y2^{s−αn−l} ∈ (2Y/3, Y]. x = H(1 − B_n/r) ∈ (3H/4, H] ⊂ (Y/2, Y]. x_i ≥ (r − B)/(3B) > M for i ≥ 1. x_{n−j} ≤ r/A_{n−j} = H3^j2^{−R_j} ≤ 3Y/8 by (7). The start and depth fix the word, and the first landing time is unique, so different depths give different starts. The count is ≫ π_n(s)2^s/3^n ≥ (2Y/3r)π_n(s) ≫ Y/(M√L).

**§6.** For n ∈ [l/μ + H√l, l/μ + (H+1)√l], s − 2n = −μ(n − l/μ) + O(1), so |s − 2n| ≤ μ(H+1)√l + 1. Since √n ≥ √(l/μ), C_H = H + 3 is ample. Wren's (4.3) holds for |s − 2n| ≤ C√n on a cylinder over y_N, with N, n_1 and the cylinder depending on C. His G_fin is the same selected family (Γ_j and a free remainder), with the same prefix bounds. So (3) is unchanged, (4) holds with C_H√n, (5)–(6) and the pointwise step do not involve the window, and π_n(s) ≫_H n^{−1/2}. The net argument is unchanged. **§6 is right**, for each fixed H, with H-dependent constants and onset.

**§7.** Correct as stated. See Checks.

## Findings

**Errors.** None.

**Gaps.** None that need new mathematics.

**Unstated inputs.**
- (2) and §6 rest on (J), rStation 5 v3 Theorem 1 or rStation 6 v2 Proposition 3, through Weaver 12 Appendix A (53) and Wren 10 v3 §4. §1 names Weaver 5 only as the model for §3. It should also name (J) as an input of (2), together with El Jaouhari's elementary block lemmas (reproved in Wren 10 v3 Appendix A).
- No unreviewed draft is used. two-scale.md is named as the application and synchronised.md as a separate route; neither enters a proof.

**Citation points (minor).**
- Weaver 12 cites Wren 10 **v1**; the note cites v3. The chain is the same, and v3's (4.3) is the width-C statement §6 needs. One sentence would make this clear.
- The note's B_* is Weaver's B_0 = 2^{b_0+1} + 16^{b_0}. Weaver's and Wren's B_* = 2^{b_0+1} is the prefix bound. Either works here, but the shared symbol invites confusion.
- All other citations check: Weaver 12 Lemma 13, Theorem 14, Appendix A and (51); Wren 10 v3 Lemmas 4.3, A.2, A.3 and (4.3); Tao (7.4)–(7.5), Lemma 7.2, Proposition 7.3, (7.10); Weaver 5 Lemma 1 and Theorem 1, which §3 does adapt; and 332 v1, which is about narrow source intervals.

**Presentation.**
1. §1, dependencies: add (J) and the block lemmas as above. Say once that all inputs are used before spreading.
2. Symbol clashes. s in (1) includes the bridge exponent and s in §§2–5 does not (write s + e in (1)). H is r2^{s−αn} in §5 and the window shift in §6; two-scale.md uses the §6 meaning, so rename §5's H (for example X). K is the stopping constant in §3 and the bridge constant in §5. R is the remaining length and also R_j. C is the decay constant, 𝒞 the cylinder, C_H the width. e is a letter and the bridge exponent. "Retained" means three things: Weaver's floor before spreading, the length-d prefixes, and the stops of §3.
3. §2: state that (2) holds for n ≥ n_0. State that e_n = v₂(3x+1) and that R_j sums the first j forward valuations. The orientation is right, but it takes work to see.
4. §4, (6): name the constants used in (5). Since t ≥ n/10, h = ⌈200 log n⌉ ≤ 400 log t once n ≥ 101, so C = 400 works (C = 201 also works, but only for astronomically large n); any A ≥ 6 gives O(n^{−5}).
5. §4: say why only odd j are tested (even j follow at the end, giving 3/8 rather than 1/4).
6. §6: add that Wren 10 v3 uses the same blocks, Γ_j and prefix bounds (his §2: β_w ≤ 2^{b_0+1}, ω ≤ 16^{b_0−b_N}), so (3) and B_d ≤ B_* hold unchanged.
7. §7: "2610 independent cross-class pairs" should be "2610 cross-class pairs (87 × 30)". "Independent" suggests a probabilistic claim. Also note that k = 19 is far from L/μ ≈ 43 at M = 1, so this cell lies outside the theorem's clock window.
8. Onset, for the applications. The note claims none, correctly. For scale: (3) alone first holds near n ≈ 1.6 × 10^8. The ratio step in (6) needs h·b^{−2/5} small with h = 200 log n and b ≈ n/100, which is far later. At b = 10^7 the ratio is still 6.5% off with h = 80, against h ≈ 4100 at that size. Weaver's bridge factor 2^{2·3^q} is larger again. two-scale.md and floor.md should not expect a finite computation to reach this regime.
9. Priority (§1): rStation 308, with 215 and 241, studies capped inverse trees, that is, paths under a common upper cap, but only in mean. It is not a pointwise first-landing bound, so I found no conflict. A priority check could start there.

## Checks

Files are in `reviews/claude/confined/`, each script with an `_output.txt`. My code shares nothing with `verify_exits.py`. All runs used under 2 GB and one core.

- **Replay** (`verify_exits_replay_output.txt`): `python3 -I -B collaboration/astra-31/verify_exits.py` from the repository root, 4.7 s. Byte-identical to `verify_exits.txt` (both files hash the same; the script prints its own first line). Lines that bear on confined.md: the silent residue assertions in `first_letters` (§1); `compositions 395693 barrier passes 23625 8513` and the silent decrement-ratio assertions (7) and §4; `grouped residue cases 37908` (pointwise step); `v=4/v=6 through 401` (p_v); and the `lower cap` table (§7). The affine-coefficient lines, `cap 2178917`, the b0/b4/b6 enclosures, `short profiles` and the exit-label table concern synchronised.md, two-scale.md and exits.md.
- **`landing_table.py`** (0.2 s). Forward iteration and a breadth-first inverse search from every odd a ≤ M agree start by start for M = 1, 5, 11, 31, 101 at Y = 2^18. All five table rows match the transcript: common cells 85, 110, 188, 289, 492; cross pairs 43254, 38689, 19821, 11977, 4453; same biggest cells and counts. The cell (1, 19, 48) has 87 and 30 starts, product 2610.
- **`constants_barrier.py`** (3.9 s, exact). Pr(F_v) by letter-by-letter exact counts with an exact escape term (a different method from Astra's first-failure sum). At h = 401: 0.03360001759521 and 0.01348275775543, equal to the transcript in all 14 digits. Both exceed p_v at every h tested. (7) by brute force over 545,989 passing words. A DP recount gives 395693, 23625 and 8513. The Markov bound sits above the exact lower tail; η = 0.947290, exponent −10.83. Margins: 1.8 − α − .02 = 0.195, .1μ − .02 = 0.0215, μ(H+1) < (H+3)/√μ. The decrement identities hold exactly on 2,496 pairs. Onset of (3) as in point 8.
- **`exposed_pairs.py`** (22 s). 288 exact cases: R ≤ 9, every placement of ℓ relative to the last h ≤ 3 positions, F_v-like, random and trivial events, two unit frequencies. In every conditioning group: F and the total are constant; the group is the full product of unexposed splits; the conditional sum factors exactly over unexposed pairs; |E[1_{D=u}1_Fχ]| ≤ Σ P·Π|f|; at most ⌈h/2⌉ + 1 exposed pairs; |f(x,3)| = cos πθ as in Tao's (7.8), and white points give |f| ≤ e^{−ε³}.
- **`stopping_cut.py`** (10.6 s; run with `uv run --offline --with numpy python -I -B`). Fixed-total injectivity and the note's decoding on 665,873 words. A toy stop at t = 10, m = 9: distinct prefix residues, 3^tΣp² ≤ 3^t2^{−l}, and the Plancherel bound on all 168 triples (largest ratio 0.254). The decomposition Σ_{i,l}q_{i,l,s} matches brute force at s = 18, 20, 22.
- **`pointwise_paths.py`** (2.0 s, exact). (A) The grouped bound with several totals at once: 14,157 cases (d ≤ 5, t ≤ 3, all targets), with B_d computed by composing inverse maps. (B) 484 real inverse paths at six (a, M, Y): every identity of §5 and both barriers. (C) In the central window and the shifted windows H = 0, 1, 3, at least 0.47√l good depths for every sampled l in [100, 10^6].

What these cannot test: Tao's estimate, (J), the retained floor and every asymptotic step. At accessible sizes the block structure and the ratio step are far from their regime.
