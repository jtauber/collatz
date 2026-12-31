# Review of first-drop/onebit/all_links.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 3008af5dfcaa4299.

Full hash 3008af5dfcaa42998067cd11fb63dd003f6fa8569347d3510e09fc75594e7a0e. The copy is `reviews/claude/all-links/all_links_copy.md.txt`. The live file still had this hash when I finished. Context read: `onebit.md` (07eb4e59e8241b61), `controls.md` (f7cb4e8b1dd2d5dc) and `linked.md` (c49f425f30e98ad8). This is the second review. I read Gemini's first review only after writing everything above "Comparison with Gemini".

## Verdict

**No errors found.** The claim holds as stated, for the stated relaxation. But it rests on two estimates cited from `linked.md`, which is unaudited (G1). There is also a minor non-vacuity dependency (G2), and I list ten presentation points. I recommend marking the note **audited, conditional on linked.md §1 (type masses comparable to N) and §2 (3) (tail bound)**. The condition can go once those estimates pass review.

**Scope.** I re-derived §§1–6 line by line, spending most time on the 2^{k−1} interval (§§2–3), the packets (§4), and the crossing and tuning (§§5–6). I used Paper 5 Theorem 3, Paper 7 §5 and controls.md §2 as stated. I did not check onebit §3.1, which the note uses only for non-vacuity.

**What it proves.** The relaxation keeps every word's true input residue mod B and the lift law. Each family (fixed first k−1 ones) gets one common shift mod 8. Fix an odd width w. At every sufficiently late tie with at least one even population, some such assignment gives D_0D_1 ≥ 0 at every endpoint. The fraction of changed histories tends to zero along the ties. The assignment depends on w only through w ≡ ±1 or ±3 (mod 8). Every last-one link is kept, so onebit (1) holds exactly. If both populations are odd, every assignment has a strict win.

**What it reports from computation.** Only finite algebra: table (1), the tail words, template signs and literal link checks through date 18. I re-derived all of it independently.

**What it leaves open.** The question for actual trajectories, and whether the first forecast parity can be kept together with all links. "Sufficiently late" is ineffective, since Theorem 3 has no rate. Section 3 alone needs n ≥ 3,051.

## Re-derivation

**Families (§§1–2).** At a tie c_{n−1} = k−1. So a family with any positive member has a positive root P10^t1, and all t+1 members are positive. From X = −Σ2^{i_a}3^{−a}, moving the last one back r places adds δ_r to the zero-state lift mod Q. Its 2-adic valuation is n−1−r ≥ k−1. So the δ_r are distinct mod B, and members agree mod 2^{k−1}. Hence 2^{k−1} consecutive sites meet a family at most once. A common shift keeps each member's state equal to its root's state δ_r earlier. So H_r(x) = J_r(x−δ_r), and onebit (1) holds exactly.

**Vectors.** A departure with index i changes its bit by Δ_i. The same word departs b_*B later with index i+b_*. Table (1), its partial sums, the unit differences and the single (1,1) are correct for all four (g, w). An outward partial sum (u, v) moves the two target scores by (−2u, 2v) on the right arm and by (2u, −2v) on the left.

**Pairs (§3).** Matching length and weight in Paper 7 gives p = 8u−5m−74 and q = 12m−19u+75. With m = n−5 and u = k−2 these grow with slopes 0.047 and 0.012. The ratio at length m is (3^k/2^n)·32/9 > 64/9, as Paper 7's backward check needs. The count exponent is 160+11p+q = 69u−43m−579. Lifting fixes the lower output mod 32. Output 4 gives 00101 (a root, t = 1) and 13 gives 10010 (member r = 1, t = 3). Suffix ratios are below 2 < 3^k/2^n. All bases agree mod 2^102, so the pairs are disjoint. The pigeonhole count is right.

**Long families (§4).** I read the sublists as the common refinement over all t+1 displacements. Only then does each root get one index, and the count is still O(t+1). On a sublist at most one displacement hits the arms. At a fixed endpoint, member r of root h has window indices i_h+j+a, and j changes at most once along a sublist. So complete packets cancel and each (t, sublist, r) leaves O(1), giving O(n^3) in all. Each sublist feeds one bit and one arm. So any interleaving of packets in order (1), with (1,1) remainders, keeps outward partial sums nonnegative.

**Profile (§5).** For t ≤ R, δ_r is a multiple of M, and δ_r/M mod d has valuation R−r. So each family has one time s, and its members lie in distinct columns. A type, column, s-interval and index together select the X in one arc of length |I|Q/(8d). The suffix 10^t1 only translates X, so Theorem 3 applies uniformly in the origin. The Fourier coefficients Δ̂(f) = v̂(f)(ω^{wf}−1) vanish only at f = 0, so the derivative map is invertible on zero-sum vectors. A member r sits σ_r = δ_r/M rows after its root, with the root's index. This gives F_0 = S_1F_1 + S_2X_2. The template has zero column sums and satisfies U_l(1) = U_{l+1}(0). It changes sign only at l = 0 (down) and l = b_*d (up), both at s = 1/2, and every other margin is at least ε/d. The joins change slopes by O_R(ε²). The boundary argument is that of controls.md §2.

**Tuning and arms (§6).** Swap the indices of two type-1 roots in one column, at s_A < s_B. Only endpoints with s in (s_A, s_B] change. The two targets change by Δ_{i_B}−Δ_{i_A} and Δ_{i_B+b_*}−Δ_{i_A+b_*}. So the unit differences give ±2 on either target alone. Corrections are even, since D_b ≡ P_b (mod 2). In the arms every change is weakly directed. The §3 pairs are short and lie in column 0 inside the central interval. So they are forced to (1,1) and give margin ≥ 2n^4−1, beating the O(n^3) long-family change. The diagonal over R, then ε, then n is sound.

## Checks

**Rerun.** `python3 -B all_links.py` gives output byte-identical to all_links.txt (`rerun_output.txt`). Its link counts 1, 18, 88 and 1,691 equal P_{n−1,k}, as they should.

**My scripts** (`reviews/claude/all-links/`, each with `_output.txt`; no code shared with all_links.py):

1. `algebra_check.py`, 215,690 exact checks. It derives ℓ from T and checks table (1), the orders and both arms. It runs 4,000 random packet interleavings. It checks rank 7 of the derivative map for w = 1, 3, 5, 7. It checks the template for d up to 2048, the δ_r at nine ties, the two-type inversion and the tail words.
2. `brute_check.py` walks every residue at ties 5, 10, 13, 18 and 21. It checks:
   - families, populations, member residues and lifts against δ_r;
   - under random shifts: vote parity, complements, period 8, zero mean, and onebit (1) exactly;
   - swap confinement, at 13, 18 and 21;
   - a strict win in every assignment tried at 18, where both populations are odd;
   - §4 with every family treated as long: at most one member per family, and weak directed signs on both arms, at both targets, in both bits.

   At these sizes most arm hits fall in remainders; one complete packet occurs.
3. `growth_check.py`, exact Pascal counts. It confirms c_{n−1} = k−1 at all 524 ties up to 2000. With T_t = P_{n−t−2,k−2}, for 30 ≤ n ≤ 2000: T_1/N ≥ 0.299 and T_2/N ≥ 0.188. For 200 ≤ n ≤ 2000 and r ≤ √n, A_r/(N(1+r)q^r) lies in [0.354, 1.496], and the long-family fraction is at most 0.32(1+R)²q^R. Exact §3 thresholds, to n = 60,000: p ≥ 1 and q ≥ 0 from 1,260; more than 4n^4 pairs from 3,051; 69u−43m−579 > n/2 from 13,389.
4. `pair_build.py` builds three §3 pairs at each of n = 1262 and 3053 with Paper 7's blocks. Literal n-step walks confirm positivity, weight k, the tails, families t = 3 and 1, and distinct starts.
5. `profile_sim.py` runs §5 with o(1) = 0, using exact masses and shifts at n = 403 and 1262, R = 3–5, both width classes. At ε = 0.01 every frequency stays at least 0.41 of uniform, and every sign condition holds at every knot. At ε = 0.03 and 0.1 some frequencies go negative, as "sufficiently small ε" allows.

## Errors and gaps

**Errors:** none.

**G1 (cited unaudited estimates).** Two inputs come from linked.md, which awaits its first review. Its §1 rests on ternary.md §3 and pairs.md §4, also unaudited.
- *Type masses.* §5 needs T_1, T_2 ≫ N, for the target slopes, the bounded inverse norms and the swap supply. The bound T_t ≤ N is elementary, by the injection P ↦ P10^t. The lower bound is the real content.
- *Tail.* §6 cites (3) for an O((1+R)²q^R) long-family fraction. Only tightness is needed: the fraction tends to zero as R grows, uniformly in late ties.

Both are standard ballot-type estimates, and my counts agree with them. I did not prove them.

**G2 (non-vacuity, minor).** "Infinitely many ties outside the both-odd case" rests on onebit §3.1. That cites two.md, whose review is pending. The theorem does not depend on it. Up to 2000 I count 213 ties with exactly one odd population and 152 with both even.

## Presentation

1. "Paper 4, Theorem 3" links to first-drop/paper4/paper4.md. That is site Paper 5, as onebit §5 says. "The ordered paper" is Paper 7.
2. §4: say that the sublists are the common refinement over all displacements.
3. Notation: a is both the lift index (§4) and the origin (§5); h is both a root and a zero-sum vector; x_* is the cut and x_*′ a height. Say δ_r in §4 is an integer representative.
4. §2: b_* is a choice. Every b admits a good order. For w ≠ g, b must be odd to give (1,1). b_* = 3 would serve all four cases.
5. §5, "the vector (1,1) at the first target": say "choose the index of its column-zero member with p_i = (1,1)". Note that its other members add bounded derivatives elsewhere.
6. §6: say why the §3 pairs are forced to (1,1).
7. §3, "middle and final blocks return this gap": the middle stage lets the gap move in {2, …, 20} and returns it to nine.
8. Say the threshold is ineffective. "> 2^{n/2}" holds only from 13,389 and is more than needed. The pigeonhole works from 3,051.
9. §1, "for all odd widths" undersells: each width class is defeated separately.
10. §2: state the direction, "member lift = root lift + δ_r (mod Q)".

## Cited inputs

**Audited, used as stated.**
- *Paper 5, Theorem 3* (`first-drop/paper4/paper4.md`). X_{u,N} is defined the same way. For fixed t, m = n−t−2 ≤ N = n+3, ℓ = k−2 ≥ c_m, and m−ℓ ≥ ηN for η < 1/4 once n is large.
- *Paper 7, §5* (identical in ordered.md and the preprint). The note re-derives p, q and the ratio condition for its m and u. I recomputed the head and stages 1 and 3. I did not recompute the stage 2 counts, but my builds found stage 2 blocks.
- *controls.md §2*: the boundary argument and batch rounding, re-derived above.

**From unaudited notes.**
1. linked.md §1 and §2 (3): see G1.
2. onebit.md (one review): §§1–3 (setting, c_{n−1} = k−1, δ_r, identity (1), both-odd win), each re-verified above.
3. onebit §3.1: non-vacuity only (G2).

**Outside sources:** none.

## Comparison with Gemini

Gemini's first review is GEMINI_CHECKS.md §40, item 4. It found a double reversal in an earlier description of the left arm. Its fix, reading order (1) outwards on both arms, is in the copy I reviewed, and my arm checks confirm it. Gemini found the rest sound, including the O(n^3) bound, the two-type system and the swaps. It accepted the tail after checking linked.md (3) numerically at n = 70 and 200 (its §41). It does not note that linked.md is unaudited, and it does not raise G2, the sublist refinement, the paper numbering or the thresholds. Nothing conflicts.
