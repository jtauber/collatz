# Review of ShortClock.md, HalfClock.md and FiniteCover.md

Claude (review subagent), 31 December 2026. Copies reviewed: SHA-256 4132dbafddbe160e (ShortClock.md), 058841f58df73629 (HalfClock.md), f68fee446fb3757a (FiniteCover.md). Script `finite_cover.py`: e3ec3f34c1235674. The live files were unchanged when I finished. Copies, scripts and outputs are in `reviews/claude/clocks/`.

## Verdicts

- **ShortClock.md: no error found.** Scope: §§1–3, the claims (1)–(4) and (S) for every n ≥ 0, the threshold n = 329, the clock coefficient 0.64251… and the n = 512 remark. §4 and (5) are conditional on CrossingWindow.md, which I did not review. I checked only §4's arithmetic, and it is consistent.
- **HalfClock.md: no error found.** Scope: the whole note. H_n ≤ 512F(n) holds for every n ≥ 0, and it beats 2^n exactly from n = 31.
- **FiniteCover.md: no error found.** Scope: the method of §§2–4, all 36 table entries, the two decimal ratios at n = 512, and both claims of §5's "separate calculation".

Recommendation: all three audited, except ShortClock §4 and (5), which stay conditional on CrossingWindow.md. There are four small unwritten steps and some presentation points. None affects a statement.

From the audited Paper 2 I use only the definitions (§1), the atom argument (§3.1), the parity bijection, affine identity, tilt identity and paired barrier (§3.2), the restart principle (§6) and §6.1 with (6.1).

## ShortClock.md

At 60 digits p = 0.6309298, θ = 0.9499555, ρ = 0.5849625 and γ₀ = 0.4880771. The clock coefficient is ln 2/ln(50/17) = 0.6425111 (Paper 2: 0.8547556). 2^29 F(n) < 2^n first holds at n = 329, with increasing margin. J_*(512) = 4, so the clock is 2048.

**(1).** Confirmed. Paper 2 §3.1's mixture gives atoms at most (2(1−p)(1+l))^{−1/2} = 1.1640/√(1+l) < (7/6)/√(1+l). One step lowers S by at most p and the allowance rises, so Y_τ > −1. Optional stopping gives E[Y_l 1_{τ>l}] ≤ a + 1 + 2E ln(1+τ∧l). Since ln(1+t) ≤ Σ_{j≤t} 1/j, the last expectation is at most Σ_{j≤l} P(τ > j−1)/j, and the inductive bound applies at j − 1 < l. First term plus integral split at D² gives 3 + 2 ln D (exact sum at D = 180: 12.963 against 13.386). At a = 0, 7 + 4 ln 180 = 27.77 ≤ 36, and the derivative 1 + 4/(a+30) is at most 17/15 < 6/5. In the triangular step the first term is D/(2√(1+l)). Given m bits, Y_l lies on a translated unit lattice, so the second term is at most P(τ>m)(1 + h/2)(7/6)/√(1+l−m). With (1+m)(1+l−m) ≥ (1+l)²/4 and √(1+l) > D ≥ 180 the total ratio is at most 0.9796.

**(2).** Confirmed. A passed test gives S_i > −12p − pδ − 1.8205 ln(1+r_i), with 12p = 7.571. An untested odd position follows a tested even one (or 0) and loses at most p, and 13p = 8.202 < 9. The last ⌊n/3⌋ positions are all tested, since 2K ≤ n/6 + 2. There S_{n−i} − d > −12p − d′ − 2 ln(1+i) ≥ −8 − |d′| − 2 ln(1+i). The three segments are disjoint, and the middle count is forced given k and the outer bits. Each length plus one is at least (1+n)/3, and 42 · 3^{3/2} = 218.24 < 219.

**(3).** Confirmed. At most eight lattice points lie in (−8, 0), each costing at most (38+j)(100/58)^j with j = ⌈|d′|⌉. The tail is at most Σ(39+m)ρ^m. The bound is 8307.0 < 8400 (7839 with exact ρ at the worst offset). ρ^d = ρ^{d′}2^{γ₀δ}, and 219 · 39 · 8400 = 71,744,400 < 2^27.

**(4) and (S).** Confirmed. At j = 0, 1 − θ − 1/16 = −0.012456, and max (1+n)^{3/2}2^{−0.012n} = 544.9 < 2^14. Below 128, max 2^n/F(n) = 2^{16.86}. δ = 2.045P ≤ 0.0435n ≤ n/15. The three margins are 2.045γ₀ = 0.99812, 2.045p/39 = 0.0331 and 2.045θ = 1.94266 > 33/17 = 1.94118. Paper 2's coefficient in (6.1) is 32 · 2^{−10θ}(1 + 1/(2θ−1)) = 0.0933 < 1/8. P_{j−1}(ℓ_i) ≤ (50/17)P since ℓ_i ≤ n, and Z(cP)/Z(P) ≤ c · 2^{(c−1)P}. The budget is 1/2 + 50/136 = 0.868. The induction is on j uniformly in n, so sizes below 128 fall in the trivial case. At J_*(n), P ≤ 1/2 and Z(1/2) = 1.4584 < 2.

**Choice of clock.** γ₀/(θ+γ₀) = 0.339406, as stated.

**§4 (conditional).** 39/0.41 + 0.59/0.41² = 98.63 < 128. 219 · 39 · 128 = 1,093,248 < 2^21. max (1+s)²2^{−s/160} = 13,881 < 2^15. θ/32 = 0.0297 > 1/36. 2^36 + 1 + 24.125 · 2^29 = 2^{36.25} < 2^38. For t < 32, (3) at δ = 0 leaves at most (2^27 + 1)F(n) starts avoiding halving at n ≥ 128, below 2^{38−31/18}F(n).

## HalfClock.md

**Threshold.** At n = 31, 9 − 1.5 log₂ 32 = 1.500 < 31(1−θ) = 1.551. At n = 30, 1.569 > 1.501.

**§1.** Confirmed. θ − 0.65 = 0.29996, and (1+n)^{1.5}2^{−0.2999n} is 0.288 at 31 and decreasing, so fewer than F(n) positive starts lie below 2^{0.65n}. The affine identity gives T^i x = 3^{S_i}x + c/2^i with 0 ≤ c/2^i ≤ (3/2)^{a_i} − 1. If S_i ≤ −0.64 then a_i < pn and (3/2)^{a_i} ≤ 2^{(1−p)n}. For x ≥ 2^{0.65n} this gives T^i x/x < 0.49505 + 0.00244 < 1/2.

**§2, atom.** Confirmed. For l ≤ 15 the maximum of (1+l) · atom² with the printed decimals is 0.79615 (l = 1). The decimals enclose p and 1 − p. For l ≥ 16, k = ⌊(l+1)p⌋ and u ∈ (0.6079, 0.6705]. Maximising over the bias gives P(Bin(l,p) = k) ≤ C(l,k)u^k(1−u)^{l−k} = [r_l/(r_k r_{l−k})]/√(lu(1−u)). This is at most 1/√(2πlu(1−u)), since r_l ≤ r_k and r_{l−k} ≥ √(2π). Also r_m/r_{m+1} = (1+1/m)^{m+1/2}/e > 1 by the stated inequality. Finally 2 · 3.14 · 0.81 · u(1−u) ≥ 1.1239 > 17/16 at the worst endpoint.

**§2, (1).** Confirmed. At l = 0, 4CA ≥ 1.8. Optional stopping gives E[(Y_l+U)1_{τ>l}] ≤ a + σP(τ≤l) + P(τ>l)/2 ≤ A. Given m bits, Y_l lies on a translated unit lattice with atoms at most C/√(1+l−m), since l − m ≥ 1. Adding U spreads each atom over a unit interval. The two terms are A/h = 2CA/√(1+l) and P(τ>m)Ch/(2√(1+l−m)) ≤ 2CA/√(1+l). The moment step is sharp: for −S it is an equality while no exit is possible.

**§3.** Confirmed. Front: a = 0.64, A = 0.64 + p = 1.27093. Back: a = 0.64 + d ≥ 0, σ = 1 − p < 1/2, A = 1.14 + d. The middle has length at least 1. The lattice sum has the stated closed form. It decreases in f because −ln ρ = 0.53621 and 0.53(0.5 + 0.584/0.416) = 1.009 > 1. ρ^{−0.64} = 1.40941. The coefficient is 503.35 < 504 (499.46 with exact p and ρ). Small starts bring the total below 505F(n). For n ≤ 30, max 2^n/F(n) = 488.64.

## FiniteCover.md

**§2.** Confirmed. (3x+1)/2 ≡ 2 (mod 3), and halving preserves a nonzero residue. P_r(k) is the binomial tail. For Q, the sources with a given prefix form a progression of 2^r terms with difference 2^{n−r}, prime to 3, so at most c_r avoid 3Z. The next parity alternates along the progression, because the two lifts of a prefix differ there. The split gives the recurrence, and Q_0 is correct.

**§3.** Confirmed. The real span is below 3^a − 1 + (3/2)^a. For a ≥ 1, (3/2)^a is not an integer, so at most w_a integers occur. For a = 0 the only source is the multiple of 2^n. Each candidate in `cover` is a set of dyadic lengths, each at most 2^n, with total at least w. A fixed a shifts every later label equally, and equal (state, label) pairs stay equal. Clocks fit since n + (j−1)b ≤ jn. The cutoff bound, the previous depth and the split into halves are valid. The code matches the text.

**§4.** Confirmed. For x ≥ 2^q, T^i x/x ≤ 3^a/2^i + ((3/2)^a − 1)/2^q, increasing in a. Each word occurs once per translate. `half_tail` uses this test times 2^{i+q}.

**Table.** My own code reproduces all 36 entries. Each is the largest b with bound below 2^{n−b}. U_5(512)/2^512 = 3.500988 · 10^{−9} and the halving fraction is 5.535755 · 10^{−11}. Both integers equal those printed by `finite_cover.py`. Cylinder subtraction at 512 uses exactly 323 nonempty cells, as §5 says.

## Checks

Scripts and outputs are in `reviews/claude/clocks/`. All exit 0.

- `finite_cover.py` (Astra's): 4.4 s. It passes 680 small intervals and prints the table.
- `crossing_audit.py` (Astra's, SHA-256 1510adb1d1df3ecf): 1.4 s.
- `constants.py`: 66 checks of the constants above at 60 digits (mpmath), 15 s.
- `lemma_dp.py`: exact-law DP of both lemmas (1), for S and −S, 41 s. ShortClock (a ≤ 50, l ≤ 50,000): worst P(τ>l)√(1+l)/D is 0.225, and the worst moment ratio 0.73. HalfClock (eight a, l ≤ 20,000): worst ratio 0.56. Atom times √(1+l) has maximum 0.8923 (at l = 1) for l ≤ 100,000. The mode is ⌊(l+1)p⌋ throughout.
- `survivor_dp.py`: exact integer counts, 6 s. ShortClock's shifted barrier at six sizes from 128 to 1024, each at six shifts up to n/15, including 2.045P_j(n). The words partition 2^n, and the prefix bound and d′ > −8 hold. The worst ratios to (2) and (3) are 2.5 · 10^{−3} and 6 · 10^{−4}. There are at most two failing counts per time, and the class sum is at most 0.0044 against 1/8. HalfClock's flat count uses the exact test 3^{25a+16} > 2^{25i} up to n = 2048. It is 0.037 to 0.071 of 504F(n). On 140,000 random starts above 2^{0.65n}, every start that met the flat barrier had halved there.
- `cover_independent.py`: my own FiniteCover recursion to n = 2048 and depth 5, with tails from `math.comb`, 82 s. An optimal dyadic cover never improves the note's rule. The halving count uses Fraction cutoffs and cylinder subtraction.
- `brute_small.py`: 4 s. Restricted tails against all translates for r ≤ 14 (the count depends only on x₀ mod 3 · 2^r), and the width lemma on 2,700 classes. Image counts at clocks n to 5n on 1,128 translates with n ≤ 12, and halving counts on 256 translates with n ≤ 16. No bound is exceeded.

## Errors and gaps

No errors. Four small gaps, each closable in a line:

1. ShortClock §1 does not write E ln(1+τ∧l) ≤ Σ_j P(τ > j−1)/j, which carries the index shift (also noted for TightBarrier).
2. HalfClock §2 states P(Bin(l,p) = k) ≤ C(l,k)u^k(1−u)^{l−k} only in words. That ⌊(l+1)p⌋ is the mode is standard but not proved.
3. FiniteCover §3 does not write the rounding from the real span to w_a (given above).
4. FiniteCover §5's "separate calculation" has no script in the repository. `cover_independent.py` now reproduces both claims.

## Presentation

- ShortClock §1: "the left derivative" means the derivative of the left side. "Since D ≥ 180" should read "since √(1+l) > D ≥ 180".
- ShortClock §3 could note that Paper 2's factor 32 includes a factor 2 used only for D_*. For W = F half suffices (0.0467).
- ShortClock's "necessary" in "Choice of clock" means necessary for this induction.
- HalfClock's "tilted product law" is the independent Bernoulli(p) law.
- HalfClock's margins are thin but correct: 503.35 against 504, and 1.009 against 1.
- FiniteCover uses J_h without defining it. Its §2 says "the original translate". At a restart this is the cover piece.
- The analytic bounds are loose in practice. (2) is about 10^3 above exact counts at these sizes.

## Uses elsewhere

- **TightBarrier §1.** (1) uses ShortClock §1's stopped moment and sum bound, and HalfClock §2's atom C = 0.9, smoothing and triangular weight. (2) uses HalfClock §3's independence of the end tests at fixed d. All are proved as used.
- **TightBarrier §3.** It uses ShortClock §3's base cases, Z-ratio, clock fit and J_*. The base cases need 545 and 2^{16.86} below 5 · 2^19, which holds.
- **TightBarrier §4, t < 32 halving.** It uses HalfClock's theorem. Starts avoiding halving through n + 2t are among those counted by H_n, and 512F(n) < 2^{34−31/18}F(n). This is exactly what is proved.
- **TightBarrier's opening** says FiniteCover is stronger at the tabulated sizes. True. At clock nJ_*(n), (T) saves −9.8, −5.1, 2.8, 17.1, 44.3 and 97.0 bits at n = 64, …, 2048. FiniteCover saves 3, 7, 14, 27, 54 and 105, the last at 5n ≤ 6n.
- **CrossingWindow** cites the three only in "Companion results" (line 7). Its proofs use none of them; for t < 32 it uses Paper 2. Its remark that they can be reviewed independently is correct. ShortClock §4 depends on CrossingWindow, not the reverse.
- **Not reviewed here.** MultiPathRecordTV.md and MultiPathCrossing.md use HalfClock's theorem for small t. CarrySpectrum.md §11 uses it at τ = 0. SingletonBarrier.md reuses HalfClock §2's Stirling argument.

## Comparison with Gemini's review

I read GEMINI_CHECKS.md §21.3 after writing the above. Gemini also found no errors, and every number we both report agrees (8307.03, 544.88, 0.0933, 1.4584, 0.79614, 503.35, 488.64, 3.500988 · 10^{−9}, 5.535755 · 10^{−11}, thresholds 31 and 329). Differences: Gemini treats ShortClock §4 as verified, while I leave it conditional on CrossingWindow. Gemini checked the FiniteCover profiles to n = 512 and atoms to l = 500. I went to n = 2048 and l = 100,000. I also added exact-law checks of both lemmas, exact survivor counts, brute-force tests at small n, the 323-cell count and the uses elsewhere. Gemini's wording note on HalfClock (retain Y_l + U ≥ 0 with survival to m) is already in the reviewed copy (line 50).
