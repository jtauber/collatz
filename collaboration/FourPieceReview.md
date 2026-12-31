# Review of FourPiece.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 abc18d2988087774.

## Verdict

**No error found. No gap affecting any claim.** The remaining points are presentation.

**Scope.** I re-derived all of §§1–3, line by line. This covers the table, (F1) and its lemma, the local moment calculation, the count tests and the cut, the source angles and their separation, the sampling and Fejér costs, both collision estimates, the two-coordinate weighting, the restart induction and the H_{L(n)} remark. I checked every constant in both tables, and every scalar inequality, at 60 digits. I reran `four_piece_audit.py` in both modes. I recomputed the four local primitive values with my own code. Neither I nor the note recomputes the depth-25 ternary value.

**Hypotheses.** Every exponent is conditional.

- **Rows 9/9 and 9/11** need only CarrySpectrum (3) at Q = 2048. That is, for coprime positive a, b with a + b = c and ln c ≥ T_2048, rad(abc) > c^(1−1/2048). MomentTransfer and EffectiveBoundary §§1–2 use the same instance. These rows need nothing else from outside:
  - the note's own script computes their moment rows;
  - the note re-proves 448 (24) and the cut facts of 477 §5.1;
  - they use no twelfth moment (477 (21)).
- **Row 16/25** needs two external inputs.
  - (3) at Q = 262144 = 2^18. This is a new instance for the carry card, which so far uses Q = 2048, 32768 and 65536. Its threshold T_Q is larger.
  - Avitia 448 (26): A_25 < 0.000556631919 for the ternary gap law at bias 0.630. This is an external numerical certificate. The binary depth-16 value in the same table is recomputed here and agrees.
- **The H_{L(n)} remark** needs n ≥ N_Q and the inputs of the row whose A it uses.

(3) enters only at the separation of the samples y_f. Everything else is deterministic and holds without it.

**Recommendation.** The rows can join the carry card as conditional results. Rows 1–2 rest on (3) at Q = 2048. Row 3 rests on (3) at Q = 2^18 and on 448 (26).

## Re-derivation

**Table.** Equal pairs stay equal, so G_h is non-increasing in h. Since 3L(n) ≤ 4n, the four columns follow from b_3, b_6, b_9 and b_12. These hold for n ≥ (20/19)^12 N_Q, and (20/19)^12 = 1.8506 < 2. In rows 1–2 the 16n entry repeats the 12n entry, which is valid by monotonicity.

**(F1).** Both laws split as a prefix plus P^m times a unit times a fresh depth-j residue. For the source law, x ≡ −3^(−k)C + 2^m 3^(−k) T^m x. For the gap law the multiplier is 2^(−s_m), by memorylessness.

Fix prefixes that collide modulo P^m. The difference of the scaled collision probabilities at precisions m+j and m+j−1 is P^m times a sum over primitive characters modulo P^j. By Hölder it is at most P^m R_j. The prefixes collide with probability K_m/P^m, so R_{m+j} ≤ K_m R_j. By induction, K_d ≤ P^j L^(d−1) + P^j L^(d−j)(L−1)L^(j−1) = P^j L^d.

**Local calculation.** In the source law, 2y goes to y and 2y+1 goes to 3y+2. In the gap law, a first-bit failure gives X = X'/2 and a success gives X = (1+3X'')/2. This is the displayed recursion. Rounding down keeps a pointwise lower vector. Since ||α|⁴ − |β|⁴| ≤ 4|α − β| for moduli at most one, the term 4(m − m/P)η is justified. The primitive sum is Parseval modulo m minus Parseval for the pushforward modulo m/P. In the packed squaring every coefficient is at most den² < 2^(8·size), so no carries occur.

**Tests and cut.** We have n − δ − 3s = t − δ − 4s ≥ 13n/Q. With q < ps + 2n/Q + 1 the margins are (13p−6)n/Q − 3 and (13p−8)n/Q − 4. Their coefficients are 2.202 and 0.202. So a_n > 3q and a_t > 4q, and every piece starts at some u ≤ n, so M ≥ s.

For the cut, the end cut gives W ≥ 2^ℓ and the first one gives W ≥ 3^q. Each summand of F equals W_i/3 for the cut at its own one, so F ≤ ℓW. F = 3^v F_L + 2^e F_R by concatenation.

**Angles and separation.** Concatenation gives C = Σ 2^(u_i)3^(k−j_i)F_i plus the suffix term, with j_i = iq. This gives the factorisation and y_f.

Suppose two samples are closer than 3^(−q). Then 3^j z + g = 2^M d with 0 < |g| < 2^s and 0 < |z| < 2^M 3^(−q). Since 3^q > 2^s, the two large terms share a sign and |d| < 2·3^(j−q); the note leaves this step implicit. Hence rad/c_* ≤ 6|d||g|/3^j < 12·2^(−2λn/Q), with 2λ = 3.1699. Using j − q ≤ u ≤ n and t ≤ 4n/3, c_* < 2^(t+1)(3/2)^n < 2^(2n). Also ln c_* ≥ 316T_Q ln 2 − ln 12 > T_Q, and 2^(1.16n/Q) > 12. So (3) gives a contradiction.

**Sampling and Fejér.** Put g = |B²|². Then g(y_f) ≤ W∫_I g + ∫_I|g'| on disjoint intervals I of length 1/W. B² has frequencies in [0, 2ℓW], so ∫|g'| ≤ 8πℓW∫|B|⁴.

For the Fejér step, K = 2^(s−2) and the arc has half-width 2^(−s−1). So K|y| ≤ 1/8 on the arc, where the kernel is at least 4K/π². Negative frequencies are conjugates, and 2π² < 32.

**Collision estimates.**

- **Law 1.** F_w ≡ −3^q x (mod 2^ℓ), so a collision is a source collision. (F1) gives W∫|B|⁴ ≤ 2^(j₂)2^(ε₂ℓ+D).
- **Law 2.** Modulo 2^e we get a left source collision. Modulo 3^v we use the exact identity F_R = 2^r Σ 3^(m−1)2^(−s_m). The right word starts with a one, so s_v = r. Its bias-a weight is then exactly the gap-law probability of its list. The map w ↦ (left, right) is injective, so enlarging to all left and right words gives W∫|B|⁴ ≤ 2^(j₂)3^(j₃)2^(ε₂e+ε₃(r+D)).

**Weighting.** I verified the weight identity l h_z − ω_z(λk − l). Within a shape every word has the same weight under either law.

- Law 1 gives ω_bδ + L₀t + Y/4, using λk − t ≥ −δ.
- Law 2 charges r_i h_a − ω_a D_i on the right parts. This gives ω_bδ + L₀Σe + L₁Σr + h_b l_s − RY ≤ ω_bδ + L₁t − RY.
- L₁ ≥ L₀ is not automatic, because h_a < h_b. The checks confirm it.

Y depends only on the shape, so the minimum of the two bounds can be taken per shape. The minimum's maximum over Y is [L₀ + (L₁−L₀)/(1+4R)]t. The prefactor is 2^67(t+1)^14 ≤ 2^70(t+1)^14. **(F2) confirmed.**

**Restart.** b_i(1−d_i) = A + cd_i holds identically. For failed starts:

- C/2^j < (3/2)^w and λw < j − δ, so the images fit in 2^(n−δ+1) integers. This uses (4/3)log₂(3/2) = 0.780.
- ℓ lies in [19n/20, n].
- j + iL(ℓ) ≤ (i+1)L(n).
- There are at most 3n groups.
- The prefactor log is below 10^(−9)n for n ≥ 2^60, which n ≥ N_Q implies.

**Induction confirmed.** For the H remark, x ≥ 2^(0.8n) and a failed test give T^j x < x/2, and 2c < 1. **Confirmed for n ≥ N_Q.**

## Checks

Scripts and outputs are in `collaboration/reviews/claude/four-piece/`. Total run time was about 23 s.

1. **Author's script.** `python3 -B four_piece_audit.py` passes in 0.4 s, and `--full` passes in 16.5 s. Its printed ceilings for the b_i and the local primitive values equal the table entries at 10^(−12). Output: `four_piece_audit_rerun_output.txt`.
2. **`constants_check.py`** (mpmath, 60 digits, 0.2 s). Every inequality passes. The tightest margins are:
   - row 3: U by 7.0×10^(−10), A by 1.5×10^(−8);
   - moment rows: R₁₆ ≤ (L−1)L^15 by 8.6×10^(−13), R₂₅ ≤ (L−1)L^24 by 7.0×10^(−13);
   - the 12n entries: 1.1×10^(−7) to 8.2×10^(−7).
   The note's ε values are above 1 − d_P as printed in 448 (26).
3. **`moments_check.py`** (numpy float64 FFT, 2.5 s). It builds the source law by direct enumeration and the gap law by correlation in discrete-log coordinates. At small depths its error against exact rationals is at most 1.6×10^(−15). It gives:
   - R₉ = 4.46353642×10^(−5) (binary, bias 0.605);
   - R₁₆ = 1.58918037×10^(−5) (binary, bias 0.627);
   - R₉ = 1.53536822×10^(−2) and R₁₁ = 8.02304037×10^(−3) (ternary, bias 0.615).
   Each lies 1 to 8×10^(−13) below the table, consistent with upward rounding. R_{m+r} ≤ K_m R_r held at every computed depth, with largest ratio 0.80. So did K_d ≤ P^j L^d. For ternary bias 0.630 I reached depth 14 only. Extrapolation gives about 3.9×10^(−4) at depth 25, the same order as 448's bound. **This is not a check of 448 (26).**
4. **`finite_check.py`** (pure Python, exact, 3.7 s). Everything passes:
   - cut facts for all words up to length 14;
   - the product structure of all 626 shape classes;
   - for all 131 classes with ℓ ≤ 10 and v ≤ 4, the collision reductions and both weighted collision inequalities, exactly;
   - the reversed-gap identity, and angle factorisation for 300 random words;
   - the Fejér majorant for every shape (5,284 shapes, both laws) on six translates with n = 10 to 14;
   - the sampling inequality;
   - the restart interval length.

## Errors and gaps

**Errors:** none.

**Gaps:** none that affect a claim. Two steps are compressed, and I supplied them above:

- |d| < 2·3^(j−q) in the separation;
- the short proof of R_{m+j} ≤ K_m R_j.

Both match EffectiveBoundary §1 (audited) and 448 Lemma 4.1. Law 2 needs only injectivity of w ↦ (left, right), not the product structure.

## Presentation

1. "All rows use (3)" should name Q per row. Rows 1–2 use 2048. Row 3 uses 2^18, a new instance. Also say that row 3 rests on 448 (26).
2. Add |d| < 2·3^(j−q) to the separation paragraph.
3. Say that the 16n entries of rows 1–2 follow by monotonicity. The script checks i = 12 only for row 3, though b₁₂ is lower anyway.
4. State n ≥ N_Q, and which row's A applies, in the H remark.
5. Several symbols are overloaded:
   - R (primitive sum and rate);
   - L (growth constant, L(n), L₀ and L₁);
   - P (prime and weight);
   - a (bias and a_j);
   - d and j (different meanings in §1 and §2);
   - W, D and T (beside W_Q, D_Q and T_Q).
   Renaming the rate, for example to κ, would help most.
6. In the §1 table, "bias" means b for P = 2 and a for P = 3, and R_j is 448's A_r.
7. 498 calls its own constants ineffective; the note could say so. Row 3 uses 448's moment inputs and improves 0.933446 at 18n only in the sixth decimal. The note claims no record, which fits.

## Cited inputs

I read the rStation pages 448, 477 and 498 read-only.

**Used, not audited here:**

- **CarrySpectrum (3)**, i.e. EffectiveABC `log_radical_bound` at η = 1/Q. It is used at Q = 2048 and Q = 2^18, for separation only. Its W_Q, D_Q, T_Q chain matches CarrySpectrum, EffectiveBoundary and 448 (12)–(13). Whether the pinned statement's threshold equals this T_Q is unchecked, as it already is for the card.
- **448 (26), ternary row.** It gives A_25 "below" 0.000556631919 and d_P "above" 0.999500103469, with the bias 630/1000 set in 448 §4. The note uses it as stated. 448's page says its C certificate was checked through retained output, not regenerated. This affects row 3 only.

**Cited, but re-proved or recomputed:**

- the 448 §4 laws (definitions; they match);
- 448 (24);
- the 477 §5.1 cut, which matches: cut before a one or at the end, W maximal, earliest on ties, W ≥ max(2^l, 3^j), C ≤ lW;
- the binary row of 448 (26);
- the angle formula of EffectiveBoundary §1.

**Context only.** These are all accurate:

- 448 Theorem A (1−η = 0.933446 at 18m);
- 448 §5 and §6.5;
- 448 (44), with coefficient 3/4;
- 498 (G_{16m}(N) ≪ N^0.93, stated in §1.1 and proved in §6.3 from 484 (K2));
- EffectiveBoundary (B3).

**Comparison with Gemini (GEMINI_CHECKS.md §24.1, read after this verdict was written).** Gemini also found no error, and its one clarity note was to write M = t − u explicitly. This review adds:

- independent recomputation of the moment values and the moment lemma;
- small-case tests of the Fejér, factorisation and collision steps;
- the hypotheses stated row by row, including Q = 2^18 and 448 (26) for row 3;
- the implicit |d| bound.
