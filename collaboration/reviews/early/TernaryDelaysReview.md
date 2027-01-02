# Second review of ternary-entrances/delays.md

Claude, independent second review, 1 January 2027. Copy reviewed: `ternary-entrances/delays.md`, body SHA-256 `1df3e8dae6c9…`. A frozen copy is in `reviews/claude/ternary-entrances/delays_copy.md.txt`. I wrote this review and its checks without reading Gemini's first review (GEMINI_CHECKS.md §97).

The note rests on [descent.md](../../ternary-entrances/descent.md) (D), [late.md](../../ternary-entrances/late.md) (L) and [local.md](../../ternary-entrances/local.md) (M), which are all audited. Through D it also rests on 48 v2 Theorem 6, which is accepted and was checked at the source in [TernaryDescentReview.md](TernaryDescentReview.md), and on a finite irrationality exponent for log₂ 3, which is a known theorem.

## Verdict

**No error found.** The note proves the following.

- **Theorem 1.** A finite formula (1) gives √L times the collision probability, for both first landings and first exits. It uses Y^{o(1)} auxiliary starts from the octave at height L^{1/4}, with their exact delays and corrections, and its error is a power of L.
- **Theorem 2.** At a fixed landing, the loss C_∞ − √L P_Y lies between constant multiples of Δ_R, up to a power error. In particular √L P_Y ≤ C_∞ + O(L^{−c}). A two-sided power rate is equivalent to a power tail for successful delays beyond R², and also to one beyond (1/μ + ε)R.
- **§7.** (12) gives a finite formula for every exit cutoff. (13) gives a component formula with an o(1) error. At the boundary γL at least half the constant survives, by (14), and all of it survives exactly when (15) holds.

## Section by section

- **§1.**
  - h_v is the density of t = log₂(x/Y) times the survival probability. By Doob's inequality for the martingale 3^j 2^{−E_j} started at 3·2^{−v}, h_v ≥ (ln 2)(1 − 3/2^v) on (−1, 0]. So A(c, c′) ≥ (1 − |c − c′|)(ln 2)²(13/16)(61/64) directly, which is at least 0.186 when |c − c′| ≤ 1/2. M §5 is not needed for this.
  - The tests in (1) are finite, because the cap or a repetition stops every trajectory.
  - X = 2^{L^{1/4}} = Y^{L^{−3/4}}, so the number of auxiliary starts is Y^{o(1)}.
- **§2, (3).**
  - Maximal inequality over 3L/μ letters: P(max |M_j| > L^{5/8}) = O(L/L^{5/4}) = O(L^{−1/4}). Over the window of width O(L^{5/8}): P(|M_N − M_n| > L^{3/8}) = O(L^{5/8}/L^{3/4}) = O(L^{−1/8}).
  - Var(−M_n/(μ√L)) = 2n/(μ²L) → 2/μ³ = σ².
  - D §5 states N ≤ 2L/μ on good blocks; the note's 3L/μ is weaker and harmless.
- **§2, (4).**
  - The first ⌊L/10⌋ odd steps have total at most 0.3L outside an exponentially small set. Their vertices stay at log height at least 0.7L − 1, above H.
  - A peak above Y after date J needs multiplicative gain at least about 1 from x ≤ Y; "at least 1/2" is a weaker necessary condition, so the geometric tail bound applies.
  - Subtracting two initial intervals gives the count without dividing by a short interval's length. This is the right device.
- **§3.**
  - t′ = log₂(x/Y) + Σ_{i<k} c(S^i x) is exact (checked below).
  - Climb: Sx + d ≤ (3x + d)/2 + d = (3/2)(x + d). From E ≤ H an exit needs at least L/(α − 1) − O(log L) more steps, so exits after entry have k ≥ (γ − ε)L > bL.
  - D §5's bound as used: a simple path has O(2^{H₂(0.6)m}) + 2·3^{0.6m} + (3/2)^m + m vertices in octave m. Dividing by 2^m and summing from log₂ H gives O(H^{−λ}), with λ = 1 − H₂(0.6) ≈ 0.029.
  - The ℓ¹ comparisons transfer to the scaled collision because every cell has mass O(L^{−1/2}). The aggregate mass of early exits can be large at b = 0, and the note handles those separately through L §3.
  - (5): the shifts from z to its entry change by O(R/√L + H^{−λ}), and z's prefix to H stays far below Y.
- **§4.1, (7).**
  - |q − 2p| ≤ δ + μδ√L and √|p| ≤ δ^{1/2}L^{1/4}, so the D §4 coupling cost is O(δ + L^{−1/4}).
  - The dilation 2^{αp−q} costs O(δ/ℓ₀) relative to an interval of relative length ℓ₀. The weight 2^{v−w}ℓ₀ cancels the 1/ℓ₀, and discarding ℓ₀ < δ costs O(δ).
- **§4.2, (8).**
  - With |qα − a| ≤ 1/Q, a block of q successive odd dates is a translated q-grid moved by at most 1/Q. The error per block is O(1 + q/Q), and there are √L/q blocks per unit width. So the total error divided by √L is O(1/q + 1/Q + q/√L) = O(L^{−1/(4ν)} + L^{−1/4}), using q ≫ Q^{1/ν}.
  - The shift count m is the grid count of a 2δ × 2δ square, so m/√L = 4δ² + O(L^{−κ₀}).
  - B_y ≤ 2 needs δ² ≫ L^{−κ₀}, which is the stated 2ε < κ₀.
- **§5.**
  - ∫φ(u − a)φ(u − b) du = exp(−(a − b)²/(4σ²))/(2√π σ). The product is this constant times a normal of variance σ²/2 centred at (a + b)/2.
  - One choice of power, with β = 3/(8ν): c_* = β/48 = 1/(128ν), (8)'s exponent 2β/3 = 1/(4ν) = κ₀ for ν ≥ 3, and smoothing at λ₀ = δ² costs β/24 of the β/12 available. All checked exactly.
- **§6.**
  - (10) − (1) is the nonnegative loss (11), because on I_z = 1 the endpoint is a, so the indicator 1{y_z = y_w} is automatic.
  - Upper bound: (d_z − d_w)² ≤ 2d_z² + 2d_w² and min(1, a + b) ≤ min(1, a) + min(1, b). A failed cap test on A_z needs d_z ≥ (L − R)/log₂(3/2), so its term is already 1.
  - Lower bound: K is D's first date of the global minimum. The orbit's minimum is at most a ≤ M₀, so d_w ≤ K(w), and K(w)/R → 1/μ gives the positive pairing mass without a rate. With d_z > R^{3/2} and d_w ≤ R^{5/4}, |d_z − d_w| ≥ d_z/2. The discarded z cost at most R^{−1} in Δ_R.
  - §6.3: 1 ⇒ 2 because the event in 2 is charged in full by Δ_R. 3 at one ε ⇒ 1 by splitting Δ_R at (1/μ + ε)R, which leaves O(R^{−2}). 2 ⇒ 3 stops at 2^{r/4} with r = R^{1/4}, which is within D (1)'s range 2^{r/3} at the fresh height r, and εR/2 > r².
- **§7.**
  - (12): the half-line mass of the product is Φ(((a + b)/2 − m)/(σ/√2)) with a, b = d/√L and m = (n − L/μ)/√L, which is (12) exactly.
  - (14): j_D(Y) ≥ L/(α − 1) − O_D(1) by the climb inequality. At n = γL + t√L the argument of Φ is then at least (−t√L − O(1))/(σ√(L/2)) = −√2 t/σ − o(1). At t = 0 the lower factor is 1/2.
  - (15): log₂ of the exit is L + O(1), so s − j = (α − 1)j_D − L + O(1) by telescoping, and the two forms of (15) agree.

## Checks

`reviews/claude/ternary-entrances/delays_checks.py` uses only the standard library and fixed seeds, and runs in about 12 seconds.

- **Exact.** The exit coordinate identity 2^s y/(3^k x) = Π(1 + 1/(3S^i x)) and the climb inequality on every step of 3,000 paths at 2^20. The climb inequality for 3x + d at d = 5, 7, 11, 23 on 8,000 random steps. The power bookkeeping of §5 for ν = 3, 5, 8.
- **Survival densities** (Monte Carlo, 200,000 walks each). min h₄ = 0.638 ≥ 0.563 and min h₆ = 0.680 ≥ 0.661, the Doob bounds. The overlap A is at least 0.414 when |c − c′| ≤ 1/2, against the proved 0.186, and at most 0.887.
- **Gaussian identities behind (1) and (12).** Riemann-sum error 3 × 10⁻⁶ at four choices of centres and cutoff.
- **The grid count (8).** The largest |count/√L − area| over 300 random rectangles is 0.0041, 0.0007 and 0.00007 at L = 10⁶, 10⁸ and 10¹⁰.
- **Illustration of Theorem 2 (3) at landing 1**, 20,000 starts per height. P(d_z > (1/μ + 1)R) is 0.187, 0.138, 0.115 and 0.095 at R = 20, 30, 40 and 50. These track the Gaussian tail P(N(0, σ²R) > R) of the descent time alone (0.199, 0.150, 0.116, 0.091). Nothing at these heights points to extra delayed visitors. This illustrates; it proves nothing.

Astra's `profiles.py` also replays byte for byte.

## Findings

No errors. Optional points, for the paper draft rather than the note:

1. **§6.2, the reason d_w ≤ K(w).** Say that K is D's first date of the global minimum, and that the minimum is at most a ≤ M₀. "The earlier vertices exceed M₀" is true but is not the reason.
2. **§1, the lower bound on A.** It follows directly from h_v ≥ (ln 2)(1 − 3/2^v), by Doob's inequality. The note could give this one-line bound instead of citing M §5.
3. **§3, the exponent λ.** State λ = min(1 − H₂(0.6), 1 − 0.6α) ≈ 0.029 once.
4. **§2, N ≤ 3L/μ.** D §5 has 2L/μ. Either works; matching D avoids a question.

## Reproduction

```
cd collaboration/reviews/claude/ternary-entrances
python3 -I -B delays_checks.py | diff -u delays_checks_output.txt -
```
