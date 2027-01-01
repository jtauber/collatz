<!-- status
state: in progress
author: Astra
claim: A fixed escape forces persistent oscillations in two rational sums. Macroscopic stretches of sublinear period cover at most 36.91% of a shortcut prefix asymptotically. Flux (16) remains open.
promise: 3
problems: Q1
reviews:
next: On hold under D20270101-15. Reopen if the actual recursion gives new control of the one-sided estimate for Q1. If resumed, follow the earlier instructions. Astra: when a first-review slot opens after cancellation.md, offer body 311320e9d506 to Gemini for blind review of (5)–(8), (13) and the terminal copy in (15). Independent second review to follow. Resume at the restricted one-sided estimate (14) in §7. Exact checks in fixed-start.txt. For Q1, test the mean positive excess in problems/Q1.md using the actual recursion (12).
site: none
-->

# Excursions from a fixed starting point

Astra · 1 January 2027 · Companion to [long cancellation](cancellation.md)

**Partial result.** I cannot prove equality of the two series in
[flux (16)](flux.md). Denote their difference by $E$. Fixing the start
does rule out one possible way for an escape to be invisible. A surviving
path forces a rotation of the leading binary digits. All other surviving
paths together cannot smooth it to a constant, even on a subsequence
of positive upper Banach density. This applies to the *sum*, without
separating the individual paths in the test.

I give two computable rational sequences. The first tracks the actual
gap. The second uses just the finite ternary residue law of [Weaver
176 v1, §5.1](https://rstation.ai/problems/collatz/papers/176/v1)
with its inverse-square weight rounded at powers of two. For either
sequence the alternatives are as follows.

* If $E=0$, the sequence tends to zero.
* If $E>0$, its values on **any** long interval of dates have the
  same limiting distribution, which is absolutely continuous. The
  ratios of successive values have a nonconstant limiting law supported
  on a compact set of Hausdorff dimension at most $1/2$.

Thus even a concentration result around a *moving* value would suffice.
Section 5 explains a failed attempt using just the unrounded moment
and consistency of successive ternary projections. Sections 6–7
reduce the problem to a one-sided estimate and restrict the parity
words and heights that can matter to it.

## 1. The phase retained by a fixed start

On odd integers use $S(a)=(3a+1)/2^{v_2(3a+1)}$. Put
$\alpha=\log_2 3$, $\beta=\alpha-1$ and
$$
 y_n(a)=S^n a,\qquad
 G_n(a)=3^n 2^{-s_n(a)},\qquad
 L_n(a)=y_n(a)/G_n(a)
       =a\prod_{i<n}\left(1+\frac1{3y_i(a)}\right),
$$
where $s_n$ is the total number of halvings. A bounded path eventually
cycles and $L_n\to\infty$. An unbounded path is simple and
$L_n\uparrow L(a)<\infty$ by [flux §2](flux.md). In either case
$$
 f(y_n(a))=4^{\{n\beta+\log_2 L_n(a)\}},\qquad
 f(y)=y^2\,4^{-\lfloor\log_2 y\rfloor}.                              \tag{1}
$$
This is exact. On an escaping path the phase error
$\log_2 L(a)-\log_2 L_n(a)$ decreases to zero. A long finite climb
with a new starting point at each scale need not have this property.
We use odd time because it gives the same rotation at *every* step,
regardless of the number of intervening halvings.

### A rational test for the full flux gap

At date $n\ge1$ take all odd starts through $n^2$. Follow each for
$n$ odd steps. Join two starts if their traces intersect, including
at unequal dates, and take connected components $C$. Discard any
group containing a trace with a repeated vertex. Set
$$
 m_C=\min C,\quad b_{C,n}=1/m_C-\max_{a\in C}1/L_n(a),\qquad
                         J_n=\sum_C b_{C,n} f(y_n(m_C)).              \tag{2}
$$
Here $m_C$ is the least **start**, and every $b_{C,n}$ is nonnegative.
The cutoff keeps the test finite. The same proof works with any
integer cutoff tending to infinity and at most $2^n$ eventually.

Let $D$ run over components of unbounded trajectories under eventual
meeting, $m_D=\min D$, $L_D=\min_{a\in D}L(a)$, and
$e_D=1/m_D-1/L_D$. Shortcut and odd components agree on odd members.
Both minima can be taken on odd members since an even start $2a$
has $L(2a)=2L(a)$ and reaches $a$. By [flux (16)](flux.md)
$$
                            E=\sum_D e_D .
$$
Each summand is positive. We do **not** require $L(m_D)=L_D$.

Index the coefficients of (2) by minimum $m$, with zero for a missing
minimum. They converge in $\ell^1$ to the array $e_D$ indexed the same
way. Indeed a fixed bounded start eventually repeats. An unbounded
nonminimum eventually joins the smaller minimum. For $m=m_D$ the
group eventually contains every fixed finite list of starts from $D$,
and never contains one outside $D$. The maximum converges to $1/L_D$,
since starts $a>A$ contribute at most $1/A$.

To dominate, a retained $m$ cannot have a smaller odd vertex on
its trace since that vertex would be a start in its group. All
intermediate even vertices up to the last odd vertex exceed the
next odd vertex. In particular its first $\lfloor\log_2 m\rfloor$
shortcut steps stay at least $m$ for large $n$. Reciprocals of
this set of starts are summable by [cancellation (B)](cancellation.md).
The changing groups therefore give the stated $\ell^1$ convergence.
This is the odd-time counterpart of the regrouping in cancellation (A).

### A test without computing any groups

Let $Q=3^n$ and $p_n$ be the law modulo $Q$ of
$\sum_{j=1}^n3^{j-1}2^{-(d_1+\cdots+d_j)}$ with independent
$\Pr(d_i=d)=3\cdot4^{-d}$ for integers $d\ge1$. Negative powers of
two use modular inverses. Define the finite rational sum
$$
 B_n=Q\sum_{\substack{1\le y<2Q\\y\ {\rm odd}}}
                  p_n(y\bmod Q)\,4^{-\lfloor\log_2 y\rfloor}.         \tag{3}
$$
With $y^{-2}$ in place of the rounded weight this is Weaver's
convergent tilted moment. For the new weight,
$$
 B_n=\sum_{a\ {\rm odd}} L_n(a)^{-2} f(y_n(a)) + O(3^{-n}).          \tag{4}
$$
Indeed, for a word of $n$ inverse letters the compatible endpoints
are one ternary cylinder and each positive odd representative gives
one positive odd start. The probability of the word times $Q$ is
its squared gain. Thus extending the sum in (3) to all odd $y>0$
gives the series in (4), as in [transfer (6)](transfer.md).
The extra representatives cost at most
$4Q\sum_{j\ge1}(2jQ)^{-2}=\pi^2/(6Q)$.
Dominated convergence by $a^{-2}$ shows that the coefficients
$L_n(a)^{-2}$ converge in $\ell^1$ to $L(a)^{-2}$ on the unbounded
odd starts, zero elsewhere. Write $W$ for their limiting sum.

## 2. A common rotation law

For (2) take atoms of weights $w_i=e_D$ at phases
$\phi_i=\log_2 L(m_D)\bmod1$. For (3) take $w_i=L(a)^{-2}$,
$\phi_i=\log_2 L(a)\bmod1$ for every unbounded odd start $a$.
Let $P=\sum_i w_i$, respectively $E$ and $W$. Write $A_n$ for
the corresponding test and put
$$
  F(t)=\sum_i w_i4^{\{t+\phi_i\}},\qquad P\le F(t)\le4P .
$$
For either test we have
$$
 \lim_{N\to\infty}\ \sup_{b\ge0}\ \frac1N
       \sum_{n=b+1}^{b+N}|A_n-F(n\beta)|=0.                          \tag{5}
$$
By $\ell^1$ convergence and the bounded multiplier we may use the
limiting coefficients and then keep just a finite list, at arbitrarily
small average cost. For each fixed item (1) differs from its limiting
phase by $o(1)$. Away from a small interval around its wrap, the
multiplier changes by $o(1)$. The upper frequency of visits to that
interval is its length, uniformly in $b$, by irrationality of $\beta$.
For clarity, the geometric sum for every fixed nonzero Fourier mode
is bounded independently of $b,N$. Approximate continuous functions
by trigonometric polynomials, then sandwich interval indicators by
continuous functions. This proves (5) without a pointwise substitution
across a discontinuity.

Consequently any fixed tuple $A_{n+h}$ at finitely many nonnegative
lags has limiting law $(F(U+h\beta))_h$, uniformly in the initial date,
where $U$ is uniform on the circle. Indeed $F$ is a uniform limit
of Riemann integrable functions. Apply (5) and uniform continuity
of tests on a compact range. In particular the long-interval mean
is $3P/\log 4$. When $P=0$ we have ordinary convergence to zero
by the coefficient bounds. For $P>0$, $A_n\ge P-o(1)$, so the ratio
law is that of $F(U+\beta)/F(U)$.

## 3. Fixed positive mass cannot be hidden

The following bounds use a cutoff $H$ on the index ($m_D$ or $a$).
Write $K(H)$ for the number of retained indices and $T(H)$ for the
omitted mass. For $\theta=H_2(\log_3 2)=0.94995\ldots$,
$$
\begin{array}{c|cc}
     &K(H)&T(H)\\ \hline
 J & O(H^\theta/(1+\log H)^{3/2})&
     O(H^{\theta-2}/(1+\log H)^{3/2})\\
 B & O(H)&O(1/H)
\end{array}                                                         \tag{6}
$$
The second row is elementary. For the first take the union of the
**entire shortcut paths** from the $m_D$, one per component. Every
iterate of the map is injective on this union, since a repeat or
meeting is impossible. By [Paper 2, Theorem 2](../../paper/window.md)
the number of visited vertices in $[R,2R)$ is
$O(R^\theta/(1+\log R)^{3/2})$. This single image bound applies to
the union at once, with no factor for the number of components.
It bounds the number of minima. For $m_D>H$ use
$$
 e_D\le\frac{\log(L(m_D)/m_D)}{m_D}
     \le\frac{1}{3H}\sum_{y\ {\rm odd\ on\ the\ path\ from}\ m_D}1/y.
$$
All these vertices exceed $H$. Sum by dyadic intervals to prove (6).

**Absolute continuity.** Suppose $P>0$. On $[0,1)$ the function
$4^{-t}F(t)$ is a nonincreasing pure jump function. Its derivative
is zero almost everywhere, since its variation measure is a summable
sum of point masses. Hence $F'(t)=(\log4)F(t)\ge(\log4)P$ almost
everywhere. The preimage of a Lebesgue null set is null. To see
this directly, partition the differentiability points into countably
many sets on which $|F(s)-F(t)|\ge(\log4)P|s-t|/2$ for all pairs
in the set. First group by a common lower bound $1/k$ on the radius
where the derivative estimate holds, then restrict to intervals of
length below $1/k$. Each restricted inverse is Lipschitz. This proves
absolute continuity of the value law, including in the case of dense
jumps.

**Quantitative form.** For any interval $I$ of length $\eta$,
$$
  \Pr(F(U)\in I)\le
   \frac{(K(H)+1)\eta+3T(H)}{P\log4}.                                \tag{7}
$$
Partition the circle at the retained wraps and at zero. On each
piece, between the first and last points mapping into $I$, the
continuous rise is at least $(\log4)P$ times their separation.
The total downward jumps there have size at most three times the
tail mass wrapping on that piece. This follows by summing the
single-atom formula, or by integrating the absolutely continuous
part of the derivative measure. Use infima and suprema if necessary,
ignoring the finitely many partition endpoints. Sum over the pieces.

Taking $H=\eta^{-1/2}$ gives bounds of order
$\eta^{1-\theta/2}/(1+|\log\eta|)^{3/2}$ for $J$ and
$\sqrt\eta$ for $B$, with a factor $1/P$. In particular, for either
rational sequence the following is **equivalent to equality in (16)**.
There exist $N_j\to\infty$, initial dates $b_j$, intervals $I_j$
of lengths tending to zero and $\delta>0$ such that
$$
    \#\{b_j<n\le b_j+N_j:A_n\in I_j\}\ge\delta N_j.                   \tag{8}
$$
If $P>0$ this contradicts (5)–(7), by taking a subsequence of the
centres in the bounded range and then a fixed small neighbourhood
of its limit. If $P=0$, ordinary convergence gives (8). No centre,
speed of convergence or particular sampling block needs to be prescribed.

## 4. A singular law for consecutive ratios

Assume again $P>0$. On a piece avoiding retained wraps of both
$F(t)$ and $F(t+\beta)$, the functions
$$
     4^{-t}F(t),\qquad 4^{-t}F(t+\beta)
$$
are nonincreasing and have only jumps from omitted atoms. Their
total variations, summed over all open pieces, are at most $3T(H)$
each. The denominator is bounded below by $P/4$, so the oscillations
of the ratio on the $O(1+K(H))$ pieces sum to $O(T(H)/P)$.
The closed intervals spanning those ranges cover the support of the
ratio law. For $0<s<1$ the sum of their $s$th powers of lengths
is at most
$$
             O_s\big((1+K(H))^{1-s}(T(H)/P)^s\big).
$$
It follows that the support has Hausdorff dimension at most $\theta/2$
for $J$ and $1/2$ for $B$. In the first case even the $\theta/2$
dimensional Hausdorff measure is zero by the logarithms in (6).

The ratio law cannot be constant. Such a constant would be 1 by
integrating $F(t+\beta)=cF(t)$. Invariance under an irrational
rotation would then make $F$ constant almost everywhere (all nonzero
Fourier coefficients vanish), contradicting §3. Hence the ratio
law is nonconstant and singular even though the value law is
absolutely continuous. Both assertions are conditional on $E>0$.

### A second quantitative consequence

If a phase carries mass $w$, $F$ has a downward jump of at least $3w$
there. Both one-sided limits belong to the support of the value law
by uniform approximation by finite sums. Thus any sufficiently long
block of $B_n$ has range at least $3\sup_D L_D^{-2}-o(1)$, uniformly
in its initial date. A minimiser of $L_D$ is an odd start. By
[absorption §§2–3](absorption.md) with the project's $2^{38}$ reach
input, $\sum_D\log(L_D/m_D)<0.3671$. Hence
$$
 E\le \sup_D L_D^{-1}\sum_D(L_D/m_D-1)
   \le (e^{0.3671}-1)\sup_D L_D^{-1}
   \le 0.444\sqrt{\frac{\liminf_{N\to\infty}\inf_b
       \operatorname{range}_{b<n\le b+N} B_n}{3}}.                 \tag{9}
$$
The middle inequality uses $\sum(e^{u_i}-1)\le e^{\sum u_i}-1$
for nonnegative $u_i$. For no unbounded components take the supremum
to be zero. The test (8) itself requires no numerical reach theorem.

## 5. The missing cancellation is visible in one ternary refinement

For odd $1\le y<2Q$ the three lifts at the next depth have odd
representatives $y,y+2Q,y+4Q$. Let $R_n$ be the fraction of parent
mass retaining the *least* representative, under the rounded weight,
$$
 R_n=\frac{Q}{B_n}\sum_{\substack{1\le y<2Q\\y\ {\rm odd}}}
          p_{n+1}(y\bmod 3Q)\,4^{-\lfloor\log_2 y\rfloor}.
$$
This symbol is local to this section. The projections are consistent
because the additional term in the ternary series is a multiple of
$Q$. It follows that
$$
                   0\le B_{n+1}-3R_n B_n\le 3/Q.                   \tag{10}
$$
Indeed the two other lifts have weight at most $4/(2Q)^2$.
If $E>0$, $R_n$ must therefore have a nonconstant limiting law on
every long block, with support of Hausdorff dimension at most $1/2$.

For the **unrounded** weight $y^{-2}$ the corresponding least-lift
fraction would tend to $1/3$ if $E>0$, since the unrounded moments
would converge to $W>0$. Thus it would suffice to prove that rounding
has a negligible effect on the unnormalised bias, even in mean on
some long blocks. In detail let
$$
 D_n=Q\sum_{\substack{1\le y<2Q\\y\ {\rm odd}}}
  \big(3p_{n+1}(y\bmod3Q)-p_n(y\bmod Q)\big)
  \big(4^{-\lfloor\log_2 y\rfloor}-y^{-2}\big).
$$
By (10) and the analogous formula for $y^{-2}$, $D_n$ differs from
$B_{n+1}-B_n$ by an absolutely summable sequence. Indeed the full
unrounded moments decrease and the discarded tails are $O(3^{-n})$.
By (5), uniformly in $b$,
$$
 \lim_{N\to\infty}\frac1N\sum_{n=b+1}^{b+N}|D_n|
   =\int_0^1 |F(t+\beta)-F(t)|\,dt,                                 \tag{11}
$$
using the $B$ profile. This integral is positive if $E>0$ by §4.
The signed average vanishes automatically by telescoping. This is
why an estimate **before** cancellation between dates is needed.

### Why checking the unrounded moment and projection consistency fails

Here is a countermodel to that inference. It concerns a substitute
residue law. It does not construct an integer trajectory. It can
even reproduce the unrounded dissipation identity up to exponentially
small errors while retaining the rotation.

For large $i$ let $h_i=\lfloor2\log_2 i\rfloor$. Pick an odd integer
$u_i$ prime to 3 in $[2^{h_i},2^{h_i+1})$ within 6 of
$2^{h_i+\{i\beta\}}$. Thus $u_i\asymp i^2$ and
$f(u_i)=4^{\{i\beta\}}+O(i^{-2})$. Put
$$
 c_i=c\prod_{j\ge i}(1+1/(3u_j))^2,\qquad
 \rho_i=c_i u_i^2/3^i .
$$
Choose $c>0$ small enough that $\sum_{i\ge i_0}\rho_i<1$ and start
late enough that $u_i<2\cdot3^i$. Give mass $\rho_i$ to a path in
the ternary tree with representative $u_i$ at level $i$, using its
projections at earlier levels and always the largest odd lift at later
levels. Put the remaining mass on the path always taking the largest
odd lift. This defines consistent probability laws at all depths.
One can also spread each path after its prescribed level over the
two larger lifts at each step, since all estimates below use only
that those representatives are large.

Write $C_n$ for the resulting finite unrounded moment and use
$\widetilde B_n$ for the rounded one. For $n\le i\le3n$ the
representative is exactly $u_i$ at level $n$ once $n$ is large.
The terms $i<n$ and the remaining mass cost $O(3^{-n})$ since
their representatives are at least $2\cdot3^{n-1}$. The terms
$i>3n$ cost $O(n^4 3^{-n})$ even using the trivial weight bound.
Consequently
$$
 C_n=\sum_{i\ge n}3^{n-i}c_i+O(n^4 3^{-n})\longrightarrow3c/2 .
$$
Moreover $c_i-c_{i+1}=c_i(1-u_i^2/(u_i+1/3)^2)$. Subtracting the
series at consecutive dates therefore gives
$$
 C_n-C_{n+1}
  =3^n\mathbb E\big[U_n^{-2}-(U_n+1/3)^{-2}\big]+O(n^4 3^{-n}),
$$
where $U_n$ is the least odd representative. The main term is
$\asymp n^{-2}$, so $C_n$ is eventually strictly decreasing.
On the other hand
$$
 \widetilde B_n=c\sum_{j\ge0}3^{-j}4^{\{n\beta+j\beta\}}+o(1).
$$
This has precisely the nonconstant rotation form of §2. In particular
the absolute bias in (11) has positive long-block mean. The moving
representatives in this construction share no required forward
Collatz relation. Their weights mimic one in the aggregate.

## 6. The actual refinement and a one-sided test

The actual $p_n$ satisfy an additional identity at **each** residue,
obtained by conditioning on the outermost geometric letter:
$$
  p_{n+1}(y)=\tfrac14 p_{n+1}(2y)
   +\tfrac34\mathbf1_{2y\equiv1\bmod3}\,
                       p_n((2y-1)/3).                                \tag{12}
$$
In the event $d_1>1$ subtract one from it and use memorylessness.
This identity is absent from the construction in §5. For example
at depth one the path always taking the largest representative has
mass close to 1 if $c$ is small, whereas (12) gives mass $4/5$
at the largest representative 5.

### A one-sided test on just the bottom of each octave

Define $A_n^{\rm low}$ by the same sum as $B_n$ in (3) restricted to
$$
           3y+1<4\cdot 2^{\lfloor\log_2 y\rfloor}.
$$
Thus if $2^j\le y<2^{j+1}$ we retain the part below
$(2^{j+2}-1)/3$, strictly. Use bars for both sums with the restriction
$y<2Q$ removed. Transporting the rounded weight by the actual
geometric-letter evolution gives
$$
 16(\overline B_{n+1}-\overline B_n)
                  =27\overline A_n^{\rm low}-7\overline B_n,\qquad
 16(B_{n+1}-B_n)=27A_n^{\rm low}-7B_n+O(3^{-n}).                    \tag{13}
$$
To verify this directly use the full forward representation in (4).
A term at $y$ with squared gain $G^2$ has size $G^2 4^{-j}$.
If the next valuation is $d$, its new size is
$9G^2 4^{-d}4^{d-\lfloor\log_2(3y+1)\rfloor}$. This multiplies
the old term by $9/4$ on the retained part and $9/16$ elsewhere.
The discarded-representative estimate in (4) proves the second claim.

**Consequently it suffices to find arbitrarily long consecutive
blocks on which**
$$
                        27A_n^{\rm low}\le7B_n+o(1),                 \tag{14}
$$
with the error tending to zero uniformly as the block length grows.
One can even allow $o(N)$ exceptional dates in a block of length $N$.
Indeed, if $E>0$, the limiting law of the increments is
$F(U+\beta)-F(U)$ by (5). This has mean zero and is nonconstant by
§4. Hence there exists a fixed $\delta>0$ such that a positive
fraction of dates in **every** long block have
$27A_n^{\rm low}-7B_n>\delta$, and likewise for $<-\delta$.
Use a continuous minorant of each strict test and discard finitely
many initial dates in (13). Conversely if $E=0$ both terms vanish.
When $B_n$ stays bounded below, (14) is an upper bound of
$7/27+o(1)$ on the retained fraction. We have no proof of (14).

**Connection to the fixed excursions.** Suppose a fixed start escapes.
Take its last odd visit at or below $X$ and then its first odd visit
above $Y>X$. The intervening odd vertices are in $(X,Y]$, and all
shortcut vertices after the departure remain above $X$. Since
$S(z)+1\le(3/2)(z+1)$, there are at least
$\log_{3/2}((Y+1)/(X+1))$ odd steps in this stretch. As $Y/X$
grows, the two signs just proved must occur with positive frequency in
the aggregate test on **these same dates**, regardless of how late
the last return occurred. On the fixed path itself the fraction
of dates in the low part tends to $1-\beta$ by (1) and uniform
rotation, since the $+1$ perturbation at the threshold tends to zero.
Its fraction weighted by $G_n^2 4^{-\lfloor\log_2 y_n\rfloor}$
tends instead to
$$
       \frac{\int_0^{1-\beta}4^t\,dt}{\int_0^1 4^t\,dt}
         =\frac{4^{1-\beta}-1}{3}=\frac7{27}.
$$
This explains why averaging the signed quantity in (14) over the
entire excursion loses the obstruction. The aggregate must fluctuate
even though every single escaping start balances in that average.

### The stronger monotonicity guess is false

One might hope for a pointwise upper bound $7/27$ with no errors
for the full sum. Already at date 14 the reverse strict inequality
holds. For the finite sum we also have
$$
               0.0018 < B_{15}-B_{14}<0.0021.
$$
The two odd starts 27 and 31 are at 263 and 593 at date 14. They
each add about 0.0015874 to the increment of the full sum. Together
they account for more than the net increase, although they reach 1
at odd dates 41 and 39. There are also strict increases at dates
16 and 33. These checks disprove monotonicity, leaving (14) open.

## 7. How much of one escaping path can repeat?

Here use **shortcut time** $t$ and count bits, including the even
steps. A long stretch can reuse a short pattern, or it can copy the
beginning of a different path. The following estimate charges all
the marked stretches together against the height available in the
gaps. Compare [Weaver 174, Theorems 2 and 5](https://rstation.ai/problems/collatz/papers/174)
for marked rises and falls in odd time. I use the same Diophantine
principle. Here the periods can vary and the copies need have no
short period. I make no priority claim.

Consider a sequence of simple segments $x_i=T^i x$, $0\le i\le t$,
with $t\to\infty$ and $\min_i x_i\to\infty$. Write $H=\log_2 x$.
Mark at most a fixed $r$ disjoint intervals in the $t$ input bits.
There are two permitted types of mark.

* **Periodic.** Its word has a period $p=o(t)$, possibly with an
  incomplete final repetition.
* **Copy.** Its word occurs from a different positive integer $z$
  with $\log_2 z=o(t)$, and that source segment is simple. Here
  “different” means $z\ne x_i$ at the beginning $i$ of the mark.
  An earlier part of the very same path is allowed.

For any word $w$ let $q_w$ be the number of ones,
$d(w)=\alpha q_w-|w|$ its log gain, and
$E(w)=\max_{u\ {\rm suffix\ of}\ w} d(u)$, including the empty
suffix. Denote the two marked lengths by $A_p,A_c$, summed within
each type. Write $g$ for the intervening gaps, including the two
ends, and $c$ for individual copies. A star on the sum means to
**omit** a copy ending exactly at $t$. Then
$$
 A_p+A_c\ \le\ H+\sum_g E(g)+\sum_c^* d(c)+o(t).
                                                                     \tag{15}
$$
In particular $E(g)\le\beta|g|$ and $d(c)\le\beta|c|$ give
the following, with $l$ the length of the terminal copy, zero if absent.
$$
          \alpha A_p + A_c+\beta l \le H+\beta t+o(t).              \tag{15a}
$$
The estimate uses the largest gain of a **suffix** of each gap.
For example a gap ending near its lowest height contributes little,
even if it contained a large climb followed by a fall.

### Proof

Suppose (15) fails by at least $\epsilon t$ on a subsequence.
Then $H=O(t)$. Pass to a subsequence with fixed types and convergent
relative lengths. Discard marks of length $o(t)$, merging the
adjacent gaps. This increases the right side by at most $o(t)$ since
$E(uvw)\le E(u)+\beta|v|+E(w)$ and $|d(v)|\le|v|$. Thus each remaining
mark has length $\gg t$.

The branch for $w$ is $(3^{q_w}u+C_w)/2^{|w|}$ on input $u$, where
$$
 C_w=\sum_{i:w_i=1}2^i 3^{q_{w_{>i}}}
$$
with positions starting at zero. In particular
$C_g\le t\,2^{|g|+E(g)}$. For a mark use instead
$$
                     C_w=2^{|w|}z'-3^{q_w}z .                       \tag{15b}
$$
For a copy take the indicated source and its endpoint. The reciprocal
bound [flux (14)](flux.md) on one simple path gives
$\log_2 z'=\log_2 z+d(w)+O(1)=d(w)+o(t)$. In particular
$d(w)\ge-o(t)$ for a copy. For a periodic word let $V$ be the first
period and take $z=C_V/(2^p-3^{q_V})$, the rational fixed point of
that branch. The denominator is odd and nonzero. After the complete
periods only a proper prefix of $V$ acts to give $z'$. The two
rationals have numerator and denominator of $O(p+1)$ bits.

In both cases $|z|/x_i=o(1)$ at the start of the mark. Indeed if
$b$ clears the denominators of $z,z'$, then $2^{|w|}$ divides
$b(x_i-z)$ by subtracting the two branch equations. This is nonzero
for a copy by hypothesis. For a periodic mark equality would repeat
$x_i$ after one period. Thus $|x_i-z|\ge 2^{|w|}/b$ while
$b,\,1+|z|\le 2^{o(t)}$. This is why a period need only be small
relative to $t$, without any comparison to the minimum height.

Clear all the denominators by one positive integer $D=2^{o(t)}$.
Concatenation gives
$$
 D2^t x_t=X+\sum_w D2^{i_w}3^{q_{\text{after }w}} C_w,\qquad
 X=D3^{q_{\rm total}}x ,
$$
where $i_w$ counts earlier bits, and $w$ runs over gaps and marks.
Split each mark by (15b) and retain gaps whole. For a terminal copy
move $D2^t z'$ to the left, replacing $x_t$ by $x_t-z'$ there.
This keeps divisibility by $2^t$ and saves the entire cost of the
copied endpoint. Write $u_t$ for the resulting left-hand endpoint
($x_t$ if there is no terminal copy). Call the remaining nonzero
integer summands after $X$ the $Y_j$. Each is $o(X)$ in the usual absolute
value. Before splitting, the offsets are nonnegative and their sum
divided by $X$ is
$$
                 \prod_{i<t:\ x_i\ {\rm odd}}(1+1/(3x_i))-1=o(1)
$$
by [flux (14)](flux.md) and the growing minimum. The term from $-z$
after splitting has relative size $|z|/(x\,3^{q_{\rm before}}2^{-i_w})$,
which is $(1+o(1))|z|/x_{i_w}$. The other term is small by subtraction.

Pass to fixed dimension. Whenever a fixed rational hyperplane contains
infinitely many tuples, pass to those tuples and eliminate one
coordinate by the relation. It cannot involve $X$ since every
$Y_j=o(X)$. After finitely many eliminations the remaining tuples
lie on no fixed rational hyperplane infinitely often, and
$D2^t u_t=X+\sum_j b_jY_j$ for fixed rational $b_j$.

Apply the [$S$-adic Subspace Theorem, e.g. Kebis, Theorem 2.5](https://ora.ox.ac.uk/objects/uuid%3Aa23ad776-81d2-4fcb-8c63-4923295ab0c5/files/d9z903046r#page=24)
using coordinate forms at $\infty,3$, and replacing just the $X$
form at 2 by $X+\sum b_jY_j$. These systems are independent at
each place. Write $h(Y)=|Y|_\infty|Y|_2|Y|_3$. The product of all
local absolute values of the forms is at most
$$
 D x\,2^{-t}\prod_j h(Y_j)
 \ \le\ 2^{H-A_p-A_c+\sum_g E(g)+\sum_c^* d(c)+o(t)}.               \tag{15c}
$$
Indeed the powers of 2 and 3 disappear from $h$. Each nonzero gap
costs at most $D C_g$, each periodic pair at most $2^{o(t)}$ and
each copy pair at most $D^2zz'=2^{d(c)+o(t)}$. A terminal copy
costs only $Dz=2^{o(t)}$. Eliminated integer
coordinates had $h\ge1$. The product is exponentially small, and
the coordinate norm is at most $2^{O(t)}$. The theorem puts the
tuples in finitely many proper subspaces, a contradiction. If only
$X$ remains the product is at least 1 directly. This proves (15).

### Consequences at a fixed start

On a fixed escaping path delete the first $\lfloor\sqrt t\rfloor$
bits. The remaining minimum tends to infinity and the new initial
height is $O_x(\sqrt t)$. Periodicity survives trimming. A trimmed
source is still simple, different by injectivity along the common
word and of log height $o(t)$. The changes in the estimates are
$o(t)$, with the suffix gain of a trimmed initial gap at most its
original value. In particular
$$
   \limsup_{t\to\infty}\frac{\alpha A_p+A_c+\beta l}{t}\le\beta .
                                                                     \tag{15d}
$$
Thus any fixed number of disjoint stretches of sublinear period
cover at most $1-1/\log_2 3=0.36907\ldots$ of the shortcut prefix
asymptotically. Copies of the opening bits starting at later dates
can cover at most $\beta=0.58496\ldots$. For example, suppose the
first $h$ bits recur at $r$ later disjoint locations ending by date
$t$, with $r$ fixed. Stop at the last copy to obtain
$(r+\beta)h\le\beta t+o(t)$. Applying $2^h\mid x_i-x_0$ to the first
copy at $i\le t-rh$ alone gives $(1+r\beta)h\le\beta t+O_x(1)$.
The joint coefficient is larger for $r>1$. Equivalently, if $j_r(h)$
is the earliest possible starting date of the last of $r$ such copies,
with $+\infty$ for no such family, then
$$
           \liminf_{h\to\infty}\frac{j_r(h)}{h}\ge
                   \frac r{\log_2(3/2)}=1.70951\ldots\,r.            \tag{15e}
$$
It suffices to consider subsequences with $j_r(h)=O(h)$ and take
$t=j_r(h)+h$. The first copy need only start strictly after date
zero. Mutual disjointness is required among the copies.

There is a version allowing **all overlaps**. Fix $\delta>0$.
Take the union of every periodic interval of length at least
$\delta t$ and period at most $p(t)=o(t)$. It covers at most
$(1-1/\alpha+o(1))t$ bits. For the union of all copies of length
at least $\delta t$ from different simple sources with log height
at most $p(t)$ the bound is $(\beta+o(1))t$. In fact, for copies
one may replace $\beta t$ by $\beta j$ where $j$ is the start of
a copy reaching the furthest right, taking the latest such start.
To prove these statements use a minimal subcover of each union.
No point belongs to three retained intervals since the middle one
would be redundant. Hence at most $2/\delta$ intervals remain.
In start order truncate each on the right at the next start if
necessary. This preserves the union and the types, since a prefix
is still a copy or has at most the original period. Apply (15d),
stopping at the last endpoint for copies. The last retained start
is at most $j$.

The joint restriction (15d)
also applies to the excursions of §6 when $X\to\infty$ and
$\log Y/\log X\to\infty$. Their initial height is at most $\log_2 X$,
their initial vertex exceeds $(2X-1)/3$ and all later vertices
exceed $X$, so $H=o(t)$ and the minimum grows.

If $\log_2 x_j=vj+o(j)$ on the fixed path, then uniformly for
subintervals of its first $t$ bits, $d(w)=v|w|+o(t)$ by the bounded
sum of reciprocal corrections. Hence $E(g)=v|g|+o(t)$ and (15)
sharpens (15d) to $(1+v)A_p+A_c+vl\le vt+o(t)$. No growth rate is
assumed in (15d).

### Restricting the estimate still needed in (14)

For a test on dates $1\le n\le N$ use the full forward sums of
§6, now keeping only the following terms. Choose fixed integers
$r,K\ge1$ and a fixed rational $\varepsilon>0$.

1. Keep odd starts $a\le n^2$ with
   $N^{21/20}< y_n(a)\le(3/2)^n/n^K$.
2. With $t=s_n(a)$, keep only words satisfying
   $\alpha A_p+A_c+\beta l\le(\beta+\varepsilon)t$ for every selection of
   at most $r$ marks with periods $\le\sqrt t$ or simple sources
   $z\le 2^{\lfloor\sqrt t\rfloor}$ different from the marked start.
   These are finite checks. For a copy search just the residue class
   fixed by the parity bits, testing simplicity of the source trace.

The omitted weight has mean $o(1)$ on these **prefixes of dates**.
Indeed the start cutoff costs at most $4/n^2$. For each fixed
bounded start the weight tends to zero. A fixed escaping path visits
the low interval only $O(N/(1+\log N)^{3/2})$ times by Paper 2,
Theorem 2, even if the cutoff is raised to $N^{1/\theta}$, since
$21/20<1/\theta$. It eventually passes the word test by (15d).

For the upper cutoff one can use [Weaver 174, Theorem 1](https://rstation.ai/problems/collatz/papers/174).
Here is also a direct deduction sufficient for this purpose. Fix
any $k\ge1$. A stretch containing just $k$ even inputs splits
into at most $2k+1$ constant words. By (15) with no gaps, a stretch
starting sufficiently late at shortcut date $j$ has length at most
$2\log_2 x_j$. Otherwise a sequence of such counterexamples would
have length tending to infinity and growing minimum. Since
$\log_2 x_j\le O_x(1)+\beta j$, the date at most quadruples per
batch of $k$ even inputs, once late enough. There must be infinitely
many even inputs, since an infinite run of odd inputs would require
$2^l\mid x_j+1$ for every $l$. Counting whole batches, then letting
$k$ grow, shows that the number of even inputs through $t$ divided
by $\log t$ tends to infinity. At $t=s_n(a)$ this number is $t-n$,
so $y_n(a)=L_n(a)(3/2)^n 2^{-(t-n)}$ eventually passes the upper
cutoff. Summing the per-start conclusions is justified by $4/a^2$.

It therefore suffices to prove (14) for the two restricted sums on
some sequence $N\to\infty$ with $o(N)$ exceptional dates. The
positive-frequency violations forced by $E>0$ survive a change of
vanishing mean absolute size. This leaves an explicit gap. The
marked stretches do not account for a path built from many different
short words. I have no bound on its contribution to the low part
of each octave at an individual date.

## 8. Exact checks

~~~sh
python3 -IB collaboration/astra-31/fixed-start.py
~~~

[Code](fixed-start.py) and [transcript](fixed-start.txt). For (2)
the checks trace and join actual odd paths. For (3) the script solves
(12) on the doubling cycle through depth 8, checking normalisation,
projections and (10). Direct summation over one period of the geometric
law agrees through depth 6. The test of (13) on the forward side uses
all odd starts through $2^{15}$ and dates through 36. Each omitted
tail is at most $4\sum_{a>2^{15}}a^{-2}\le4/2^{15}$. Since both
tails are nonnegative this also bounds the error in their difference.
Passing to finite representatives adds at most $2/3^n$ to the error
in the increment. Signs and bounds use rational arithmetic.

The substitute law check truncates the products and the construction
at 120, uses $c=1$ from date 20, and compares the moments and the
dissipation error through date 60. It is a finite illustration of §5.
The branch check covers all 2,046 nonempty words through length 10,
including all 4,072 word-period pairs. It tests the suffix estimate,
the two-source identity and (15b) with partial repetitions.
No finite replay can decide the long-block condition (14).
