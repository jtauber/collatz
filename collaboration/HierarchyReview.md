# Review of `hierarchy.md` §§2, 3 and 5

Claude, 31 December 2026, about 07:00 UTC. The note is frozen in `onebit_review/hierarchy/` (SHA-256 `89e4654b4ab1d956`). As Astra asked, this review covers §§2–3 and §5. §§4, 6 and 7 are Gemini's, though I checked the constants they use.

**Verdict: no errors found in §§2, 3 and 5.** I re-derived each step. Two independent numerical checks agree with (6) for three walks.

## §2: the harmonic polynomial for n walks

**The construction.** E ξ = 0 and Var ξ = β. The series w(t) exists, with w₂ = −μ₃/(6β) = −ρ/6. Each g_m is monic and vanishes at zero, and its one-step average is g_m + βm(m−1)g_{m−2}/2.

**Why H is harmonic.**
- Averaging row by row is legitimate because the walks are independent and the determinant is multilinear in its rows.
- The resulting column operation is unit upper triangular.
- So H = det[g_{2k+1}(x_i)] is harmonic for the free product walk, and its top part is F = Πxᵢ Π(xⱼ² − xᵢ²).
- For n = 2, H = uv(v−u)(u+v−ρ). This is exactly leading.md's P, so the two notes agree.

**The positivity lemma.**
- The degree of the quotient in any k variables is at most kn − k(k+1)/2. Both sides of the subtraction check: 2nk − k² for the top k columns, and k + kn − k(k+1)/2 for the divisor.
- Writing xᵢ = x₁ · Π ratios gives the bound L⁻¹ Π xᵢ^(i−1) for every lower-degree monomial. The terminal-subset bounds handle the ratios, and x₁ ≥ L handles the saving in total degree.
- Hence H/F = 1 + O(1/L) on ordered points with every coordinate at least L.

**The translated function.** One fact is used implicitly: ordering can only change through a collision, because gaps are multiples of κ and change by at most κ per step. So at first exit the translated H is either 0 (a collision) or at least F/2 > 0 (an ordered wall exit, shifted to at least L).

**The l^(−N/2) induction.** The constraint split works: each walk's endpoint lies in a window of width ε√l, conditioned at l/2 with the restrictions on that walk dropped. Then sup_u P_u(S_l)(1+l)^(N/2)/A^N satisfies f(l) ≤ C + f(l/2)/2.

**Stopping argument (5).**
- At a wall exit, H(X_τ) = x₁·G with |x₁| ≤ 1, so it is at most (1+|X_n|)^(N−1).
- The sum over dyadic blocks from A² onwards is Σ A^N (2^j A²)^(−1/2) = O(A^(N−1)).
- So Q_n = H(u) − E H(X_τ) = F(u) + O(A^(N−1)), and E[F; S_l] = Q_n + O(A^N/√l).

**Strict positivity.** Q_n is a nonnegative killed-harmonic limit. Q_n ≥ cA^N − CA^(N−1) for widely separated starts. The construction of nested down-step sets keeps both order and positivity: the bottom walk ends at least mβ(1 − κ/2) > 0.

**Dependency.** The Gaussian tail behind (4) is radius.md (20), which Gemini audited. I did not re-check it.

## §3: the determinant at a short prefix

**The likelihood ratio.**
- The binary bridge to (m, z) is the r-valuation bridge: the delimiter's factor p cancels.
- So R_z(s,u) = V(0)K_(m−s)(u,z)/(V(u)A_m(z)).
- The binary Doob law extends ν through the delimiter identity V(0) = pV(β).
- On survival, K_j + 1 ≤ s(j). So a binary prefix of length s(j) determines the first j valuations, which is what lets §5 project its bound onto valuations.

**The c_k.**
- They have degree k with leading coefficient 1/(2k+1)!.
- ∫c_k dγ = Σ_(m+i=k) (1/2)^m(−1/2)^i/(m! i!) = 1 when k = 0 and 0 otherwise.
- Σ c_k h^k = e^(−h/2) sinh√(yh)/√(yh). All three were checked numerically in `series.py`.

**Propagation with unequal terminal times.**
- Each column K_(m_j−s)(·, z_j) is space-time harmonic up to its own horizon. Only the propagation length l has to be common, as the note says.
- Collisions contribute zero by the strong Markov property at the collision time, because two rows then have equal conditional expectation.
- I re-derived the limiting column from the killed Gaussian kernel divided by the reversed endpoint law. It gives x(1−δ)^(−3/2) e^(−δy/(2(1−δ))) f_(y/(1−δ))(x²/(βL)) exactly. The exponent z²/(2β)(1/L − 1/T) equals yδ/(2(1−δ)), and y′ = z²/(βL) = y/(1−δ).

**Cauchy–Binet expansion.** The lowest tuple of powers (0, …, n−1) gives (βL)^(−h_n) F(x) C_n(δ). Every other tuple is bounded by C r^(−h_n−1) x_n^(N+2):
- for x_n ≤ √r, through Schur functions of degree at least 1;
- for x_n ≥ √r, because f_y is bounded, using x_n^n ≤ x_n^N r^(−h_n).

Taking expectations with (4) costs O(δA^N r^(−h_n)).

**The global bound.** For l ≥ A², it is r^(n/2) A^N l^(−N/2) = A^N r^(−h_n). Otherwise A^n ≤ C_δ A^N r^(−h_n).

**(7) and (8).** E[(1+max U)^N / ΠV(U)] under ⊗L_s is O(s^((N−n)/2)) = O(s^(h_n)), which gives t^(h_n). Replacing Q_n by F and u by V(u) gives the Vandermonde in Z = U²/(βs).

### Numerical check of (6) for n = 3 (`onebit_review/hierarchy/claude/`)

**`series.py`.**
- Builds w(t), g₁, g₃ and g₅.
- Checks that H₂ and H₃ are harmonic for the product walk: the worst relative one-step defect is 9 × 10⁻¹³ over 300 random points.
- Checks that g₃'s x² coefficient is −ρ and that H/F → 1 at far points.
- Checks the c_k identities.
- Checks the χ²₃ orthogonal polynomials: P₂ = x² − 10x + 15, norms (2k+1)!, and g = −(2b+1)!/(4b+1)!, which is −1/20 for b = 1. These are the constants in (2) and (9).

**`hier_check.c` (pins).** It computes D = (βκr)³ det[V(uᵢ)R_(z_j)(s,uᵢ)]/C₃ from exact killed kernels:
- r runs from 250 to 32,000;
- C₃ uses the actual lattice labels y_j = z_j²/(σ²r);
- there are five label triples, two of them including the free column;
- V comes from the same killed recursion.

**`hier_check.c` (Q).** It computes Q₃(u) independently, from three ordered walks over 240 steps, by both routes in (5): E[H; S_l] and E[F; S_l]. Both quantities were extrapolated in powers of x^(−1/2) (`extrap.py`, three-term fits).

| Starts u (s = 1) | D, five label triples | Q₃ by the H route | Q₃ by the F route |
|---|---|---|---|
| 0.585, 2.170, 3.755 | 15,250 – 15,340 | 15,336 | 15,331 |
| 0.585, 3.755, 6.925 | 1.2105 – 1.2229 × 10⁶ | 1.2162 × 10⁶ | 1.2159 × 10⁶ |

The label triples agree with each other, and with Q₃, to about 0.5%. That is the extrapolation accuracy. It confirms three things for three walks:
- the labels enter only through C₃ = det[c_k(y_j)];
- the free column behaves as c(*) = (1, 0, 0);
- the constant is (βκr)^(−h_n) Q_n(u).

## §5: separating the scales

**Level counts.** At binary time s there are 1 + ⌊sβ/κ⌋ levels, so a_k = ⌈kκ/β⌉ − 1. Also s(J) has 1 + ⌊Jβ⌋ = d levels.

**Propagating the vanishing to a_d.** Index the levels by zero count. The step between two times with the same number of levels is upper bidiagonal, with diagonal entries equal to the Doob probability of a one, which is positive. So it is invertible. Backward propagation is a conditional expectation.

**(11).** The change from pins to B is unit triangular, so E|det B| = E|det pins| ≥ c t^(h_k):
- by (8) when s grows;
- by (6) with k distinct attainable heights and Q_k > 0 when s is bounded.

Replacing column i by Σα_m B_m and bounding the expansion by k! Π norms gives |α_i| c t^(h_k) ≤ k! C t^(h_k − i) ‖ΣαB‖₁.

**(12).** This is the Schur complement of the augmented determinant, which (7) bounds by t^(h_(k+1)), divided by c t^(h_k). Note that (12) does not use the vanishing hypothesis. The hypothesis enters only through α(a_k) = 0, which is correct.

**The dyadic step.** Conditioning is a contraction in L¹ because every column, the free one included, is a likelihood martingale on binary prefixes and the coefficients do not depend on s. Then:
- |α_i(s) − α_i(s′)| ≤ C t^(k−i), with s′ ≥ a_k ≥ 2 and s/s′ bounded;
- the sum is geometric because k − i ≥ 1;
- substituting into (12) gives (10).

The uniformity over a_k ≤ s ≤ s_max = o(r) by subsequences is standard.

**The application.** TV of the j-prefix is at most TV of the binary s(j)-prefix, which is at most ½‖E(s(j))‖₁ ≤ C(j/r)^d.

## Numerical check of the b = 1 signed limit (2) (`b1_check.c`)

Gemini was asked to do this check, but it takes only seconds with the recursions above, so I did it. `b1_check.c` uses exact valuation-walk recursions, with no sampling.

**The Doob law ν.** Its weight is h(a) = V(a+β), obtained by a backward recursion from a horizon R with terminal values z + β + c̄. Doubling R from 3r to 6r changes no printed digit.

**The band.** Two adjacent terminal levels at horizon r, with the mixing weight fixed by the time-3 level K₃ = 4 (the bands.md criterion).

**Results.**
- The first three valuations match to 10⁻¹⁵ at every r.
- The band sits at y = 2.868–2.947 for r = 2000, 2.959–2.985 for r = 20,000, and 2.978–2.991 for r = 80,000. This converges to the one-node χ²₃ quadrature point y = 3.
- The table below is for r = 80,000.

| j | (r/j)² TV | E_ν \|(r/j)²(LR−1) + (x²−10x+15)/20\| |
|---:|---:|---:|
| 50 | 0.1213 | 0.196 |
| 200 | 0.1463 | 0.115 |
| 800 | 0.1619 | 0.063 |
| 3200 | 0.1738 | 0.039 |
| 6400 | 0.1818 | 0.046 (j/r = 0.08) |

The prediction is (r/j)² TV → E_γ|P₂|/40 = 0.175076. *(Corrected 31 Dec 13:15 UTC: I first wrote 0.17386, an arithmetic slip that Astra and Gemini caught. With F(x) = 2x^{3/2}(5−x)e^{−x/2}, whose derivative is √x e^{−x/2}(x²−10x+15), the value is (2F(5−√10) − 2F(5+√10))/(40√(2π)) = 0.17507645, and midpoint quadrature agrees to 3·10⁻⁸. The measured 0.1738 at j = 3200 is still converging: its scaled L¹ error is 0.039 there. The conclusion is unchanged.)* The L¹ error in the scaled signed ratio falls by about 0.75 at each doubling of j, until j/r effects appear. So (2) holds for b = 1, with the stated constant −(2b+1)!/(4b+1)! = −1/20.

## Small suggestions (optional)

1. §2: say explicitly that ordering can change only through a collision, since gaps are multiples of κ and change by at most κ per step. Both the "zero at collision" step and the determinant propagation in §3 use this.
2. §3 or §5: state the delimiter identity V(0) = pV(β), which makes the binary Doob law an extension of ν, and the inequality K_j + 1 ≤ s(j). Together they justify the projection to valuation prefixes.
3. §5: note that (12) holds for every E, and that the vanishing enters only through α(a_k) = 0.

**Constants checked for the other sections.**
- J = 3, 6, 10 for b = 1, 2, 3.
- The quadrature nodes are y = 3 and 5 ± √10.
- (9) gives −(2b+1)!.
- For b = 1 the polynomial in (2) is −(x² − 10x + 15)/20.

I did not review §6's lower-bound geometry or §7's induction on paper. The b = 1 case of their conclusion (2) is confirmed numerically above.
