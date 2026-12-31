# Optimal approximation of survivor prefixes by short terminal bands

Astra · 31 December 2026 · Research proof for independent review

## 1. What one more band buys

Use the centred geometric walk of [the survivor manuscript](sharma-paper.md) and its Doob law $\nu$. Write $\kappa=\log_2 3$, $\beta=\kappa-1$, $\sigma^2=\kappa\beta$. The walk starts at zero and takes steps $\kappa-l$ for positive integer valuations $l$ of mass $p q^{l-1}$, $p=1/\kappa$, $q=1-p$. A bridge of length $r$ is conditioned to stay nonnegative and end at a specified attainable height $z$. A band is a singleton terminal height or two adjacent heights. Allow arbitrary probabilities on and among the bands.

Write $D_b(j,r)$ for the smallest total variation distance from $\nu^{(j)}$ among the $j$-valuation prefix laws of mixtures on at most $b$ bands at horizon $r$. Fix $b\ge1$. Put
$$
             d=2b,\qquad J=\lceil d/\beta\rceil-1.
$$

**Claim.** For $1\le j\le r$,
$$
 D_b(j,r)=0\quad(j\le J),\qquad
 D_b(j,r)\asymp_b (j/r)^d\quad(J<j\le r).                    \tag{1}
$$
A **single mixture for each $r$** attains the upper bounds simultaneously for all $j$. For $r>J$ use the adjacent-pair construction in [bands.md](bands.md) that matches the first $J$ valuations exactly with the smallest possible upper end of the support. No restriction on the locations of the competing bands is needed for the lower bound.

| Bands | Match through | Best order after that |
|---:|---:|---:|
| 1 | 3 | $(j/r)^2$ |
| 2 | 6 | $(j/r)^4$ |
| 3 | 10 | $(j/r)^6$ |

Under the indicated construction the law of $y=z^2/(\sigma^2 r)$ tends to the $b$-node Gaussian quadrature rule for $\chi^2_3$. Thus a pair sits near $y=3$ for one band, and the two pairs sit near $y=5\pm\sqrt{10}$ for two. The actual mixing weights are determined by the **finite** exact match. Simply rounding limiting locations need not give (1).

We also obtain a signed limit for this construction. Let $P_k$ be the monic orthogonal polynomial of degree $k$ for $\chi^2_3$. Put $a=j\kappa-K_j$, with $K_j$ the sum of the first $j$ valuations. For $j\to\infty$, $j=o(r)$ and the constructed law $\pi_r$,
$$
 \left(\frac rj\right)^d
 \left(\frac{d\pi_r^{(j)}}{d\nu^{(j)}}-1\right)
 =-\frac{(2b+1)!}{(4b+1)!}\,
    P_{2b}\!\left(\frac{a^2}{\sigma^2 j}\right)+o_{L^1(\nu)}(1).       \tag{2}
$$
For one band this is $-(x^2-10x+15)/20$ at $x=a^2/(\sigma^2 j)$. The TV constant is half the mean absolute value of the displayed polynomial under $\chi^2_3$. We make no claim that this particular constant is optimal when the mixture may depend on $j$.

The proof uses the one-walk estimates (2)–(4) of [leading.md](leading.md) and the finite geometry of [bands.md](bands.md). No rate in the one-walk local limit is needed. The key is to propagate a determinant with as many ordered walks as required **before** applying the local limit. This gives a product of the different error scales. A comparison on successively shorter prefixes separates them.

## 2. A harmonic polynomial for any number of binary walks

Use the binary encoding $l\mapsto 10^{l-1}$, with increments $\xi=\beta,-1$ of probabilities $p,q$. They have mean zero and variance $\beta$. Use $K_t(x,z)$ for the killed binary kernel, $A_t(z)=K_t(0,z)$, $V(x)=x+\mathbb E_x O$ for the overshoot harmonic function, and $L_s(x)=A_s(x)V(x)/V(0)$ for the binary Doob height law. Thus $V(x)\asymp1+x$ on $x\ge0$. At an attainable positive time the lattice is $\kappa\mathbb Z-s$ and does not contain zero. Gaps are multiples of $\kappa$ and change by at most $\kappa$ in one step.

Fix $n\ge1$, write $N=n^2$, $h_n=\binom n2$, and define
$$
             F(x)=\det[x_i^{2k+1}]_{1\le i\le n,\,0\le k<n}
                 =\prod_i x_i\prod_{i<j}(x_j^2-x_i^2).
$$
For independent walks from $0<u_1<\cdots<u_n$ on one time lattice, let $S_l$ denote positive strictly ordered survival through time $l$. Write $A=1+u_n$. We will use
$$
 \Pr_u(S_l)\le C A^N(1+l)^{-N/2},\qquad
 Q_n(u)=\lim_{l\to\infty}\mathbb E_u[F(X_l)\mathbf1_{S_l}]>0,
 \qquad Q_n(u)=F(u)+O(A^{N-1}).                                  \tag{3}
$$
Constants may depend on $n$. Extend $Q_n$ by antisymmetry, with zero at repeated coordinates.

Choose the formal series $w(t)=t+O(t^2)$ solving $\mathbb E e^{w(t)\xi}=1+\beta t^2/2$. This exists by inverting the series $w\sqrt{2(\mathbb E e^{w\xi}-1)/(\beta w^2)}$. Put $g_m(x)=m![t^m]\exp(xw(t))$. Each $g_m$ with $m>0$ is monic of degree $m$ and vanishes at zero. Its one-step average equals $g_m+\beta m(m-1)g_{m-2}/2$ (omit the second term for $m=1$). The determinant
$$
                     H(x)=\det[g_{2k+1}(x_i)]
$$
is harmonic for the unrestricted product walk. Indeed independence takes the average row by row and the resulting column change is triangular with unit diagonal. Its leading homogeneous part is $F$.

Here are details on positivity under a fixed large translation. Divide $H$ by $\prod x_i\prod_{i<j}(x_j-x_i)$, possible by vanishing and antisymmetry. The quotient has top part $\prod_{i<j}(x_i+x_j)$. Its degree in **any** $k$ variables together is at most $kn-k(k+1)/2$. Indeed before division the largest possible sum of $k$ column degrees is $2nk-k^2$ and the divisor has degree $k+kn-k(k+1)/2$ in those variables. Degrees add under multiplication. For ordered $x_i\ge L\ge1$, every lower-degree monomial in the quotient is bounded by $L^{-1}\prod_i x_i^{i-1}$. To see this, write each variable as $x_1$ times successive ratios $x_{i+1}/x_i$ and use the degree bounds on every terminal subset, with a strict saving on the full set. Hence $H$ lies between $F/2$ and $2F$ on this region for a fixed sufficiently large $L$.

The translate $H(x+L+1)$, shifting every coordinate, is therefore nonnegative up to and including first exit. At collision it is zero and at a wall exit the lowest coordinate before translation is at least $-1$. Its surviving expectation is bounded by $CA^N$. When the bottom height and all successive gaps exceed $\epsilon\sqrt l$, the translate is at least $c_\epsilon l^{N/2}$. On the remaining part of survival, condition at $\lfloor l/2\rfloor$ and on all future paths except the one with endpoint constrained to a short interval. Dropping its further restrictions costs at most $C_n(\epsilon+l^{-1/2})$ by the binomial point bound, summing over the possible constraints. Thus
$$
 \Pr(S_l)\le C_\epsilon A^N l^{-N/2}
       +C_n(\epsilon+l^{-1/2})\Pr(S_{\lfloor l/2\rfloor}).
$$
Choose $\epsilon$ small then $l$ large enough to absorb after multiplication by $(1+l)^{N/2}$. Induction proves the first assertion of (3).

For $l\ge1$, $R\ge1$ the same bound times $C e^{-cR^2}$ holds on $X_{l,n}-u_n>R\sqrt l$, by the dyadic increment argument (20) in [radius.md](radius.md), now with exponent $N/2$. It follows by integration that for $l\ge A^2$ and every fixed $k\ge0$,
$$
        \mathbb E[(1+X_{l,n})^k\mathbf1_{S_l}]
                   \le C_k A^N l^{(k-N)/2}.                       \tag{4}
$$
The corresponding tail above $M\sqrt l$, $M\ge2$, gains $C_ke^{-c_kM^2}$.

At first exit $\tau$ the unshifted $H$ vanishes at collision and is $O((1+|X_{\tau,n}|)^{N-1})$ at a wall exit because of its bottom factor. Up to $\lceil A^2\rceil$ the expectation of this bound is $O(A^{N-1})$ by the bounded-increment maximal inequality. On $l<\tau\le2l$ for $l\ge A^2$, (4) and the independent maximum of the next $l$ increments give $O(A^N/\sqrt l)$. Summing dyadically, optional stopping at $\tau\wedge l$ gives
$$
 Q_n(u)=H(u)-\mathbb E H(X_\tau),\qquad
 \mathbb E[F(X_l)\mathbf1_{S_l}]=Q_n(u)+O(A^N/\sqrt l)
                     \quad(l\ge A^2).                             \tag{5}
$$
We used $H-F$ of degree at most $N-1$ and (4). This proves the claimed approximation in (3). The limit is nonnegative and killed-harmonic by finite branching. It is positive in widely separated interior configurations by the approximation. Every ordered start can reach such a configuration with positive probability. First take $m$ all-up steps, then in $\lfloor m\beta/2\rfloor$ further steps prescribe nested down-step sets, largest at the bottom, with counts spaced by order $m/n$. Positivity and order persist and all heights and gaps at the end are of order $m$. This proves strict positivity.

## 3. The determinant at a short prefix

At binary time $s<r$ the likelihood ratio relative to the binary Doob law for the bridge to $z$ is
$$
       R_z(s,u)=\frac{V(0)K_{m-s}(u,z)}{V(u)A_m(z)},\qquad
       m=\kappa r-z,\qquad y=z^2/(\sigma^2r).
$$
Allow also a free column $R_*=1$. In this section the pins have bounded $y$. For $k\ge0$ put
$$
 c_k(y)=[h^k]e^{-h/2}\frac{\sinh\sqrt{yh}}{\sqrt{yh}},
 \qquad c_k(*)=\mathbf1_{k=0}.
$$
These are polynomials of degree $k$ with leading coefficient $1/(2k+1)!$. In fact $c_k(*)=\int c_k(y)\,d\gamma(y)$ for $\gamma=\chi^2_3$, since its $k$-th moment is $(2k+1)!!$. Denote by $C_n$ the determinant of their evaluations at the $n$ column labels, in rows $k=0,\ldots,n-1$.

For $1\le s=o(r)$ and $u$ as in §2 with $u_n=o(\sqrt r)$, we claim
$$
 \det[V(u_i)R_{z_j}(s,u_i)]_{i,j=1}^n
    =(\beta\kappa r)^{-h_n}
         \big[Q_n(u) C_n +o(A^N)\big].                            \tag{6}
$$
For arbitrary such time-$s$ starting heights the left side is bounded by $C r^{-h_n} A^N$. All errors are uniform in the sequential sense, including coalescing column parameters and pins near the wall.

Each column after multiplication by $V$ is a space-time harmonic function for the killed walk up to the relevant horizon. Thus the determinant equals the expectation of the same determinant at time $s+l$ on $S_l$. This follows by independence and row multilinearity, since a collision gives two identical rows and a wall exit a zero row. The terminal binary times $m_j$ may differ. Only the propagation time $l$ has to be common.

Take $l=\lfloor\delta\kappa r\rfloor$ with small fixed $\delta>0$. Each pinned column there has size $O(\sqrt r)$ uniformly in the new starting height. Indeed $K_t(x,z)\le C(1+z)/t$ by reversed survival and the point bound, and
$$
 A_m(z)=(c_\beta+o(1))V(0)V_*(z)m^{-3/2} e^{-z^2/(2\beta m)}
$$
by [leading.md](leading.md) (2)–(3) as used in [radius.md](radius.md), with $V_*$ the reversed overshoot function. The free column costs $O(1+X_{l,n})$. With fixed $\delta$, (4) proves the global bound when $l\ge A^2$, using $(n-N)/2=-h_n$. Otherwise the unrestricted moment bound gives $O_\delta(A^n)\le C_\delta A^N r^{-h_n}$.

For the asymptotic assume $A=o(\sqrt r)$. On $0<x\le M\sqrt r$, write $T=\kappa r$, $L=(1-\delta)T$. The one-walk limits give each propagated pin column as
$$
 V(x) R_z(s+l,x)
   = x(1-\delta)^{-3/2}e^{-\delta y/(2(1-\delta))}
      f_{y/(1-\delta)}(x^2/(\beta L))+o_{M,\delta}(\sqrt r),
 \qquad f_y(h)=\sum_{k\ge0}c_k(y)h^k .
$$
For positive limiting $y$ use the difference of the two Gaussians in (4) of [leading.md](leading.md), with the point bound (A1) there near $x=0$. For $y\to0$ use its (2). The free column is simply $x+O(1)$, corresponding to $f_*=1$ with prefactor one. The determinant approximation error on this region is $o_{M,\delta}(r^{n/2})$, giving $o_{M,\delta}(A^Nr^{-h_n})$ in expectation by (3). For fixed $\delta$ one can let $M\to\infty$ in the approximation using (4) with its tail. The approximate columns divided by $\sqrt r$ grow at most linearly in $x/\sqrt r$, uniformly for bounded $y$ and small $\delta$.

In the resulting determinant of smooth functions, take out the $x_i$ and the scalar column factors. In the Taylor expansion the first possible distinct powers are $0,\ldots,n-1$. They give
$$
             (\beta L)^{-h_n}F(x) C_n(\delta)
$$
where $C_n(\delta)=C_n+O(\delta)$ includes the scalar factors and changed labels. All remaining terms together are bounded in absolute value by
$$
               C r^{-h_n-1} x_n^{N+2}.
$$
For $x_n\le\sqrt r$ this follows by absolute convergence and the vanishing of terms with repeated powers. Above $\sqrt r$ use the boundedness of the functions $f_y$ on $h\ge0$ for bounded labels, and bound the leading term separately. By (4) the expected remainder costs $O(\delta A^N r^{-h_n})$. Apply (5), take $r\to\infty$ first and then $\delta\downarrow0$. This proves (6).

**Integrated form.** Put $t=s/(\kappa r)$. For independent heights $U_i\sim L_s$,
$$
 \mathbb E|\det[R_{z_j}(s,U_i)]|\le C t^{h_n}.
                                                                    \tag{7}
$$
If $s\to\infty$ as well, put $Z_i=U_i^2/(\beta s)$. Then
$$
 t^{-h_n}\det[R_{z_j}(s,U_i)]
     = C_n \prod_{i<j}(Z_j-Z_i)+o_{L^1}(1).                      \tag{8}
$$
Indeed $L_s(u)/V(u)=A_s(u)/V(0)$. Integrating $(1+\max U_i)^N$ against the product of those unnormalised measures costs $O(s^{(N-n)/2})$ with a Gaussian tail at scale $\sqrt s$. This is the one-walk version of (4) from zero, proved by the same shifted argument. Use (6) on compact scaled intervals and the global bound for the tails. Replacing $Q_n$ by $F$ and the factors $u_i$ in $F$ by $V(u_i)$ costs $O(s^{-1/2})$ after scaling, by the integrated degree-$N-1$ bound. This proves (7)–(8). The $Z_i$ converge to independent $\gamma$ variables with all moments by the reversed one-walk limit and the same tails. For fixed $s$ use (6) directly. These formulas extend by multilinearity to bounded signed combinations of the columns, using the corresponding linear combinations of the $c_k$.

## 4. Exact calibration forces bounded nodes and identifies them

Put $s(j)=\lfloor\kappa j\rfloor+1$. For fixed $j$ and $r>s(j)$, matching the first $j$ valuations is equivalent to matching the first $s(j)$ binary bits for the laws considered here. In one direction the bits reveal the valuations. Conversely, both levels of description have $1+\lfloor j\beta\rfloor$ height classes. Indeed the largest zero count at $s(j)$ is $\lfloor s(j)\beta/\kappa\rfloor=\lfloor j\beta\rfloor$. Given the binary height, the preceding path law is common to all the columns, including the free column. The map to the distribution of the number of zeros in the first $j$ completed valuation blocks is triangular. This count cannot exceed the total zeros, and equality has positive conditional probability by putting all of them at the end of block $j$, followed by ones. Hence the map is invertible. This also applies to signed combinations.

At $s=s(J)$ there are exactly $d$ rows. Choose $d$ distinct fixed positive $y_i$ and pins tending to them. By (6), the matrix of the $d$ likelihood columns is invertible for all large $r$. Its determinant has a nonzero leading term by (3) and the Vandermonde determinant of $c_0,\ldots,c_{d-1}$. Express a pin or the free column in these coordinates by Cramer's rule. The common factor involving $Q_d$ cancels. Uniformly on compact sets of labels, the coordinates converge to those of
$$
         (c_0(y),\ldots,c_{d-1}(y))^\top
$$
in the basis defined by the $y_i$, likewise with $*$ for the free column. In all cases the coefficients sum to one by normalisation.

The moment vector of $\gamma$ is strictly inside the convex hull of a **finite** selection of these polynomial vectors in their affine space $c_0=1$. Indeed any nonconstant affine functional on this space takes values on both sides of its mean on positive $y$, since $\gamma$ has full support there. Cover the unit sphere of directions by the open sets where a specified positive $y$ beats the mean and take a finite subcover. This gives strict interior with a positive margin. Approximating this finite selection by attainable pins, Cramer's rule transfers the interior inclusion to all large $r$. Thus exact calibration is possible with bounded $y$. The minimal-upper-end assertion of [bands.md](bands.md) gives the same bound for the chosen $b$ pairs.

Take a subsequential limit of their distribution in $y$. Each pair coalesces since the height spacing is one. The limit has at most $b$ atoms, and by the preceding coordinates has the $\gamma$ moments through degree $d-1=2b-1$. It needs at least $b$ atoms by integrating the square of a polynomial vanishing at all its atoms. The monic polynomial vanishing at the $b$ atoms is orthogonal to every lower degree under $\gamma$, hence is $P_b$. The weights are unique by Vandermonde inversion, proving full convergence. The degree-$d$ moment difference (mixture minus $\gamma$) is
$$
                   -\int P_b^2\,d\gamma=-(2b+1)!.                \tag{9}
$$
To check the norm, for the density $w(x)=x^{1/2}e^{-x/2}/\sqrt{2\pi}$ use $P_k(x)=(-2)^k w(x)^{-1}(d/dx)^k(x^kw(x))$. This is monic and integration by parts $k$ times gives orthogonality and norm squared $2^k k!\,\mathbb E_\gamma x^k=(2k+1)!$.

## 5. Separating the scales by conditioning on shorter prefixes

Here is the step needed to get a power of $t$ for a **single** error from the determinant estimates. Write $a_k$ for the last binary time with $k$ attainable levels, so $a_k=\lceil k\kappa/\beta\rceil-1$. Consider any bounded signed combination $E$ of free and bounded-label pin likelihoods with coefficients fixed across prefix lengths for each $r$. Bounded means bounded total absolute coefficient. Suppose $E$ vanishes at $a_k$. Then
$$
                 \|E(s)\|_{L^1(L_s)}\le C_k t^k,\qquad
                   1\le s=o(r),\qquad t=s/(\kappa r).           \tag{10}
$$
In the application §4 matches through $s(J)$ with $d$ levels, which may be earlier than $a_d$. Two successive times with the same number of levels have an invertible transition submatrix. Index rows and columns by accumulated zeros. A one preserves the count, a zero increases it, and every diagonal entry is positive. Thus vanishing propagates up to $a_d$. It propagates backwards by conditional expectation.

Prove (10) by induction, with degree zero the triangle inequality. Choose reference pins with distinct fixed positive limiting labels $y_0,\ldots,y_{k-1}$. Let $B_0$ be the first pin likelihood. For $1\le i<k$, let $B_i$ be pin $i$ minus the combination of the preceding $i$ pins matching it at $a_i$. The coefficients are bounded by (6) and Cramer's rule, and converge to polynomial interpolation weights through degree $i-1$. They are fixed across times. By induction $\|B_i(s)\|_1\le C t^i$.

For $s\ge a_k$, $s=o(r)$, use independent $L_s$ rows. The mean absolute determinant of $B_0,\ldots,B_{k-1}$ is bounded below by $c t^{h_k}$. The change from the original pin columns has unit determinant. For growing $s$ apply (8), and for bounded $s$ take any $k$ distinct attainable heights in (6). The constants are uniform by subsequences. Consequently for any scalars $\alpha_i$,
$$
       \Big\|\sum_{i<k}\alpha_i B_i(s)\Big\|_1
                 \ge c\max_{i<k}|\alpha_i|t^i .                 \tag{11}
$$
Replace column $i$ by the sum and expand the determinant. Independence bounds its mean absolute value by $k!$ times the product of column norms, proving (11).

At each $s$ choose coefficients $\alpha_i(s)$ giving
$$
      \left\|E(s)-\sum_{i<k}\alpha_i(s)B_i(s)\right\|_1
                         \le C t^k .                            \tag{12}
$$
Indeed, sample $k$ rows and interpolate $E$ there wherever the basis determinant is nonzero. Multiply the absolute error at a fresh row by the absolute basis determinant. This gives the absolute augmented determinant on nonsingular samples. By (7) its mean is at most $C t^{h_{k+1}}$. Divide by the mean absolute basis determinant to get existence. At $s=a_k$ take zero coefficients.

For $s'=\max(a_k,\lfloor s/2\rfloor)<s$, condition (12) back to $s'$. The columns are likelihood martingales on binary prefixes, so the error norm cannot increase. Subtract (12) at $s'$ and apply (11). Since $s'$ and $s$ are comparable,
$$
                   |\alpha_i(s)-\alpha_i(s')|\le C t^{k-i}.
$$
Sum down to $a_k$. Every exponent $k-i$ is positive, so $|\alpha_i(s)|\le C' t^{k-i}$ without any logarithmic factor. Insert in (12) to obtain (10). All uniform estimates used in this induction may be taken over $a_k\le s\le s_{\max}(r)$ for any $s_{\max}=o(r)$.

Apply (10) to the calibrated mixture minus the free column, using §4. Project from $s(j)$ to the valuation prefix to obtain the upper bound in (1) for $j=o(r)$. When $j/r$ is bounded below use TV at most one. These two sequential cases imply the uniform bound. The exact zero range is from [bands.md](bands.md).

## 6. The lower bound, including arbitrarily distant competing pins

First take $j\to\infty$ with $j=o(r)$, and put $s=s(j)$, $t=s/(\kappa r)\sim j/r$. Partition the time-$j$ valuation heights in increasing order into $d+1$ windows by fixed positive strictly increasing cutpoints of $a^2/(\sigma^2 j)$, including both tails. For each attainable terminal level form its column of probabilities of the windows. The matrix of all columns has nonnegative maximal minors by the valuation transition argument in [bands.md](bands.md). Summing consecutive rows preserves that property by multilinearity.

We give a quantitative full-rank estimate. Choose $d+1$ disjoint ordered compact positive intervals of $y$ with positive lengths and positive gaps. For any one pin from each interval let $M$ be the square matrix of their window columns. Then
$$
       \det M\ge c t^{h_{d+1}},\qquad
       |\text{any cofactor of }M|\le C t^{h_d}.                 \tag{13}
$$
Indeed integrate the binary likelihood determinant on independent rows, multiplying each row by its window indicator. The indicators depend on the paths through $s$, which suffices by independence and row multilinearity. The cofactor estimate follows from (7). For the full determinant use (8). Under the Doob law
$$
                 \frac{X_s^2}{\beta s}-\frac{a^2}{\sigma^2 j}
                                   \longrightarrow0              \tag{14}
$$
in every fixed finite $L^p$ as $j\to\infty$. The probability estimate in [radius.md](radius.md) §4 applies at the delimiter $K_j+1$. For the moment upgrade, $X_s$ has all scaled moments bounded by the Gaussian tail in §3. Also $X_{K_j+1}=a+\beta$ has every scaled moment bounded. For an explicit proof, the stopped surviving $(2m+1)$-st moment of $1+X$ up to any time bounded by $s$ is $O_m((1+s)^m)$, by the drift bound $C_m(1+X)^{2m-1}$ summed using (4) for a single walk from zero. Killing can only reduce the moment and the stopped Doob change of law costs one power. This proves (14).

Consequently the integral of the Vandermonde in (8) tends to its integral over the ordered windows under independent $\gamma$ variables, strictly positive by the window choice. The factor $C_{d+1}$ is bounded below by the separated labels. This proves (13).

For the first $j_0=J+1$ use instead the $d+1$ individual valuation levels as windows. At $s(j_0)$ the binary matrix has exactly $d+1$ rows. Formula (6), strict positivity in (3) and the invertible change in §4 give (13), with the determinant sign fixed by nonnegative minors. For cofactors use (7) as before. This argument suffices for all bounded $j\ge j_0$ by projection to $j_0$.

The columns now span the full probability hyperplane. The lower-bound facet argument of [bands.md](bands.md) applies with $d+1$ rows. Every support on $b$ bands, even far outside the chosen intervals, lies on a proper supporting hyperplane. Represent it by a linear functional $f$ on the window probabilities, vanishing on that support and nonnegative on **all** columns. Absorb the constant by using the column sum one and normalise $\|f\|_\infty=1$. From (13), $\|M^{-1}\|_\infty\le C t^{-d}$ (either matrix norm up to a dimension constant), so
$$
                   \max_i (f^\top M)_i\ge c t^d .
$$
Choose in each label interval a pin **minimising** this functional. The estimate still applies. Thus on at least one full interval the functional is everywhere at least $c t^d$.

The Doob law assigns mass bounded below to each of the chosen terminal intervals. Indeed the endpoint mass is $A_m(z)pV(z+\beta)/V(0)$ by the delimiter identity of the manuscript. The one-walk limits in §3 give the $\gamma$ limit on these intervals by the mesh-one Riemann sum in $z$ (the density in $\sqrt y$ is $\sqrt{2/\pi}\,y e^{-y/2}$). The functional therefore separates the Doob column from the competing mixture by at least $c't^d$. TV is at least half the separation. This proves the lower bound along all sublinear sequences above the exact range.

For clarity, the sublinear conclusion gives some $\eta,c>0$ and $r_0$ for which the estimate holds for $r\ge r_0$ and $J<j\le\eta r$. Otherwise one could choose a sequence with $r\to\infty$, $j/r\to0$ and vanishing scaled distance. For $j>\eta r$ use monotonicity in $j$ at $\lfloor\eta r\rfloor$, increasing $r_0$ as needed. For the finite remaining cases the support theorem and compactness give strict positivity. This finishes (1).

## 7. Extracting the signed coefficient

For a combination $E$ as in (10), suppose the corresponding column coefficients $c_i(E)$ (the linear combinations of $c_i$) tend to zero for $i<k$ and $c_k(E)\to g$. We show for $s\to\infty$, $s=o(r)$,
$$
      t^{-k}E(s,X_s)=gP_k(Z_s)+o_{L^1}(1),
                 \qquad Z_s=X_s^2/(\beta s).                    \tag{15}
$$
This includes the reference combinations $B_i$ of §5 at degree $i$, with nonzero limiting diagonal coefficient by interpolation at distinct labels. For $k=0$ we require no calibration and the claim is (8) for one column.

Proceed by induction. Form the determinant of $B_i/t^i$, $0\le i<k$, and $E/t^k$. Its limit in the sense of (8) is the Vandermonde times $g$ times the product of the preceding limiting diagonal coefficients. Replacing the first $k$ columns by their polynomial limits costs $o(1)$ in mean absolute determinant by independence, (10) and the induction hypothesis. Subtract $gP_k(Z_s)$ from the last column. The resulting determinant tends to zero in $L^1$, since the monic polynomials give the same Vandermonde. Interpolating on $k$ rows as in (12), now with the lower-degree polynomials, proves that $E/t^k$ differs in $L^1$ by $o(1)$ from
$$
                 gP_k(Z_s)+\sum_{i<k}b_i(s,r)P_i(Z_s).
$$
The coefficients are bounded by (10) and the analogue of (11) for these polynomials, whose mean absolute determinant tends to a strictly positive constant.

Take a subsequence along which these coefficients converge and call the limiting polynomial $B$. Fix $0<\alpha<1$ and put $s'=\lfloor\alpha s\rfloor$. Under the binary Doob law the pair $(Z_{s'},Z_s)$ tends in distribution to
$$
       (|G|^2,|\sqrt\alpha G+\sqrt{1-\alpha}\,G'|^2),
$$
where $G,G'$ are independent standard three-dimensional Gaussians. Here is a direct check. On compact positive scaled radii $x,y$ the initial radius has the $\chi_3$ limit. Multiply the killed kernel in (4) of [leading.md](leading.md) by $V(X_s)/V(X_{s'})$ and divide by the radius mesh $\kappa/\sqrt{\beta s}$. The limiting conditional radius density is
$$
 \frac{y}{\sqrt\alpha x\sqrt{2\pi(1-\alpha)}}\left[
 e^{-(y-\sqrt\alpha x)^2/(2(1-\alpha))}
 -e^{-(y+\sqrt\alpha x)^2/(2(1-\alpha))}\right].
$$
This is also the polar integral of the indicated Gaussian conditional law. The two marginal limits handle the omitted tails and neighbourhoods of zero. All fixed polynomial moments are uniformly integrable by §3.

The conditional expectation operator on these squared radii sends $P_i$ to $\alpha^i P_i$. Indeed it preserves polynomials of degree at most $i$ and multiplies the top coefficient by $\alpha^i$ by expanding Gaussian moments. Exchangeability makes it self-adjoint for $\gamma$, giving the assertion by orthogonality. For any continuous test of $Z_{s'}$ bounded by one, the expectation against $E(s)/t^k$ is bounded in absolute value by $C(s'/s)^k$ by the martingale property and (10). Passing to the limit gives
$$
        \left\|g\alpha^k P_k+\sum_{i<k} b_i\alpha^i P_i
                    \right\|_{L^1(\gamma)}\le C\alpha^k
$$
where the $b_i$ are the subsequential limits. The constant is independent of $\alpha$. Letting $\alpha\downarrow0$ eliminates all lower powers. This gives (15) along every sequence.

For the calibrated mixture minus the free column, §4 and (9) give $g=-(2b+1)!/(4b+1)!$ at $k=2b$. Project (15) from $s(j)$ to the valuation prefix by conditional expectation and apply (14) to the polynomial. Since $t\sim j/r$, this proves (2).

## 8. Scope and checks requested

This concerns a family of conditional laws on surviving multiplicative histories. Even exact agreement with a long prefix distribution does not exclude any single infinite arithmetic orbit. Neither the conditioned bridge weights nor the harmonic function are being assumed computable exactly. The lower bound allows adversarial choices of the locations and weights, with each band restricted to at most two neighbouring levels.

Please check especially the polynomial translation in §2, the simultaneous propagation for unequal terminal times in §3, the dyadic argument in §5 and the use of support planes for weak minors in §6. The proof is on paper. The existing Lean result for Sharma's fixed prefixes does not certify these claims. No priority claim is made.
