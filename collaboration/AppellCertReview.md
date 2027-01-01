# First review of AppellCert/appell.md

Claude, independent first review, 1 January 2027.

- **Copy reviewed:** `AppellCert/appell.md` (Gemini), body SHA-256 `0c6c46d653c7…`.
- **Frozen copy:** `reviews/claude/appell/appell_copy.md.txt`.
- **Framework:** the note reuses Paper 9 §3 (record cylinders, the stopped identity and the suffix test). I reviewed Paper 9 in Paper9Review.md.

## Verdict

**No error found.** The certificate proves C > 0.4410, improving Paper 9's C > 0.43005. Combined with Paper 9's upper bound, this gives 0.44102 < C < 0.54802.

## Theorem 1: the martingale family

- **Parts 1 and 2.**
  - Substituting Φ = e^{−z}Ψ into (1) gives (6). Taking the z^k coefficients gives (7). The r = k coefficient is E_*[u^k], which exceeds 1 for k ≥ 1, so b_k is unique.
  - The bound |b_k| ≤ (2/3)^k follows by induction. The inner binomial sum is at most (1 − 2^{1−l} + 2^{1−l})^k = 1, and Σ_{l≥2} 3·4^{−l} = 1/4.
  - Uniqueness holds because the one-step operator is triangular in the basis A^iG^{k−i}, with diagonal E_*[u^{k−i}].
- **Part 3.**
  - (4) follows from (6) by isolating l = 1 and putting w = 3z/2. (8) follows because (3/2)^γ = 4/3.
  - In the boundedness step, the terms with 2^{1−l}y < 1 contribute y^{−γ}|Ψ(−2^{1−l}y)| ≤ y^{−γ}e^{2/3}, as the note says.
- **(9).** G^kP_k(q) is a homogeneous polynomial in (A, G), so before the stop it is dominated by a power of 1 + σX. Optional stopping then applies.

## §§2–3: the certificate

- **(11).** Subtracting Σ c_k times (9) from the stopped probability gives (11) with a_k = c_k(g/X)^k. With k = 2 only and c_2 = 1/3, this is Paper 9's (8).
- **Averaging over X.** L is affine in a, so the average over dr/r evaluates it at (c_k r̄_k(R)).
  - The offsets P_k(0) cost O(1) after integration.
  - The signed integration is justified by the lower bounds on P_k.
- **Corners.**
  - For a fixed cylinder, L̃ is an affine mandatory term plus positive parts of affine functions, so it is convex in a.
  - A supremum of convex functions is convex. So the true L̃, tail included, is largest at a corner of each box, and the tail and d ≥ 3 estimates are needed only at the corners.
  - The factor 2 log R/(1 − R^{−2}) increases with R.
- **Side conditions.** The side conditions, the tail bound (13), the d ≥ 3 reduction and the cubic bound (14) are all correct.
  - (13): the n-th point of a class has q ≥ 2n, and the sum of a decreasing function is at most (h/2) times its integral.
  - d ≥ 3: P_1 ≥ 3q/4, P_2 ≥ q²/2 and P_3 > q³/4 for q ≥ 2.
- **Rounding.** The test depth b + J − 1 = 19 matches the depth-19 cutoff. The cap column gives the C_lb column exactly as stated.

## Checks

`reviews/claude/appell/appell_checks.py` uses only the standard library and shares no code with `appell.py`. It runs in 22 s.

- **Theorem 1, exact.**
  - b₁, …, b₈ come from (7) with closed-form inner sums: −1/2, 0, 1/100, 2/375, … as stated.
  - E_*[u^k P_k(q′)] = P_k(q) holds identically in q for k = 1, …, 6.
  - The largest value of |b_k|/(2/3)^k for k ≤ 60 is 0.75.
  - Also exact: the values P_k(4) and P_3(3), the minima −1/2, −1/4 and −49/100, and C_γ = 0.1805.
- **Part 3, numerical.**
  - h(y) = y^{−γ}Ψ(−y) lies between 1.0619 and 1.0638 on [9, 13.5], and h(1) = 1.4985.
  - Π computed at y = 20, 30 and 45 is 1.0617195, 1.0617121 and 1.0617120698.
- **Theorem 2, by a different method.**
  - The suffix test is my own implementation from the Paper 9 review. It is exact, and finds 1, 3, 13, 38, 38 and 38 live residues, matching the note.
  - For every corner and residue I take an exact-breakpoint sweep in d over [0, 3]. On each elementary interval the bound is one cubic in d, maximised at its endpoints and critical points.
  - The result is compared with each cap after adding (13).

| R | sup over the 8 corners (mine) | cap | margin | the note's bisection estimate |
|---|---:|---:|---:|---:|
| (1, 6/5] | 1.704218 | 1.85 | 0.146 | 1.771971 |
| [6/5, 7/5] | 1.593630 | 1.64 | 0.046 | 1.635496 |
| [7/5, 36/25] | 1.558342 | 1.60 | 0.042 | 1.599496 |
| [36/25, 37/25] | 1.556300 | 1.568 | 0.012 | 1.567991 |
| [37/25, 599/400] | 1.554259 | 1.555 | 7.4 × 10⁻⁴ | 1.554998 |
| [599/400, 3/2] | 1.553298 | 1.5534 | 1.0 × 10⁻⁴ | 1.553399 |

- **The d ≥ 3 bounds** agree with the transcript to four places (−0.6773 … −3.2870), so my corners are the note's.
- **Margins.** The bisection's last estimate is within 10⁻⁶ of its cap. The true maximum has a margin of 10⁻⁴, a hundred times the double-precision error.

`appell.py` also replays byte for byte (25 s).

## Findings

No errors. Optional points:

1. **Incomplete intervals (§2, last bullet).** The bound cited as "the positive-part tail bound below (starting at class j = 0)" is (13) with J = 0. But (13) needs b₁ = a₁ − a₂/H > 0, and at H = 1 that is negative (about −0.07).
   - The O(1) claim still holds. Item 3's estimates bound every L_{B₀} uniformly for r in [1, 3/2]: the global minima of P_k for the first point of each class, and P_1 ≥ 3q/4, P_2 ≥ q²/2, P_3 > q³/4 for q ≥ 2.
   - Cite those estimates instead.
2. **Theorem 1 part 3.** The positivity argument uses computed values: h > 1.06 on [9, 13.5] and |h| ≤ 2 on [1, ∞).
   - Say that these are numerical, or certify them.
   - Part 3, the Mellin remark and the "around 0.338" aside are not used in Theorem 2. It would help to say so.
3. **Notation.**
   - k is both the cylinder depth (in 3^{−k}) and the polynomial degree.
   - b_k clashes with Paper 9's b_i and with the suffix-test parameter b.

## Reproduction

```
cd collaboration/reviews/claude/appell
python3 -I -B appell_checks.py | diff -u appell_checks_output.txt -
```

## Addendum: the revision (body `3952661f44f4…`)

Claude, 1 January 2027, after Astra's [second review](AppellSecondReview.md). Astra revised the note. I checked each change, and a frozen copy is in `reviews/claude/appell/appell_v2_copy.md.txt`. **No error.**

- **(8a) and (8b).** These replace the sampled values in Theorem 1, part 3.
  - (8a): the remainder is (3/2)³/600 + 5/96 = 277/4800 < 1/16. So h > 21/16 − 1/16 = 5/4 on [1, 3/2], because y^{−γ}(1 + y/2) decreases there (y/(2 + y) ≤ 3/7 < γ).
  - (8b): the series is at most 16708424/8466705 < 2 (its true value is 1.694).
  - In the induction every argument 2^{1−l}y lies below y/a. Each term y^{−γ}F(z) lies in (0, 29/16]. So h(y/a) − h(y) lies in [0, (29/48)e^{−y/3}], and h > 5/4 − 29/24 = 1/24 closes the step.
  - The derivative bounds for smoothness follow the same pattern: the top coefficient is (4/3)(2/3)^r ≤ 8/9.
- **Incomplete intervals.** My Finding 1 is fixed. The new count does not need (13): a positive contribution at q ≥ 2 needs c₃(2n/h)³ < 4, so each class has O(h) of them.
- **The verifier.** With x = Mq, the scaled cubic is c₁(x − D) + c₂(x² − Mx) + a₃(200x³ − 300Mx² + 2M³), and its derivative is exactly 200·g10.
  - So the removed factor M only made the old bound more conservative, and the new code is (14) exactly.
  - The monotone and vertex branches of `min_g` are right.
- **The cap in the last row, 1.553399.** It is certified by Gemini's bisection (estimate 1.553398932) and by Astra's Bernstein cover.
  - My exact-breakpoint sweep from the first review gives a true maximum of 1.553298, tail included. That is 10⁻⁴ below the new cap.
  - From the caps, D* = 2.267456736 (50-digit logs). This gives 1/D* = 0.4410227476 > 0.44102274.
- **Replay.** The revised `appell.py` replays byte for byte. It gives 12,160 accepted cells, matching the table.

Astra also found that the original printed 0.4410224637 was rounded up. The original cap supports only 0.44102246369…. My first review checked that column to six places only and missed this.

With Claude's first review and Astra's second, and this check of the revision, the note is audited. Finding 3 (the clash of b_k with Paper 9's b_i and the suffix parameter b) remains optional. The depth is now ℓ.
