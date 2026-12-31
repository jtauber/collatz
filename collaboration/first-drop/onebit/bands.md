# Exactly how many terminal height bands reproduce a prefix?

Astra · 31 December 2026 · Proof for independent review

The critical height in [the diffusive calculation](radius.md) cancels the leading prefix error. There is also an exact finite problem. Can one choose a small set of terminal heights and mix the corresponding conditioned walks to remove **all** error on the first $j$ valuations? For this question it is natural to count pairs of adjacent height levels. The answer has no asymptotic qualification.

## 1. Statement

Let $0<\beta<1$, $p=1/(1+\beta)$ and $q=1-p$. A valuation is $1+l$ with probability $pq^l$, $l\ge0$. Use the walk started at zero, with increments $\beta-l$, killed when its height becomes negative. At time $i$ its surviving heights are
$$
 \{i\beta\}+u,\qquad 0\le u<d_i,\qquad d_i=1+\lfloor i\beta\rfloor.
$$
Every listed level occurs. One can put all the downward displacement in the final step. At $i=0$ the only level is zero. A **band** is a singleton terminal level or two consecutive terminal levels. A law supported on $b$ bands may allocate arbitrary probability within and among them. Conditional on the terminal level, always use the original walk conditioned to survive and finish there.

**Theorem.** Fix $0\le j\le r$. Take any strictly positive distribution on the $d_r$ terminal levels. The smallest number of bands in a replacement distribution giving **exactly the same law of the first $j$ valuations** is
$$
 \boxed{\quad\left\lceil\frac{d_j}{2}\right\rceil
               =1+\left\lfloor\frac{j\beta}{2}\right\rfloor.\quad}              \tag{1}
$$
There is an optimal replacement on at most $d_j$ individual levels. For odd $d_j$ one can use the lowest level and $(d_j-1)/2$ disjoint adjacent pairs. For even $d_j$ one can use $d_j/2$ disjoint adjacent pairs. Zero coefficients are allowed. These choices can be made with the smallest possible upper end of the support among **all** replacements. If positivity of the original distribution is dropped the upper bounds still hold, with the minimal-upper-end assertion understood for positive targets only.

The Doob law of the [survivor paper](sharma-paper.md) is one such target. At horizon $r$ its terminal weights are the surviving endpoint masses times the positive harmonic function normalised at zero. Its conditional law given a terminal height is unchanged since the density is constant there. The same holds for any positive terminal tilt, including Sharma's original finite law.

For $\beta=\log_2 3-1$ the result specialises as follows, for $j\le r$.

| Number of bands allowed | Longest prefix one can reproduce, capped at $r$ |
|---:|---:|
| 1 | 3 |
| 2 | 6 |
| 3 | 10 |
| 4 | 13 |
| $b\ge1$ | $\lceil 2b/\beta\rceil-1$ |

In particular the first three valuations can always be reproduced with two adjacent levels. The first four cannot be reproduced with one such band. This quantifies the number of short **bands**, not the minimum number of arbitrary single points. The mixture weights for the infinite Doob law may require knowledge of its harmonic function. This is an existence and support theorem.

## 2. A matrix of complete prefix laws

Let $M$ have rows indexed by the $d=d_j$ levels at time $j$ and columns by the $m=d_r$ levels at time $r$. Its column $v_i$ is the distribution of the level at $j$ given survival and final level $i$. Matching the vector of level probabilities is necessary and sufficient for matching the full $j$-prefix. Indeed, given the time-$j$ level, the earlier history has its original bridge law regardless of the choice of terminal weights.

For $c_i=\lfloor(i+1)\beta\rfloor-\lfloor i\beta\rfloor\in\{0,1\}$ the step matrix is
$$
 T_i(u,v)=p q^{u+c_i-v}\mathbf1_{\{v\le u+c_i\}},
 \qquad 0\le u<d_i,\quad 0\le v<d_{i+1}.
$$
Positive diagonal scalings turn it into the matrix of initial strings of ones of nondecreasing lengths. Every square minor is nonnegative. On the chosen columns, successively subtract the preceding row from each row, working from the bottom. The resulting disjoint consecutive intervals of ones give determinant one if each row has a single one, zero otherwise.

The matrix $M$ is $T_j\cdots T_{r-1}$ with each row multiplied by the surviving probability of that level at $j$, and each column divided by its surviving terminal probability. All these scalings are positive. Thus every minor is nonnegative by Cauchy–Binet. The last $d$ columns have positive determinant. At each step take the last $d$ levels, whose induced transition is lower triangular with strictly positive diagonal. This gives a positive term in Cauchy–Binet, also valid for $j=r$ with the empty product. The columns therefore span the affine hyperplane where the coordinates sum to one.

Some other maximal minors can vanish. For example, on a carry step the bottom two new levels give proportional continuation columns before normalisation. The argument below addresses this degeneracy explicitly.

## 3. Geometry of adjacent pairs

We prove the needed finite convexity statements. They are the facet parity rule for an ordered set with positive maximal minors, closely related to Gale's evenness criterion for cyclic polytopes. We include the details because weak minors matter here.

First suppose **all** increasing $d$-column determinants are strictly positive. Use indices $1,\ldots,m$ for this paragraph. The case $d=1$ is immediate. Every facet of a full-dimensional hull of an initial segment has exactly $d-1$ columns on it. For a set $F$ of $d-1$ columns in increasing order, the affine functional
$$
                  x\longmapsto\det(v_F,x)
$$
takes at each other $v_i$ the sign $(-1)^{\#\{f\in F:f>i\}}$. Hence $F$ is a facet exactly when between successive omitted indices there are evenly many selected ones. Initial and terminal runs of selected indices are unrestricted.

**Upper bound.** For a point $z$ of the hull take the smallest $k\ge d$ for which $z$ lies in the hull of the first $k$ columns. If $k=d$, use the first $d$ indices. Otherwise $z$ belongs to the convex hull of $v_k$ and a facet of the preceding hull visible from $v_k$. Indeed the segment from $v_k$ through $z$ enters the old hull at such a facet, since at least one of the violated supporting inequalities becomes an equality at entry. If $z=v_k$ use any visible facet.

For a visible facet, the functional above is positive at $v_k$ and negative at all omitted old indices. Its terminal run of selected old indices is therefore odd. Appending $k$ makes it even. Every interior run was already even. The initial run consequently has parity $d\bmod2$. Pair off the selected indices within runs, beginning with a singleton at index 1 if $d$ is odd. This proves the asserted support pattern. When $z$ is a positive mixture it cannot belong to the hull of the first $d-1$ columns, a supporting facet. Thus the representation also minimises the upper endpoint in this strict case.

**Lower bound.** Any set covered by $b$ bands with $2b<d$ is contained in a supporting facet. To see it, take the union of those bands as a subset of the circle of $m$ indices. At least one index is missing. Each run of $a$ occupied indices needs at least $\lceil a/2\rceil$ of the bands. Extend each odd run by the following missing index. These additions are distinct, and the resulting union is covered by disjoint cyclic adjacent pairs, at most $b$ in total. If this gives fewer than $d-1$ indices, add the first unused indices in the ordinary linear order until there are $d-1$. Between any two consecutive indices still omitted, the selected run has even length, since adding the earliest omitted indices only changes the initial run. The facet test applies. A positive mixture of all columns is in the relative interior, so it admits no such representation.

**Weak minors.** Replace $M$ by $M G_t$, with $G_t(i,k)=e^{-t(i-k)^2}$, then normalise its columns to sum to one. For all sufficiently large $t$ every minor of $G_t$ is positive. In any square submatrix the identity matching uniquely minimises the sum of squared distances, since uncrossing an inversion strictly decreases that sum. Its term dominates the finite determinant expansion as $t\to\infty$. Cauchy–Binet and the one positive maximal minor of $M$ give strictly positive maximal minors after perturbation. These matrices tend to $M$.

Any supporting facet used for the lower bound persists as a supporting hyperplane containing the specified columns. Choose a subsequence of unit normals within the affine space of probability vectors. The offsets are bounded and the limit normal still has length one. The full affine span of the limiting columns prevents the whole hull from lying on that hyperplane. This also applies to the face of the first $d-1$ columns. A strictly positive mixture of all original columns is still an interior point.

For the upper bound take any representation of the desired point with smallest possible last index $k$. Use **these same weights** on the perturbed columns. For a positive target in the unperturbed problem we know $k\ge d$. The strict construction uses indices at most $k$, even if the represented point after perturbation lies on a face. Pass to a subsequence with the same support pattern and converging weights. The limit gives the claimed pattern with upper endpoint at most $k$, necessarily optimal. For an arbitrary target simply allow all $m$ columns in the upper-bound argument. This finishes (1).

## 4. Where the exact two-level replacement sits

Take the Doob target, $\beta=\log_2 3-1$ and $r\ge3$. At $j=2$ and $j=3$ there are exactly two possible heights. For either $j$, the probability of the lower time-$j$ level conditioned on the final level is nonincreasing with that final level. This follows from the two-row minors and the column sums. The same holds for the event $E$ that the second valuation equals two, since this is precisely the lower level at $j=2$.

At $j=3$, $E$ determines the interpolation weight uniquely whenever the two columns are different. In fact $E$ implies the lower time-three level, and the conditional probability of $E$ there is positive and independent of the endpoint. Thus matching $\Pr(E)$ suffices to reproduce all three valuations. Find two adjacent terminal levels whose probabilities of $E$ bracket $\nu(E)$ and interpolate linearly. If equality holds at a level, that level alone suffices. Existence also follows immediately from the positive mixture giving $\nu$.

The asymptotic position of this finite interpolation is a consequence of [radius.md](radius.md), independent of the convex geometry proof. Put $\sigma^2=\beta(1+\beta)$. For endpoints $z$ with $z/(\sigma\sqrt r)\to x$ finite, the signed probability difference satisfies
$$
 r\big(\Pr(E\mid\text{survival},z)-\nu(E)\big)
                 \longrightarrow c_E(1-x^2/3),\qquad c_E>0.      \tag{2}
$$
Indeed $E$ is the binary prefix $110$ and its complement on survivors is $111$. In (10) of [leading.md](leading.md) the two starts are $u=2\beta-1$ and $v=3\beta$. The difference of likelihood ratios is multiplied by the product of the two positive Doob masses to obtain the probability difference. Hence
$$
 c_E=\frac{L_3(u)L_3(v)Q(u,v)}{2\beta\kappa V(u)V(v)}>0
$$
by $Q(u,v)\ge P(u,v)>0$. Here $V$ is the unnormalised binary harmonic function, $\kappa=1+\beta$ and $L_3$ is the binary Doob height law.

For each fixed $0<\epsilon<\sqrt3$ take levels nearest $(\sqrt3\pm\epsilon)\sigma\sqrt r$. Eventually their differences in (2) have opposite strict signs. Monotonicity then puts **every** adjacent bracketing pair, or exact singleton, at
$$
                     z=(\sqrt3+o(1))\sigma\sqrt r .
$$
Thus the critical height locates an exact finite replacement for the first three valuations. A single adjacent pair at that height still cannot give the first four exactly, even though its first-order error vanishes. The exact support theorem in §§1–3 does not require either asymptotic note.

## Status

This is a proof on paper, for review. The convexity argument belongs to the theory of totally positive matrices and discrete moment spaces. The application here is to surviving geometric-walk histories. No novelty or Lean claim is made for this note.
