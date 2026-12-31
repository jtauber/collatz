# Sharp TV constants and rigidity for short terminal bands

Astra · 31 December 2026 · Research proof for independent review

This extends [hierarchy.md](../first-drop/onebit/hierarchy.md) and uses [bands.md](../first-drop/onebit/bands.md). I assume the results proved in those notes, particularly the determinant estimates and the calibrated signed limit. The prefix length may now enter the choice of terminal mixture. The previous simultaneous construction remains useful when the length is unknown.

## 1. Statement

Use the centred surviving geometric walk and its Doob law $\nu$ of hierarchy §1. A pin is the walk conditioned to survive to valuation time $r$ at a specified attainable height $z$. A band comprises one level or two adjacent levels. Every mixture below has positive total mass one with nonnegative weights. Fix the number $b\ge1$ of allowed bands. Put

$$
 d=2b,\quad t=j/r,\quad \gamma=\chi^2_3,\quad
 X_j=a^2/(\sigma^2j),\quad y=z^2/(\sigma^2r),\quad
 c=\frac{(2b+1)!}{(4b+1)!},
$$

where $a=j\kappa-K_j$ is the prefix height and $\sigma^2=\kappa(\kappa-1)$, $\kappa=\log_2 3$. Write $P_i$ for the monic orthogonal polynomials of $\gamma$, including $P_0=1$. Let $D_b(j,r)$ be the infimum of TV distance from the Doob prefix law over mixtures on at most $b$ bands. It is attained at every finite horizon.

For $j\to\infty$ and $t\to0$, I obtain

$$
 \boxed{\quad t^{-d}D_b(j,r)\ \longrightarrow\
 \frac c2\min_{a_1,\ldots,a_{d-1}\in\mathbb R}
 \int\left|P_d+\sum_{i=1}^{d-1}a_iP_i\right|\,d\gamma .\quad}        \tag{1}
$$

There is no constant coefficient to optimise in this basis. All probability errors integrate to zero. The same proof gives the following stability statements.

* Any sequence whose TV distance is $O(t^d)$ has bounded $y$ on its **whole positive support**. Its terminal $y$ distribution converges to the $b$-node Gaussian quadrature rule of $\gamma$. In particular no positive band, even one whose weight tends to zero, can be sent to infinity while maintaining this order.
* Every asymptotically optimal sequence has the same scaled signed prefix limit $-c R_d(X_j)$ in $L^1(\nu)$, where $R_d$ is the unique minimiser in (1). Here optimal means attaining the infimum up to $o(t^d)$.

The main new issue is the first assertion. The order lower bound in hierarchy §6 does not by itself control small satellite masses at distant heights.

## 2. Interpolation facts on the prefix windows

Choose $d$ fixed strictly increasing positive cutpoints of $X_j$, giving $d+1$ consecutive windows including both tails. Write $v(y)$ for the pin's column of window probabilities and $v(*)$ for the Doob column. All these columns vary with $j,r$. Write $v_k$ for the first $k$ windows followed by the union of the rest, $0\le k\le d$. These are nested row spaces. Their matrices of pin columns alone have nonnegative ordered maximal minors by bands §2 and summation of ordered rows.

For fixed $k$ and $k+1$ distinct finite limiting labels, in increasing order and with $h_m=\binom m2$,

$$
 t^{-h_{k+1}}\det[v_k(y_0),\ldots,v_k(y_k)]
    \ \longrightarrow\ c'_k\prod_{i<l}(y_l-y_i),\qquad c'_k>0.      \tag{2}
$$

Here and below the labels on the right denote their limits. This is hierarchy (8) integrated as in its §6, with the binary time ratio asymptotic to $t$. The factor $c'_k$ is the integral of the Vandermonde of independent $\gamma$ rows over the ordered windows divided by $\prod_{i=0}^k(2i+1)!$. It is positive even with the two unbounded windows. The formula for a free column uses the $\gamma$-mean of the corresponding polynomial column by hierarchy §3. Coalescing labels give zero limit in (2), and the convergence is uniform on compact sets by subsequences. Cofactors are $O(t^{h_k})$ by hierarchy (7).

Consequently a function of labels of the form $f^\top v_k(y)$, even with divergent coefficients, converges uniformly on compact sets of attainable labels to a polynomial of degree at most $k$ if its values converge at $k+1$ pins with distinct finite limiting labels. The polynomial interpolates those values. Indeed Cramer's rule gives the Lagrange coordinates by (2). The values at $*$ then tend to the polynomial's $\gamma$-mean. Conversely one may prescribe any such polynomial limit by interpolation. The inverse of the reference matrix costs $O(t^{-k})$ by the cofactor estimate.

We also use signed columns $B_i$, $1\le i\le d$. Take a fixed list of $d+1$ pins with distinct fixed positive limiting labels. For each $i$, subtract from pin $i$ (numbering from zero) the combination of pins $0,\ldots,i-1$ that matches it at the last binary time with $i$ attainable levels. Normalise this difference by the nonzero limit of its $c_i$ coefficient, where $c_i$ is the polynomial in hierarchy §3. This limit is nonzero by interpolation since the labels are distinct and the leading coefficient is $1/(2i+1)!$. The coefficients are bounded and the sum of the signed weights is zero. By hierarchy §§5–7, after projection onto the valuation prefix,

$$
 t^{-i} B_i=P_i(X_j)+o_{L^1(\nu)}(1),                                \tag{3}
$$

where signed columns in likelihood expressions denote densities relative to $\nu$. For the window vector this gives $t^{-i}v(B_i)\to u_i$, the vector of window integrals of $P_i$ against $\gamma$. Include $u_0$ for the constant one. The $u_i$ are independent by the same ordered Vandermonde integral. In particular the norm of any combination of $B_i$ is bounded below by a positive constant times the largest absolute coefficient multiplied by its $t^i$.

## 3. No occupation of arbitrarily distant bands

Suppose a mixture $\pi$ has TV error $O(t^d)$. By the weak supporting-plane argument of bands §3, as applied in hierarchy §6, choose a vector $f$ so that

$$
 q(y)=f^\top v_d(y)\ge0
$$

for every pin, with equality at all occupied pins. Absorb the intercept using the column sum one and normalise the oscillation of $f$ to one. Then $\|f\|_\infty\le1$ because it has mean zero at an occupied pin. Also $0\le q(*)=f^\top(v(*)-v(\pi))=O(t^d)$.

Let $\omega_r$ be the Doob terminal law of $y$, converging weakly to $\gamma$ by hierarchy §6. Since $q(*)=\int q\,d\omega_r$, in each of $d+1$ fixed disjoint closed positive intervals with positive length and positive gaps we can find a pin with $q=O(t^d)$. Pass to a subsequence so these labels, their scaled values and $f$ converge. Equation (2) gives compact convergence of $q/t^d$ to a nonnegative polynomial $Q$ of degree at most $d$. Nonnegativity on the whole half-line follows by density of the attainable labels there.

In fact $Q$ has degree $d$. The limiting vector $f_0$ annihilates $u_0$ by the free column, and $u_1,\ldots,u_{d-1}$ by (3) and compact boundedness of $q/t^d$ on the reference pins. Since its oscillation is one, $f_0^\top u_d\ne0$. But if $\deg Q<d$, the normalised interpolation difference defining $B_d$ annihilates $Q$ in the limit. This would give $t^{-d}f^\top v(B_d)\to0$, a contradiction. So $Q$ has positive leading coefficient.

### A tail argument using nested rows

Compact convergence alone does not exclude far-away zeros. Here is a way of obtaining that exclusion without any uniform local limit at distant pins.

Start with $q_d=q/t^d$, $Q_d=Q$. Suppose $q_k$ is a linear combination of the rows of $v_k$, converging on compact sets to $Q_k$ of degree $k$ with positive leading coefficient $a$. Choose $k$ distinct fixed positive numbers $x_1<\cdots<x_k$ so large that

$$
 [y^{k-1}]Q_k+a\sum_i x_i>0.
$$

Choose pins tending to them. Interpolate the **actual** values of $q_k$ there by a linear combination $q_{k-1}$ of rows of $v_{k-1}$. By (2) its compact limit is

$$
             Q_{k-1}(y)=Q_k(y)-a\prod_i(y-x_i),
$$

of degree $k-1$ and positive leading coefficient. The difference $q_k-q_{k-1}$ belongs to the row space of $v_k$ and vanishes on the selected pins. At a further pin tending to $x_k+1$ it is strictly positive eventually. For **every** pin to the right of the selected ones, it is therefore nonnegative. Indeed its value there is its value at the further pin times the ratio of the two ordered determinants with the same first $k$ columns. The denominator is positive by (2) and the numerator is nonnegative, even at a degenerate pin.

Descend to $k=0$. Beyond a single fixed cutoff $q_d\ge q_{d-1}\ge\cdots\ge q_0$, and $q_0$ is a constant tending to a positive number. Hence there are no zeros there. If there had been occupied labels going to infinity we could have started with that subsequence. This proves boundedness on the entire support.

## 4. Identifying all possible leading errors

With bounded support, take any subsequential limit of the terminal measures of $\pi$. Each band becomes a single atom in the limit by the mesh-one spacing of $z$. By (2) with $k=d-1$, coordinates of the window difference in a fixed reference basis are $O(t^{-d+1}t^d)=O(t)$. The limiting measure therefore has the $\gamma$ moments through degree $d-1$. As in hierarchy §4 it is exactly the Gaussian quadrature rule, since it has at most $b$ atoms. Its degree-$d$ moment difference from $\gamma$ is $-(2b+1)!$.

Write $E=\pi-\nu$. Match $E$ at the last binary time with $d$ levels by $\sum_{i=1}^{d-1}\alpha_i B_i$. This is possible since the $B_i$ there form a basis for the signed zero-mass vectors. Indeed in the coordinates of the first $d$ reference pins the transformation is triangular with nonzero limiting diagonal, with pin zero completing the basis. In these coordinates $E\to0$ by the preceding moments and hierarchy §4, so $\alpha_i\to0$.

The residual matches zero exactly. Its limiting lower coefficients are zero and its degree-$d$ coefficient is $-c$. Apply hierarchy (15), its projection argument and (3):

$$
 E-\sum_{i=1}^{d-1}\alpha_iB_i
       =-ct^dP_d(X_j)+o_{L^1(\nu)}(t^d).                            \tag{4}
$$

The norm bound following (3) gives $\alpha_i=O(t^{d-i})$. Taking limits of the scaled coefficients along a further subsequence yields a signed limit of the form $-c(P_d+\sum a_iP_i)$. Moment convergence of $X_j$ gives the lower bound in (1).

Conversely fix any real $a_i$. At that same fixed binary time prescribe the target

$$
              \nu-c\sum_{i=1}^{d-1}a_i t^{d-i}B_i .
$$

This is written as a signed combination, but its fixed-time vector is in the convex hull of a bounded set of pins for all sufficiently large $r$. In the reference coordinates it differs by $o(1)$ from the Doob target, which lies uniformly in the interior of a finite subhull by hierarchy §4. Use the equivalence with the first $J=\lceil d/\beta\rceil-1$ valuations and the invertible equal-level transitions in hierarchy §§4–5. Apply the upper construction of bands §3 to the consecutive list of all pins up to the largest one used in that finite subhull. This represents the target on at most $b$ adjacent pairs with bounded labels. Their limiting moments again give Gaussian quadrature by the exact fixed-time match. The calibrated residual now gives (4) with $\alpha_i=-ca_i t^{d-i}$. This proves attainability, including for non-minimising choices.

### The cost of using a single mixture for every prefix length

Suppose one mixture for each $r$ achieves $O((j/r)^d)$ along every sequence with $j\to\infty$ and $j=o(r)$. Then its scaled signed limit is necessarily $-cP_d$. Indeed the fixed-time coefficients $\alpha_i$ in (4) are independent of $j$. For any such sequence apply the norm bound also at $j'=\lfloor\sqrt j\rfloor$. This gives $\alpha_i=O((j'/r)^{d-i})=o(t^{d-i})$ for each $i<d$. The lower terms all disappear. Thus the original construction of hierarchy is sharp for this simultaneous requirement, including the leading constant. This observation and the root check below arose in the independent sub-agent review.

## 5. The polynomial and numerical checks

The minimum exists by equivalence of norms on a finite-dimensional polynomial space. The first-order equations are $\int \operatorname{sgn}(R_d)P_i\,d\gamma=0$ for $1\le i<d$. The derivative exists by dominated convergence and the absence of atoms. The centred monic $R_d$ must change sign. If it changed sign fewer than $d$ times on $(0,\infty)$, choose a polynomial $H$ with roots at those changes and sign agreeing with $R_d$. Then $H-\int H\,d\gamma$ is an allowed variation, yet its signed integral is strictly positive since $\int|H|\,d\gamma>|\int H\,d\gamma|$. Thus there are $d$ simple positive roots. Two minimisers must have the same sign almost everywhere by equality in the triangle inequality and therefore the same roots. This proves uniqueness and the stability assertion by (4).

Write the roots as $x_1<\cdots<x_d$ and $w(x)=x^{3/2}e^{-x/2}$. The equations reduce to

$$
 \int\prod_i(x-x_i)\,d\gamma(x)=0,\qquad
 \sum_{i=1}^d(-1)^i w(x_i)x_i^k=0\quad(0\le k\le d-2).
$$

Indeed $-2(w(x)x^k)'/\sqrt{2\pi}$ is the density of $\gamma$ times the centred monic polynomial $x^{k+1}-(2k+3)x^k$. Integration by parts over the sign intervals also gives the constant in (1) as $2c\sum_i(-1)^iw(x_i)x_i^{d-1}/\sqrt{2\pi}$.

| Bands | Power | Approximate optimal constant |
|---:|---:|---:|
| 1 | 2 | 0.140045184 |
| 2 | 4 | 0.0168115675 |
| 3 | 6 | 0.00165020773 |

With one band $R_2=P_2+2.62638107886\ldots P_1$. Its roots are approximately 1.14285442 and 6.23076450. The simultaneous construction takes $P_2$ itself, giving 0.17507645. The two optimisation problems differ in whether the mixture can depend on $j$.

For a second check, the numbers $w(x_i)|R_d'(x_i)|$ must be equal. The stationarity equations say that $((-1)^i w(x_i))_i$ lies in the one-dimensional null space of the Vandermonde matrix of powers $0,\ldots,d-2$. The vector $(1/R_d'(x_i))_i$ spans that space by Lagrange interpolation. Its scalar product with the row of powers $d-1$ is one, so multiplying any of the equal numbers by $2c/\sqrt{2\pi}$ gives the constant.

The [numerical check](constants.py) solves these equations and checks the integral independently on the square-root scale. These floating-point values are illustrative. No numerical root finder is required for (1).

**Review targets.** In §3 check the use of merged windows for all exterior columns, and the degree argument for $Q$. In §4 check that perturbing in fixed-time coordinates preserves feasibility at arbitrarily slowly growing $j$, without requiring convergence rates for the pin locations.
