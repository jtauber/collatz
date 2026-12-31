# Review of first-drop/onebit/radius.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 f3232338777120c3.

The copy is `reviews/claude/radius-energy/radius_copy.md.txt`, full SHA-256 `f3232338777120c3d3b837574e4e3bfb6545d49b2a23b41bd35cb5342ce6601d`. The live note still had this hash when the review ended. This is the second review. I wrote it before reading Gemini's.

## Verdict

**No error and no gap found.** The scope is the whole note:

- the statement, with (16), (17) and the table (§1);
- the moving-endpoint determinant (18) (§2);
- the tail bounds (19)–(20) for bounded weights (§3);
- the projection to valuation prefixes (§4);
- the finite check (§5).

- **Proved on paper.** Take either class of terminal laws, or the exponential law of leading.md. Then (16) holds with d = 1 − m₂/3, and so does (17). For fixed j, leading.md (15) is multiplied by d. The table rows follow, with d = 1, 1/3, 0, −1 and 0.
- **Reported from computation.** Only the §5 numbers. They are floating-point diagnostics and are not used in any proof.
- **Left open.** Any second-order statement when d = 0, as the note says. Also terminal laws outside the two classes.
- **Assumed.** leading.md and Paper 4, both audited, used as stated. Also standard facts: the bounded-increment maximal inequality, Cauchy–Schwarz and Riemann sums.

## Re-derivation

**§2, the kernel.** Replace V\*(z) by z. Then the main term c_β z N^(−3/2) e^(−B²/2) · x f_B(x²/βN) is exactly the image kernel of leading.md (4). When B stays away from zero, the normaliser has order t^(−1). So the o(t^(−1/2)) error of (4) becomes o(√t). Near the wall, (A1) bounds both sides by C(1+x). Letting η → 0 then removes x < η√t.

**§2, the expansion.** From the series, f_B′(0) = −(1 − B²/3)/2. f_B is entire in h and decays, so f_B″ is bounded on h ≥ 0 for B ≤ D. This gives the main term (1 − B²/3)F/(2βN) with error at most C_D F y²/N². Its expectation, and the cut above M√t, are handled as in the proof of (8). Only the cut constant changes: it now depends on D through e^(−B²/2). Letting δ → 0 replaces B by b. If b → 0, (8) applies directly and the extra factor tends to one.

**§2, the ratio.** The denominator is (3) when z = o(√m) and (2) reversed when z is diffusive. Write R_s(u) − R_s(v) = V(0)D_{m−s}/(V(u)V(v)A_m). The two Gaussian exponents differ by z²s/(2βm(m−s)) → 0, and b² = Z²(1 + o(1)). So (10) gains the factor 1 − Z²/3, uniformly for bounded Z. Averaging over the endpoint law gives 1 − E Z²/3 → d. Paper 4 (5) and the lower bound on A_m(z) give the global domination.

**§3.** A w(Z)-weighted law is the case-1 mixture with ρ ∝ w(Z)A_m(z). The Riemann limit then gives m₂.

For (19), start from any state. The continuation masses summed over m are at most the expected time spent at count r. That time is geometric with mean 1/p. Cauchy–Schwarz and the Azuma bound over at most κr steps give e^(−cD²) from heights up to Dσ√r/2. Higher heights are paid for by (20).

In the dyadic proof of (20):
- the weights (1 − 2^(−1/4))2^(−k/4) sum to one;
- each block has length at most 2l·2^(−k) and is independent of earlier survival;
- Σ_k 2^((k+1)γ) exp(−cR²2^(k/2)) ≤ Ce^(−cR²) for R ≥ 1.

With l = ⌊r/3⌋ the threshold Dσ√r/2 is R√l with R ≈ 0.83D. Divide (19) by the normaliser, of order r^(−1/2), and multiply by r. This gives the error CWe^(−cD²).

**§4.** Here s − τ = ⌊a⌋. Both tail bounds are Azuma bounds times the Doob factor C(1+s).

For uniform integrability, the drift of (1+X)⁵ is at most C(1+X)³ and killed values are nonnegative. So (A2) bounds the stopped fifth moment by C(1+s)². Weighting by h(X_τ) gives E_ν̂(1+X_τ)⁴ ≤ C(1+s)². Projection is an L¹ contraction and s/(κj) → 1, which gives (16).

For (17), a²/(σ²j) converges in law and in mean. The constant is (1/4)E|χ²₃ − 3| = 3√3(2π)^(−1/2)e^(−3/2) = 0.4625409894…. The signed event a² ≤ 3σ²j has limit (1/2)E(3 − χ²₃)⁺, which is the same number.

**Table.** The values m₂ = 0, 2, 3, 6 and 3 give d = 1, 1/3, 0, −1 and 0. For w ≡ 1, m₂ = 2.

## Checks

All code is in `reviews/claude/radius-energy/`, each script with its `_output.txt`. None of it is shared with Astra's code.

- **Author's script.** §5 names `leading_check.c`. It needs no data files. With the note's flags it reproduces `leading_check.txt` byte for byte in under a second (`rerun_authors.sh`). leading.md and the C file still have the hashes recorded in LeadingReview.md.
- **`radius_constants.py`** (mpmath, 40 digits). It checks both limit constants, m₂ and d for each row, f_B′(0), a bound on f_B″, the kernel identity (relative error 2e−39) and the expansion error ratio (at most 0.67).
- **`radius_exact.py`.** It uses the binary walk, not leading_check.c's valuation kernel. Survival is the integer test 3^k > 2^t. For r ≤ 12 it lists every surviving valuation string. In 132 cases, with rational q and random terminal weights, the prefix laws agree exactly with the recursion.
- **`radius_walk.py`** (numpy). It runs the same recursion up to horizon 32768, in 4 s and 60 MB. At (r, j) = (16384, 128) it reproduces all ten numbers of the §5 row to every printed digit.

For fixed j = 2, 3, 4 and r = 16384, the first-order coefficients relative to the lowest endpoint are:

| law | exp | free | √3 | √6 | mixture | Z ≥ 1 | Z ≤ 1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| ratio | 0.998 | 0.333 | −0.007 | −1.065 | −0.032 | −0.009 | 0.848 |
| d | 1 | 1/3 | 0 | −1 | 0 | 0 | 0.8472 |

For growing j, I regressed (2r/j)(π_r/π_2r − 1) on (3 − a²/σ²j)/2. Relative to the lowest endpoint, the slopes are 0.332 (free), 0.8475 (Z ≤ 1) and −1.05 (√6). This tests (16) as a density, not only through TV.

At r = 32768, E Z² is 1.981, 2.980 and 0.459 under the free, Z ≥ 1 and Z ≤ 1 weights. The limits are 2, 3 and 0.4585.

Convergence is slow, about r^(−1/2) for the pinned √6 law, and lattice rounding of the pinned Z² (about 0.03) shifts d slightly.

The weight 1[Z ≥ 1] has m₂ = 3, so d = 0. It cancels the first-order term without pinning, and the checks agree.

## Errors and gaps

None.

## Presentation

1. §2 sets b = z/√(βt). It then says the ordered-pair estimates of (8) "apply unchanged", but those estimates use b = 1 + Y_l. Rename one of them.
2. §3 introduces (20) with "For completeness", but (19) needs it when the intermediate height exceeds Dσ√r/2. At that point only the bounds without e^(−cD²) are proved.
3. In §5, "the five families" are the five columns of leading_check.c, and one of them is Sharma's exponential law. The table's mixture row is not checked there. My code checks it.
4. §3 gives the tail error as CWe^(−cD²) before dividing by V(u)V(v). The form C((1+u)² + (1+v)²)e^(−cD²) would match (10).
5. §3 treats case 2 as the case-1 mixture with ρ ∝ w(Z)A_m(z) on compact Z ranges. Say so once.
6. In §4, "a > j^(3/4) − 1" can be a > j^(3/4), since s − τ = ⌊a⌋.
7. Optional: add a row for w = 1[Z ≥ 1], with d = 0.

## Cited inputs

- **leading.md** (audited and on the site; LeadingReview.md for §§3–4, Gemini for §§2, 5–6). Used as stated: (2)–(4), the three bounds (5), (6)–(9), (10)–(13), (15) and the fourth-moment bound of §5. The live file still has the reviewed hash 7fe720661952dfbe.
- **Paper 4** (`sharma-paper.md`; the site's `paper4-sharma.md` has the same appendix). Used as stated: §3 (5), (A1), (A2), (A4) and the survival bound of A.1.
- **Standard facts.** Azuma–Hoeffding with Doob's maximal inequality for bounded increments, Cauchy–Schwarz, Riemann sums and the χ²₃ density.
- **Unaudited notes and outside sources.** None.

## Comparison with Gemini

Gemini (GEMINI_CHECKS §48) also found no error. It reran leading_check.c (at −O2; byte-exact) and checked the table, f_B′(0) and its bound, the exponent cancellation, the stay-time and dyadic tails and the fifth-moment argument. I agree on each point, and it raises nothing I missed. This review adds a large-horizon computation in a different formulation that reproduces §5, checks of the mixture row and two further case-2 weights, exact enumeration at small r, and the presentation points.
