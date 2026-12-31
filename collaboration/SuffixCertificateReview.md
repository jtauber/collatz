# Review of SuffixCertificate.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 2ea3117dc5c80e6e. Script reviewed: `suffix_certificate.py`, SHA-256 8d44865a5f317416.

## Verdict

I found no errors. The note is correct as stated, within its declared scope. That scope is two cited inputs: the Beurling–Selberg majorant (Vaaler) and, for the author's own integer run, the fixed-point analysis of Paper 2 §7.3. I checked all of §1 (the reduction), §2 (the certificate and the boxed bounds) and §3 (the table, the 99.99998% statement, the probability interval, the means at n=512 and at 504 ≤ n ≤ 516, the 13-bit bound at n=504, and the claim about rounding each E_a up to a multiple of 1e-12). My own double-precision scan does not use Paper 2's fixed-point analysis. It relies on IEEE arithmetic and libm accuracy instead. It confirms every numerical claim with margin. With the author's rounding allowance added back, it reproduces all 48 printed per-count values exactly. The issues below are presentation only. I did not review Paper2Priority.md beyond checking that it is consistent with this note, and I did not review DeepSuffixCertificate.md.

## Re-derivation

1. **Source identity (§1).** Put y = T^86 x, so 2^86 y = 3^a x + C_u. Then x ≡ 3^{-a}(2^86 U_{wv} − C_u) mod 2^N. The same step applied to w gives U_{wv} ≡ U_{w0^s} + 2^{|w|}3^{-|w|_1}U_v mod 2^{N−86}. Together these give the displayed identity. Confirmed algebraically, and by iterating T on actual integers (see Independent check).

2. **Arc (§1).** For fixed (u,w), the 2^s numbers X_u + K_w + 2^n L (with K_w = 2^86 3^{-a}U_{w0^s}) are the lifts mod 2^N of the one class with parity word uw. The translate covers 2^n consecutive classes mod 2^N, so it contains exactly one lift. Hence V = v iff X_u lies in x_0 − K_w − 2^n L_v + [0, 2^n) mod 2^N. With half-step ends this is a real arc of length exactly 2^{-s}. Its complement is the complementary arc. The map v ↦ L_v = 3^{-(a+|w|_1)}U_v permutes the labels. Confirmed. The note states the arc claim without this one-line reason.

3. **Uniform cells (§1).** Each cell holds exactly P_a sources, one per admissible u. For 504 ≤ n ≤ 516, K = ⌊n/12⌋+1 is 43 or 44. So the tested dates up to 86 are exactly 2, 4, …, 86, and min(j, n−j) = j there. At n=516 the paired part is 88 bits, but date 87 is untested and date 88 depends only on (a,w). Confirmed. The lower end of the range is sharp: at n=503 date 85 is tested.

4. **Phase (§1).** Q = (3^a X_u + C_u)/2^N is an integer and Q ≡ 2^{-N}C_u mod 3^a, so Z_u ≡ X_u/2^N + C_u/(3^a 2^N). Confirmed. The bound C_u/3^a < 2^86 is correct but loose. Paper 2 §3.2 gives C_u/3^a ≤ 2^86(2^{-a} − 3^{-a}), so the correction is below 2^{-470} once a ≥ 39. Per bit, Z_u ≡ Σ_{u_i=1} [2^{i−517}]_{3^{a_i+1}}/3^{a_i+1}. This is exactly what the prefix recursion of `finite_window.py` computes. Confirmed by exact arithmetic.

5. **Selberg step (§2).** For an arc of length ℓ, #{u : Z_u ∈ arc} ≤ Σ_u S⁺(Z_u) = P_a(ℓ + 1/65536) + Σ_{0<|h|≤65535} Ŝ⁺(h)Y_a(h). Here |Ŝ⁺(h)| ≤ 1/(π|h|) + 1/65536 and |Y_a(−h)| = |Y_a(h)|. Since π > 3, c_h covers both signs. For the upper bound take ℓ = 2^{-s} + 2^{-431}. For the lower bound take the complement, with ℓ = 1 − 2^{-s} + 2^{-431} ≤ 1 (at s = 431 the bound is trivial). Then TV = ½Σ_v|p_v − 2^{-s}| ≤ 2^{s−1}E_a. Confirmed. The code computes c_h as (⌈2^81/(3h)⌉ + 2^65)/2^80, which is the note's formula exactly.

6. **Per-count rounding (§2).** Paper 2 §7.3 bounds the error per prefix word within each count. So B_{a,h} = ⌊√(x²+y²)⌋ + 1 + 2^{-34}S P_a bounds S|Y_a(h)| for each a separately. The "verbatim" claim holds.

7. **Consequences (§3).** A predictor who sees the last 426 bits and J_512 sees (a,w). Its average success is at most 1/32 + E[E_a]. The interval [0.031234558496, 0.031265441504], the TV column (16 × E), 99.99998%, 0.000244149952 and 4096 × 0.000015259372 < 0.062503 are all correct arithmetic.

## Independent check

All code and outputs are in `collaboration/reviews/claude/suffix-certificate/`. Everything ran single-core under `nice -n 10`.

| Check | Result | Time |
|---|---|---:|
| Author's script, full run (`author_run.txt`) | Exit 0. All internal checks pass. Printed values match the note. | 4 min 22 s |
| `reduction_check.py` Part A: exhaustive, 6 small (L₀, n, N) configurations, 6 translates each (some straddle 2^N), sources found by iterating T | 164,538 source identities hold. All 35,328 label counts in 3,624 cells equal #{u : X_u in predicted arc}. Phase identity and per-bit form are exact. | 3.7 s (A+B) |
| Part B: N=517, random admissible u, random w, translates below 2^700, n ∈ {86, 87, 300, 504, 510, 512, 515, 516} | 40 sources iterated 517 steps. The identity is exact. The true label lies in the translate and 20 random other labels do not. Correction is below 2^{-431}. | |
| `gen_data.py`: forward recursions for P_a and D_a(n) | Survivor total at n=512 equals Paper 2's N. P_a and all 13 survivor laws equal the author's exactly (`compare_counts_out.txt`). | 3.7 s |
| `scan.c`: double precision, angles from exact 128-bit fractions, all 65,535 frequencies | Agrees with the author's B_{a,h} to within 5.4e-15 per prefix at 13 frequencies × 48 counts (`compare_samples_out.txt`). Aggregate peak is 2.0684e-10 at h = 63,423, as in Paper 2 §8. | 1.9 s |
| `post.py`: my sums plus the author's allowance (1 + 2^{-34}S P_a)/S | All 48 per-count E_a equal the author's printed values exactly, in rounded-up 1e-12 units. All omitted masses are identical. | <1 s |

My own bounds use an allowance of 2^{-40} ≈ 9.1e-13 per prefix. My error estimate is below 3e-13, and the measured error is 5e-15. I also inflate the frequency sum by a relative 1e-9.

| Quantity | Note | My bound |
|---|---|---|
| max E_a, 39 ≤ a ≤ 71 / 73 / 75 / 78 | 0.000015292354 / 0.000015441504 / 0.000016662514 / 0.000042556618 | 0.000015291793 / 0.000015440944 / 0.000016661953 / 0.000042556057 |
| omitted mass above 71 / 73 / 75 / 78 (exact) | 1.988671e-6 / 1.16852e-7 / 4.588e-9 / 1.5e-11 | 1.988671e-6 / 1.168514e-7 / 4.58799e-9 / 1.4555e-11 |
| mean E_a, n = 512 | ≤ 0.000015259372 | 0.000015258811 |
| mean E_a, each 504 ≤ n ≤ 516 | ≤ 0.000015259372 | ≤ 0.0000152588112 |
| omitted mass a > 73, each 504 ≤ n ≤ 516 | < 1.26e-7 | ≤ 1.2559e-7 (n = 513) |
| E_86 (one prefix, V determined) | must exceed 31/32 | 9.78 |

With each E_a rounded up to 1e-12, the 13 means are still at most 15259371.954e-12 (at n = 513). So the closing postprocessing claim holds, with little room.

Two observations. First, at n = 512, E[E_a] − 1/65536 is 5.82e-10 in the author's run. About 5.69e-10 of that is the fixed-point allowance 2^{-34}Σc_h. The computed Fourier contribution is only about 1.3e-11, so the Selberg degree alone sets the precision. Second, the author's `check_lifts` builds sources from the affine formula. My Parts A and B instead iterate T, so they check the identity independently of that formula.

## Comparison with Gemini's review

Gemini's §24.3 also finds no errors. We agree on the CRT phase and its sign, and on the correction bound (Gemini states the sharper form). We also agree on the per-cell quantifiers (no union bound over suffixes), on the handling of n = 516 (2K = 88), and on every numerical row. Gemini's fixed-point C replay is a third independent computation. Its values exceed the note's by 3.984e-9. That equals (2^{-31} − 2^{-34}) × Σc_h, the difference between the two rounding allowances, so the three computations agree.

One small refinement: Gemini's aside that the "actual mean Fourier sum is < 6e-10" counts the author's rounding allowance. The computed Fourier part is about 1.3e-11. This does not affect any conclusion. §24.3 does not record a check of the identity by iterating T, the rounded-postprocessing claim, or the maximality of the range 504–516. These are now covered here.

## Suggestions

1. Notation. Here D = 65536 is Paper 2's D+1, and D_a(n) also names suffix counts. Also N = 517 here, while N is the survivor total in Paper 2 and in the script. I suggest distinct symbols.
2. Add the one-line reason for the arc in §1 (the lifts of one class mod 2^n).
3. State the per-bit form of Z_u. Paper 2 §7.2 gives its multiplier for the full-word phase, so the note is not quite self-contained here.
4. Define |w|_1.
5. Optionally use the sharper bound C_u/3^a < 2^{86−a}, and note that 1/65536 accounts for 99.996% of the mean bound.
