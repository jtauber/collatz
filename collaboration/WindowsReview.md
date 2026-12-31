# Review of astra-31/windows.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 254bee229329b02a. Script: windows.py, SHA-256 21b35ea17774fdd0.

## Verdict

No error found. The scope is all of windows.md: the limit theorem (1), §2 (continuity, strict decrease, both endpoints active, the certificate (2)), §3 (the expansions (3) and (4) and the Hessian formula), §4 (the one-band reduction, the table and both constants), and windows.py. It also covers Astra's follow-up in LOG.md (31 December, "Survivor windows"): the bordered-Hessian argument, η = O(t²), uniqueness and endpoint-only activity for narrow windows, the matching ε² and ε³ coefficients, and the three coefficients. §1 is conditional on survivor.md §§3–4, which I did not re-derive (listed below). §2 uses two classical theorems, Lindemann–Weierstrass and Schur's irreducibility of L_n^{(1/2)}. I take both as known and did not open the cited sources. I checked the irreducibility numerically for every even d ≤ 40. The follow-up is correct but local: it holds for ρ near 1, with no explicit threshold. Its uniqueness claim needs one more line, given below. Every printed number agrees with my independent computation to all the digits shown.

## Re-derivation

**What is taken from survivor.md.** (S1) §3: a mixture with TV error O(t^d) at prefix m has bounded scaled terminal support, and its terminal law tends to the b-node Gaussian quadrature rule. (S2) §4: E = π − ν is matched at the fixed early binary time a_d (hierarchy §5) by Σα_iB_i. The α_i depend only on π, not on the prefix length. The norm bound after survivor (3) gives α_i = O(t_m^{d−i}). The residual satisfies survivor (4), and the B_i satisfy survivor (3), at every prefix k with k → ∞ and k = o(r). (S3) §4, converse: for any fixed a there is a mixture on at most b bands with α_i = −c a_i t_m^{d−i} and a Gaussian quadrature limit. (S4) §5: F has a unique minimiser a_*. R_{a_*} has d simple positive roots. The integration-by-parts identity holds. I re-derived S4 myself; it is elementary. S1–S3 are under separate review.

**(1).** Put u = m/k. Then α_i t_k^i = −c t_k^d u^{d−i} a_i, so E^{(k)}/t_k^d = −c R_{S_u a}(X_k) + o_{L¹(ν)}(1). Half the L¹ norm tends to F(S_u a), because X_k tends to χ²_3 with moments. The subsequence argument makes this uniform over m ≤ k ≤ j. For the lower bound, take u in (ρ,1]. The grid m/k has mesh at most 1/m and covers [m/j,1], so some grid point lies near u, and the liminf is at least max over [ρ,1] of F(S_u a_∞), which is at least M(ρ). This direction does not need continuity of M. The upper bound uses S3 with a fixed a. The objective is coercive because the u = 1 term is F(a). Finally M(0) = F(0), since S_0 a = 0, and M(1) = F(a_*). Confirmed, given S1–S3.

**§2, g has no zero components.** For a centred monic polynomial of degree i, the antiderivative against the density √(x/2π)e^{−x/2} is −2w(x)B_{i−1}(x)/√(2π), with w = x^{3/2}e^{−x/2}. I checked the identity d/dx[w x^k] = −½·x^{1/2}e^{−x/2}(x^{k+1} − (2k+3)x^k). On (0, x_1) the sign of P_d is +, since d is even, so g_i = (2c/√2π) Σ_l (−1)^l w(x_l)B_{i−1}(x_l). The coefficients are algebraic. They are not all zero, because deg B_{i−1} < d. So L–W applies. Confirmed. Later steps use only g ≠ 0 (§2) and g_{d−1} ≠ 0 (§3).

**Strict decrease.** I checked each step. The semigroup property gives uv ∈ [ρ,1]. Max-convexity makes the average ā optimal. Equality in Jensen holds pointwise by continuity in x. So R_{S_{uv}a}(x) never takes opposite strict signs for two values of v. Near a sign change ξ of the centred monic R_{S_u ā}, every member is ≥ 0 on one side and ≤ 0 on the other. Hence R_{S_{uv}a}(ξ) = 0 for all v in an interval of positive length. The exponents d − i are distinct and positive, so P_d(ξ) = 0 and a_iP_i(ξ) = 0 (u ≥ σ > 0). The formula P_d = (−2)^d d! L_d^{(1/2)}(x/2) is right. I derived the coefficients (−1)^{d−k} C(d,k) ∏_{m=k+1}^{d}(2m+1) from the Laguerre sum. They match Gram–Schmidt from the moments (2n+1)!! for d ≤ 40. Irreducibility follows from Schur's theorem that H_{2n+1}(x)/x is irreducible, since that polynomial is a multiple of L_n^{(1/2)}(x²). The argument only needs P_d to share no root with any P_i, i < d. Then a = 0, which contradicts M(ρ) < F(0) for ρ > 0. Continuity also holds, since all optimisers lie in the compact set {F ≤ F(0)}. Confirmed.

**Both endpoints active; certificate (2).** If the left end is slack, the same a works on [ρ − δ, 1]. If the right end is slack, S_{1+ε}a works on [ρ/(1+ε), 1]. Either way M is not strictly decreasing. F is C¹ everywhere, since R_a is a nonzero polynomial and so has a null zero set. The gradient of a ↦ F(S_u a) is S_u∇F(S_u a). Danskin, separation and Carathéodory in R^{d−1} give (2) with at most d points. A certificate supported inside a smaller interval [α, β] would give M(α/β) = M(ρ). Confirmed.

**(3).** K is closed and bounded. A small step −s g_{d−1}e_{d−1} lies in K: s ↦ F(−s g_{d−1}e_{d−1}) is convex with negative slope at 0, and S_u only shrinks s. F is smooth near 0, so F(S_u a) = F(0) + u g_{d−1}a_{d−1} + O(u²) uniformly on bounded sets. For the upper bound on the gain, limits of optimisers lie in K, and testing at u = ρ gives limsup (F(0) − M)/ρ ≤ A. For the lower bound, fix θ. Then h(u) = F(S_u a_θ) satisfies h < F(0) on (0,1] and h′(0) = −(1−θ)A − θs g_{d−1}² < 0. So max over [ρ,1] equals h(ρ) for small ρ. Let ρ → 0 first, then θ → 0. The order of limits is sound, because the liminf does not depend on θ. Confirmed.

**(4) and the Hessian.** Differentiating across the roots gives H_il = c Σ γ′(x)P_iP_l/|R′|. My central differences of the exact gradient agree with this to 10⁻²⁷ for b = 1, 2, 3. H is positive definite, because a polynomial of degree < d cannot vanish at all d roots. S_{1−εs}(a_* + εz) = a_* + ε(z − sDa_*) + O(ε²). By the parallelogram law, min over z of max over s ∈ [0,1] of ‖z − sDa_*‖²_H is ‖Da_*‖²_H/4, attained at z = Da_*/2. The constant ε²/8 is right. Confirmed.

**§4.** For a scalar, u ↦ F(ua) is convex, so the maximum is at an endpoint. I checked sign(g_1) < 0 directly. w(5 − √10) ≈ 0.994 and w(5 + √10) ≈ 0.394. On [a_*, a_*/ρ], F(a) − F(ρa) is strictly increasing. Outside that interval the objective exceeds the crossing value, so the crossing is the unique optimiser. Confirmed.

**Follow-up.** With u = e^{z−t} and a′ = e^{−tD}a, the window becomes z ∈ [−t, t]. P and Q are even in t and analytic near (0, a_*). At t = 0 the bordered Jacobian is [[H, HDa_*], [(HDa_*)ᵀ, 0]]. Its determinant is −det H · (Da_*)ᵀH(Da_*) ≠ 0, since a_* ≠ 0. The IFT then gives an even solution with η = O(t²). The endpoint weights ½ ± η/(2t) are positive. Also ∂²_z f(0, a_*) = (Da_*)ᵀH(Da_*) > 0, so the interior of [−t, t] is strictly below the endpoints, and convexity certifies optimality.

One step is missing. Uniqueness among all optimisers does not follow from local IFT uniqueness alone. The extra line: the Lagrangian L = p₊f(t,·) + p₋f(−t,·) is convex with a positive-definite Hessian at a(t). So a(t) is its unique minimiser. Any optimiser a″ has L(a″) ≤ M = L(a(t)), so a″ = a(t). Gemini's §64 supplies this argument too.

Finally M = F(a_*) + (t²/2)‖Da_*‖²_H + O(t⁴), and t² = (ε² + ε³)/4 + O(ε⁴). So both coefficients equal ‖Da_*‖²_H/8, the coefficient in (4). Confirmed.

## Independent check

The code was written from the statements alone (reviews/claude/windows/wcheck.py and wcheck2.py, run with mpmath at 40 digits). The polynomials are exact rationals. F and ∇F are integrated exactly on the sign intervals with the incomplete gamma function. The Hessian uses finite differences. The minimax near ρ = 1 is solved directly as a two-point certificate by Newton's method, then checked on a grid of interior u. The coefficients come from fitting (M − F(a_*))/ε² at ε = 10⁻², …, 5·10⁻⁴. This does not use the quadratic form.

| Quantity | Note / follow-up | Independent |
|---|---|---|
| windows.py | PASS | PASS, 0.16 s |
| a_*, F(a_*), F(0), b=1 | 2.62638108, 0.14004518, 0.17507645 | 2.62638107886, 0.140045183834, 0.175076449771 |
| Endpoint of K, b=1 | 4.77528408 | 4.77528407995 |
| Table rows ρ = 0.1 … 0.9 | as printed | agree to all 8 printed digits |
| A, b=1 | 0.11432753 | 0.114327525604; (F(0)−M)/ρ = 0.1143260 at ρ = 10⁻⁵ |
| (4) coefficient, b=1 | 0.01094569 | 0.0109456883235 (form); fit ε²: 0.0109456883235, ε³: 0.0109456883234 |
| b=2 | 0.01742346 | 0.0174234616821; fit 0.0174234616821, 0.0174234616784 |
| b=3 | 0.00415832 | 0.00415832135095; fit 0.00415832135095, 0.00415832132906 |
| F(a_*), b=2, 3 (survivor) | 0.0168115675, 0.00165020773 | 0.0168115674991, 0.00165020773315 |
| Components of ∇F(0) | nonzero | all nonzero for b ≤ 3 (smallest 1.4·10⁻⁷, b=3) |
| P_d irreducible | Schur | irreducible mod a prime for every even d ≤ 40 (d=30 first at p=607) |

Runtimes: wcheck.py 31 s; wcheck2.py 7 min (single core, nice 10).

Beyond the claims, wcheck2 follows the two-point certificate for b = 2 and 3 from ρ = 0.99 down to 0.001 in about 130 steps. Every step has weights in (0,1) and negative interior slack, and M is strictly monotone. So on that grid only the endpoints are active for all ρ, not just near 1 (numerical evidence only). (F(0) − M)/ρ at ρ = 10⁻³ is 0.148 (b = 2) and 0.107 (b = 3), consistent with a finite positive A.

## Comparison with Gemini's review

I read GEMINI_CHECKS.md §60 (part 3) and §64 (part 2) after forming the verdict. We agree on every point, including the H_{2n+1}(x)/x route to Schur, the order of limits in (3), the bordered determinant and the three coefficients. Gemini also supplies the convex-Lagrangian uniqueness step that the LOG row omits. Differences are of scope only. Gemini took the follow-up coefficients from the quadratic form; I also got them, and the equal ε² and ε³ coefficients, from direct minimax solves. Gemini does not record that §1 rests on survivor §§3–4. The §64 heading says "for Arbitrary b", which is right for b, but the result is only for sufficiently narrow windows.

## Suggestions

1. Say in §1 which statements of survivor §§3–4 are used (S1–S3 above).
2. In §2, note that only g ≠ 0 and g_{d−1} ≠ 0 are used later. Cite Schur's Hermite result directly: H_{2n+1}(x)/x is a multiple of L_n^{(1/2)}(x²).
3. In (4), γ′ for the density clashes with the derivative notation; a different symbol would help.
4. In the follow-up, add the one-line uniqueness argument and state that it is local in ρ.
