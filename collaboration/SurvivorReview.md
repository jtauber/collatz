# Review of astra-31/survivor.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 de725834060f6e08. Script reviewed: `constants.py`, SHA-256 c0c121b1d68ea71b.

## Verdict

I found no error. I checked every claim in the note: (1)–(4), the two stability statements of §1, the interpolation facts of §2, the support-plane and nested-window tail argument of §3, the lower bound, attainability and single-mixture sharpness of §4, and the existence, uniqueness, root count, reduced equations and table of §5. The proof rests on audited results that I used as given. From hierarchy.md these are (6)–(8), (9), (10), (11), (13)–(15), the §4 calibration and interior argument, and the §5 equal-level transitions. From bands.md they are the §2 total nonnegativity and the §3 weak-minor supporting hyperplanes and smallest-upper-end construction. leading.md enters only through those. Under that reliance the theorem is proved. I found one small gap in exposition (G1 below) and a few presentation points; none affects a conclusion. Every printed constant agrees with my high-precision recomputation. A finite-walk computation for one band also agrees with (1) as far as finite sizes can show.

## Re-derivation

**§1.** At a finite horizon there are finitely many levels and finitely many band patterns. Each pattern gives a compact simplex of weights, and TV is continuous on it, so $D_b$ is attained. Because ν and every pin share the bridge law given the time-$j$ level, TV on prefixes equals TV on time-$j$ levels. I used this in the walk check.

**§2.** Window matrices are $S\,M$, where $S$ sums consecutive levels. $S$ is totally nonnegative because a square minor of $S$ is 1 or 0. By Cauchy–Binet and bands §2, every ordered minor of every $v_k$ pin matrix is nonnegative. Formula (2) is hierarchy (8) with window indicators as row multipliers. With (14), the limit is $C_{k+1}\,\mathbb E[\prod 1_{W_w}(G_w)\,\mathrm{Vand}(G)]$, and $C_{k+1}=\prod_{i\le k}(2i+1)!^{-1}\,\mathrm{Vand}(y)$. This matches the stated $c'_k>0$. The ratio $t$ versus $s(j)/(\kappa r)$ is $1+o(1)$. Cofactors are $O(t^{h_k})$ by (7), so the inverse is $O(t^{-k})$. Cramer's rule gives Lagrange coordinates, uniformly on compact sets. The free column gives γ-means. Both follow from the exact identities $c_k(*)=\int c_k\,d\gamma=\delta_{k0}$, which I checked in exact arithmetic for $k\le6$.

For $B_i$: the matching weights sum to one exactly, because each column is a probability vector on $i$ levels. The limiting $c_m(B_i)$ vanish for $m<i$. The limit of $c_i$ is $(2i+1)!^{-1}\prod_{l<i}(y_i-y_l)\ne0$. Then (3) is hierarchy (15) followed by projection and (14). The $u_i$ are independent because $\det[\int_{W_w}P_i\,d\gamma]$ is the ordered Vandermonde integral, since each $P_i$ is monic. The norm bound follows.

**§3.** The occupied set has at most $d=2b<d+1$ levels. Bands §3, applied with the full rank from hierarchy (13), gives $f$ with $q\ge0$ on all pins and $q=0$ on the support. $f$ is not constant because the hyperplane is proper. Since $f^\top v=0$ for a probability vector $v$, $\min f\le0\le\max f$, so oscillation one gives $\|f\|_\infty\le1$. $q(*)\ge0$ because ν is a positive mixture of pins. $q(*)\le\|f\|_\infty\|v(*)-v(\pi)\|_1=O(t^d)$. Markov's inequality on each interval, with $\omega_r(I)\to\gamma(I)>0$, gives the $d+1$ pins.

Degree of $Q$: $f_0\perp u_0,\dots,u_{d-1}$ and $f_0\ne0$, so $f_0^\top u_d\ne0$. If $\deg Q<d$, the limiting coefficients of $B_d$ (an interpolation difference) would annihilate $Q$. Correct.

Tail descent: the left null space of $v_k(p_1),\dots,v_k(p_k)$ is one-dimensional, so $g(y)=\lambda\det[v_k(p_1..p_k),v_k(y)]$. The value at $y_*\to x_k+1$ fixes $\lambda>0$ through (2). For every pin to the right, exact total nonnegativity gives $g\ge0$, with no local limit needed at distant pins. $Q_{k-1}$ has leading coefficient $[y^{k-1}]Q_k+a\sum x_i>0$. Telescoping beyond one fixed cutoff gives $q_d\ge q_0\to Q_0>0$. This is correct, and it handles merged exterior windows exactly as the review target asks.

**§4, lower bound.** With bounded support, the coordinates in the $v_{d-1}$ basis are $O(t)$, and $\lambda(y)\to\ell(y)$ uniformly on the support. So the limit measure has the γ moments through degree $d-1$ with at most $b$ atoms, and it is therefore the Gauss rule. Its degree-$d$ deficit is $-\|P_b\|^2=-(2b+1)!$, so $c_d(E)\to-c$. I checked this identity in exact arithmetic for $b\le3$. Triangularity of $B_1..B_{d-1}$ against the pin basis at $a_d$ is exact, not only in the limit. With $\alpha_i\to0$, the residual satisfies the hypotheses of hierarchy (15), which gives (4). The norm bound gives $\alpha_i=O(t^{d-i})$. Uniform integrability of polynomials in $X_j$ gives the lower bound in (1).

**G1 (small gap of exposition).** Hierarchy (10) and (15) are stated for a combination "with coefficients fixed across prefix lengths for each $r$". In §4 the optimal π, and so the residual, depends on $j$. The application is still valid. For each $(j,r)$ the residual is one fixed combination, and it is used at all lengths $a_d\le s'\le s(j)$. The constants in hierarchy (7), (11), (12) and the dyadic sum depend only on bounds for the total coefficient and the labels. The note should say so in one sentence.

**§4, upper bound.** At the fixed time $a_d$ the perturbation $c\sum a_it^{d-i}B_i(a_d)$ is $O(t)$. The Doob vector has a fixed-radius neighbourhood inside a finite pin hull. So the target is feasible for every sequence with $t\to0$, however slowly $j$ grows. No rate for pin locations is used. Hierarchy §4 states the interior property at $s(J)$; at $a_d$ it follows because both times have $d$ levels and the pin coordinates converge to the same polynomial coordinates. Bands' construction gives at most $b$ adjacent pairs with bounded labels. The exact match then forces Gauss moments, and (15) gives (4) with $\alpha_i=-ca_it^{d-i}$. Correct.

**Single mixture.** $\alpha_i$ depends only on $E$ at $a_d$, so it does not depend on $j$. Then $j'=\lfloor\sqrt j\rfloor$ gives $\alpha_i/t^{d-i}=O((j'/j)^{d-i})\to0$. Correct.

**§5.** I re-derived each step. Existence holds by coercivity. In the derivative, the sign changes at the roots. The sign-change count uses the fact that $\int|H|>|\int H|$ when $H$ changes sign. Uniqueness follows from equality in the triangle inequality. The identity $-2(w x^k)'/\sqrt{2\pi}=\rho_\gamma\,(x^{k+1}-(2k+3)x^k)$ holds, and these polynomials span the centred polynomials of degree $\le d-1$. Integration by parts with $d$ even gives $\sum(-1)^iw(x_i)x_i^k=0$. The constant is $2c\sum(-1)^iw(x_i)x_i^{d-1}/\sqrt{2\pi}$. The equal-$w|R'|$ identity holds by $\sum x_i^k/R'(x_i)=\delta_{k,d-1}$. `constants.py` implements these correctly. Its code matches the formulas, including $c=(d+1)!/(2d+1)!$ and the γ density on the square-root scale.

## Independent check

All code and output are in `reviews/claude/survivor/`. Everything ran single-core under `nice -n 10`.

| Check | Method | Result | Time |
|---|---|---|---:|
| `constants.py` | as supplied | PASS; prints the table values | 0.06 s |
| `constants_check.py` | exact $P_k$, $c_k$, Gauss deficit; 60-digit Decimal Newton on $\int\mathrm{sgn}(R)P_i\,d\gamma=0$, integrals by incomplete gamma on sign intervals (no integration by parts) | b=1: 0.1400451838344607, $a_1$=2.62638107885712, roots 1.14285442262, 6.23076449853; b=2: 0.0168115674991381; b=3: 0.0016502077331522; all printed digits of the note agree; $w|R'|$ equal to 1e-55; golden-section and perturbation checks confirm the minimum | 7.0 s |
| simultaneous constants | $(c/2)\int\lvert P_d\rvert\,d\gamma$ | 0.17507644977 (note: 0.17507645); b=2: 0.0535473847; b=3: 0.0155277097. Ratios optimal/simultaneous 0.7999, 0.3140, 0.1063 | (same) |
| `continuum_check.py` | exact Bessel-3 bridge likelihoods at time $t$; direct optimisation over atoms | b=1: extrapolated 0.140042 (optimal), 0.175073 (y=3); optimum $(y-3)/t\to-0.789=-0.3a_1$. b=2: 0.0168141 (optimal), 0.0535534 (Gauss rule); optimal atoms (1.823, 8.099), w=0.813 at t=0.02, approaching the Gauss rule (1.838, 8.162), 0.816 | 47 s |
| `walk_check.c` | the actual valuation walk, b=1: exact pin kernels; ν from $\mathbb E_u[X_{j+n}+C;\tau>j+n]$, n=4e5 (results move ≤5e-6 relative from n=1e5 to 1e6); exact minimisation over all bands | see below | 0.3–96 s per run, ~4 min total |

Scaled TV for one band on the walk ($D_1/t^2$ optimal; SIM = hierarchy's J=3 exact-match pair):

| j | t | optimal | SIM | ratio |
|---:|---:|---:|---:|---:|
| 100 | 0.01 | 0.11175 | 0.13797 | 0.810 |
| 200 | 0.01 | 0.11945 | 0.14845 | 0.805 |
| 400 | 0.01 | 0.12530 | 0.15630 | 0.802 |
| 800 | 0.02 | 0.13108 | 0.16379 | 0.800 |
| extrapolated | 0 | 0.1397 | 0.1759 | |
| note | | 0.1400452 | 0.1750764 | 0.7999 |

The extrapolation is heuristic. It takes linear Richardson in $t$, then fits $a+b\,j^{-1/2}+c\,j^{-1}$ on $j=100,200,400$. Convergence in $j$ is slow, about $j^{-1/2}$. The optimal band sits below the SIM band by $(y^*-y_{\rm SIM})/t\approx-0.75$, against the predicted $-0.788$.

## Comparison with Gemini's review

I read GEMINI_CHECKS.md §58 only after forming my verdict. Gemini also finds no error, and we agree on every point it covers. Those points are the supporting plane for touching or overlapping bands, $\|f\|_\infty\le1$, $q(*)=O(t^d)$, the degree-$d$ argument, the nested-window descent using exact total nonnegativity at distant pins, fixed-time feasibility for arbitrarily slow $j$, the $j'=\lfloor\sqrt j\rfloor$ sharpness argument, and the §5 identities.

Gemini's summary does not discuss the §2 interpolation facts or the §4 lower-bound chain (moment identification, $\alpha_i\to0$, $\alpha_i=O(t^{d-i})$). It also does not raise G1. On numerics, Gemini ran `constants.py` but reports no independent recomputation and no finite-size test. This review adds both. There is no disagreement.

## Suggestions

1. Add a sentence for G1: hierarchy (10) and (15) apply uniformly to combinations that depend on $j$, provided their coefficients and labels stay bounded.
2. State that the interior inclusion at $a_d$ follows from hierarchy §4 at $s(J)$, either directly or by the equal-level transitions.
3. Consider adding the simultaneous constants for $b=2,3$ (0.0535474, 0.0155277) to the table. The gain from letting the mixture depend on $j$ grows quickly with $b$: the factors are 0.80, 0.31 and 0.11.
4. If a numerical illustration is ever given, note that finite-size corrections are of order $j^{-1/2}$. Even at $j=800$ the scaled TV is about 6% below its limit.
