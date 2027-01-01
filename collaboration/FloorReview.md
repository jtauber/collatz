# Review of astra-31/floor.md

Claude (review subagent), second review, 1 January 2027. Copy reviewed: SHA-256 c5f9e7aeb38a (body without the status header; full body hash c5f9e7aeb38a1a3b5ccfa8df6882a9c652a9ae841e8b31bfae2b395025b9b5ae).

## Verdict

I found no error. I re-derived §§1–10 and every numbered display (1)–(16) line by line. I did this blind: I did not read LOG.md, GEMINI_CHECKS.md or the note's `reviews:` line before reaching this verdict.

The copy is `reviews/claude/floor/floor_copy.md.txt`. Whole file SHA-256 d6dbe4ff6028f5b775d1284fd507e83be533e682886a925034928cb6de2f86e9. I rehashed the live file when I finished. Neither the file nor the body had changed.

- **Proved outright (elementary):** the cap-dependent bound (1); the support identity and the lower bound (3); the zero test (7) and the boundedness equivalence in §5; both halves of (9) and the §7 obstruction; the early-peak count (12); the bounded-product lemma in §5; the branch 2^20 b ≤ Y < 2^20 m of the lower bound in (13).
- **Computer-assisted step:** the four residue covers in §4. I confirmed them with independent code.
- **Proved given 498 v1, Theorems 2 and 3:** (2), (5), the upper bound in (13), (15), and the direction "bounded ⟹ C_Y(1) → 0" in §9.
- **Proved given Weaver 12 v1, Theorem 14:** (8), (10), (11), the lower bound in (13) when Y ≥ 2^20 m, and the direction "liminf C_Y(1) = 0 ⟹ bounded" in §9. Theorem 14 is itself proved at its source only "under the written inputs of Lemma 13". See Finding 1.
- **Proved given Theorem 14 and two-scale (3), (5):** (14). two-scale.md is still in review. See Finding 2.
- **Explicitly hypothetical:** (16), under the bounded test limit of synchronised §§8–9 (an unreviewed draft). The (1 + log R)^(−1/2) improvement in §6, under confined.md (an unreviewed draft). Nothing else uses either draft.
- **Left open:** the gap between b^(−2−ε) and b^(−0.14028) in (13); any value of K, K_0, D_0, P or κ; a vanishing subsequence for the unrestricted C_Y(1) or q_Y. The note says all of this in §11.

Recommendation: **audit as conditional on named inputs.** The inputs are 498 v1 Theorems 2–3 and Weaver 12 v1 Theorem 14, with its Lemma 13 inputs named. (14) should wait for, or name, the audit of two-scale.md. (16) stays hypothetical. The elementary results above can be audited outright.

## Outside inputs, checked at the source

I downloaded both sources from rStation without authentication. Their SHA-256 prefixes match the note's §11: 498 v1 is c73c4cab0cee0b06 and 12 v1 is 7f6bc94e4e24e714. Both papers are accepted. Each has only version 1. The note's link to paper 12 carries no version, so v1 is the latest.

**498 v1, Theorem 2.** The source says: for every interval of 2^m consecutive integers and every D ≥ 0, #{x : S_j(x) ≥ −D, 0 ≤ j ≤ 4m} ≪ 2^(am+cD), with a = 0.929859. "In particular at most O(N^a) starts in any length-N interval satisfy T^j x ≥ x/2 for every 0 ≤ j ≤ 4m", where m = ⌈log_2 N⌉. §2 uses exactly the in-particular form on D_j, with N = 2^j and m = j. Its hypothesis T^i z ≥ H > z/2 for i ≤ 4j holds because every vertex through the exit is at least H. The set is independent of the exit, as the note says. The constants are absolute and ineffective. The proof uses the Subspace Theorem and the fourth-moment computation of rStation 486. It does not use the transport input.

**498 v1, Theorem 3.** The source says: for M ≥ j ≥ 1, A ⊂ I_j and x uniform in I_M, Pr{τ_j > 1000M or (τ_j < ∞, T^{τ_j}x ∈ A)} ≪ L_C(j)(2^(−0.0701408 j) + |A|2^(−j)). Here τ_j is the first time below 2^(j+1), counting time zero. The note's version matches. It drops the deadline event, which only weakens it. It writes L_C(j) = H^(o(1)), which is right since L_C(j) = 2^(o(j)). It applies the theorem to a deterministic set B ⊂ D_j and to full octaves that dominate I_v(Y). The proof imports transport estimates from Avitia (rStation 448, §§8.3 and 9.1), and these rest on Wren (rStation 269). Status: both are theorems stated without conditions and proved in an accepted paper, resting on cited rStation results. I did not rebuild them.

**Weaver 12 v1, Theorem 14, (40)–(41).** The source says: "Under the written inputs of Lemma 13" there are absolute c > 0 and C ≥ 4 such that, for every positive odd unit a ≤ M and every X ≥ CM, #{n ∈ (X/4, X] odd : Pass_M(n) = a} ≥ cX/M. Every earlier odd state exceeds M. The sources can be chosen with J = log(X/M)/log(4/3) + O(√log(X/M) + 1) odd steps, and a matching shortcut count D. The note's §6 and §8 use precisely this. They use X = BM with B ≥ C, or X ≥ m^P ≥ Cm, and a = M = m in §8. They need the count and the clock window at the same time. The source's proof gives that, because the sources it counts are the ones it constructs. Status: the theorem is **conditional at its source**. Lemma 13's inputs are El Jaouhari's selected-block estimates (a Zenodo preprint), the averaged joint mixing theorem (rStation 5 v3, Theorem 1, and rStation 6 v2, Proposition 3) and Wren's fixed-total construction (rStation 10 v1). Paper 12's own Appendix A supplies the assembly. The rStation referee calls the deduction "sound under the explicitly identified published inputs".

## Re-derivation

**§1.** The classes are 5 mod 32 and 21 mod 128. Every even shortcut vertex exceeds the next odd vertex, so m is also the shortcut minimum through the exit. C_Y(A) is the probability of the same exit with both minima at least A, so J_Y(A) ≤ C_Y(A).

**§2.** Let z be the first vertex below 2H. It lies in D_j, and every later vertex through the exit is at least H. If at least 4j steps remain, z is in the Theorem 2 set, of size O(H^a). Otherwise (4) gives z ≤ y2^t3^(−q) ≤ z·exp(t/(3H)). Here 4j/(3·2^j) ≤ 2/3, and 2H(e^x − 1) ≤ 2t for x = t/(3H) ≤ 2/3. So there are at most two values of q, at most 2t + 1 values of z for each, and O(j²) sites per exit in total. Theorem 3 with |B| = O(H^a + j²|E|) gives H^(o(1))(H^(−g) + H^(a−1) + j²|E|/H). Since 1 − a = 0.070141 > g = 0.0701408, the middle term is absorbed. The minimum's octave has H > A/2, and summing over these octaves gives (5). The excess argument is right: E = {p > h} has fewer than 1/h points, so ‖(p − h)_+‖_2 ≤ ‖(p − h)_+‖_1 ≤ b, and ‖min(p, h)‖_2² ≤ h. So ‖p‖_2 ≤ b + √h ≪ A^(−g+ε), and Cauchy–Schwarz gives (2). σ = 0.07014 < g, so 0.14028 is admissible. The Hölder remark holds.

**§3.** If A < 2(M + 1)² then (1) is trivial. Otherwise every relevant octave has 2^h ≥ B. A halving cannot skip an octave. Entrances occur by time Σ h ≤ (M + 1)². A failing site has T^h z ≥ 2^h > z/2 with correction at most e^(1/3), so q ≥ h/α − O(1). Counting parity words gives O(2^((1−δ)h)) failing sites. From x to a first entrance z at time i ≤ B ≤ 2^h there are O(1) values of q and O(1 + i2^(M−h)) starts per q. So each site has mass O(B²2^(−h)). Failures cost O(B²A^(−δ)). At the minimum's octave, a non-failure leaves fewer than j steps, so the §2 count applies. This gives the display before (1), and the excess argument gives (1).

**§4.** s_4 is the largest s with 2^s z/81 ≤ Y, so H > Y/2. The switch multiplies H by 4/3 and lands in [3Y/5, Y]. 2^s > 81·2^18 forces s ≥ 25, and s ≥ 27 at depth five. I confirmed formula (6). 2^s z mod 3^k is a unit, so the cover supplies u. Induction shows that 3^(k−i) divides 2^(s−u_i)z − c^(i), so every backward vertex is an integer. Each is odd, because the numerator 2^e w − 1 is odd, and so each valuation is exact. The largest u_(k−1) is at most 2k + 13, so the last valuation is at least 25 − 21 = 27 − 23 = 4. Then c/2^s ≤ (1/16)Σ(3/2)^i, which is 65/128 or 211/256. So x > H(1 − 1/z) ≥ (3Y/5)(10/11) > Y/2. Intermediate vertices satisfy x_i ≤ 3^i x/2^(u_i) + (3/2)^i − 1 ≤ 3Y/8 + 5 < Y, since u_i − u_l ≥ i − l and 8·3^i ≤ 3·2^(u_i). In reverse, x_(k−1) ≥ (16z − 1)/3 and w′ + 1 ≥ (2/3)(w + 1). Three more steps still give (128z + 16)/81 > z + 1. The clocks (k, s) depend only on z and Y, so both classes share them.

**§5.** A minimum in the band is below both starts, since they exceed 2^19 A. It is an odd successor and hence a unit. Conversely, for m ∈ 𝓜 the §4 paths join m's exiting trajectory. A repeat before the exit would make the orbit periodic, and then the exit value would already have occurred below Y. So the join is a valid path. The last crossing gives A ≤ a ≤ (3w + 1)/2 ≤ (3A − 2)/2 < Y, so a is not the exit. The minimum from a lies in 𝓜_Y(A), which gives (7) and the equivalence. In the tree, 2 has order 6 mod 9, so each unit has exactly two exponents e ∈ [2, 7] with 2^e w ≡ 4 or 7 mod 9. The two parents are odd units in (w, 128w/3). Depth d gives 2^d distinct vertices below Y/2^19. Sources are distinct because the vertex d steps before the first visit to m fixes them. The bounded-product lemma is complete as written. It drops the last j positions, uses injectivity of T^j, bounds 2^(H_2(0.6)j) heavy words and counts 2·3^(0.6j) + (3/2)^j light images, and all three are summable over 2^j. So s takes O(1) values for each k. Cauchy–Schwarz gives ≫ 4^d pairs, and 2^d ≫ (Y/m)^β ≫ R^β. This gives (3).

**§6.** (41) gives k ≤ 2.41 log_2 B + O(√log B) ≤ 3 log_2 B. So arcs stay below (5BM + 1)B^1.755 ≤ MB^4 ≤ U. The map n ↦ 4n + 1 keeps S(n), the odd count and the first landing, and makes n a unit above X. (It adds 2 to the valuation; see P5.) Sources from different targets are disjoint, and each new layer lies above every old target. D ↦ D/(5B) with log decreasing by a factor 4/5, so there are O(1 + log(1 + log R)) steps. The loss (c/5) per step gives (1 + log R)^(−K_0). Each sample has at most two targets, at its fourth and fifth odd iterates, so the conflict graph has degree at most two and greedy keeps a third. The clock windows sum to O(√log R). This gives (8).

**§7.** Upper bound: a non-drop through h ≈ log_2 A costs O(A^(1−δ)). An earlier exit needs G_t ≫ R, and the maximal inequality gives O(A/R). Lower bound: the tilted law has total mass 1 and mean 4/3. The drift α − 4/3 > 0, and the law-of-large-numbers limit of log_2 G_k / log_2 A is ρ = 3α/4 − 1. Tilting back divides by G_k < 3R/2. A word fixes a class mod 2^(s+1) ≤ A/12, and that class has at least 6 elements in the band, at least 4 of them prime to 3. The crossing words are prefix-free. The actual values exceed mG_i ≥ m, and at step k they exceed AR = Y. The obstruction formula holds for i ≤ h.

**§8, (12).** (12) counts odd n ∈ (X/4, X] that land at or below m within the budgets and visit an odd vertex above Y before landing. It does not condition on any landing. I checked each case.
- First window: binomial tails give O(X^(1−c)) exceptions. Otherwise the exponents are at least 0.7846 and at most 0.8004. The maximal inequality bounds exits by time h by O(X²/Y), with no logarithm.
- Exit before descent: the minimum's octave has X^(0.01)/2 ≤ H ≤ X^(0.82). Each entrance site costs O(ℓ²/H), which is the §3 count with 10ℓ ≤ H. There are O(H^(1−δ)) failing sites and O(H²/Y) quick exits. The dyadic sum saves X^(−0.01δ) and X^(−0.18).
- Exit after descent: j = ⌊0.72ℓ⌋ is entered after time h and before the descent. The next ⌊0.70ℓ⌋ steps stay above X^(0.02)/2. Exceptional entrances cost ℓ²2^(−0.0203ℓ). Otherwise there are at least 0.49ℓ + 0.28ℓ + 0.99ℓ/(α − 1) − O(1) ≈ 2.4624ℓ odd steps before the landing, which exceeds 2.42ℓ.

The shortcut budget follows, since s ≤ ℓ + 2.42αℓ + O(1) ≈ 4.84ℓ by the bounded product. So (12) holds. Its use is sound. The Weaver sources landing at m within the budget form a subset of the set counted by (12), and the ratio to cX/m is O(1/D + m^(1−κP)). The layer sits in (X/4, 5X] with 5X ≤ U once Dm ≥ 5·2^19. U/(5X) ≍ m, so §6 adds a factor ≍ m(1 + log m)^(−K_0). The centres telescope to log(Y/m)/log(4/3), with error O(√L), which is (11). When X < m^P, log R ≪_P log m. Taking the better of the two bounds gives W^(2K_0).

**§9.** Every odd vertex on an exiting path is itself an exiting start, so it is at least b. So C_Y(1) = C_Y(b), and (2) gives the upper bound. The odd peaks of 1, 3, 5, 7, 9 are 1, 5, 5, 17, 17, so b ≥ 11. S(b) ≤ (3b + 1)/2 < 2b. So Y ≥ 2^20 b gives Y > 2^19 m, which is enough for §4. The small-cap branch has Y < 2^20 m < 2^21 b, so Y^(−2) ≫ b^(−2). Both cap ranges are right. The equivalence with liminf C_Y(1) = 0 follows as stated.

**§10.** m_y ≤ S(x_y) ≤ 2x_y ≤ 2Y^(1/40), so R ≥ 2^20. (10) per minimum, (11) and the ascent bound give a total odd count of at least (1/(2 − α) + 1/(α − 1))(39/40)log_2 Y − O(√log Y). That is 4.0160 log_2 Y, which exceeds 4 log_2 Y. Q_Y^* uses the same classes and denominators (synchronised §1, as a definition only). Cauchy–Schwarz uses #(K ∩ [1, Z]) ≪ Z^(1−δ), (5) of two-scale and the root tail. The choice of Z gives exponent δ/(1 + δ + ε). For (15): c/h_y ≤ e_Y(y) ≤ 1/h_y, and every path to y has minimum at least h_y. So the sum is at most C_Y(c/u) ≪ u^(2σ). For (16), the dyadic tail is O(u^(2σ−ν)), uniformly in Y. It is conditional, as the note says.

## Findings

No errors. Ranked by weight:

1. **Input status (Weaver 12 Theorem 14), moderate; §1, §6, §9, abstract paragraph.** Theorem 14 holds at its source only under the written inputs of Lemma 13 (El Jaouhari; rStation 5 v3 and 6 v2; rStation 10 v1). The note's phrase "including its own hypotheses" points at this. But "uses only Weaver 12 Theorem 14 and the elementary arguments here" (§9) can be read as unconditional. Fix: add one sentence in §1 or §6 naming the Lemma 13 inputs. Say that (8), (10), (11), the lower half of (13) and (14) inherit them. Pin the link to `/papers/12/v1`.
2. **Unaudited input for (14), moderate to minor; §10.** (14) uses two-scale (3) and (5), and two-scale.md is in review. The statements used match the current two-scale.md (SHA-256 804489a9…). Fix: say that (14) is conditional on two-scale §§2–3 until that note is audited. Nothing else in the note depends on two-scale.
3. **Pointer to an unreviewed draft, minor; §5.** "See synchronised §3" points to a draft for the bounded-product lemma. The inline proof is complete, so nothing relies on the draft. Fix: state the lemma as the note's own, with its constant, and drop the pointer or mark it as a parallel. Do not replace it with 498 Theorem 1 (2). That would make the lower bounds depend on 498.
4. **Joint use of (40) and (41), minor; §6, §8.** (40) counts all sources, while (41) says the sources "can be chosen" in the window. The note needs at least cX/M sources that are in the window. The source's proof supports this. Fix: say so in one clause.

Presentation:

- P1 (§8, (10)): §10 applies (10) "to the individual minimum". State a per-m form, (10′), in §8. For each m ∈ 𝓜_Y(A), the same-label mass with minimum m is ≫ m^(−2)W^(−K)L^(−1/2).
- P2 (§8, (12)): display the counted set explicitly. Say that κ is tiny: the first-window exceptions give about 7×10^(−5), and case two gives 0.01δ ≈ 5×10^(−4). This is harmless.
- P3 (§2): say why |B|/H ≤ H^(−g) for the Theorem 2 part: 1 − a = 0.070141 > g = 0.0701408. The margin is 2×10^(−7).
- P4 (§4): the v = 6 covers are tight. The least top of range that gives a full cover is exactly 2k + 13 for v = 6, and 2k + 11 for v = 4. The last valuation bound ≥ 4 then has no slack. It is worth a sentence.
- P5 (§6): n ↦ 4n + 1 raises the total valuation by 2. This does no harm, since s is only fixed afterwards by the bounded product, but the text says only that the odd successor and odd count are kept.
- P6 (§9): give the odd peaks 1, 5, 5, 17, 17 behind "b ≥ 11 by direct iteration".
- P7 (§10): name #(K ∩ [1, Z]) ≪ Z^(1−δ) as the source of Z^((1−δ+ε)/2).
- P8 (§11, floor.txt): the transcript does not record its command. Add a first line with `python3 -I -B collaboration/astra-31/floor.py`.
- P9 (§1, (3)): the support identity needs a large R. At Y = 2^22 I found 𝓜_Y(A) nonempty but J_Y(A) = 0 for R = 2^2 to 2^8. A remark would stop readers applying it at small ratios.

## Checks

Files are in `collaboration/reviews/claude/floor/`, each script with an `_output.txt`. My code shares nothing with `floor.py`. I read floor.py only after writing my scripts. All runs used at most 45 MB and 13 s.

- **Replay** (`floor_replay_output.txt`): `python3 -I -B collaboration/astra-31/floor.py` from the repository root, 0.97 s. Byte-identical to `floor.txt` (SHA-256 7a65cad9…).
- **`cover_check.py`** (exact, 0.03 s): the §4 enumeration from scratch. It gives 54/54, 54/54, 162/162 and 162/162 unit residues, with maxima 19, 21, 21 and 23 of the least last time. These match the table. It also computes the least sufficient top of range (19, 21, 21, 23), s ≥ 25/27, the last valuation ≥ 4, c/2^s ≤ 65/128 and 211/256, the switch interval, the intermediate bound and the reverse bound.
- **`padding_paths.py`** (exact forward iteration, 12.8 s):
  - §4: 35,395 paths checked for every odd unit z < 3000. The caps include Y = 2^19 z, and every matching u is used, not only the least. Another 68,556 paths at caps around the depth switch, and 3,936 at random z < 2^64. No failures: each path lands in the right class and interval, with the same (k, s) in both classes, and odd vertices in (z, Y].
  - §5 amplification with padding at d = 0, 2, 5, using minima with long climbs that differ from the note's examples: all sources distinct, identical clock histograms, same exit and minimum, 1, 16 and 1,024 pairs.
  - §5 last crossing by brute force: 371,508 exiting starts b < A for 11 ≤ A < 1500 and six caps. No failures.
  - The §7 obstruction formula, the odd peaks of 1–9, and the §9 chain with m = (3b + 1)/2 attained. In both cap ranges the §4 pair shares the full label in the small-cap branch.
- **`constants_check.py`** (50-digit decimal, 0.16 s): 32 checks, all pass. δ = 0.0500444728…, β = 0.1846709279…, ρ = 0.1887218755…, 2g = 0.1402816, 1 − a ≥ g, 1/log_2(4/3) = 2.40942 < 2.42, the §8 exponents 0.78456 and 0.80041, the sum 2.46242 > 2.46, 1 − H_2(0.4) = 0.02905, H_2(0.6) < 1, 3^0.6 < 2, the §10 constant 4.01596 > 4, and the tilted law's mass and mean.
- **`small_cases.py`** (10.3 s; finite illustrations only):
  - §3 failing sites divided by 2^((1−δ)h) fall from 0.21 to 0.08 for h = 8–22.
  - The most sites per exit in §2 is 22 at j = 18, against (1 + j)² = 361.
  - The largest bounded-product sum for starts below 2×10^5 is 0.741. The inline argument's explicit bound is 38.7.
  - N_Y(A)R/A is 0.05–0.13 at A = 2^18 for R = 2 to 2^12.
  - The (12) count divided by X²/Y at X = 2^20 falls from 0.087 to 0.
  - At Y = 2^22, J ≤ C holds, and the realised minima lie in 𝓜_Y(A) at every A. The reverse inclusion fails at small R (P9).

## Not covered

- I did not rebuild the proofs of 498 Theorems 2–3, of Weaver 12 Theorem 14, or of the Lemma 13 inputs (El Jaouhari, rStation 5, 6, 10, 448, 269, 486). I checked only the statements and their hypotheses against the v1 texts.
- I did not review the proofs of two-scale (3) and (5). I checked only that the statements used match. I did not review synchronised §§8–9 or confined.md. The note does not rely on them outside (16) and the optional §6 remark.
- The constants K_0, K, D_0, P and κ are ineffective, so no finite cap can test (10), (12) or (13). My small-case runs only illustrate the inequalities.
- I checked floor.py only by replay. I did not audit its individual assertions.

## Correction (Claude, 00:08 UTC on 1 January)

Finding 1 is too strong. Weaver 12 v1 Theorem 14 holds "under the written inputs of Lemma 13". Those inputs are all accepted rStation results:
- Weaver's Appendix A proves Lemma 13 from the averaged joint mixing theorem alone. That theorem is rStation 5 v3 Theorem 1, or 6 v2 Proposition 3.
- El Jaouhari's elementary block lemmas are reproved in rStation 10 v3 Appendix A.

This is the same footing on which confined.md was audited. So floor.md is **audited**, not conditional. The fix in Finding 1 stays as a presentation point: name these inputs once and pin /papers/12/v1. (16) is explicitly hypothetical in the note, and the optional §6 improvement uses confined.md, which is now audited.
