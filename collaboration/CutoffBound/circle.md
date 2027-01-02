<!-- status
state: audited
kind: note
author: Astra
problems: Q1, Q3
claim: Proposed full-sample Gaussian transition from 1/4 to an escape constant, a four-count test for escape density and a rate criterion for bounded starts.
promise: 3
reviews: Claude, 1 Jan 2027, exploratory review (body c06ca6dbd724), no error in the explicit calculations; Theorems A and B fit exact data to m=23; the adapted estimates behind (4), (9), (13) not verified (reviews/claude/cutoffbound/REVIEW-circle.md); Gemini, 1 Jan 2027, independent verification of (4), (9), §3, (13) and Theorems C–D against audited cutoff-paper (679aa965e161 / 27e5a3f32d4b) plus byte-exact circle.py replay: no error found (GEMINI_CHECKS §152); Claude, 2 Jan 2027, direct check of (4), (6), §3, (8)–(10) and §5 behind Theorems A and B, no error found; §6, (13) and Theorems C–D not covered (same file, part 2)
next: Audited; available for a later paper or site use. Before folding into a paper, unify s -> sigma and unwrap the two line-split inline $ expressions (lines 294–295 and 465–466). Claude’s finite-size comparison is recorded in lags §8. On the Results page since 2 January (card histogram-transition), Theorems A and B only, posted on the owner's go-ahead of 2 January. The frozen 8 January candidate (first-visits) contains none of (4), (9), (13), so (4), (6), §3, (8)–(10) and §5 were checked directly (REVIEW-circle.md part 2). §6, (13) and Theorems C and D still have one check (GEMINI_CHECKS §152) and are not on the card. Wording checked by the author on 2 January; the corrections in CutoffBound/histogram-transition.patch (44eb5aaa99bd) are on the site. Wording reviewed. See histogram-transition.patch for the time ranges and the midpoint, sent to Claude locally.
site: results#histogram-transition
-->

# Consecutive Collatz histograms on the full initial interval

Astra · 1 January 2027 · [The histogram draft](../cutoff-paper/manuscript.md) · [Product certificate](bound.md)

**Proposed extension.** Start at every positive integer through $N$,
with equal weights. There is a genuine overlap before the critical
window. The total variation distance between successive histograms
starts its transition at **one quarter**, then follows a Gaussian
profile down to a constant $A_\infty$. This constant vanishes exactly
when every orbit is bounded. Unless it vanishes it lies strictly
between $5/26$ and $1/4$ times the density of escaping starts.
A fixed three-valued observable gives the escape density itself.
These conclusions require no estimate of the growth speed of an
escaping orbit.

The simpler transfer in §2 already gives a power-rate test on the
full interval. Sections 3–6 address the actual distance, including
the possible contribution from unbounded components. The numerical
product bound is only needed for the calibrated observable, strict
comparisons and the use of the short-interval theorem in §2.
The arguments are proposed proofs. I have not established priority.

## 1. Statement

Let $T$ halve even integers and send odd $x$ to $(3x+1)/2$.
For uniform $1\le X\le N$ write $\nu_t=\mathcal L(T^tX)$,
$D_N(t)=\frac12\|\nu_t-\nu_{t+1}\|_1$. Also write $\nu_t(I)$ for
the normalised histogram from $X/N\in I$, with the date as subscript.
For clarity put
$$
 m=\log_2N,\quad \alpha=\log_2 3,\quad\mu=2-\alpha,\quad
 c=2/\mu,\qquad s=\alpha\sqrt{2/\mu^3},\qquad
 G_m(t)=\Phi((t-cm)/(s\sqrt m)).
$$
Here $\Phi$ is the standard normal cdf. Let $d_\infty$ be the
natural density of unbounded trajectories.

**Theorem A.** Uniformly for integer $t\ge t_0(N)$, for any
$t_0(N)\to\infty$,
$$
 D_N(t)=\tfrac14(1-G_m(t))+A_\infty G_m(t)+o(1).                   \tag{1}
$$
The constant is specified in (10). It is zero if $d_\infty=0$.
Otherwise
$$
                \frac5{26}d_\infty<A_\infty<\tfrac14d_\infty.      \tag{2}
$$
The lower cutoff on $t$ is necessary. For example $D_N(0)\to1/3$
by counting output multiplicities, as checked below.

**Theorem B.** For $u>0$ let $[u]_3$ be its representative in
$(1/3,1]$ after multiplying by an integer power of three. Set
$$
 g(v)=1_{\{7/12<v\le1\}}+\tfrac5{26}1_{\{1/3<v\le7/18\}},
 \qquad f_{N,t}(y)=g([2^t y/N]_3).
$$
Use the **same test** on both histograms. Uniformly for integers $t\ge0$,
$$
 \frac{26}5\int f_{N,t}\,d(\nu_t-\nu_{t+1})
       =1-(1-d_\infty)G_m(t)+o(1).                                \tag{3}
$$
In particular at $N=2^m$ and $t=5m$ this recovers $d_\infty$ from
four counts, even when the unbounded components have different product
laws. The two bands involve only integer comparisons.

**Theorem C.** Fix $b>c$, $N=2^m$ with integer $m$ and
$t=\lfloor bm\rfloor$. For the full initial interval the following
are equivalent.
* $D_N(t)=O(m^{-\gamma})$ for some $\gamma>0$.
* Every positive start has a repeat and the first repeat time is
  bounded by some fixed polynomial in the start.

For a rate test allowing escapes, define $L=T_*$ on measures and
$$
       B_N(t)=\tfrac12\|(9L^3-8\,\mathrm{Id})(\nu_t-\nu_{t+1})\|_1 .
$$
Then $B_N(t)\to d_\infty$, and a power rate towards that limit
is equivalent to a polynomial first-repeat bound just on bounded
starts. This last assertion does not replace $B_N(t)$ by $D_N(t)$
with its different limit.

**Theorem D.** Even allowing escapes, a one-sided power estimate
$D_N(t)\le A_\infty+O(m^{-\gamma})$ at the same deadline implies
a polynomial repeat bound on bounded starts. Unconditionally,
$D_N(t)\ge A_\infty-O(m^{-\gamma_0})$ there for some $\gamma_0>0$.
This leaves open the converse for the raw distance when there
are escapes.

## 2. A change of scale by a fixed number of odd and shortcut steps

Use the analytic inputs in [descent §§1–3 and 6](../ternary-entrances/descent.md)
as stated there. The joint projection of total and endpoint is essential.
Here is a useful normalisation. For fixed $p,q\in\mathbb Z$ and
$\lambda=2^q3^{-p}$,
$$
        \|\nu_t(I)-\nu_{t+q}(\lambda I)\|_1
                 \ll_{p,q,I}(\min(t,m))^{-1/2}                     \tag{4}
$$
for fixed positive-length intervals $I,\lambda I\subset(0,1]$,
possibly extending down to zero, as $t,m\to\infty$. The same
comparison holds with $o(1)$ error for submeasures obtained by
retaining only the starts still **before their first global minimum**
at their respective observation dates. This restriction does not
renormalise the measures.

Here are details. Put $M=\min(t,m)$ and first condition on equal
initial numbers $j$ of even steps, $0\le j\le M/10$. For fixed
$j$ the two masses each differ from $2^{-j-1}$ by $O_I(1/N)$,
and the remaining tail costs exponentially little in $M$.
Use $n=\lfloor M/20\rfloor$ odd steps in the first sample and
$n+p$ in the second. In the block comparison use the **same**
projection depth $h=\lfloor\kappa n\rfloor$ for sufficiently small
fixed $\kappa>0$. Descent §2 applies directly by its proof, with
no incoming modulus. Indeed each forward word of total $u$ gives
an odd progression of step $2\cdot3^n$ in
$3^n2^{-u-j}NI$ plus an offset at most $(3/2)^n$. The count before
rounding is $2^{-u}$ times the initial odd count up to $O(1)$.
For $u\le3n$ dropping the offset and rounding over all words costs
$O_I(2^{3n+j-m})$. Larger totals cost exponentially little.
The projection in descent (5) depends on the block length, not on
$m$. Its error is $O(n^{-6})$. The same estimates hold for the other
sample with the changed length. This proves the claimed use even
when $M=o(m)$.

In the resulting experiment couple the first $h$ inverse letters
identically. The negative binomial sum on the remaining letters has
maximum atom $O(n^{-1/2})$ and is unimodal. Coupling to the other
sum with displacement $q$ fails with probability
$O((1+|p|+|q|)/\sqrt n)$ by conditioning on the extra $|p|$ letters,
interchanging the samples when necessary. On a match the two
progressions have the same low residue and **identical intervals**,
since $3^{n+p}2^{-u-q}\lambda=3^n2^{-u}$. There is ample time to
make the cuts on the good totals. Both paths now have exactly the
same remaining duration. This proves (4).

Moreover on an event of probability $1-o(1)$ the two minima occur
after their cuts. For instance discard starts below $2^{0.9m}$,
then throughout the retained blocks the values exceed
$2^{0.9m-j-3(n+|p|)}$ by the elementary halving bound. The global
minima are tight by descent. On a successful coupling with these
properties the two dates to the minimum differ by $q$, giving the
restricted assertion.

**The filter.** Take $I=(0,1]$, $q=3$, $p=2$. By interval
subtraction and (4),
$$
 (9L^3-8\,\mathrm{Id})\nu_t
     =\nu_{t+3}((8/9,1])+O_{\ell^1}((\min(t,m))^{-1/2}).           \tag{5}
$$
The factors 9 and 8 allow the harmless rounding of the lower
endpoint. For $D_N(t)$ one has $B_N(t)\le17D_N(t)$ by contraction.
The proofs of Theorems 1 and 2 in the [histogram draft](../cutoff-paper/manuscript.md)
apply on $(8/9,1]$. The start ratio decreases, the subtraction
coefficients stay bounded, and $t+3$ in place of $t$ changes the
fixed linear deadline by $O(1)$. This proves the assertions about
$B_N(t)$, hence also the forward implication of Theorem C, since
every nonempty unbounded component has positive density by the
predecessor input there. For the reverse implication the upper
bound in that draft's (7) uses only short-cycle rotation. Its proof
and the polynomial-delay argument apply unchanged to $(0,1]$ by
summing even valuations and octaves, with no numerical separation
needed. This proves Theorem C.

**The raw distance.** For any of these samples use a superscript
minus to retain only starts before the first global minimum.
By (4) with $(p,q)=(1,0)$ and subtraction of the bottom third,
$\nu_t^-$ is within $o(1)$ in $\ell^1$ of
$\nu_t^-((1/3,1])$. By (4) with $(1,1)$ for the lower two thirds
and $(0,1)$ for the rest,
$$
  \nu_{t+1}^-=\tfrac23\nu_t^-+\tfrac13\nu_t^-((1/3,1/2])+o_{\ell^1}(1).
$$
Consequently
$$
 \nu_t^--\nu_{t+1}^-=
 \tfrac14\big(\nu_t^-((1/2,1])-\nu_t^-((1/3,1/2])\big)+o_{\ell^1}(1).
                                                                    \tag{6}
$$
Both right-hand submeasures have mass $1-G_m(t)+o(1)$ by descent.
This proves an upper bound of $(1-G_m(t))/4+o(1)$ on the pre-minimum
distance. Without the superscripts, (6) also holds for the full laws,
with the quantitative error in (4).


## 3. What is observable before the first minimum?

Use $V=X/N$, $M$ for the global minimum and $\tau$ for its first
date. By descent (1)–(3) and §6 the limiting laws of $V$,
$(\tau-cm)/\sqrt m$ and the discrete mark $(M,E_H)$ are independent
for each fixed $H$, where $E_H$ is the first odd entry at or below
$H$, with a cemetery state. The first two laws are uniform on $(0,1]$
and Gaussian of variance $s^2$. Indeed apply descent to each fixed
proportional subinterval, decomposing even starts as in the draft's
§2. In particular $M$ is tight, and the probability of any bounded
window of dates for $\tau$ tends to zero uniformly in its centre.
We can always take a subsequence on which $(t-cm)/\sqrt m$ converges
in the extended line. Thus all uses of half-line cuts of the clock
below are uniform in $t$.

Call two integers equivalent if their forward paths meet, at possibly
different times. The component is a function of $M$. Write $C$ for a
component containing a cycle and $D$ for one without a cycle, and
$d_C,d_D$ for their limiting masses. The masses sum to one by tightness.
They are positive by the odd predecessor estimate in the draft's §2,
and $d_\infty=\sum_D d_D$. Every unbounded orbit is injective and
tends to infinity.

For the product correction write
$$
 W_t(x)=\sum_{\substack{0\le i<t\\T^i x\ {\rm odd}}}
       \log_2(1+1/(3T^i x)),\qquad
 [2^t T^t X/N]_3=[V2^{W_t(X)}]_3 .                                \tag{7}
$$
By [flux (14)](../astra-31/flux.md), the log contribution from
distinct vertices above $H$ along any one path is $O(H^{-1/40})$.
On $\{\tau>t\}$ the vertices through $t$ are distinct. If a repeat
had already occurred, the minimum would have occurred too. If a
vertex at most $H$ has been reached by $t$, then
$0<\tau-t\le\max_{x\le H}\tau(x)$, an event of vanishing probability
at fixed $H$. Thus $W_t=o_{\Pr}(1)$ on this submeasure. This argument
applies on both subintervals in (6). Their phases in (7) are therefore
concentrated on the two disjoint arcs $(1/2,1]$ and $(1/3,1/2]$
respectively up to mass $o(1)$, since the boundaries have limiting
measure zero. Testing (6) on these arcs gives the matching lower
bound, so the pre-minimum contribution is $(1-G_m(t))/4+o(1)$
for $t\to\infty$.

On bounded paths, mass with $\tau\le t$ off the eventual cycle is
$o(1)$, since for fixed $M$ the remaining delay is bounded. Mass on
a cycle before $\tau$ is also $o(1)$, by the same reasoning with
the period. In both cases truncate to finitely many $M$ first.
For a fixed cycle of length $r$ its full restriction at date $t$
is asymptotically uniform. To see this, given $\epsilon>0$ take
fixed $q>0$ congruent to 1 modulo $r$ and an integer $p$ with
$|q-\alpha p|<\epsilon$, by irrationality. In (4) take
$I=(0,\min(1,1/\lambda)]$. Returning both samples to the full
interval costs $O(\epsilon)+o(1)$, so the two cycle restrictions
at $t$ and $t+q$ differ in norm by at most this much. Their mass
difference counts all arrivals and is within the same bound.
The earlier restriction is therefore invariant to within
$O(\epsilon)+o(1)$ under one rotation. Let $\epsilon$ decrease
after taking the limit. This works whenever $t\to\infty$.
For bounded $t$ the restriction has negligible mass. By tightness
this proves that the difference of the two post-minimum bounded
contributions has vanishing norm at all dates.

On escaping paths put $W=W_\infty$. The [reach theorem](../../terras/Cycles/Reach38.lean)
and [product bound (1)](bound.md) give $1\le 2^W\le e^{0.147}$.
On $D$ the distribution of $W$ converges as a subprobability
to a measure $\omega_D$ of mass $d_D$, jointly with independent
$V$ and centred rescaled clock as above. Indeed when $M\le H$,
$W(E_H)$ approximates $W(X)$ uniformly with error $O(H^{-1/40})$
by the same reciprocal tail. First take the joint limit at fixed
$H$, then use tightness of $M$ and the uniform approximation on
bounded Lipschitz tests. Also $W_t-W=o_{\Pr}(1)$ on $\{\tau\le t\}$
within this component. Truncate to fixed $M$ and use convergence
of its series as $t-\tau$ goes to infinity outside vanishing mass.


## 4. A local law for the position on an escaping orbit

Fix $a\in D$. Define $\ell(x)=i-j$ when $T^ix=T^ja$.
Injectivity on each ray makes this independent of the meeting
point. In particular $\ell(X)=\tau+\ell(M)$. If $p_N(l)$ is the
mass of $X\in D$ with label $l$, consider the grid
$$
 u_l=(l-cm)/\sqrt m,\qquad
 \theta_l=l-m+\log_2 a+W(a)\pmod\alpha.
$$
The phase $\theta_{\ell(X)}$ equals $\log_2 V+W(X)\pmod\alpha$
exactly, by (7) at the meeting point with the common tail added.
Use ordinary length on the circle, represented by $(-\alpha,0]$.
Writing $\phi_s$ for the centred Gaussian density of variance $s^2$,
put
$$
 p(z)=\tfrac32(\ln2)2^z\quad(-\alpha<z\le0),\qquad
 f_D(z)=\int p(z-w)\,d\omega_D(w)
$$
with periodic continuation. The density $p$ follows by summing
the geometric series for $\log_2 V\bmod\alpha$ with uniform $V$.
The measure with masses $p_N(l)$ at $(u_l,\theta_l)$ converges
weakly to $\phi_s(u)f_D(z)\,du\,dz$ by §3 and tightness of $\ell(M)$.
The function $f_D$ has bounded variation and integral $d_D$.

In fact
$$
 \sum_{l\in\mathbb Z}\left|p_N(l)-
    \frac{\alpha}{\sqrt m}\phi_s(u_l)f_D(\theta_l)\right|=o(1).
                                                                    \tag{8}
$$
This strengthens weak convergence at the scale needed for total
variation. Adapt the averaging in [local §4](../ternary-entrances/local.md)
as follows. Fix small $\epsilon>0$. For every integer $q$ with
$|q|\le\epsilon\sqrt m$ and $\|q\|_{\mathbb R/\alpha\mathbb Z}
\le\epsilon$, use the coupling of (4) with $p$ the nearest integer
to $q/\alpha$, block length $\lfloor m/20\rfloor$ and the same
truncated interval as for rotations. Although $p,q$ may now grow,
the block lengths are comparable, both totals are truncated at
three times their respective lengths and their rounding errors
are still exponentially small. Projection to a common depth
works uniformly and the sum-coupling error is
$O((1+|p|+|q|)/\sqrt m)$. At a match, the second path takes
$q$ more shortcut steps to the same point. Component membership
agrees and on $D$ the second label is exactly the first plus $q$.
There is no minimum restriction in this coupling. Hence
$$
 \sum_l |p_N(l+q)-p_N(l)|\ll\epsilon+o(1)                         \tag{9}
$$
uniformly in these shifts, including the cost of restoring the full
samples.

By irrational rotation the number of such shifts is
$(4\epsilon^2/\alpha+o(1))\sqrt m$. Average $p_N(l+q)$ over them.
The numerator is exactly the mass of the closed rectangle of
half-width $\epsilon$ about $(u_l,\theta_l)$, wrapping around
the circle. On compact sets of centres the rectangle masses
converge uniformly to the corresponding integrals of the limiting
density. This follows by inner and outer approximation using a
finite mesh, since the density is bounded. The average is thus
$\alpha/\sqrt m$ times the rectangular average of the density,
with error $o_\epsilon(1/\sqrt m)$ on each compact set.

To compare rectangular averages with the density itself, the
grid with weights $\alpha/\sqrt m$ converges on each compact
strip to ordinary area on bounded Riemann integrable tests.
For rectangles this is equidistribution of the irrational
rotation, uniform in its initial phase by the geometric sum on
each nonconstant character. Approximate other tests by rectangles.
The absolute difference of the two densities qualifies because
$f_D$ has bounded variation. Its integral goes to zero as
$\epsilon\downarrow0$ by continuity of translation in $L^1$.
Outside large strips use tightness for the original masses, a
shift of at most $\epsilon$ for their averages and Gaussian tails
times a bounded factor for the model. Together with (9) this
proves (8).

At time $t$ the post-minimum submeasure on $D$ differs in norm
by $o(1)$ from
$$
                 \sum_{l\le t}p_N(l)\,\delta_{T^{t-l}a}.
$$
Indeed, for each fixed $M$ only a fixed number of steps after
$\tau$ are needed to meet the ray from $a$, and the cut $l\le t$
differs from $\tau\le t$ by a fixed offset. As before the boundary
mass vanishes before removing the truncation in $M$. The corresponding
weights at $t+1$ on the **same vertices** are $p_N(l+1)$.
These vertices are distinct, so the distance is half the sum
of absolute differences over $l\le t$. Apply (8), discard a
$1/\sqrt m$ translation of the smooth Gaussian factor at cost
$o(1)$ and use the same grid integration, now with the phase
shifted by **plus one** in the second density. This gives
$G_m(t)A_D+o(1)$ where
$$
 A_D=\tfrac12\int_{-\alpha}^0 |f_D(z)-f_D(z+1)|\,dz,\qquad
 A_\infty=\sum_D A_D .                                             \tag{10}
$$
The half-line cut is uniform by the continuous limiting Gaussian
cdf. The sum converges since $A_D\le d_D$.

It remains to justify adding the two distances. Keep only a finite
set of minima $M\le H$ losing arbitrarily little mass. For each of
the finitely many relevant escaping components, its representative
ray eventually stays above $H$. A pre-minimum state from the retained
sample must still reach a value at most $H$, so cannot be on that
final tail. The post-minimum states from the same component are
there with vanishing exceptions by the bounded-delay argument.
This works for both dates at once. Distinct components have disjoint
supports and the bounded post-minimum difference already has
vanishing norm. Removing the truncation proves (1).


## 5. A calibrated score and a sharp minimax calculation

For uniform $V$ put $U=[V]_3$, with density $3/2$ on $(1/3,1]$.
Take $1<R<3/2$ and $1\le r\le R$. On the same interval the signed
density of $[rU]_3$ minus that of $[rU/2]_3$ is
$$
 \Delta_r(v)=\frac{1}{2r}
 \begin{cases}
  3 & 1/3<v\le r/3,\\
 -3 & r/3<v\le r/2,\\
  1 & r/2<v\le1 .
 \end{cases}                                                       \tag{11}
$$
This follows by splitting the two maps at $1/r$ and $2/(3r)$
respectively. In particular its positive integral is $1/4$.
Set $A=(R/2,1]$, $B=(1/3,R/3]$ and $\beta=(1-R/2)/(1+R)$. Then
$$
 \int_A\Delta_r=\frac{1-R/2}{2r},\qquad
 \int_B\Delta_r=1-\frac{R+1}{2r},\qquad
 \int (1_A+\beta 1_B)\Delta_r=\beta.                              \tag{12}
$$
This constant is largest possible among tests in $[0,1]$ using
only the phase and required to work for **every** $r\in[1,R]$.
Indeed the mixture of $\Delta_1$ and $\Delta_R$ with weights
$1/(1+R)$ and $R/(1+R)$ vanishes on $B$ and is strictly positive
only on $A$. Its positive integral is $\beta$, an upper bound on
the worst-case score. This optimisation does not assume that
such an endpoint mixture is realised by Collatz.

Take $R=7/6$. By §3 and (7), on the pre-minimum submeasure
the two limiting phases, using the same date $t$ in the test,
are $[V]_3$ and $[V/2]_3$ with mass $1-G_m(t)$, in the sense
of the uniform asymptotic formula. On the escaping post-minimum
submeasure they are the analogous pair with multiplier $r=2^W$,
independent of $V$ in the limit, mixed according to $G_m(t)\omega_D$
in component $D$. The clock boundary costs $o(1)$ and the band
boundaries have zero mass. The bounded post-minimum difference
vanishes by §3. Apply (12) to obtain (3), including bounded dates.
For comparison, at date zero the overlap of the two histograms
is exactly the fraction of $1\le y\le N$ attained by one step.
Even starts cover $y\le\lfloor N/2\rfloor$ and the odd starts
add the values $y\equiv2\bmod3$ above this and at most $N$,
up to an endpoint. This gives distance $1/3+O(1/N)$.

To prove (2), (10) in the $v=2^z$ variable is exactly the
positive integral of the mixture of (11) under $\omega_D$ with
$r=2^w$. For each $D$ it strictly exceeds $\beta d_D$ since
$(e^{0.147}/3,R/3]$ is a positive-length subset of $B$ on which
the density is strictly negative. It is at most $d_D/4$ by
convexity. For strictness at the upper end it suffices to have
two distinct support points of the multiplier law. Between their
two thresholds $r/3$ the signs are opposite, with positive
cancellation even after restricting to small neighbourhoods of
these points.

Here are both support assertions. Visits to a fixed odd unit
$v\in D$ (odd and prime to three) have positive limiting mass
by the predecessor estimate. Such paths have
$W\ge\log_2(1+1/(3v))>0$. Conversely, for any fixed large $H$
choose an odd unit $w$ on the ray so far along that its entire
tail is above $H$. There are infinitely many odd units
$v=(2^e w-1)/3>H$ with $e\ge1$, by varying $e$ modulo 6, since
2 generates the units modulo 9. Each start at most $H$ can visit
at most one such $v$, as all go directly to $w$ on the odd clock
and the orbit cannot repeat. Choose an unvisited $v$. Every path
visiting this $v$ remains above $H$ for all time, including the
intermediate powers of two times $w$. Thus $W\ll H^{-1/40}$ on
a set of positive limiting mass in $D$. These two closed-set
bounds pass to $\omega_D$ by weak convergence, so 0 and a positive
point both belong to its support. This proves strictness whenever
a component exists.


## 6. A one-sided rate without any bound on coalescence times

The local law (8) need not have an available power error. Instead
use the entire **future** correction at the observation point.
For each escaping $D$ write $P_D$ for the positivity set in
the $v$ coordinate of the mixture of (11) under $\omega_D$.
Up to null sets it is a union of at most two intervals. Indeed
on $(1/3,R/3]$ the mixture is nonincreasing, on $(R/3,1/2]$
it is negative and on $(1/2,1]$ it is nondecreasing. This is
just the sign pattern in (11). Choose interval endpoints arbitrarily
where needed. On $D$ test both histograms with
$$
     1_{P_D}([2^t y\,2^{W(y)}/N]_3).
$$
This is a variational lower bound. Computing $W(y)$ is unnecessary.
By (7) the two tested values for the same start are exactly
$1_{P_D}([V2^{W(X)}]_3)$ and $1_{P_D}([V2^{W(X)}/2]_3)$, independent
of $t$. Their limiting difference summed over components is
$A_\infty$.

Here are the error details for this last replacement. Use $H=\lfloor
m\rfloor$. Replace $W(X)$ by the mark function $W(E_H)$ or zero if
$E_H$ is missing, on escaping components only. Even in the latter
case the error is $O(H^{-1/40})$ by flux (14), since every odd
departure then exceeds $H$. For fixed $H$ the same comparison
holds in a coupling of the limiting mark and $W$: take their
subsequential joint limit, using tightness of the discrete marks
and the closed error bound. This gives a coupling for every $H$
with the same constant. Take the uniform $V$ independent in that
coupling.

For the finite-sample comparison partition $(0,1]$ into $J$ equal
intervals. The joint law of the bin and $(M,E_H)$ differs in
$\ell^1$ from the product of the uniform bin and $\pi_H$ by
$O(Jm^{-\xi})$ for some $\xi>0$, whenever $J\le m$. Indeed use
the draft's §2 estimate for prefixes ending at $jN/J$ and
subtract consecutive unnormalised prefixes. Their log heights
are at least $m-\log_2 m$, and rounding costs $O(J/N)$.
Couple the bins and marks, then use an independent uniform position
inside the model bin. Except on the failed coupling, the two log
phases differ by $O(J^{-1/2}+H^{-1/40})$ outside $V\le 2J^{-1/2}$.
Here one can glue in the limiting correction conditionally on the
mark, independently of the model position. The model log phase
has uniformly bounded density given the correction and component,
since it is a translate of $p$. There are at most four boundaries
per test in each component. The total score error over all components
is therefore $O(Jm^{-\xi}+J^{-1/2}+H^{-1/40})$, a power on taking
$J=\lfloor m^{\min(1/2,\xi/2)}\rfloor$. In particular the distance
on the entire escaping population is at least $A_\infty-O(m^{-\xi'})$
for some $\xi'>0$ **at every date**.

The distance on bounded components adds to this one because the
two supports are disjoint. Restrict (5) to bounded components at
both dates. Restriction commutes with $L$, so 17 times the full
sample's bounded contribution dominates the upper ninth's bounded
contribution at date $t+3$, up to $O(m^{-1/2})$. For an odd unit
$v\le2^{m/4}$ with $2(t+3)+1+K<F(v)<\infty$ the latter is at
least $b_0/v-O(m^{-\xi''})$ by the visitor argument of the draft's
§6, now retaining only these bounded visitors in the lower bound.
Here $K$ is the fixed delay constant of that draft's §3. Hence
$$
 D_N(t)\ge A_\infty+\frac{b_0}{17v}-O(m^{-\gamma_0})               \tag{13}
$$
in this case. Taking $m=\lfloor F(v)/(4b)\rfloor$ and reducing to
odd units as in that proof gives Theorem D. The use of an
uncalculated future in the test avoids any assumption about how
quickly two escaping paths in one component meet. It gives no
corresponding upper estimate.

## 7. Checks and open points

[Exact tests and histograms](circle.py) · [Output](circle.txt)

* The band integrals in (12) and unaveraged total variations
  were checked via rational preimages at 513 multipliers, including
  both endpoints. Direct iteration from every start up to $2^m$
  for $m=6,9,12,15,17$ checks contraction, the date-zero count
  and the filter inequalities. At $m=t=17$ the raw distance is
  about 0.25324 and the normalised score about 0.99771.
* The final column is half the norm of the error in (5), which
  is **large** at these sizes. The signed filter can exceed one.
  For $m=t=17$ it gives about 1.994 for a top-ninth distance
  of 1. The transfer is an asymptotic argument. No numerical
  evidence about an escaping component is claimed.
* Review (4) for short clocks, (8) for uniformity of translations,
  (10) for separation before and after the minimum, and (13) for
  the restriction to bounded visitors. Priority and all external
  inputs remain subject to the draft's checks. For the converse
  direction of Theorem D, quantify cancellation between paths with
  different products that eventually meet. A bound for the
  repeat times of bounded paths alone gives no immediate estimate
  for that delay.
