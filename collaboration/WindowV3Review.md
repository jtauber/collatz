# Review of the Paper 2 version 3 changes (window-finite)

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 b6178d99b731a360; compared with 7e98b168f6eb3ca4.

Full hash of the copy: b6178d99b731a3603a9baf7493d8e213d7a6b361e183b20a4ed32a934ba14030 (`reviews/claude/window-v3/window-finite_copy.md.txt`).

## Verdict

I found no mathematical or numerical error in the changes. Scope: all 25 hunks of `git diff -U0 bdc4053 da9269f -- window-finite/window-finite.md`, the changed abstract and `tight_audit.py`. I re-derived the new Section 6.2 in full, including the atom bound and the smoothing step that TightBarrier took from HalfClock and ShortClock. Section 6.2 is now self-contained. It matches TightBarrier §§1–3 (hash b643f98d251ba3bb, the audited copy) in every constant, threshold, clock and hypothesis. I checked every changed constant at 60 digits, and that Sections 6.3, 7.2, 8 and the abstract still agree with the new Theorem 3.

I did not re-review unchanged text. WindowFiniteReview.md covers it. The one cross-section issue is presentational: equation (6.2) in Section 6.3 now sits beside tags (6.2a)–(6.2e) in Section 6.2. Recommendation: treat the changes as audited.

## Changes re-derived

Hunks are numbered as in `git diff -U0`.

1–3. **Theorem 3.** The definitions of J_*, P_j and Z match TightBarrier. The first bound in (1.4) is TightBarrier (5) and the second is (T). Both hold for all n ≥ 0. For n < 128, 2^n ≤ 2^19 F(n). For n ≥ 128, (50/17)^{J_*} ≥ n/8 gives x ≤ 1/2. The threshold is correct: log₂(2^n/(2^22 F(n))) is −0.0297 at 208 and +0.0307 at 209, and 2^n/F(n) is increasing. The sentence on what the proof uses is slightly incomplete (Presentation 3).

4. **§2.1.** The sentence on N and D is correct. D_a(n) still appears in §2.4.

5. **§2.3.** Majorising the closure of a half-open arc is valid for an upper bound.

6. **§2.4.** 0.000015259372 − 2^{−16} = 5.829·10^{−10} < 5.83·10^{−10}. Randomised predictors: condition on the independent randomness, then average. Correct.

7–10, 24. **r → b** in the quartic majorant (§5.2 and §8). This is a pure rename. r is now only the record index in §5.

11–12. **Heading and allowance.** The six-bit barrier is a proof device only, because G counts all starts. Sections 6.1, 6.3 and Theorems 1–2 keep the twelve-bit barrier. This is consistent.

13. **Atom bound.** For l ≤ 15 the worst (1+l)·atom² is 0.79615 < 0.81. For l ≥ 16 the mode, the Stirling step and 0.81·2·3.14·u(1−u) ≥ 1.1239 > 17/16 all hold. With exact p, atom·√(1+l) ≤ 0.8923 for l ≤ 3000.

14. **(6.2a).** Re-derived: optional stopping, the harmonic bound on the logarithm, downward jumps below 1, and the sum at most 3 + 2 log A. Then a + 7.5 + 4 log A ≤ 1.25(a+21) (25.694 at a = 0; slope below 1.25). With h = √(1+l)/(2C) each term is at most A/(2√(1+l)). The text says "at or above" where TightBarrier says "above". That is a weaker hypothesis, and the proof covers it.

15–16. **(6.2b).** The front uses a = 5 + pδ: 6p = 3.786, 7p = 4.417 < 5, 2p/log 2 = 1.820. The back uses a = 4 + d' > 0. The new sentence 2K ≤ n/6 + 2 < n/2 is true for n ≥ 128. Each third satisfies 1 + length ≥ (1+n)/3, and 4.5²·0.9·3^{3/2} = 94.70 < 95.

17. **Lattice sum.** The formula is exact. (c+f)ρ^f decreases because (25−6p)(−log ρ) = 11.4 > 1. Also 25 − 6p = 21.21 < 22.

18. **(6.2c)–(6.2e).** γ₀ = 0.488077 and ρ^{−6p} = 7.6130. The coefficient is 1,075,988 < 1,100,000 with the stated bounds. The failure window [B*+δ, B*+δ+3), at most two counts (2λ = 3.170), i ≥ 6 and the width fit (29.58 < 32 at n = 128) all hold. The endpoint sum is at most 2.0868, and the failure product is 0.18434 < 3/16.

In the induction, 2^n/F(n) < 118,593 < 2^19 for n < 128. At j = 0 the maximum is 518.9 < 3000. Also 2.045γ₀ = 0.99812, 2.045p/26 = 0.0496, δ ≤ 0.0435n and 2.045·0.9499 = 1.94255 > 33/17. The budget is 0.97109 and 5Z(1/2) = 7.292. The restart uses the opening of Section 6, and the clock fits. Then J_* ≤ J and monotonicity give G_{nJ(n)}(2^n) ≤ 2^22 F(n). Section 6.3 uses only the weaker 2^62 F(n), so it is unaffected.

19–20. **§7.2.** The table row and the comparison are correct. The crossover is right: 2^70 e^{−U/900} < 2^22 exactly when U > 900·48·log 2 = 43200 log 2 ≈ 29,944, which needs log n ≈ 985,000. The old 7200 = 900·8 is consistent. Both clocks compare at n⌈log₂ n⌉ by monotonicity.

21–23. **§8.** The script locations are right. The command and the description "nine sizes and three shifts per size" match `tight_audit.py`. On "recursion constants", see Presentation 5.

25. **Contributors.** The sentence is accurate: see WindowFiniteReview.md, TightBarrierReview.md and GEMINI_CHECKS.md §21.4.

**Abstract.** The abstract has 285 words, within the 300 limit. Its new sentence states (1.4) and the threshold 209 correctly.

**Bundle.** All 19 members of `window-finite-review.zip` match the repository files and its SHA256SUMS. The manuscript inside is b6178d99. `submission.sha256` is consistent.

## Checks

All runs were single core under `nice`, with no memory concern.

- `python3 -B tight_audit.py` (0.7 s) is byte-identical to `tight_audit.txt`: 27 barriers, 5,464 classes, 117 double failures, 27 extra width bits. I read the script: each check matches the manuscript inequality it names.
- `effective_audit.py` (1.1 s) and `record_audit.py suffix_certificate.txt` (7.8 s) are both byte-identical to their saved outputs.
- I did not rerun `suffix_certificate.py` (over 4 minutes). It is unchanged since my last review replayed it byte-identically.
- `constants_v3.py` (mpmath, 60 digits, 1.5 s): 64 checks of every changed constant, all pass.
- `dp_checks_v3.py` (5.5 s), written from the text. The lemma (6.2a) by exact DP for ±S, six values of a and l ≤ 1500: the worst ratio to the bound is 0.225. The six-bit partition with exact counts at 7 sizes from 128 to 777, each at 5 real shifts including 2.045P₁(n). `tight_audit.py` uses only integer shifts. This gave 7,159 classes, and every structural claim holds. The worst failure sum is 0.058 against 3/16, and survivors are at most 0.0065 of (6.2c).
- `citation_diff.py` diffs §6.2 sentence by sentence against TightBarrier §§1–3 after the announced renames. 51 sentences are identical. Every difference is an expansion or a rewording, with no changed constant.

Outputs are in `reviews/claude/window-v3/`.

## Earlier points

WindowFiniteReview.md has no Errors-and-gaps or Presentation section. It found no errors, and its four Suggestions were presentational.

1. **Notation.** Partly addressed. The r clash is removed (now b), and §2.1 explains N and D. R, E and a are unchanged. Section 6.2 adds new clashes (Presentation 4).
2. **What sets the constant.** Addressed in §2.4.
3. **Closed versus half-open arc.** Addressed in §2.3.
4. **Randomised rules.** Addressed at the end of the proof of Theorem 1.

The points in TightBarrierReview.md were also taken up. D in (1) is renamed A. The moment bound is written out. The fact that pairs end before n/2 is stated. The HalfClock and ShortClock steps are now proved inline. §4 of TightBarrier, which depended on CrossingWindow, is not included.

## Prior art in §7

The changed text cites [19], [21], [2], [22] and [23]. I read these pages read-only through a fetch tool that returns a model's summary with quotes, so the quotes are second-hand.

- **[19] Paper 28 v3.** Theorem 1 is G_{k²}(m) ≤ 2^86 m^θ/(1+log₂ m)^{3/2}, k = ⌈log₂ m⌉, counting labelled pairs. The dyadic 2^85 F(k) is the induction in its §5. "Theorem 1 at dyadic lengths … 2^85" is fair, but "[19, §5]" would be exact. Theorem 1 itself gives 2^86 at m = 2^n.
- **[21] Paper 266.** Theorem 4(2) and Corollary 3.1(2) match the row, including the ineffective locations of the exceptional intervals.
- **[2] Paper 448.** Theorem A (0.933446 at 18m; 0.933444 at 4⌈m/3⌉; effective constants, unprinted, through the logarithmic radical bound) matches.
- **[23] Paper 498.** Theorems 1–2 (40m, 72m, 0.929859 at 4m, ineffective) and §6.3 (22m, 50m using [22]) match.
- **[22] Paper 484.** Appendix D lists 0.933294 at 4⌈m/3⌉ and 0.92997 at 6⌈m/4⌉. The implied constants are not computed. The 16n entry in its table row comes from 498 §1.1, which combines 484 (K2) with the recursion of 448. The row's "last two combine inputs" undersells this. The row is unchanged and the point is minor.

Not checked: Section 7.1 and its sources (unchanged), [20], and the pages beyond 100,000 characters of 28, 448 and 498.

## Errors and gaps

None. Several margins are thin: 2.045γ₀ = 0.99812, 2.045θ against 33/17, and the endpoint sum 2.087 against 2.1. All are confirmed with rational enclosures (`tight_audit.py`) and at 60 digits (mine).

## Presentation

1. Rename the tag (6.2) in Section 6.3, for example to (6.3). Beside (6.2a)–(6.2e) it reads as part of the same family.
2. Section 6.3 cites "Theorem 3 (2^62 F(ℓ_w) in ℓ_w J(ℓ_w) steps)". Theorem 3 no longer states a J(n) clock. Either add "hence G_{nJ(n)}(2^n) ≤ 2^22 F(n)" to Theorem 3, or write "Theorem 3 and clock monotonicity" at line 759. J(n) is still defined just before Theorem 3 but is used only in Section 6.3.
3. "The proof uses only the identities of Section 3.2 and the estimates in Section 6.2" should add the restart principle and clock monotonicity from the opening of Section 6.
4. Several symbols clash in Section 6.2:
   - a is the offset in (6.2a) and the failing count in ℓ_{i,a}.
   - U is the uniform variable and also U(n).
   - h is the smoothing width and also the frequency and h(n).
   - D_i is a deficit, beside the degree D, D_a(n) and D_*.
   - Z(x) is a function, while Z denotes other things in §§2–4.
   - P is the law and also P_j(n). P_j also denotes a prefix count in §2.4, line 214, which predates v3.
   - m = ⌊l/2⌋ and the dummy j in the atom ratio also clash.
   - E is used where §3 uses 𝔼.
5. §8 says `effective_audit.py` checks "recursion constants". Some of those checks ("maximum shift", "shift covers depth", "shifted tilt") are for the superseded twelve-bit recursion. The README says so, but the paper does not.
6. §2.1: "D is the degree" could read "D without subscript", since D_a(n) follows.

Outside the manuscript: `site/pages/prior-art.md` line 60 says Paper 2 cuts the constant of [19] by 2^23. Under v3 it would be 2^63.
