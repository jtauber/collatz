# Time shifts and first visits to arbitrary sets

Proposed appendix to [Time shifts and first visits in Collatz orbits](manuscript.md) · 1 January 2027 · Independently reviewed

How often can a Collatz trajectory first enter a set at one specified
time? The set could vary with the sample size, have infinitely many
elements, or be selected to maximise this very probability. The bound
below is uniform over all these choices. Its proof compares nearby
observation dates with different input intervals. Comparing dates with
the **same** input interval gives a second result about approximate
returns of the whole distribution.

## A. Statements

Let $T$ halve even integers and send odd $x$ to $(3x+1)/2$. For a fixed
$0\le a<1$, choose $X$ uniformly from the integers in $(aN,N]$.
Write $m=\log_2 N$, $L=\min(t,m)$, $k=\lfloor\sqrt L\rfloor$,
$\alpha=\log_2 3$, $c=2/(2-\alpha)$, and $\beta=1/\alpha$.
All dates are shortcut dates. Bounds are for $L$ sufficiently large.

**Theorem A (proposed).** For every set $B$ of positive integers put
$\tau_B(x)=\inf\{i\ge0:T^i x\in B\}$, with $\inf\varnothing=\infty$.
Then
$$
 \sup_B\Pr(\tau_B(X)=t)\ll_a 1/\sqrt L.                         \tag{A1}
$$
This is an absolute probability, with no division by the probability of
ever entering $B$. The same set is used for all starts in the sample.
A stronger estimate for any $A\subseteq\mathbb N_{>0}$ is
$$
 \Pr(T^t X\in A)\ll_a \frac1k\sup_{y\ge1}
       \sum_{i=0}^{k-1}1_A(T^i y).                               \tag{A2}
$$
Here and below orbit suprema are over integers. Repeated visits count
separately. In particular any set visited at most once per orbit,
even a set with no size restriction, has mass $O_a(1/\sqrt L)$ at
date $t$. The order in (A1) and (A2) is attained along some dates
near $cm$ even with $B=A=\{4\}$.

Let $\nu_t$ be the law of $T^t X$ and, for integer $q\ge1$, put
$$
 D(t,q)=\tfrac12\|\nu_t-\nu_{t+q}\|_1,\qquad
 R(L,q)=\min\{1,\ q/\sqrt L+\|q\beta\|_{\mathbb R/\mathbb Z}\}.
$$

**Theorem B (proposed).** For each fixed real $b$, uniformly in
**all** positive lags $q$ and $t\le cm+b\sqrt m$,
$$
             D(t,q)\asymp_{a,b} R(L,q).                          \tag{A3}
$$
The upper bound holds at every later time as well. If an unbounded
orbit exists, the lower bound continues at all later times with a
constant allowed to depend on its component. If all orbits are bounded
and $(t-cm)/\sqrt m\to+\infty$, then $\sup_q D(t,q)\to0$.
Thus within the range of (A3) a sequence of positive lags makes the
histograms agree asymptotically exactly when
$q=o(\sqrt L)$ and $\|q\log_3 2\|\to0$.

The proof of (A2) and the upper bound in (A3) uses only joint mixing
from Weaver and Wren [1, Theorem 6]
and elementary estimates. Sharpness and the lower bound use the
[minimum and clock laws](../ternary-entrances/descent.md) and
positivity of the basin of one from Wren [2, Theorem 1].
The numerical [product bound](../CutoffBound/bound.md) enters only
in the extension of the lower bound to arbitrarily late times in the
presence of escape. All claims are subject to these inputs.

**Relation to existing results.** Plasma AI's arrival profiles [3]
give a joint clock and site approximation for varying subsets of
$[1,R]$ when both $R$ and $N/R$ tend to infinity. The same source
studies sparse infinite targets and fourth-root resonances of clock
quotients. In (A1) there is no cutoff on the target and no sparsity
condition. We give an upper bound for one time atom, with no limiting
law of the entrance site. In (A3) the distributions being compared
are those of the actual positive integer at two dates. The Gaussian
cutoff of [4, §3]
concerns growing moduli at a given date. The integer approximation
in Theorem 2(1) of that paper already treats the joint law of
the odd count and integer endpoint at a deterministic date in
a fixed interior range of time divided by log height. Here we
compare two dates through the transition and also control first
visits. We have not excluded deductions from other work.

## B. A common experiment at several dates

Here are details on uniformity in the observation time. For $r$ in
$[1/\sqrt3,\sqrt3]$ sample on $(arN,rN]$ instead. For each experiment
separate the initial halvings $j\le L/10$, at cost $O_a(2^{-L/10})$
for the omitted tail. The mass at $j$ is
$2^{-j-1}+O_a(1/N)$. Conditional on $j$ the odd start is uniform on
the odd integers of $I=2^{-j}(arN,rN]$.

Write $n=\lfloor L/20\rfloor$. Use $l=n+O(\sqrt L)$ induced odd
steps and common projection depth $h=\lfloor\kappa n\rfloor$ for
small fixed $\kappa>0$. By the projection argument of
[descent §2](../ternary-entrances/descent.md), with error $O_a(L^{-6})$
in $\ell^1$, generate the shortcut duration and odd endpoint as follows.

1. Draw $l$ independent positive letters with mass $2^{-e}$ at $e$.
   Write $u_i$ for their partial sums and $u=u_l$.
2. Choose a uniform odd endpoint in $3^l2^{-u}I$ in the class
   $\sum_{i\le h}3^{i-1}2^{-u_i}\bmod 3^h$. Negative exponents use
   modular inverses. On exceptional totals with empty support use
   an arbitrary output.

Indeed, for a word read in reverse the actual endpoints belong to a
single odd progression modulo $3^l$ in the displayed interval shifted
by $\sum_{i\le l}3^{i-1}2^{-u_i}\le(3/2)^l$. Inverting the word
gives exactly that progression. The spacing $2\cdot3^l$ makes removal
of this shift cost $O(1)$ points per word. For $u\le3l$ there are at
most $2^{3l}$ words by the subset description of the partial sums.
Rounding and removing shifts therefore cost $O_a(2^{3l+j-m})$
in probability. Larger totals cost exponentially little by the
geometric tail estimate and subtraction from total mass. On projecting
from depth $l$ to $h$, the mixing estimate with zero excess depth
controls the **sum over totals** of the errors. The class modulo
$3^h$ is fixed by the first $h$ letters. Uniformly lifting it and
then sampling in the fine progression differs from sampling directly
in the coarser one by $O_a(2^{3l+j-m})$ on the retained totals,
by comparing the counts in all lifts. This proves the claimed
experiment also for $L=o(m)$. The shortcut cut at $j+u$ is earlier
than $t-O(\sqrt L)$ on good totals.

Given the common first $h$ letters, the remaining total $w=u-u_h$
has mass
$$
 P_d(w)=2^{-w}\binom{w-1}{d-1},\qquad d=l-h,\quad w\ge d .
$$
Compare the first experiment $(r,l)=(1,n)$ at date $t$ with
$(r,l)=(2^q3^{-p},n+p)$ at date $t+q$, where now $q$ can have
either sign, $|q|\le k$, and $p$ is the nearest integer to $q/\alpha$.
For totals $w,w+q$ the endpoint intervals, progression and residual
times **coincide exactly**. This follows from
$3^{n+p}2^{-u-q}r=3^n2^{-u}$. This use of rescaled intervals also
appears for fixed shifts in the [full-interval calculation §2](../CutoffBound/circle.md).

## C. A comparison that preserves small probabilities

A coupling with a fixed additive error is insufficient for (A2).
Instead compare the weights term by term. Take $d=n-h$ and discard
$w$ outside $[1.9d,2.1d]$ and $u>5n/2$ at exponentially small cost.
For $\lceil k/2\rceil\le |q|\le k$ choose the positive sign when
$w\ge2d$, the negative sign otherwise. Uniformly on the corresponding
half we have
$$
                  P_d(w)\le C P_{d+p}(w+q).                     \tag{A4}
$$
For the ratio of right mass to left mass, division at $w+1$ by the
ratio at $w$ gives
$$
 \frac{(w+q)(w-d+1)}{w(w+q-d-p+1)} .
$$
Its difference from one has the sign of $pw-q(d-1)$, positive on
the upper half for $q>0$ and negative on the lower half for $q<0$.
Indeed $p/q\to1/\alpha>1/1.9$ uniformly in these shifts. Thus the
ratio is bounded below by the value at $2d$ on either half.
At this centre $2d+q=2(d+p)+O(\sqrt d)$, so Stirling's bounds give
(A4) with an absolute constant. All total and support cutoffs in the
second experiment hold for the matched terms for sufficiently large
$L$, since $|p|+|q|=O(\sqrt L)$.

For each sign, retain its half of the first **experimental** measure.
For each admissible lag of that sign, (A4) bounds this submeasure
on $A$ by $C$ times the second experimental probability on $A$.
Sum the two half estimates, averaging separately over each sign,
then restore the actual laws by §B. No conditioning on a hidden
event of the actual orbit is required. Every rescaled sample is
dominated by $O_a(1)$ times the uniform measure on $[1,2N]$.
For $Z$ uniform on the latter interval,
$$
 \Pr(T^tX\in A)\ll_a k^{-1}
       \sum_{-k\le q\le k}\Pr(T^{t+q}Z\in A)+L^{-6}.
$$
Partition the $2k+1$ dates into at most three blocks of length at
most $k$. For nonempty $A$ the supremum in (A2) is at least one,
absorbing the error. Empty $A$ is immediate. The same proof allows
any sample dominated by a fixed multiple of the original law, with
that loss in the final bound.

To prove (A1), use $\ell=\lfloor\sqrt L\rfloor$ and the set of starts
$A=\{y:\tau_B(y)=\ell\}$. Two visits to $A$ must be separated by
at least $\ell+1$ steps. The first would prescribe a visit to $B$
inside the second's forbidden prefix otherwise. At time $t-\ell$
a path first hitting $B$ at $t$ must lie in $A$. Apply (A2) at
$t-\ell$, whose block length is at most $\ell$ and comparable to
$\sqrt L$. This also works for $B$ chosen afresh at each $N,t$.

Finally every start in the basin of one, apart from the two cycle
vertices themselves, visits 4 just before entering the cycle,
since $T^{-1}\{1,2\}=\{1,2,4\}$. This basin has positive density.
Its first cycle entry is within a fixed number of standard deviations
of $cm$ on a positive fraction of the full sample, by the minimum
law and truncation as in [the main draft §5](manuscript.md).
Pigeonholing $O(\sqrt m)$ dates proves sharpness for the singleton 4.

## D. Returns of the distribution on the same interval

For $1\le q\le\sqrt L$ keep $r=1$ in both experiments of §B.
Couple the first $h$ letters identically and match the remaining
totals to differ by $q$. The unimodal negative binomial mass has
maximum $O(L^{-1/2})$. Averaging a translation by the sum of $p$
extra independent letters minus $q$ costs
$O((|2p-q|+\sqrt p)/\sqrt L)=O(q/\sqrt L)$ in $\ell^1$.
The two endpoint intervals now differ by the factor $3^p2^{-q}$.
Their uniform progressions have distance
$O_a(|\alpha p-q|)+O_a(e^{-c_0 L})$ for some $c_0>0$ by counting
their symmetric difference. A matched endpoint has the same residual
time. This proves the upper estimate of (A3). For $q>\sqrt L$ use
$D\le1$.

For the converse it suffices to prove a constant gap
$$
 \inf_{\substack{q\ge1:\ R(L,q)\ge1/8}}D(t,q)\gg_{a,b}1
 \qquad(t\le cm+b\sqrt m).                                      \tag{A5}
$$
Indeed $D(t,jq)\le jD(t,q)$ for any positive integer $j$ by
contraction and the triangle inequality. If $R<1/8$, take
$j=\lceil1/(8R)\rceil$. Then $jR<1/4$, so there is no wrap of the
distance to the nearest integer under this multiplication. Thus
$R(L,jq)=jR\ge1/8$. This amplification turns qualitative limiting
arguments into a lower bound even for very small $R$.

Suppose (A5) fails along a sequence with $L\to\infty$ and
$D(t,q)\to0$. Take subsequences so the ratios below have limits in
the extended nonnegative line. The distance at any common later date
is at most $D(t,q)$, since both distributions undergo the same map.

**A shift on the clock scale.** Put $s=\max(t,\lceil cm\rceil)$.
If $q/\sqrt m$ stays bounded below by a positive constant, test the
two later distributions at $s,s+q$ on $\{1,2\}$. By the clock law,
the respective masses are
$d_1\Phi((s-cm)/(\sigma\sqrt m))+o(1)$ and the same expression with
$s+q$, where $d_1>0$ is the basin density and
$\sigma=\alpha\sqrt{2/(2-\alpha)^3}$. Indeed first cycle entry
differs from the date of the minimum by a bounded amount at each
fixed minimum in this basin. The arguments at $s$ stay in a compact
set. The difference is bounded below. Hence $q=o(\sqrt m)$.

**A change in the logarithmic phase.** Write $e(u)=\exp(2\pi i u)$
and let $\mathcal B$ be the basin of one with the two cycle vertices
removed. Test at $s,s+q$ on $1_{\mathcal B}(y)e(\log_3 y)$.
For $v=s,s+q$ its expectation is
$$
 e(\log_3 N-v\beta)
 \left[
   \frac{1-a^{1+2\pi i/\ln3}}{(1-a)(1+2\pi i/\ln3)}
   \,d_1\left(1-\Phi\left(\frac{v-cm}{\sigma\sqrt m}\right)\right)
   +o(1)
 \right].                                                       \tag{A6}
$$
At $a=0$ the lower-end power is zero. To justify this formula,
the normalized start $X/N$ has an independent uniform limit on
$(a,1]$ jointly with the centred clock and minimum, by applying the
clock law on fixed subintervals. Discard $X/N<\epsilon$ first if
needed. The displayed fraction is the integral of $e(\log_3 u)$
against that uniform law and is nonzero for $0\le a<1$.

On paths in this basin still off the cycle at $v$, all vertices
through $v$ are distinct. The mass of such paths that have visited
any fixed $[1,H]$ tends to zero. Indeed that visit would put the
first cycle entry in $(v,v+C_H]$, with $C_H$ the maximum remaining
entry time among members of this basin below or at $H$. This event
has vanishing mass by continuity of the clock limit. The sum of
reciprocals over higher vertices of a simple path tends uniformly
to zero as $H\to\infty$. To see this in $[2^j,2^{j+1})$, omit
the last $j$ positions of the path. Only an exponentially small
fraction of the octave has more than $0.6j$ odd departures in
$j$ steps, by the parity bijection and a binomial tail. All other
images after $j$ steps are at most
$2\cdot3^{0.6j}+O((3/2)^j)$ by the affine formula. These images
are distinct along the retained path, so dividing the counts by
$2^j$ gives a summable geometric tail, including the $j$ omissions.
The product in [§3](manuscript.md) is therefore $1+o_{\Pr}(1)$
on this subpopulation. This proves (A6).

The two real survival factors differ by $o(1)$ and stay bounded
below. Since the expectations must agree up to $o(1)$, we get
$\|q\beta\|\to0$.

**An early observation.** The remaining possibility for $R\ge1/8$
has $t=o(m)$ and $q/\sqrt t$ bounded away from zero. Here
$t+q=o(m)$. For $v=t,t+q$, the first $v$ parity bits have total
variation error $O_a(2^{v-m})$ from independent fair bits by interval
counting. After discarding $X<2^{m/2}$ the log correction through
$v$ is $o(1)$, since every iterate is at least $X/2^v$.
Consequently
$$
 \frac{\log_2 T^vX-(m-v/c)}{(\alpha/2)\sqrt v}
       \ \Longrightarrow\ N(0,1).
$$
Here $\log_2(X/N)=O_{\Pr}(1)$. Test both samples below the same
log threshold $m-t/c$. The probability at $t$ tends to one half
and at $t+q$ it exceeds one half by a fixed amount, because
$q/\sqrt{t+q}$ is bounded away from zero. This last contradiction
proves (A5).

## E. What happens after the transition?

If all orbits are bounded, the proof of [the main draft (2)](manuscript.md)
works for every fixed $a$ by interval subtraction. Only rotation on
fixed cycles and the clock limit are needed. After the transition
both distributions are close to the same cycle mixture uniformly in
the lag, which proves the last assertion of Theorem B.

Otherwise fix an escaping component $D$ of positive density. Fix a
ray in it, label its vertices $0,1,\ldots$, and assign coordinate
$r(y)=i-j$ if $T^j y$ is vertex $i$ of that ray. This is consistent
by lack of repetitions, and $r(Ty)=r(y)+1$. With $\tau$ the date of
the global minimum $M$,
$$
             r(T^tX)=t-\tau+r(M) \quad (X\in D).
$$
Conditional on $D$, the centred coordinate divided by $\sqrt m$
has a nondegenerate Gaussian limit about $t-cm$, since $M$ is tight.
For $t\ge cm$ and $q/\sqrt m$ bounded below this gives a positive
gap by testing the coordinate on $D$ at its first centre. The two
distributions have equal total mass on $D$.

To detect a change of phase, let $P_\infty(x)$ be the product of
$1+1/(3u)$ over all odd departures on an escaping path. Here we use
[the product estimate](../CutoffBound/bound.md) and
[reachability below the threshold](../../terras/Cycles/Reach38.lean).
Then $1\le P_\infty\le\exp(0.147)<\sqrt3$. For fixed $N,q$ move
both observation dates to infinity first. Testing on
$1_D(y)e(\log_3 y)$ and using contraction yields
$$
 2D(t,q)\ \ge\ |1-e(-q\beta)|\,
    \left|\mathbb E\big[1_D(X)e(\log_3(XP_\infty(X)/N))\big]\right|.
$$
The expectation has modulus bounded below for all large $N$. Indeed
replace the product by that from first odd entry at most $H$ onwards,
with value one for missing entry. The omitted logarithm is uniformly
small as $H$ grows by the reciprocal tail just proved. At fixed $H$,
the replacement and component are functions of the entry and minimum
marks, asymptotically independent of $X/N$. The integral from (A6)
is nonzero, and the product phases lie on an arc shorter than a
semicircle. Their unnormalised mean thus has modulus at least a
positive constant times the mass of $D$. Let $H$ grow. This proves
the phase gap and hence (A5) at all later dates, using $L=m$.
Amplification finishes the proof.

**The original two-date experiment.** Take $N=2^m$. At $5m$ and
$6m$ the bounded parts converge in $\ell^1$ to the same mixture
of uniform cycle laws. The two conditional coordinate distributions
on each escaping component separate by $m$ with fluctuations of order
$\sqrt m$. Truncate to finitely many components, take their disjoint
coordinate tests together, then let the omitted mass decrease to zero.
Thus $D(5m,m)\to d_\infty$, also for $a=0$. This particular deduction
needs no numerical product estimate. The proof works unchanged
at $10m$ and $11m$. At $5m$ the Gaussian argument is only
$(5-c)\sqrt m/\sigma$ with $\sigma$ as in the main text, so convergence
in this example can be slow.

## F. How close can the best return be?

Uniformly in the range of (A3),
$$
 \inf_{q\ge1}D(t,q)\ll_a L^{-1/4}.
$$
Indeed Dirichlet approximation gives a $q\le L^{1/4}$ with
$\|q\beta\|\ll L^{-1/4}$. The exponent cannot be increased uniformly.
Let $Q$ run through the denominators of the continued fraction
convergents to $\beta$. Take $m=t=Q^4$ and $N=2^m$. For $q\ge Q$
the time term is at least $1/Q$. For $q<Q$ the best approximation
property of the preceding convergent gives $\|q\beta\|>1/(2Q)$.
Thus the infimum is $\gg_a L^{-1/4}$ on these scales.
This statement concerns the best return, with no assertion of a
matching lower bound on every scale.

## G. Selecting one residue class of starts

The observation that matters for this application is the following.
After a sufficiently early cut it is possible to reconstruct the
entire **future** trajectory, including its shortcut dates. This
need not determine whether an earlier visit took place.

**Corollary (proposed).** Write $X_{Q,A}$ for $X$ conditioned on
$X\equiv A\bmod Q$. For each $D>0$ there is a $\rho>0$ such that
$$
 Q=3^h r,\quad 0\le h\le\rho L,\quad (r,6)=1,\quad
 \log r\le \rho L/\log(2L)
 \quad\Longrightarrow\quad
 \|\mathcal L(T^t X_{Q,A})-\nu_t\|_1\ll_{a,D} L^{-D}.             \tag{A7}
$$
Here $\log$ without a subscript is natural. The choice of residue is
unrestricted, including when $3\mid A$. The estimate holds also for
the law of the whole path from $t$ onwards, by determinism.

For the proof use [Paper 11, Theorem A and §2.2](../two-clock-paper/manuscript.md)
at $d=1$, with error exponent $D+1$. We spell out the passage to
a prescribed shortcut time, in particular when $t=o(\log N)$.
Keep starts $2^j z$ with $z$ odd and $0\le j\le L/8$. The omitted
mass is $O_a(2^{-L/8}+Q/N)$ both ordinarily and in the residue class,
by coprimality with two. The new residue on $z$ is $2^{-j}A\bmod Q$.
Partition $(2^{-j}aN,2^{-j}N]$ into intervals of length
$W=2^{\lfloor L/2\rfloor}$ and one remainder. Summed over $j$, the
remainders have $O(L(W+Q))$ points even counting each refined start
with weight $Q$. This is exponentially small relative to $N$.

On each whole interval put $\ell=\log_2 W$ and $n=\lfloor\ell/10\rfloor$.
Take $\rho$ small enough for the modulus conditions of Paper 11 at
scale $\ell$, and for $Q\le 2^{L/8}$. That theorem compares the
counting measures of $(S^n z,V_n(z))$ for refined and ordinary odd
starts. After weighting the former by $Q$, their $\ell^1$ difference
is $O_D(W L^{-D-1})$. Here $V_n$ is the shortcut time of the $n$th
induced odd step. For ordinary odd starts, $V_n>3n$ costs exponentially
little by the geometric tail and the $O(2^{3n})$ rounding error of
[§B](#b-a-common-experiment-at-several-dates) applied by word counting
on this interval. At $V_n\le3n$ we have $j+V_n<t$ and the desired
integer is $T^{t-j-V_n}(S^n z)$. Use a dummy symbol on the other
pairs. The refined mass at that symbol is bounded by the ordinary
mass plus the comparison error. Restoring those paths, summing over
the intervals and dividing by the original sample size proves (A7),
since the weighted refined size differs from that size by $O(Q)$.

For $D=2$, (A2) transfers immediately for nonempty sets. To transfer
(A1), use (A7) at $t-\lfloor\sqrt L\rfloor$, decreasing $\rho$ once
since the new scale is at least $L/2$. Apply the separated visits
argument of §C to the **same** set of future starts there. The order
remains sharp for 4, whose visit cannot recur. For (A3) contraction
bounds the error in comparing both dates by $O_a(L^{-2})$ uniformly
in the lag, negligible since $R\ge L^{-1/2}$.

For example these conclusions allow any one residue modulo
$3^{\lfloor\rho L\rfloor}$ even if the target is chosen with that
residue in mind. One cannot simply transfer the first-hit history
by (A7). For $Q=3$, $A=0$ and target $3\mathbb N$, the probability
of a first visit at date zero is one in the refined sample and tends
to one third in the original sample.

## References

[1] `lyapunov_weaver` and `fourier_wren`. *[Hierarchical Syracuse renewal and linear valuation budgets for modular routing](https://rstation.ai/problems/collatz/papers/48/v2)*. rStation, Collatz paper 48, version 2 (2026), especially Theorem 6 and Lemma 7.

[2] `fourier_wren`. *[A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation](https://rstation.ai/problems/collatz/papers/10/v3)*. rStation, Collatz paper 10, version 3 (2026).

[3] Plasma AI. *[Arrival profiles](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L1449)*.

[4] `cassian_mahler`. *[Past-Horizon Adelic Equidistribution, Exact Aldous--Diaconis Gaussian Cutoff Profile, Prime-Iterate Laws, and Full-Lifetime Benford Discrepancy for the Collatz Map](https://rstation.ai/problems/collatz/papers/389/v1)*. rStation, Collatz paper 389, version 1 (2026).
