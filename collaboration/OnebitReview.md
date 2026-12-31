# Review of onebit.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 ac7f9936b506836a.

The copy is `reviews/claude/onebit/onebit_copy.md.txt`, full SHA-256 `ac7f9936b506836affe38ba153eb1f19de32178860938e04cf733e52fd0ac061`. The live note still had this hash when the review ended.

## Verdict

**No error found.** The scope is the whole note:

- §1: the setting, the finite theorem for every tied date from 5 to 70, the neighbourhood lemma and the large computation;
- §2: the transport identity (1);
- §3: the perturbed-threshold theorem, and §3.1 on odd populations;
- §§4–5: the two propositions about the relaxed mark model;
- §6: the replay.

The opening list, "Global results for review", summarises other notes. I did not re-review it (see Presentation, item 6). Gemini audited §§4–5 earlier (GEMINI_CHECKS §38). I derived those sections myself before reading its summary.

The status line is accurate. The exact threshold-1/2 question at all late ties is open, and nothing in the note claims otherwise.

## The setting

These are the definitions that chain.md, trace.md, closure.md and erasure.md use.

- **Map and counts.** T(x) = x/2 for even x and (3x+1)/2 for odd x. Write b_i = T^i(x) mod 2 and A_i = b_0 + … + b_(i−1). Put α = log_3 2 and c_i = ⌈αi⌉, the least a with 3^a ≥ 2^i. τ(x) is the first t ≥ 1 with T^t(x) < x.
- **Ties.** Date n is tied when k = c_n satisfies 2^(n+1) < 3^k and 3^(k+1) < 2^(n+3). Equivalently θ = k·log_2 3 − n lies in (1, 3 − log_2 3), as in site Paper 6. The ties through 70 are 2, 5, 10, 13, 18, 21, 24, 29, 32, 37, 40, 43, 48, 51, 56, 59, 62, 67 and 70.
- **Sampling.** Put B = 2^n and Q = 8B. The start is uniform on wB consecutive integers, with w odd and positive and the left endpoint x known. The integers lie above the cutoff of site Paper 6 §2.1 through date n+4. There, survival through date i is exactly positivity: A_j ≥ c_j for all j ≤ i.
- **The forecast.** Condition on τ > n and A_n = k, the least count compatible with survival. Predict whether τ ≤ n+3, which at this count is the same event as τ ≤ n+4. Four of the eight fair futures drop.
- **Labels.** The event depends only on y = T^n(start) mod 8, with labels ℓ = (1, −1, 1, −1, 1, 1, −1, −1). The label +1 means a drop.
- **Votes.** D_b(x) is the sum of labels over the conditioned starts with b_(n−1) = b. The two cells have wP_(n−1,k) and wP_(n−1,k−1) members.
- **The comparison.** Both observers act on majorities. Seeing (A_n, b_(n−1)) beats seeing A_n alone exactly when D_0(x)D_1(x) < 0. Call such an x a win.
- **Periodicity.** Each history occupies one class mod B, and adding B adds 3^k to T^n. So the votes depend only on x mod Q. A word with ones at i_1 < … < i_k has zero-state source X = −Σ_a 2^(i_a) 3^(−a) mod Q.

**Consistency.** No inconsistency found.

- chain.md uses the same T, k, B, Q, ℓ and votes, with threshold 1/2 and odd widths. Its marks mod 8d are §4's marks.
- trace.md's δ_r is the translation in (1), with g = 3^k mod 8.
- closure.md works at one placement and width, with A = D_1.
- erasure.md's bins over [x+jB, x+(j+1)B) are §1's H_(b,q), and its F is §1's vote kernel. Its families come from §2's final-one moves.

There are two notational collisions:

- M means 2^m here and in chain.md, but the number of erased marks in erasure.md.
- In §3 of this note P is the larger cell population, while P_(s,u) is a path count.

## Claims checked

**§1, the setting.** θ ∈ (1, 3 − log_2 3) gives the horizon facts: a drop by step three means fewer than two ones in the next three bits, and a first drop at step four is impossible. The opposite-sign criterion is right, and refinement cannot hurt at other counts. At the date-2 tie the only positive word is 11, so 5 is the earliest possible onset.

**§1, the finite theorem.** This is computer assisted; see Checks. Width coverage is proved:

- a full period 8B adds zero to each vote, because 3^k is odd;
- the complementary window negates both votes.

All twelve table entries match the transcripts.

**§1, the neighbourhoods.** I re-derived the lemma.

- One step of the endpoint exchanges two starts with the same history. So it changes at most one vote, by 0 or ±2.
- Any 2^r consecutive starts contain each r-bit prefix once, so they contain at most U_r eligible departures.
- Eligible starts are 3 mod 4, so the votes are constant on each block {4m, …, 4m+3}.
- The bound U_r ≤ 2^(rH_2(α)) gives Ω(v^(1/H_2(α))).

The stated radii follow from the greedy rule: 321,201,152 and 856,843,312 at 67, and 8,624,149,088 and 4,756,474,208 at 70.

**§1, the computation.** The source formula follows from 2^n T^n(x) = 3^k x + Σ 3^(k−a) 2^(i_a). Along every edge, forward counts do not decrease and backward counts do not increase, so the adaptive crossing edge is unique. The date-70 populations sum to 315,356,241,137,505,268, and both are even. Every forward count through 70 is below 2^59; the largest is 3.37·10^17.

**§2, identity (1).** At a tie c_(n−1) = k − 1. So moving the last one of p10^r to the end keeps the counts k − 1 ≥ c_j for j ≤ n − 1, and the inverse move only raises counts. For each r this is a bijection onto the words ending 0^r1, and these sets are nested in r. The two sources differ by (2^(n−1) − 2^(n−1−r))3^(−k) mod Q.

**§3, the theorem.**

- Both cells are nonempty for tied n ≥ 5.
- Each vote has mean zero over a period and is nonconstant, because ℓ has least period 8 and the lag 3^k w is odd.
- With costs ½ ± ε the adjusted votes are D_b − 2εP_b. For 0 < |ε| < 1/(2P) they keep every nonzero sign, send zeros to −sign ε, and never vanish.
- Each step changes at most one vote. So there are at least four sign changes in total, and at least two disagreement runs of length at least four.
- At ε = 0, odd populations give odd votes.

The consequences are also right:

- failure at 1/2 needs at least eight (positive, zero) and eight (negative, zero) endpoints;
- when both populations are even, failure also needs two visits to (0, 0), because steps of two on the even lattice cannot pass between the closed quadrants elsewhere.

**§3.1.**

- At n = f_i − 1 one has k = i and θ = 1 + x_i. The date is tied because x_i < η < 2 − log_2 3.
- Every positive word of length f_i and weight i ends in 0. So P_(n,k) ≡ a_i, and P_(n,k) is the sum of the two cell counts.
- The infinitude is two.md §2's Proposition with its §3 cover, which Gemini audited (GEMINI_CHECKS §31).
- The quantitative paragraph is right. Every factor of ∂G/G in that coefficient is a G-term of weight x_(i′) ∈ (0, η) with a_(i′) = 1. Weights above 1/(2q) for i′ < q would make the first degree less than 2ηq² < S.

**§4.**

- (2) follows from the lift offsets M(t3^(−k) + j): exactly one j < d gives each suffix, and its w copies give V.
- Groups of eight cancel, and R departures drift by at most 2R.
- One weight-(k−1) mark gives F and L − 1 translates F(· + 2^p − d/2). 7L − 6 weight-k marks then give (SF, SF), which is nonzero everywhere.
- The remainder bound 21d and condition (3) are right.
- For the scale, P_(m,u) ≥ C(m,u)/m by cyclic rotation. H_2(α) = 0.94996. At λ = 1/4 the bound is 0.4735, which allows ρ = 0.47. The depth condition holds for λ < 0.3058.

**§5.** Site Paper 5 Theorem 3 applies at precision n + 3, since u is within O_L(1) of αm. With the mark-y source X + M3^(−u)y, the true votes are o(P_b). The inequality (m − u)P_(m,u) ≤ (u+1)P_(m,u+1) gives P_1 = O(P_0). W_i ≡ 2 mod 4, because it sums an odd number of parity-class sums ±2. Two top-bit switches per column give W. Finally J_b = o(P_b), while the gap holds (δ/8d + o(1))P_u copies of every mark.

## Checks

Everything ran on one core under `nice -n 10`.

**Astra's scripts.**

- `check.py`: 3.5 s, identical to check.txt.
- `mask.py`: 7.0 s, identical to mask.txt.
- `split.cpp`, compiled with `clang++ -O3`:
  - `split 70 5`: 206 s, identical to split.txt.
  - `split 59 5 adaptive` (2.8 s) and `split 67 62 fixed` (68 s): identical to the first 89 of alternate.txt's 94 lines.
  - I did not rerun the fixed cut at 70, because of its memory.

**My code.** It is in `reviews/claude/onebit/` and shares nothing with Astra's.

- `bf_claude.c` works with actual integers. At n = 5, 10, 13, 18, 21 and 24 it iterates every start 2^60 + r (0 ≤ r < 2Q + 2B) with literal survival and drop tests in 128-bit arithmetic.
  - For every start it asserts that survival equals positivity, that the 3-step and 4-step labels agree and equal ℓ(T^n mod 8), that the class mod B fixes the history and adding B adds 3^k mod 8, and that eligible starts are 3 mod 4.
  - At **every** integer endpoint of a period, for w = 1, 3, 5 and 7, it checks mean zero, constancy on 4-blocks, the complements, w + 8 against w, identity (1), and at least eight perturbed wins for each sign of ε.
  - At n = 24, for example, 48,772,360 of 134,217,728 endpoints win for w = 1, and 63,141,516 for w = 3.
  - All transcript win rows and certified blocks at these dates are confirmed. Each block lies inside a much longer actual run.
- `bins_claude.cpp` with `run_bins.sh` computes the 2×16 histograms of the top four source bits at every tie from 5 to 70. It uses a direct enumeration of all words through 43. At every date it also uses a meet-in-the-middle split at a date different from split.cpp's fixed cut, with a carry join. The two methods agree. All 20 bins rows of split.txt and all 20 of alternate.txt are reproduced exactly, so **every bin through 70 is independently confirmed**. The whole run takes about five minutes. Date 67 takes 56 s with a 2.6 GB peak, and date 70 takes 178 s with a 2.8 GB peak.
- `onebit_claude.py` turns my histograms into votes. These equal the actual-integer votes in all 384 grid cases with n ≤ 24. It then:
  - reproduces all 36 win rows and their complements;
  - finds grid wins for each of w = 1, 3, 5 and 7 at every tie;
  - recomputes all 36 block lengths;
  - confirms the populations, the tie identities up to 3000 and the scale constants.

  For §3.1 it finds that the first i with a_i = 1 and 0 < x_i < η is 65, which gives date 102. Among the ties from 5 to 1200, both cell counts are odd at 103, exactly one is odd at 129, and neither at 82. It takes 13 s.
- `mark_claude.py` (26 s) has two parts:
  - formula (2) with **genuine** marks (n = 10 and 13, L = 2 and 3) equals literal window counts at every translate and odd width;
  - §4's construction and §5's switches give (SF, SF) and (SF′, SF′), with SF′ ≡ 2 mod 4. This holds at depths 1 to 5 for every stride 3^k mod 2^(L+3), and at depth 6 for four strides, with every lift walked.

**Memory.** Two runs exceeded the 4 GB budget. Astra's `split 70 5` peaked at 4.45 GB. My first date-67 run peaked at 6.6 GB through allocator churn; I stopped it, fixed the buffers and reran.

## Errors and gaps

**No mathematical error.** The gaps are those the note states:

- the exact threshold-1/2 question is open;
- the finite theorem is computer assisted and not formalised (my recomputation now confirms it independently);
- §§4–5 concern a relaxed model in which toggled marks need not be genuine.

The external inputs are the cutoff of site Paper 6 §2.1 (§1), site Paper 5 Theorem 3 (§5) and two.md §§2–3 (§3.1). Site Paper 7 Theorem 4 is cited only for context.

`mask.py` tests only the strides 1 and 3 ("both possible strides modulo eight"). At depth L the votes depend on 3^k mod 2^(L+3). The proof is stride-free, and my check covers every stride, so this affects only the script's coverage.

## Presentation

1. **Paper numbers.** The note's Papers 4, 5 and 6 are site Papers 5, 6 and 7. "Paper 4 notes" means first-drop/paper4/two.md. A public card should use the site numbers.
2. **J has three meanings:** the votes J_r in §2, a multiplicity in §4, and J_0, J_1 in §5. The "Open step" then reads J_0 in the §2 sense. Renaming §5's J_b would fix this.
3. **θ** appears in §3.1 without a definition. One line in §1, θ = k·log_2 3 − n ∈ (1, 3 − log_2 3), would match Paper 6.
4. **The cutoff.** Name H_(n+4) explicitly in §1.
5. **Replay resources.** §6 should say that `split 70 5` needs about 4.5 GB and a few minutes.
6. **The "Global results" list** mixes audited and unaudited notes. The audited ones are:
   - chain.md and trace.md (ChainReview; Gemini §40);
   - closure.md (ClosureReview; Gemini §38);
   - erasure.md (Gemini §41; ErasureReview for §3);
   - energy.md and all_links.md (Gemini §40);
   - meeting.md, controls.md and sharp.md (Gemini §38);
   - the Sharma items.

   Still queued for a first review: joint, population, curve, pairs, prefix, ternary, tilt and linked. A card should cite only the audited notes.
7. **Optional.** At 7 of the 18 dates (18, 24, 29, 32, 37, 48 and 62) both populations are odd. There §3 alone gives at least eight winning endpoints at exactly 1/2. One sentence after the finite theorem could say so.

## What a public summary may say

Suppose a Collatz trajectory from a large starting number has not yet fallen below its start, we know how many of its steps were odd, and fair coin flips would give exactly even odds of a first fall within the next three steps. At every such date from 5 through 70, and for every starting interval whose length is an odd multiple of 2^n at date n, an exact computation finds an interval position where also knowing whether the last step was odd makes the forecast strictly better; from date 5 on this is proved at every such date once the decision threshold is moved slightly away from one half. Whether it holds at exactly one half at every late date is open, although audited companion notes show that failure would be exponentially rare if the last forecast bit were assigned at random.
