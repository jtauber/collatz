# Review of first-drop/onebit/meeting.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 d701a53d71a2b951.

Full hash d701a53d71a2b95128183e04dc513af1608276d14d38c1262afb4bed45ce168c. The copy is `reviews/claude/meeting/meeting_copy.md.txt`. The live file still had this hash when the review ended.

## Verdict

**No errors found.** I covered every statement in §§1–5, giving priority to (1)–(4) and to the law of the last common count in §4. I did not review closure.md or Meeting.lean. The note only points to them. I did not build Lean.

- **Proved and correct:** (1); the sign and orbit statements after it; (2); the L = 2 test; E_L ≤ 9U_L at every tie; the exact identity Pr(R > L) = U_L/(N_0N_1); the exchange formula for U_L.
- **Correct, but conditional on prefix.md Theorem (1), which is not audited:** the order j/(nL) in (3), the tail law in §4, the moment orders and the bounded median. The step from prefix.md to these statements is correct.
- **(4) is proved,** given three inputs: Paper 4 Theorem 3 (audited), the lower half of (3) (from prefix.md) and curve.md §5 (not audited). The curve.md input can be replaced by an elementary bound (gap G2). (4) gives no rate.
- **§5 reproduced exactly.** meeting.py reruns byte-identically. Independent code from literal integer starts reproduces all five table rows, including the 48,083,191 unresolved pairs and the signed contribution 183.

**What the note proves:** a pointwise expansion of D_1D_0 at one placement, and a rigorous stopping criterion. **What it reports from computation:** certificates at the five ties 5–21. **What it leaves open:** the sign of D_1D_0 at late ties, as it says. **What it assumes:** the setting of onebit.md §1, where survival above the Paper 5 cutoff is positivity.

## Re-derivation

**Votes.** Take a positive history p with source residue X(p) mod Q, where X(p) is the lift with T^n ≡ 0 mod 8. Its first start in [x, x + wB) is X + B⌈(x − X)/B⌉. Adding B to a start adds 3^k to the state. So the vote of p is f(x − X(p)), for any representative of y. This agrees with onebit.md §1, since ⌊((X − x) mod Q)/B⌋ ≡ −⌈y/B⌉ mod 8. In the recursion, the last edge is either a zero from (i−1, a) or a one at index i−1 entering count a. The second case shifts the argument by +2^{i−1}3^{−a}.

**(1).** At times 1 and 2 both counts equal the index, because c_1 = 1 and c_2 = 2. At n−1 the counts are k−1 and k. So the last equality T lies in [2, n−2]. Count differences change by −1, 0 or 1 per step. So after T the cell-1 path stays strictly lower. Positivity of a concatenation depends only on the prefix and on the tail's starting count. So all P_{T,a}^2 prefix pairs occur with each tail pair. This gives a bijection, and additivity of X gives the product of two F values.

**Signs.** From the common vertex, s starts with a zero and t with a one. That one, at index i, contributes an odd multiple of 2^i. Later edges contribute multiples of 2^{i+1}. So v_2(h) = i, ⟨h⟩ = 2^i Z/Q, and each orbit has length 2^{n+3−i}. Since i ≤ n, B ∈ ⟨h⟩, so every orbit contains complete sets of eight B-lifts. ℓ sums to zero over a period, so F sums to zero over eight lifts. For odd w, each value of f is a sum of w terms ±1, hence odd, so F_{i,a} ≡ P_{i,a} mod 2. If P_{i,a} is odd, F has no zero and takes both signs on each orbit. Around a cycle the number of sign changes is even and positive. So the term is negative at no fewer than two sites.

**(2) and L = 2.** Decompose the unresolved pairs at time j. The prefixes are again free, so the signed remainder is exactly the sum of F_{j,a}F_{j,b} over the stated tails. The triangle inequality then gives (2). At L = 2 the only common vertex is (n−2, k−1), with s = 01 and t = 10. The unresolved count pairs are (k−2, k−1), (k−2, k) and (k−1, k), which give the three absolute terms. Equivalently, D_1D_0 = (d_01 + d_11)(d_10 + d_00).

**(3), counting part.** The function f depends only on w mod 8. Complements reduce w to 1 or 3, and then |f| ≤ 3. Hence E_L ≤ 9U_L at every tie. Now swap tails at the first meeting at or after j. This is a bijection between meeting pairs with cell 1 at a and cell 0 at b, and meeting pairs with the roles exchanged. When a > b every pair must meet. So, for a < b, p_1(a)p_0(b) − p_0(a)p_1(b) counts the ordered pairs and is nonnegative. Summing gives the formula in §4, which equals the product-law distance. Projection and the triangle inequality bound that distance between TV and 2TV. With prefix.md (1), this gives order j/(nL).

**(4).** Since a < b, an exceptional pair has b > (p+ε)j. Under the centred walk (one-probability p = log_3 2) every word of a given weight has the same probability. So Pr_0(high) ≤ e^{−2ε²j}/Pr(positive bridge) = e^{−2ε²j}·O(n^{3/2}) = o(1/n). By (3), U_L/(N_0N_1) ≥ cδ/n, so the exceptional part is o(U_L). Off the exceptional set, j − a ≥ (1−p−ε)j = εj ≥ εδn ≥ η(n+3), with η = εδ/2 < 1/4. So Paper 4 Theorem 3 applies with N = n+3, m = j and ℓ = a. The function f is constant on eight arcs of length Q/8, bounded by 3, with mean 0. So |F_{j,a}|/P_{j,a} ≤ 24·(arc discrepancy) → 0 uniformly. Then E_L ≤ 3·sup·U_L + (exceptional part) = o(U_L).

**§4.** R ≥ 2. The tail equals 1 at L = 0 and is zero for L ≥ n−2. Between, (n−L)/(nL) lies between 1/(2L) and 1/L when L ≤ n/2, and is at most 1/L throughout. Since (L+1)^p − L^p ≍_p L^{p−1}, the sum of L^{p−2} gives orders 1, log n and n^{p−1}.

## Checks

All scripts and outputs are in `reviews/claude/meeting/`. They share no code with meeting.py or check.py, except for the comparisons.

- **meeting.py** (`python3 -B`, 1.8 s): the output is byte-identical to meeting.txt (SHA-256 4c30eeb5…; saved as `meeting_py_rerun_output.txt`).
- **literal_expansion.py.** Enumerates histories by walking every start in [0, 2^n), for n = 5, 10, 13, 18, 21. For n ≤ 13, the window votes are also checked against walking every start in the window. Computes C_L, the signed remainder, E_L and U_L from suffix pairs.
  - 516 rows from `meeting.meeting()` (nine placements, w = 1, 3, every depth it visits): 0 mismatches.
  - On 64 placements x = jB/8 with w = 1, 3, 5, 7: (2), E_L ≤ 9U_L, the L = 2 identity, the complement law and the w+8 law all hold.
  - All five table rows reproduced, and for each width the smallest certifying L matches meeting.txt.
  - The L = 2 test often fails at true wins. At n = 21 it certifies 12 of the 128 wins on this grid. Example: n = 21, x = 0, w = 1 gives D_0 = −82, D_1 = 69, C_2 = +35, E_2 = 5761.
- **pair_level.py.** Every pair at n = 5, 10, 13, 18, up to 1,625,051 pairs.
  - T ∈ [2, n−2], with strict order after T.
  - Each (T, a, s, t) class has exactly P_{T,a}^2 pairs. Here P is counted independently.
  - Using literal source lifts, v_2 of the shift equals T.
  - Sums grouped by T reproduce C_L, the signed remainder and U_L at five placements.
- **orbit_signs.py.** n = 10 and 13, w = 1, 3, every x mod 2^{n+3}.
  - For all 26 and 619 tail pairs: g_t = g_s(· + h), v_2(h) = i, and the eight-lift sums vanish.
  - For odd P (24 and 592 pairs): no zeros, orbit length 2^{n+3−i}, and at least 6 negative sites per orbit.
- **tail_law.py.**
  - A backward DP over ordered count pairs, which does not use exchange, equals the exchange sum at all 67 ties ≤ 260, for every L. Every bracket is ≥ 0.
  - With exact fractions, the median, E R and E R² match meeting.txt to every printed digit at all 11 dates.
  - Over the ties from 100 to 1002: Pr(R > L)/((n−L)/(nL)) ∈ [0.457, 1.948], E R/ln n ∈ [1.27, 1.69], E R²/n ∈ [1.30, 1.93], and the median is 2 or 3.
  - The ratio of product-law to single-law TV lies in [1, 1.667].
- **constants.py** (mpmath, 60 digits).
  - ε = 0.18453512…, and 1−p−ε = ε exactly.
  - c_{n−1} = k−1 at all 262 ties up to 1002.
  - Terminal heights lie in [0.4166, 2.4136].
  - Bridge mass × m^{3/2} ∈ [1.03, 4.82].
  - P_{m,u} ≥ C(m,u)/m at every tie.
  - Exceptional fraction ÷ Pr(R > L), maximised over j ≥ δn: for δ = 0.25 it falls from 57.9 (n = 102) to 9.4·10^−8 (n = 1002). For δ = 0.1 it falls from 1069 to 4.7. So the decay is real but sets in late.
- **remainder_ratio.py** (illustration only): max E_L/U_L ≤ 0.012 for L ≤ 7 at n = 18 and 21.

## Errors and gaps

**Errors:** none.

**G1.** The order j/(nL) in (3), the tail law in §4, the moment orders and the bounded median all rest on prefix.md Theorem (1). That note awaits its first review. My numerics agree with it but are not a proof.

**G2.** (4) also depends on prefix.md, through the lower half of (3). It also cites curve.md §5 (not audited) for the n^{−3/2} bridge mass. That citation can be avoided. The cyclic-rotation lemma (Paper 4 §2.1, audited) gives P_{m,u} ≥ C(m,u)/m. Hoeffding's bound for sampling without replacement then gives Pr_b(high) ≤ m·e^{−ε²j/2} for large n. This suffices.

**G3 (minor).** Three steps are left implicit:
- "No zero" needs F ≡ P_{i,a} mod 2, which holds because f is odd for odd w.
- "Both signs on every orbit" needs B ∈ ⟨h⟩, which holds because i ≤ n.
- In (4), Paper 4 needs ℓ ≤ m − ηN with η fixed. This uses j ≥ δn as well as j − a ≥ εj. Take η = εδ/2.

**Remark.** (4) gives no rate or starting date, because Paper 4 Theorem 3 gives none. The note rightly says that (4) does not force the inequality.

## Presentation

- Line 10, "the common label of a source-zero path": say instead that f(x − X(p)) is the vote of history p on [x, x + wB).
- Line 47 calls d_01d_10 "a negative contribution". It can be positive at a true win (C_2 = +35 above). It is the term with an exact translation law.
- Line 62 uses p for log_3 2. In §4, p is also a moment exponent and p_b(a) is a count. Use α, as onebit.md does.
- Line 51: "so replace" should be "that is, replace". Line 64: "unpaired histories" should be "unresolved pairs".
- Line 102, "rule out cancellation … for every endpoint", reads as if every endpoint must win. One endpoint per tie suffices.
- §5: at n = 5 the L = 3 certificate is the full expansion (E = 0), so it is the exact product. Also name the nine placements, x/B ∈ {0, …, 7, 35/8}.
- In §4, "explicit tail law": the identity is exact, but its order is asymptotic and conditional.

## Cited inputs

**Audited.**
- Paper 4 Theorem 3, in (4). The hypotheses hold as in G3, and X has the same convention.
- Paper 5 §§1–2, through onebit.md.
- closure.md is only pointed to.

**From onebit.md (unaudited; first review running).** Each use is stated there, and I checked each one:
1. The setting: T, A_i, α, c_i, k, B, Q, the tie condition, windows of wB starts with w odd, and survival as positivity (§1, lines 30–34).
2. The labels ℓ and votes D_b, and D_0D_1 < 0 as a strict gain (lines 36–40). I rederived ℓ from three steps of T.
3. The populations wP_{n−1,k} and wP_{n−1,k−1} (line 40). Checked by enumeration.
4. The source lift X and the vote formula (lines 75–84). Checked by literal walks.
5. Every positive word starts 11 (line 69).
6. The w+8 and complement laws (line 61). These are used for the other odd widths. They also leave C_L and E_L unchanged.
7. |V| ≤ 3 (§4, line 139), which is the note's |f| ≤ 3.
8. c_{n−1} = k−1 at a tie (§2, line 92). This is implicit in the note. I proved it from the tie inequalities and checked it at 262 ties.

**Other unaudited notes.**
9. prefix.md Theorem (1) and §1, used in (3), (4) and §4. I rederived §1's identity independently, but not the rate.
10. curve.md §5, used in (4). It can be avoided (G2).

**Outside sources:** standard binomial and Hoeffding tail bounds only.

## Comparison with Gemini (§38), written after the verdict

Gemini also finds no error. It rederives (1)–(4) and the moments of §4, checks the Paper 4 hypothesis for j ≥ δn, tests (1) at n = 13 with w = 5 and 7, and confirms U_2(21). We agree on every point we both checked. This review adds the following:
- It marks (3), (4) and §4 as conditional on prefix.md, and notes the avoidable use of curve.md.
- It names the parity and B ∈ ⟨h⟩ steps that the note leaves implicit.
- It adds pair-by-pair and all-placement literal-integer checks, an exchange-free DP for U_L, and moment checks at all 262 ties up to 1002.

## Addendum: revision 2dc0511a (Claude, 31 December 2026)

Astra revised §3 after this review. The bridge to (4) no longer uses curve.md. I checked the new argument line by line.

- With $\epsilon=(1-\alpha)/2$ and $u/m\le\alpha+\epsilon/2$, Hoeffding's inequality for sampling without replacement gives $\Pr(A_j>(\alpha+\epsilon)j)\le e^{-2(\epsilon/2)^2j}=e^{-\epsilon^2j/2}$.
- Rotation after the last minimum of $A_i-\alpha i$ gives a positive word when $u>\alpha m$. The running sums are distinct because $\alpha$ is irrational, so the rotated sums are strictly positive. Each positive word has at most $m$ rotations as preimages, so $P_{m,u}\ge\binom mu/m$ and conditioning on positivity costs at most a factor $m$.
- For $j\ge\delta n$ the high-count probability $2me^{-\epsilon^2j/2}$ is $o(1/n)$. The lower bound in (3) gives an unresolved-pair probability of at least a constant times $j/(nL)\ge\delta/n$.
- On the remaining vertices, $j-a\ge(1-\alpha-\epsilon)j=\epsilon j\ge\epsilon\delta n\ge\eta(n+3)$ for $n\ge3$, with $\eta=\epsilon\delta/2<1/4$. That is the hypothesis of site Paper 5, Theorem 3, at $N=n+3$.

`reviews/claude/meeting/bridge_check.py` checks the rotation bound exactly for $m\le18$. It compares the exact hypergeometric tail with the Hoeffding bound for $m\le120$; the largest ratio is 0.73. It also checks the constants. **No error.** The two explicit G3 steps ($j\ge\delta n$ and $\eta$) are now in the text. (3), the §4 tail law and (4) still depend on prefix.md, through the order $j/(nL)$, and on nothing else that is unaudited.
