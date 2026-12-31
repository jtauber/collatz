# Review of SplitIncrements.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 ad9cb255256e84ec.

## Verdict

I found no error. Scope: all of §§1–7 and Scope, every equation (1)–(15), the rounding proof in §7 and the description of the code. I gave most care to (7)–(11), the common first-letter rule in §3, the budget cancellation in §4 and the entropy bound (15). I re-derived each step and checked every constant.

There is one gap, and it is an input. The bound sup_j ‖G_j‖_p < ∞ for some p > 1 in (4) comes from "the sentence immediately following (30)" of rStation 480. SplitRecoveryReview did not check that sentence. It must be checked at the source. The proof needs it, and it fails for every p > log 3/log(9/4) ≈ 1.3548 (see Errors and gaps). Recommendation: audit as a proof conditional on 480 (30) and that sentence, once the sentence is confirmed with an exponent at most 1.3548. The identification of the limits also rests on SplitRecovery (audited), and so on its 480 inputs.

The copy is `reviews/claude/split-increments/SplitIncrements_copy.md.txt` (full SHA-256 ad9cb255256e84ec9549a0b484fecd8e416a38830c98f30069cf1a7e2d631c32). It differs from the arrival version 6ec8b675 only in the `reviews:` header line. While I worked the live file changed again, only in the `next:` header line.

- **Proved, given (4):** the expansion (1) uniformly in h, r, d; (2); the limit min(1, u + v); (3); the full-depth form s_d + c_d/n + O(n^−2); 1 − s_d ≪ e^{−cd}; the limit of B_{r,d} + C_{r,d} as r → ∞.
- **Proved, given (4) and SplitRecovery:** s_d = E L_d(R), 0 < s_d < 1, s_1 = s_*; (14) uniformly in F, so bounded Lipschitz distance O(1/n); the entropy expansion at full depth.
- **Reported from computation only:** the table. The finite values have certified enclosures. Nothing bounds the distance to the limits.
- **Left open:** the values of s_d and E H(R); effective constants; partial-observation entropy.
- **Assumed:** 480 (29)–(30) and the L^p sentence after (30); D > 0; SplitRecovery (4) and §5.

## Re-derivation

**§1–2.** Outputs F_v(z), F_v(z′) agree mod 3^n iff z ≡ z′ mod 3^{n−i}, so the tail density of K ≥ i is T^i(f_{n−i}²) and p_i = T^i G_{n−i}, p_n = t_n. E_h T_e = T_e E_{h−1} gives (5); for i ≥ h, E_h T^i G_{n−i} = T^h E_0 T^{i−h} G_{n−i} = b_{n−i} t_h. ∫T_e g = 3·4^{−e}∫g. G_j is the sum of cross terms of the branches L_e f_{j−1}, hence nonnegative. The expansion of M_n and V_{0,r,d} = B_{r,d} are right.

**§3.** t_j(x) ≥ A_w² at the output of the sampled word, and E log A_e² = 2μ = 0.34883, so (6) holds by Markov and Chernoff. In the Jensen bound the weights at each x sum to at most 12/5 ≤ 3. Hölder gives the old-date bound, summable over i < δj when δ log 3 < a. t_j is constant on depth-j cells, so ∫_{U_j^c} p_i = b_{n−i}∫_{U_j^c} t_j for i ≥ j, j ≤ h.

(7): t_{l−1} ≤ f_{l−1}² by induction (G_k ≥ 0), so T_e t_{l−1} ≤ u_e². Each losing u_e² ≤ u_e u_{e*}, and the pairs containing e* make up at most half of G_l. (8): E_l E_h T_e T^{i−1} G_{n−i} = T_e T^{l−1} E_0 T^{i−l} G_{n−i} = b_{n−i} T_e t_{l−1} for l ≤ i and l ≤ h. The rule e* depends only on depth l, so ∫Σ_{e≠e*} p_{i,e} = b_{n−i}∫W_l, uniformly in n, h, i. **The common first-letter decision is sound:** one rule at depth l controls every date i ≥ l at once, including all late dates.

**§4, (9).** For h ≥ 1, p_{i,e} = T_e p′_{i−1}, with p′ the rows for (n−1, h−1). A positively homogeneous, translation-invariant Φ with Φ(0) = 0 gives Φ(branch_e)(x) = (9/4^e)1_{I_e}Φ(p′)(F_e^{−1}x). Integrating gives 3·4^{−e}V′, and the sum over e is V′.

**(10).** |J_j − J_{j−1}| ≤ 2p_j everywhere, since L_d is 1-Lipschitz and Σ_e p_{j,e} = p_j. On U_j, the deletions leave the summed vector and branch e* both equal to (0, …, 0, p_{l,e*}, …, p_{j,e*}), and every other branch zero. So both truncated differences vanish. Each costs at most twice the bracket, so the difference costs at most four times. The bracket is exponentially small by the old-date bound and (8). Correct, uniformly in n, h, d.

**(11).** The late entries are b_{n−i}t_h in the summed vector and b_{n−i}T_e t_{h−1} in branch e. So the order of the late block is the same in every vector. Entries of rank above d never matter. At most h entries precede the late block (in a branch, the leading zero and dates 1, …, h−1). So by exchange some optimal d-set contains the top a_0 = max(0, d − h) late dates. Their contribution cancels exactly, since p_i = Σ_e p_{i,e}. The budget d − a_0 equals d or h, so J_{h−1} is unchanged. At most h late rows remain, and the argument of (10) at j = h, with the rule at depth ⌊δh⌋ ≤ h ≤ i, gives (11). **The cancellation for unbounded budgets is right.** The implied constant also bounds Δ_{h,r,d} for small h, uniformly in r and d, which (3) and C_{r,d} need.

**§5.** (12) uses ‖E_{h−i}G_{n−i} − G‖_1 ≤ ‖G_{n−i} − G_{h−i}‖_1 + ‖G_{h−i} − G‖_1 and the L¹ contraction of T and Σ_e T_e. Letting h → ∞ in (10) makes a_{j,d} Cauchy uniformly in d, and (13) follows with j = ⌊h/2⌋. Summing gives (1) with C_{r,d} bounded; (3) and (2) follow as stated. a_{d−1,d} = ∫G = D because L_d is linear on d coordinates, so 1 − s_d ≪ e^{−cd} uses only (4). The second boundary limit is right: for r ≥ 2d the top d order statistics of (b_0, …, b_r) move by O(r^{−A}).

**§6.** Lipschitz constant 3: ‖v − w‖ for the weights, plus |w|·‖v/|v| − w/|w|‖ ≤ 2‖v − w‖. At full depth the terminal block is the single row h, so (10) at j = h suffices. For (15), Φ is the perspective of H, hence concave and superadditive. The grouping bound gives 0 ≤ Φ(m + v′) − Φ(m) ≤ |v′| log₂N + (|m| + |v′|)h₂(·), and h₂(x) ≤ 1.623√x. Cauchy–Schwarz over branches and over the integral is correct. The square root halves A in (12), which is harmless. **The entropy estimate holds.** SplitRecovery §5 identifies the slope as E H(R).

**§7.** The recurrence, the circuit length 2·3^{j−1}, the floor fixed point, e_max < 1/(1 − 2^{−p′}) ≤ 2, f_j ≤ 2^j, the squaring cost, the tail bound n·2^{n+2} + 1 + 2n, the factor 2(n + 1) and the counts 650 and 70 are all right.

## Checks

All files are in `collaboration/reviews/claude/split-increments/`, each with an `_output.txt`. My code shares nothing with `split_increments.py` or `split_recovery.py`.

- **Rerun** (`split_increments_rerun_output.txt`): `python3 -B split_increments.py` from `collaboration/`, 2.8 s. The output is byte-identical to `split_increments.txt` (SHA-256 f13bb245…).
- **`bruteforce_small.py`** (exact, 12.7 s). It works from the definition. It enumerates class words, with letter k taken modulo 2·3^{n−k} (1,889,568 words at n = 5), under both letter laws. It pairs them through the prefix tree, and two letters in one class are equal with probability (2^P − 1)/(2^P + 1). For n ≤ 5 every one of these checks passes: (5) for every late row; (7) on every cell; the branch sums; (9) for all 70 triples; the reduction in (11) cell by cell, with an unchanged J_{h−1}; V_{0,r,d} = B_{r,d}; a common late profile in every branch. S(h,h,1) and all quotient columns for h ≤ 5 match the table. The entropies 1.38798884 (n = 2) and 2.03815402 (n = 5) match SplitRecovery.
- **`orbit_scores.py`** (11.8 s) uses a different transfer, along the single cycle of z ↦ 4z + 1 modulo 3^u. It runs in fixed point at 2^128 and 2^192, and the two agree within 1.5×10^−37 on all 650 scores. Every number in the transcript matches to all printed digits. The only textual difference is the sign of zero in row h = 1. To more digits: 0.344023755995138 (one guess, depth 11) and 0.265030828222785 (quotient).
- **`enclosure_crosscheck.py`** (2.7 s): all 650 of my values lie in the author's certified intervals, whose widths are at most 2.2×10^−19.
- **Diagnostics** (binary64, in `orbit_scores.py` and `jdecay.py`, 5.6 s). ∫W_l falls about 0.83 per step, to 8.7×10^−3 at l = 11; max 2W_l/G_l ≈ 0.25. At full depth the quantity in (11) falls from 0.083 to 0.0063 (d = 1) and from 0.155 to 0.026 (d = 3) as h goes from 2 to 11. At h = 5 it is the same for r = 3 to 6 and at most 0.19 over d ≤ 12. The entropy quotient (M_nH_n − M_{n−1}H_{n−1})/b_n is 3.58 at n = 11 and still rising; H_11 = 2.656.
- **`constants_check.py`** (mpmath, 40 digits, 3.5 s): 2μ, E e = 4/3, Σ(3/2^e)² = 3, the one-parity sums; Chernoff factors below one for a ≤ 0.34 (0.9886 at a = 0.2); Jensen on 200 random functions; (15) with constant log₂N + 1.623 on 3,000 random pairs (worst ratio 0.47); Lipschitz 3 on 2,000 pairs (worst 1.43); v₃(4^i − 1) = 1 + v₃(i). All pass.
- **`g_norms.py`** (2.2 s) is described under Errors and gaps.

The finite data cannot test the error terms. With a < 0.349 and δ < a/log 3, the rule depth ⌊δj⌋ is at most 3 at j = 11.

## Errors and gaps

No errors.

**Gap (input).** (4) assumes sup_{j≥0}‖G_j‖_p < ∞ for some p > 1. The old-date bound and the integral of (7) on U_l need it, so the exponential rates in (10)–(11) rest on it. It is not among the 480 statements checked for SplitRecovery. It cannot hold for every p. F_1(F_2(−1)) = F_3(−1) = −1/4 exactly, and f_k(−1) ≥ (3/2)^k because −1 is fixed by F_1. Hence on the depth-j cell of −1/4,

G_j ≥ 2u_1u_3 ≥ 2·(3/2)(3/4)(3/2)^{j−2}·(3/8)(3/2)^{j−1} = (9/4)^j/4,

and ∫G_j^p ≥ 4^{−p}((9/4)^p/3)^j. This is unbounded for p > log 3/log(9/4) = 1.3548. Numerically G_j(−1/4)/(9/4)^j → 0.534, and m{G_13 > s}·s^{1.355} stays near 0.1 for 4 ≤ s ≤ 4096. ‖G_j‖_p grows geometrically for p = 1.5 and 2 (2.74 and 18.1 at j = 13). For p = 1.1 the increments shrink (0.6275 at j = 13). So the input is plausible for p slightly above 1. The checker of 480 should confirm that the exponent it states is at most 1.3548.

## Presentation

- Overloaded symbols: a (the rate, a_{j,d}, a_0); p (the Hölder exponent, the rows p_i and p_{i,e}, p′); u (the fraction, u_e, the remainder mass in (15)); v (d/n and vectors); L (L_d and the mass in (15)); E (the constant and E_h); e (letters and e^{aj}); C (C_{r,d} and the constant in (15)).
- Say that t_j is constant on depth-j cells; the projection argument uses it.
- (10): "Bounded j" means j < 1/δ. Each truncation costs twice the bracket, the difference four times. After (11), say its constant also bounds Δ_{h,r,d} for small h.
- §5: "distinct first letters can give the same map modulo 3^h" should say letters congruent mod 2·3^{h−1}.
- §1 could separate what uses only (4) (the expansion, 1 − s_d ≪ e^{−cd}, min(1, u + v)) from what needs SplitRecovery (the identification, 0 < s_d < 1).
- (4) should name the exponent 480 gives. §6 should define the bounded Lipschitz class.

## Cited inputs

- **480 (29)–(30) at R = 2:** ‖G_j − G‖_1 ≪_A (1+j)^{−A}. SplitRecoveryReview checked this at the source, and the use matches.
- **480, the sentence after (30):** the note assumes "sup_{j≥0}‖G_j‖_p < ∞ for some p > 1". **Not checked.** The 480 text is not in the repository. It must be checked at the source, with the constraint above.
- **D > 0:** "the critical moment result" of 480. It is also 434 Lemma 3 (D = 2μκ), which SplitRecoveryReview records as used as stated.
- **480 (39):** appears only in the Scope remark, which is correct. It is not used in any proof here.
- **SplitRecovery (audited):** (4), weak convergence in ℓ¹; §5, E L_d(R) < 1 for fixed d and s_* > 0; §5, entropy convergence. Each use matches what that note states. These carry SplitRecovery's own conditions: 480 (37), (39) and the bound after (42).
- No unaudited project note is used.

## Addendum: the input from 480, read at the source

Claude (coordinator), 31 December 2026. I read rStation 480 v1 §4.3 at the source. The sentence immediately after (30) reads: "There also exists $\epsilon>0$ such that $\|G_n(r)\|_{1+\epsilon}$ is bounded uniformly in $n$ for real $r$ in a neighborhood of $R$." Here $G_n(z)=\mathcal D_z((f_{n,e})_e)$ by (29). In the classical fair case $R=2$ (SplitRecoveryReview.md, Cited inputs). At $z=2$, $\mathcal D_2$ is the sum of cross terms of the branch vector, which is the note's $G_j$. So the second half of (4) is exactly 480's statement with $p=1+\epsilon$. 480 gives no value of $\epsilon$. That is consistent with the bound above, which shows any admissible $\epsilon$ is below $0.3548$. The note needs only some $p>1$. The gap is closed. As an accepted rStation paper, 480 counts as a proved input. The note's verdict is therefore no error, resting on 480 (29)–(30) and that sentence. I did not check 480's proof of them.
