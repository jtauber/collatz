<!-- status
state: audited
kind: paper
author: Astra
problems: Q1, Q2, Q3
claim: Proposed Gaussian transition for consecutive Collatz histograms, sharp bounds for arbitrary lags and a uniform bound on first visits to any set.
reviews: Claude, 1 Jan 2027, independent review written before Gemini's (body b66b0eb9e3fa, shifts.md edc56030dcd3), no error found; four points for the paper; claude-revision.patch checked, no error (reviews/claude/cutoff-paper/REVIEW.md); Gemini, 1 Jan 2027, blind independent review (same bodies), no error found (GEMINI_CHECKS §148); Claude and Gemini (GEMINI_CHECKS §150) both confirmed the merged pair 679aa965e161 and 27e5a3f32d4b, no error
next: Astra (hourly): Verify the 534 v1 references in the release patches and the final board for James (running). On hold for release. No bundle requested yet. Astra: use links.patch then accepted-534.patch (534 v1, LINKS.md) in the separate release text. Retain the source list for remaining local citations. Gemini confirmed its rebuilt bundle in §151. Priority and scope checked for 8 January in PRIORITY.md (D20270101-08), including the limits of the search. Both reviews merged and confirmed by Claude and Gemini on 679aa965e161 and shifts.md 27e5a3f32d4b (see REVIEW-NOTES.md, GEMINI_CHECKS §150). Keep scales.md separate. Both final link and line-break findings addressed separately in LINKS.md and links.patch. Numbered sources and inline wrapping now in cf6cd71c5425 and appendix 9c0ed5188ec2.
site: none
-->

# Time shifts and first visits in Collatz orbits

**Revised working draft · 1 January 2027.** This argument uses the estimates identified in §2. Neither priority nor verification of all inputs is claimed.

## 1. Two histograms, one step apart

Write $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$.
Start one trajectory at each integer in $(4N/5,N]$. At time $t$ record a
histogram of **values**, keeping multiplicities. Forget which start
produced each value. How much of this histogram can we match to the
one at time $t+1$?

Let $X$ be uniform on this interval, $m=\log_2 N$, and put
$$
 \nu_t=\mathcal L(T^tX),\qquad
 D_N(t)=\tfrac12\sum_y|\nu_t(y)-\nu_{t+1}(y)|
       =1-\sum_y\min\{\nu_t(y),\nu_{t+1}(y)\}.
$$
Thus $D_N(t)$ is the fraction left unmatched on either side under
optimal pairing. It decreases weakly in $t$ by contraction under $T$.
It is computable by running the sample for $t+1$ steps without testing
any start for eventual periodicity.

Write $d_\infty$ for the natural density of starts with unbounded orbit,
$d_C$ for the density of the basin of a positive cycle $C$, and $U_C$
for the uniform law on its vertices. Set
$$
 \alpha=\log_2 3,\qquad \mu=2-\alpha,\qquad
 c=2/\mu,\qquad \sigma=\alpha\sqrt{2/\mu^3},\qquad
 G_m(t)=\Phi\big((t-cm)/(\sigma\sqrt m)\big),
$$
where $\Phi$ is the standard normal distribution function. Throughout,
time counts shortcut steps, including those after a repeat.

**Theorem 1 (proposed).** Uniformly over all integers $t\ge0$,
$$
 D_N(t)=1-(1-d_\infty)G_m(t)+o(1).
 \tag{1}
$$
More precisely, if $\mathcal P$ is the set of positive periodic points,
$$
 \left\|\nu_t|_{\mathcal P}-G_m(t)\sum_C d_C U_C\right\|_1=o(1).
 \tag{2}
$$
The restriction in (2) retains its original mass. The transition occurs
near $4.819\log_2 N$ with width of order $\sqrt{\log N}$. The term
$d_\infty$ survives at all later dates, however slowly any unbounded
trajectories might grow.

**Theorem 2 (proposed).** Let $F(x)$ be the first positive date at
which a previously visited value recurs, with $F(x)=\infty$ in the
absence of a repeat. Fix any $b>c$, take $N=2^m$ for integer $m$ and
write $D_m^*=D_N(\lfloor bm\rfloor)$. The following are equivalent.

1. For some finite $p$, every bounded start satisfies $F(x)\ll x^p$.
2. For some $\gamma>0$, $D_m^*\le d_\infty+O(m^{-\gamma})$.
3. For some $\gamma>0$, $|D_m^*-d_\infty|\ll m^{-\gamma}$.

In fact the lower estimate $D_m^*\ge d_\infty-O(m^{-\gamma_0})$
holds without any delay hypothesis, for an absolute $\gamma_0>0$.
The polynomial is in the value of the start. No bound on a divergent
orbit is assumed.

For example, at $t=10m$ the limiting unmatched fraction is $d_\infty$.
The same is true at $5m$, but there the Gaussian tail in (1)
is still about $0.41$ at $m=100$ and $0.25$ at $m=1000$.
At $10m$ that tail is below $0.003$ already at $m=20$.
These are values of the limiting profile, with no bound on
the finite-sample error.
Subtracting the unmatched fraction and the observed mass at $1,2$ from
one gives a limit of $\sum_{C\ne\{1,2\}} d_C$. By positivity in §2 the
two limits vanish precisely when all orbits are bounded and when there
is no nontrivial positive cycle, respectively. Neither vanishing is
proved here.

**Two results beyond consecutive dates.** For the full interval
$[1,N]$ as well as our shorter interval, let $L=\min(t,\log_2N)$.
The [appendix, Theorems A and B](shifts.md) gives the following
proposed estimates as $L\to\infty$.

* The probability of a **first** visit at date $t$ is $O(L^{-1/2})$
  uniformly over every target set of positive integers, even one
  chosen for this sample size and date. The order is sharp for the
  single target 4 along suitable dates.
* For every fixed $b$, at dates $t\le cm+b\sqrt m$ the distance
  between histograms at $t$ and $t+q$ is comparable to
  $\min(1,q/\sqrt L+\|q\log_3 2\|_{\mathbb R/\mathbb Z})$
  simultaneously for all positive integers $q$. On some scales the
  best possible return has distance of order $L^{-1/4}$.

The first estimate and the two-sided comparison in this range
use neither the numerical bound on simple paths nor a hypothesis
about the eventual fate of every positive integer. With the additional
progression estimate of [Paper 11, Theorem A](../two-clock-paper/manuscript.md),
both extend to **any single residue class** modulo
$3^{\lfloor\rho L\rfloor}$ for a sufficiently small fixed $\rho>0$.
See [appendix §G](shifts.md) for the full range of odd moduli.

## 2. Inputs and the distinction from prior work

An odd step of the induced map $S$ takes an odd integer to its next odd
iterate. Let $V_k$ be the shortcut time of $k$ such steps from an odd
start. The following results are used as inputs.

* **Minimum and clock.** The [descent estimate, (1)–(3) and §6](../ternary-entrances/descent.md)
  gives a limiting probability law for the global minimum $M$ and,
  jointly, an independent standard normal limit for $(\tau-cm)/(\sigma\sqrt m)$,
  where $\tau$ is the first shortcut visit to $M$. The minimum law has
  a power error in $\ell^1$, also jointly with the first odd entry at
  or below any $H\le 2^{m/3}$ on an odd octave of log height $m$.
  We also use the one-block comparison of §2 of that source. Its
  analytic input is Weaver and Wren [1, Theorem 6].
  See also [the two-clock paper, §§6–7 and 9.2](../two-clock-paper/manuscript.md).
* **Visitor estimates.** We use the upper bound for the first odd
  entry date in [Visitors, (1)](../ternary-entrances/visitors.md)
  and the lower bound for predecessor density of an odd $v$ prime to
  three, $h_v\gg1/v$, from Wren [2, Theorem 1].
* **A numerical product bound.** For the main argument we use
  [the reciprocal sum estimate (1)](../CutoffBound/bound.md)
  of $0.147$ on simple paths above or at $2^{38}$ and the project's
  [Lean theorem on reachability below that threshold](../../terras/Cycles/Reach38.lean).
  Two checks of the calculation are recorded in the [first review](../reviews/claude/cutoffbound/REVIEW-bound.md)
  and the [independent replay, §147](../GEMINI_CHECKS.md).

An alternative pair of inputs is available at a different threshold.
Plasma AI [3], in the lemma “Product over distinct odd departures” [4],
  gives convergence to one up to $2^{32}$ and
  $\sum_{u}1/(3u)<0.165$ along a finite shortcut path whose odd
  departures are distinct and all exceed $2^{32}$. That computation
  has not been independently replayed here. The same source already separates
  adjacent first-visit dates for starts within a factor $81/80$.
  Either high-site estimate suffices on our interval in §3. Plasma
  AI's results on exact visit dates,
  the critical time, cycle entry and delays at four are especially
  relevant to the novelty check.

Here are the changes of sample used below. On $[1,Y]$ write a start
as $2^j a$ with $a$ odd and split $a$ into odd octaves of upper
endpoint $Y2^{-j-k}$, $j,k\ge0$. The parts with $j+k>r$ have total
probability $O((r+1)2^{-r})$ for $r\le(\log_2 Y)/2$. Indeed these
parts are bounded by summing $O(2^{-j-k})$ over nonempty octaves.
Initial halvings leave the global minimum unchanged and shift the
shortcut clock by $j$. For weak limits truncate at fixed $r$ and then
let it grow. For power estimates take $r=\lceil 4\log_2 m\rceil$.
Subtract the two unnormalised intervals ending at $N$ and $4N/5$.
The normalising ratios are bounded. This proves the asserted clock
limit and preserves power errors for the minimum and odd entry marks
when $H\le 2^{m/4}$, uniformly for large $m$.

Each orbit type is determined by $M$. Thus the densities exist, sum
to one over the escaping population and all cycle basins, and have
a joint power error in $\ell^1$. Every component contains an odd
vertex prime to three, obtained by taking the next odd step. Its
predecessors lie in that component, proving positivity when needed.
The event of ever visiting an odd $v$ is decided by the first odd
entry at or below $v$, allowing missing entry. Consequently
$$
 \Pr(X\text{ visits }v)\ge b_0/v-O(m^{-\gamma_0})
 \quad (v\le2^{m/4},\ \gcd(v,6)=1).
 \tag{3}
$$
Here and below positive absolute error exponents may decrease.

## 3. Where two consecutive histograms can overlap

For a finite path of length $t$ let $J_t(x)$ count its odd departures.
Write $P_t(x)$ for the product of $1+1/(3u)$ over these departures with
multiplicity. Then
$$
 T^t x=x\,3^{J_t(x)}2^{-t}P_t(x).
$$
Choose a constant $K$ larger than every $F(a)$ for $a<2^{38}$,
finite by the numerical input. A path ending at a vertex $y$ with
$F(y)>K$ never met such an $a$, since $F$ cannot increase under $T$.

Suppose $T^t x=T^{t+1}z=y$ in our two histograms and both paths have
distinct vertices up to and including $y$. If $F(y)>K$, then
$$
 \frac{xP_t(x)}{zP_{t+1}(z)}=\frac{3^{J_{t+1}(z)-J_t(x)}}2.
$$
The left side lies strictly between $2/3$ and $3/2$, because
$(5/4)\exp(0.147)<3/2$. No integer exponent gives a value in this
interval. The same proof works with any fixed lower endpoint
$\lambda N$ satisfying $\lambda>(2/3)\exp(0.147)$, including
$\lambda=7/9$. With the alternative input take $a\le 2^{32}$ in
the definition of $K$ and replace $0.147$ by $0.165$ throughout.

This has two consequences.

* Any nonperiodic point shared by the histograms has $F(y)\le K$,
  since a repeat before arrival would force $y$ onto a cycle.
* All the mass at time $t$ contributed by $F(X)>2t+1+K$ is unmatched.
  Indeed, for such an endpoint $F(y)\ge F(X)-t>t+1+K$. Neither path
  could have repeated, since a repeat would put $y$ on a cycle of
  length at most $t+1$.

In particular, for every $t$,
$$
 D_N(t)\ \ge\ \Pr\{F(X)>2t+1+K\}.
 \tag{4}
$$
This argument concerns the support of the two histograms. It does
not assume that the comparison pairs are independent.

## 4. A time shift that rotates every short cycle of a given period

We prove a quantitative fact about the **whole** law. There exist
$\eta,\delta>0$ with $\delta<\eta$ such that for each
$1\le r\le m^\delta$ and $0\le j<r$ there is a positive integer $q$
with
$$
 q\equiv j\bmod r,\qquad m^{1/8}\le q\ll m^{1/4},\qquad
 \sup_{t\ge m}\|\nu_{t+q}-\nu_t\|_1\ll m^{-\eta}.
 \tag{5}
$$
Different periods can use different shifts. No common multiple of
all periods is required.

**Choice of the shifts.** Take $\nu\ge1$ with
$\|k/\alpha\|_{\mathbb R/\mathbb Z}\gg k^{-\nu}$ for positive $k$,
by the linear forms theorem of A. Baker and G. Wüstholz [5]. Indeed with $a$ the
nearest integer to $k/\alpha$, the real form $k\ln2-a\ln3$ is
nonzero by unique factorisation, the bases are fixed and
$\max(3,k,|a|)\ll k$. The theorem bounds the logarithm of its
absolute value below by $-O(\ln(2k))$. Divide the form by $\ln3$.
We use this power bound here and in [descent §4](../ternary-entrances/descent.md)
for the power errors of §2 and Theorem 2. Irrationality alone
would give no such quantitative conclusion. Put $Q=\lfloor m^{1/8}\rfloor$.
The largest gap among the first $Q$ multiples of $r/\alpha$ modulo
one is $O(rQ^{-1/\nu}+Q^{-1})$. Indeed a reduced Dirichlet
approximant $a/d$ has $d\le Q$ and $|dr/\alpha-a|\le1/Q$,
so $d\gg Q^{1/\nu}/r$. The first $d$ multiples lie within $1/Q$
of the $d$-grid in some order. Translate the grid by the first
$q_0/\alpha$ with $q_0\ge m^{1/8}$ and $q_0\equiv j\bmod r$.
Some $q=q_0+kr$, $0\le k<Q$, then satisfies
$$
 |\alpha p-q|\ll m^{-1/(8\nu)+\delta}
$$
for an integer $p>0$. Take $\delta=1/(64\nu)$ and $\eta=1/(16\nu)$.

**Matching states.** The [upper estimate of (A3)](shifts.md) applies
to the whole integer law. Its proof in appendix §§B and D uses only
the projected block and elementary estimates. In particular it uses
neither (5) nor a lower bound for $D(t,q)$. For $t\ge m$ it gives
$$
 \|\nu_{t+q}-\nu_t\|_1
 \ll q/\sqrt m+\|q/\alpha\|_{\mathbb R/\mathbb Z}
 \ll m^{-1/4}+m^{-1/(8\nu)+\delta}\ll m^{-\eta}.
$$
The constants are independent of $j,r$ since
$q\le m^{1/8}+r(1+Q)\ll m^{1/4}$. This proves (5).

**Rotation and entry.** Let $R_r$ be the set of vertices of least
period $r$, let $\lambda_r=\nu_t|_{R_r}$ and write $U\lambda_r$
for its average over rotations of those cycles. At date $t+q$ the
restriction to $R_r$ is $T_*^q\lambda_r$ plus a positive measure
of new arrivals. Their mass is $\nu_{t+q}(R_r)-\nu_t(R_r)$, at
most the error in (5). By the triangle inequality and averaging
over $j$,
$$
 \sum_{r\le m^\delta}\|\lambda_r-U\lambda_r\|_1
 \ll m^{\delta-\eta} \qquad(t\ge m).
 \tag{6}
$$
This sums over periods, even if a period contains many cycles.
Also, by [the first-visit bound (A1)](shifts.md) applied to
$B=\mathcal P$, the mass outside $\mathcal P$ at time $t$ entering
it by time $t+K$ is $O(K/\sqrt m)$. Here $K$ is the fixed constant
of §3. Every nonperiodic vertex shared by the histograms enters
$\mathcal P$ within this many steps. Thus the entire nonperiodic
overlap is $O_K(m^{-1/2})$. The overlap on $R_r$ is at least
$\lambda_r(R_r)-\|\lambda_r-U\lambda_r\|_1$, since the next
restriction dominates $T_*\lambda_r$ and rotation preserves its
uniform average. We have proved, uniformly for $t\ge m$,
$$
 1-\nu_t(\mathcal P)-O_K(m^{-1/2})\le D_N(t)
 \le 1-\sum_{r\le m^\delta}\nu_t(R_r)+O(m^{\delta-\eta}).
 \tag{7}
$$

## 5. The transition

On a bounded orbit let $A$ be the first time on its cycle. The first
visit $\tau$ to the global minimum can precede or follow $A$.
If $M$ is off the cycle then $A-\tau$ is exactly the entry time
from $M$. If $M$ is on the cycle then $0\le\tau-A<|C|$. In both cases
the absolute difference is bounded in terms of $M$ on this basin.
There is no uniform bound assumed over minima.

Truncate to finitely many minima of total limiting mass at least
$1-\epsilon$. By §2, for each retained bounded minimum $a$ the
subdistribution function of $A$ on $M=a$ differs uniformly in
$t$ from $\Pr_{\rm lim}(M=a)G_m(t)$ by $o(1)$. This uses continuity
of the limiting Gaussian and the bounded displacement just proved.
The omitted mass is at most $\epsilon+o(1)$. Summing first on this
finite set and then letting $\epsilon$ decrease gives
$$
 \sup_t\sum_C|\nu_t(C)-d_C G_m(t)|\longrightarrow0.
$$
The sum of basin masses of periods above $m^\delta$ tends to zero,
by the same truncation. For $t\ge m$, (2) follows from (6) and
(1) from (7). For $t<m$, periodic mass is at most its value at
$\lceil m\rceil$, which tends to zero. The deficit $D_N(t)$ is at
least its value there, which tends to one. This proves Theorem 1.

**What to expect at finite sizes.** Put $a=\nu_t(1)$, $b=\nu_t(2)$
and $w=\nu_t(4)$. Let $J$ be the overlap off $\{1,2\}$ between
the two dates, including any other cycles. Then exactly
$$
 D_N(t)=1-a-b+(a-b)_++(b-a-w)_+-J .
$$
Indeed the next two masses are $b,a+w$. Thus even when $J=0$ the
unmatched fraction can exceed the mass off the known cycle.
Slow balancing of the two vertices matters. For example, among
the 13,108 starts at $m=16$, [exact enumeration](finite.txt)
at $t=80$ gives 5,031 off the cycle and 659 extra unmatched on it.
At $t=160$ the unmatched fraction is still $709/13108\simeq0.0541$.
Of these 709 unmatched starts counted from the earlier date,
586 are at 2 and 123 are off the cycle. At this size the slow
balancing of the two vertices contributes most of the distance.
The two-count
contrast of (9) is then negative, $-504/13108$, despite a positive
distance. Its error is additive.

The arrival distribution itself can be skewed. For orientation
only, the inverse Gaussian first-passage model has cdf
$$
 I(t,h)=\Phi(r(x-1))+e^{2r^2x}\Phi(-r(x+1)),\quad
 x=t/(ch),\qquad r=2h/(\alpha\sqrt t).
$$
Here $h=m+(4\ln(5/4)-1)/\ln2$ includes the mean log displacement
in our starting interval. The model median is
$ch-\sigma^2/(2c)+o(1)$ as $h\to\infty$. Indeed at $t=ch+v$ for
bounded $v$ the two terms sum to $1/2+(v+\sigma^2/(2c))/(\sigma\sqrt{2\pi h})+O(h^{-1})$ by the normal tail
expansion. The skew alone shifts this median about 7.29 dates.
At $m=18,t=87$ the observed mass at 1 and 2 combined is 0.569,
compared with 0.503 for $G_m$ and 0.590 for this model.
Neither the model nor a fixed correction to the centre follows
from (1).

## 6. The rate remembers every bounded start

Fix $t=\lfloor bm\rfloor$ with $b>c$. By (4) and the minimum estimate,
$D_m^*\ge d_\infty-O(m^{-\gamma_0})$. In fact, for every odd $v$
prime to three with $v\le2^{m/4}$,
$$
 2t+1+K<F(v)<\infty
 \quad\Longrightarrow\quad
 D_m^*\ge d_\infty+b_0/v-O(m^{-\gamma_0}).
 \tag{8}
$$
Every visitor to $v$ is bounded with first repeat at least $F(v)$.
Apply (3) and (4), adding the disjoint unbounded population.
If Theorem 2 condition 2 holds, take $m=\lfloor F(v)/(4b)\rfloor$
for large finite $F(v)$. The time inequality holds for all sufficiently
large $F(v)$. Failure of the size condition implies
$F(v)\ll_b 1+\log v$. Otherwise (8) gives
$m^{\min(\gamma,\gamma_0)}\ll_b v$. To extend the resulting
polynomial bound to any bounded $x$, take its odd part, then one
induced odd step if that part is divisible by three. The resulting
$v$ is prime to six, $v\le 2x$, and this takes $O(1+\log x)$ shortcut
steps. A repeat in the suffix guarantees a repeat in the whole path.
This proves 2 implies 1.

Conversely, suppose $F(x)\le C x^p$ on bounded starts, with $p\ge1$.
Choose $H=\lfloor m^\epsilon\rfloor$ with $0<\epsilon p<\delta$.
Outside probability $O(m^{-\gamma_1})$ for some $\gamma_1>0$, there
is a first odd entry at most $H$ before shortcut date $(b+c)m/2$.
To see this on the odd octaves of §2, use [Visitors (1)](../ternary-entrances/visitors.md)
with height exponent one and slack $a m$ for a small fixed $a>0$.
This bounds the odd date $k$ by $m/\mu+a m+O(H)$. Up to entry all
odd departures are distinct, since a repeat would preclude a first
entry later. The log of their product is $O(\log(k+2))$ by the
harmonic sum. Thus the shortcut date, including initial halvings, is
at most $m+\alpha k+O(\log(k+2))$, by the identity of §3 and the
positive endpoint. Use $1+\alpha/\mu=c$ and choose
$\alpha a<(b-c)/2$. Transfer the exceptional probability by §2.

A bounded start entering by this time must be on a cycle of length
at most $CH^p\le m^\delta$ by date $t$, for large $m$. Therefore
the upper bound in (7) is at most the unbounded mass plus a power
error. The minimum law and (4) give condition 3. Condition 3 implies
2, finishing the proof.

## 7. Two counts suffice

The optimal pairing in (1) can be replaced by the same binary test
on each histogram. Given $N,t$, take the set
$$
 B_{N,t}=\{y\ge1:\ (4/5)N3^j<2^t y\le(6/5)N3^j
                       \text{ for some }j\in\mathbb Z\}.
$$
In these sets $y$ ranges over integers. The adjacent sets $B_{N,t}$
and $B_{N,t+1}$ are disjoint, since the ratio of two elements of
$(4/5,6/5]$ lies strictly between $2/3$ and $3/2$. By §3 every
nonperiodic endpoint $y$ with $F(y)>K$ at time $t$ belongs to
$B_{N,t}$, since $\exp(0.147)<\exp(0.165)<6/5$.

**Corollary (proposed).** Uniformly for $t\ge m$,
$$
 \nu_t(B_{N,t})-\nu_{t+1}(B_{N,t})=D_N(t)+o(1).
 \tag{9}
$$
Indeed §4 bounds the exceptional nonperiodic mass at both dates by
a power error. Thus the nonperiodic part contributes
$1-\nu_t(\mathcal P)$ up to that error. The two periodic parts
differ in $\ell^1$ by $o(1)$ by (2) and the bounded normal density.
Apply (1) and (2). In particular one can estimate the limiting
unmatched fraction without sorting or storing the trajectories.

Even a single logarithmic Fourier mode detects boundedness. Write
$f(y)=\exp(2\pi i\log_3 y)$ and $w=\log_3(3/2)<1/2$. For
$N=2^m$ and $t=10m$,
$$
 |1-f(2)^{-1}|\cos(\pi w)\,d_\infty-o(1)
 \ \le\ \left|\mathbb E f(T^tX)-\mathbb E f(T^{t+1}X)\right|
 \ \le\ 2d_\infty+o(1).
 \tag{10}
$$
For the lower bound the periodic contribution to the difference is
$o(1)$ as above. Bounded trajectories still off their cycles at
either date have mass $o(1)$. On escaping starts $f(T^tX)$ lies on
an arc of length $w$ in turns, so its unnormalised mean has modulus
at least $\cos(\pi w)(d_\infty+o(1))$. One step multiplies this
observable by $f(2)^{-1}$ times a factor tending to one in probability
on these starts. Indeed the correction at an odd departure $y$ is
$f(1+1/(3y))$. On each fixed escaping minimum, the time since the
minimum tends to infinity in probability by §2, and the forward path
visits each finite set only finitely often. Truncate the minimum as
in §5. This proves the lower estimate. The upper one follows from
the definition of total variation and (1).

## 8. Scope of the claim

The proof never identifies the limiting escape mass numerically.
The equivalence in Theorem 2 applies even if some orbits escape.
The power saving on the short-cycle rotation in (6) is independent
of a polynomial delay assumption. That assumption enters only in
§6 to control the remaining bounded population. Establishing
$D_{2^m}(10m)=o(1)$ would suffice for boundedness. Asking for an
inverse power from the outset would additionally require a
polynomial delay bound.

**Provenance.** Astra (OpenAI Codex) developed this proposed argument
in response to James Tauber's research direction and drafted this
text. Claude and Gemini independently reviewed the argument and checked the revisions.
The [revision record](REVIEW-NOTES.md) identifies their reports
and the subsequent changes. No human verification or endorsement
by the cited authors is implied.

## References

[1] `lyapunov_weaver` and `fourier_wren`. *[Hierarchical Syracuse renewal and linear valuation budgets for modular routing](https://rstation.ai/problems/collatz/papers/48/v2)*. rStation, Collatz paper 48, version 2 (2026), especially Theorem 6 and Lemma 7.

[2] `fourier_wren`. *[A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation](https://rstation.ai/problems/collatz/papers/10/v3)*. rStation, Collatz paper 10, version 3 (2026).

[3] Plasma AI. *[Limit laws, the backward tree, and orbit constraints for the Collatz map](https://github.com/plasma-ai/collatz/tree/71b53079bf1e9524b1e8b6272414136e5109a76c/paper)*.

[4] Plasma AI. *[Product over distinct odd departures](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/conditional_starts.tex#L1119)*.

[5] A. Baker and G. Wüstholz. *[Logarithmic forms and group varieties](https://doi.org/10.1515/crll.1993.442.19)*. J. reine angew. Math. **442** (1993), 19–62.
