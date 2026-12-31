# Review of window-finite/window-finite.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 7e98b168f6eb3ca4.

## Verdict

I found no mathematical or numerical error. Theorem 1, Corollary 1 and Section 2.6 are fully re-derived. I recomputed every constant they use with my own code (exact counts, plus an independent floating-point Fourier scan at all 65,535 frequencies), and all of them hold. For Theorems 2–4 I re-derived every step that is new relative to the audited Paper 2 (`paper/window.md`), and I checked every explicit constant in Sections 3–6. I took the unchanged parts from Paper 2 as given (listed below). I did not check external inputs: the Bugeaud–Laurent constants, the theorem numbers cited in [3, 4] for the Selberg majorant (the fact itself is standard), the literature comparison in Section 7, or the qualitative deduction from Avitia [7] in Section 7.1. I also reviewed `window-sixteen.md` and independently recomputed all its figures. I did not re-derive its C integer error budget. My independent scan makes the result independent of that budget. All my remaining comments are about presentation.

## Re-derivation

### Theorem 1 (Section 2)

- **2.1.** For 504 ≤ n ≤ 516 and i ≤ 86 we have r_i = i, so the tests through date 86 are exactly (2.1). For n = 516 the extra pair test at 88 reads bits 86–87, which lie in w. So every later test depends only on (a, w). Each length-n word occurs once in any translate, so the conditional law on the P_a admissible prefixes is uniform.
- **(2.2).** I derived (2.2) from 2^86 T^86 x = 3^a x + C_u, U_{0^s} = 0 and the same rule applied to w. The start with first word uw is unique, and it continues with v exactly when U_{uwv} lies in the image of I mod 2^N. That image is 2^n consecutive grid points, so the test is a half-grid arc of length 2^{-s}.
- **(2.3).** Q = (3^a X_u + C_u)/2^N is an integer, and Q ≡ C_u 2^{-N} (mod 3^a), so Z_u ≡ X_u/2^N + C_u/(3^a 2^N). The correction is below 2^{86-517} = 2^{-431} because C_u/(3^a 2^86) < 1. Enlarging the arc on the right gives the upper bound. Applying the same step to the complement (length 1 − 2^{-s} + 2^{-431} < 1) gives the lower bound.
- **2.2 recursion.** Expanding C_u gives hZ_u ≡ Σ over ones of [h 2^{i-N}]_{3^{J_i+1}}/3^{J_i+1} (mod 1). This is the column rule.
- **2.2 rounding.** I checked items 1–4 step by step. Cosine update: derivative ≤ 1/(4 cos(π/4)) < 1/2, so the error stays below 2/S_2. Sine: by √|x−y|, the error is below 1/S + 1/S_2. Powers: (1+7/S)^4095 − 1 < 60,000/S. One phase: below 300,000/S + 2π·2^{-48} < 2^{-44}. Per word: e_{i+1} ≤ (1+2^{-44})e_i + 2^{-44} + 2/S, so e_86 < 2^{-37}. Skipping zero sums is safe. B_{a,h} is a valid upper bound.
- **2.3.** The Selberg majorant has degree D and integral d + 1/(D+1). Its excess over the indicator is nonnegative, so each excess coefficient is at most 1/(D+1). The indicator's own coefficients are at most 1/(π|h|) < 1/(3|h|). Together these give c_h and (2.5). E_a does not depend on s, w, v or x_0.
- **2.4, Theorem 1(i)–(ii).** These follow from (2.5) and the masses m_a. The numbers are confirmed below. The 1/4000 claim holds: 16 × 0.000015441504 = 0.000247064 < 0.00025. The 99.99998% coverage and the survivor ratio 6.07·10^-8 are correct.
- **Corollary 1.** I confirmed the identity s − H = Σf(x_v)/(2^s log 2) and the secant step (Σx_v = 0). The second derivative of (f(x)+f(−x))/2 is 1/(1−x²), which gives δ²/(2(1−δ²)log 2). Taking the minimum with s covers the deterministic cells.
- **2.6.** A depth-four adaptive tree pairs the 32 words at its leaves, and max(p, p′) ≤ (p+p′)/2 + E_a. So success ≤ 1/2 + 16E_a on average, and each leaf satisfies (1/32+E)/(1/16) = 1/2 + 16E.

### Theorems 2–4: new steps

- **(3.3).** The negative part is at most 8·9·0.58^{-8} ≈ 5,622. The positive part uses ρe^{0.43} ≤ 0.8993 < e^{-0.09} < 100/109, and Σ(m+2)(100/109)^m ≈ 159. The total is below 2^14. A direct sum over 200 lattice translates gives at most 1,336.
- **(3.4) lower bound.** With k = ⌊pn⌋ − 1 we have d ∈ (−2, −1). By Chebyshev the mode has mass ≥ 1/(4√n). The mode ⌊(n+1)p⌋ is one or two steps above k, and each downward ratio is ≥ 0.9472 at n = 128. Rotating a word to start after a minimum of S_0…S_{n−1} keeps every height ≥ d > −2, so every test passes (2λ < 12). Each rotation class has at most n preimages, and ρ^d > 1/ρ. This gives N ≥ 0.343·2^{θn}/n^{3/2} > 2^{-2}F(n).
- **Section 4.** U ≥ 4000 forces L ≥ 4000·log(200(L+2)²) > 8000, so the Paper 2 arguments still apply. Clipping keeps the 1/97 lower bound on each disjoint carry edge. For a fixed record, moving the one in a mixed pair shifts hZ by ν_i/3^{j_i}, independently of the other orientations. This gives |Y_{h,r}|²/N_r² = Π cos²(πz_i). The Q-law construction checks out. The added 00 mass Δ(1 − 1/(2p)) is ≥ 0. The mean is 2pR_i. The variance from the 11 outcome is ≥ p²(2−2p)² = 0.2169. On paths, P·Πq ≤ Q·ΠR. The inequality sin²(πz) ≥ 9.5·min(z², 1/97) holds (the ratio is 9.539 at z = 1/√97). Also 19(1−p)·0.99/194 = 0.035785 > 1/28, and e^{19(1−p)/194} < 2. Summing with (3.2) and (3.3) gives (4.3).
- **(5.2) and Theorem 2.** The bound is a majorant of Σ_{γ∈A_r} 1_{I_k}(Z + γ/H) for each record. On a block, Parseval gives Σ|S_{h,r}|² = H|A_r|. A partial last block only lowers this sum. Cauchy–Schwarz over (h, r) gives H^{3/2}√(MN). Then 2 + H_{2R²−1} ≤ 3 + log(2R²) < 6 + U/50. The complement event gives the lower bound. The sup over events equals the mean conditional total variation. Also 1/56 − log 2/42 = 0.0013536 > 0.0013492, 6 + 84/e = 36.9 < 38, and 4 + 38·2^{32.5} < 2^38. The frequency range is ≤ 8n^{0.06} < n. For U < 4000 the bound is trivial.
- **Section 6.1** with exponent 900: e^{log(3/2)/900} < 2. The constant 32·2^{-9.4}(1 + 1/0.88) = 0.101 < 1/4.
- **Section 6.3.** The product-law Markov bound and the bracket 0.0233705 > 7/300 hold. βs ≤ U/900 holds exactly. The transfer total is 5·2^60 + 38·2^61.5 < 2^67. α = 0.036161 > 1/28, and α·0.94·0.693 = 0.023556 > β. The bound λ(d+b′) − s ≤ −αs holds for either sign of d+b′. ℓ_w ≤ n − αs + 2 ≤ n − 2 (αs ≥ 6.87), and ⌊λΔ⌋ ≥ Δ gives the geometric sum: 2^{1.5}·2^{2θ} ≤ 12 and the series sum is ≤ 3. Also 68e^β < 96. In the induction for (6.2), the first-failure clock is i + ℓ_i(J(ℓ_i)+1+r) ≤ n(J(n)+2+r). The spare depth is r ≥ 0.2095L − 3 > L/900. In the halving argument, 2^{0.24n} > (1+n)^{1.5}n^{1/900} for n ≥ 128, and 2^67 e^β < 2^68.
- **Taken from Paper 2 (unchanged text):** (3.1), the point-probability bound, (3.2), the N ≤ 2^60F(n) half of (3.4), the carry bound (4.1) and its Bugeaud–Laurent application, (5.1), the quartic majorant, the shape of (6.1), and Theorem 3 (Section 6.2). I spot-checked (3.1)'s constant version and (5.1) and found nothing wrong.

### window-sixteen.md

The capped coefficient is correct. For h ≠ 0, the enlarged arc has |1̂(h)| ≤ min(1/(πh), 2^{-s}+ε). The enlarged complement's coefficients are the negatives of those of an arc of length 2^{-s} − ε. Also 2^{-48} > 2ε. Every displayed figure is confirmed below.

## Independent check

My code, written from the statements, is in `collaboration/reviews/claude/window-finite/`. Survivor counts use exact integer DPs: prefix forward, and each suffix forward from each a, which is a different route from the draft's backward pass. The split count equals an unsplit DP. The Fourier scan is in C: the phases are exact 128-bit fixed-point values of [2^{i−N}]_{3^{j+1}}/3^{j+1}, rotated with `__sincospi` in double precision. I add an a priori allowance of 2^{-40} per word per frequency (the expected error is about 1.5·10^-13) and a worst-case summation allowance. It is a cross-check, not a formal certificate. Against brute force over all 218,348 admissible 18-bit prefixes, its column recursion agrees to 5·10^-14 per word. A separate test iterated T on four translates (including x_0 = 10^30 + 7) and confirmed (2.2) and the arc test in 207,200 cases.

| Quantity | Draft | Mine |
|---|---|---|
| Survivors, n = 512 | 147-digit integer in record_audit.txt | identical; ratio to 2^512 = 6.0739e-8 |
| Active a; P_86 | 39–86; 1 | 39–86; 1 |
| Mass a > 71, 73, 75, 78 | 1.988671e-6, 1.16852e-7, 4.588e-9, 1.5e-11 | 1.988671e-6, 1.168514e-7, 4.58799e-9, 1.4555e-11 |
| max_n Σ_{a>73} m_a(n), 504–516 | < 1.26e-7 | 1.25586e-7 (n = 513) |
| max E_a, a ≤ 71/73/75/78 (1e-12) | 15292354/15441504/16662514/42556618 | 15291794/15440944/16661954/42556058 |
| All 48 E_a | — | draft − mine ∈ [4.2, 5.6]·10^-10, all positive |
| Mean E, every n = 504–516 | ≤ 15259372e-12 | 15258811–15258812e-12 |
| (1.2) mean TV | 0.000244149952 | 0.000244140972 |
| Corollary 1 | < 1.721e-7 | 1.72020e-7 |
| 2.6: all / per observation | 0.500244149952 / 0.500247065 | 0.500244140972 / 0.500247055 |
| n = 504, 13 bits, mean TV | < 0.062503 | 0.0625001 |
| 16-bit: max E_a (a ≤ 73); mean E | 3.51468e-7; 2.38518e-7 | 3.51384e-7; 2.38434e-7 |
| 16-bit: relative; TV; missing bit | 0.023034; 0.011517; 0.511517 | 0.0230283; 0.0115141; 0.5115141 |
| 16-bit: mean TV; missing bit; 16 − H | 0.007816; 0.507816; 0.000176339 | 0.0078130; 0.5078130; 0.000176214 |
| Record identity (n = 20, 5 pairs) | — | 248,831 records × 8 frequencies, max diff 7.8e-16 |
| Constants of Sections 3–6 | — | 35 checks pass |

The gap of about 5.6·10^-10 between each draft E_a and mine is exactly the difference between the draft's integer allowance (2^{-34} per word, times Σc_h ≈ 9.78) and mine. Runtimes are single core under nice: counts 16 s, 5-bit scan 1.1 s, 16-bit scan (4,194,303 frequencies) 70 s, constants 27 s. I also replayed the draft's scripts: `record_audit.py` (8 s), `effective_audit.py` (1 s), the full `suffix_certificate.py` (4 min 20 s) and `deep_crosscheck.py` (2 s). Each output was byte-identical to the archived one. `record_audit.py` on the regenerated certificate was also identical. I did not run the full integer 2^22 scan (`deep_suffix_cert.py --run`); my own 16-bit scan replaces it. I also did not run the older quartic comparison in `finite_window.py`.

## Comparison with Gemini's review

I read §25 and §26 of GEMINI_CHECKS.md after finishing the above. We agree on every point both of us cover. Specific agreements: the (3.3) split (5,622 + 159), the rotation and the 0.9472 ratio, the 9.5 clipping constant and 1/28, the block Cauchy–Schwarz argument including the partial block, the exponent 0.0013536 > 0.0013492, the §6.3 constants, and all §2.6 and sixteen-bit figures.

Differences in coverage. Gemini's §25 covers §2.5 and Sections 3–6 and replays `record_audit.py` on the saved certificate. It does not re-derive §2.1–2.4 or regenerate the certificate (that part was covered earlier, in §24, for SuffixCertificate.md). This review adds a full re-derivation of §2.1–2.4, a full regeneration of the certificate, and a Fourier computation independent of the draft's integer code at both degrees. Gemini's nit (record_audit.py, `Q(4000, 1500)`) is already fixed in the file under review: line 32 reads `Q(4000, 900)`. Gemini raised no presentation points. Mine follow.

## Suggestions

1. **Notation.** In the proof of Theorem 2, r denotes both the record index and the quartic parameter r = R. R is also the number of coin tosses (§3.1), the prefix record (§7.1) and R_i. N is 517 in §2 and the survivor count afterwards. D is the Selberg degree, D_a(n), the parameter D = 1 in (4.1) and D_*. E is used for E_a, E_k, the Bugeaud–Laurent parameter and the event in §5.2. a is J_86, the ballot depth and the first large pair start. Renaming a few of these would help.
2. **What sets the constant.** For most a, E_a is essentially 1/(D+1) = 2^{-16}. The Fourier term adds at most 5·10^-11 for a ≤ 60. The headline 0.000015259372 is 2^{-16} plus about 5.8·10^-10 of rounding allowance. One sentence saying that the constant is set by the majorant degree, not by the size of the sums, would help readers.
3. §2.3 speaks of a closed arc, while §2.1 builds a half-open one. A majorant of the closure covers it, so this is harmless, but it is worth one clause.
4. In Theorem 1(ii), add that randomised rules follow by averaging.
