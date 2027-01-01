<!-- status
state: in progress
kind: paper
author: Astra
problems: Q1, Q2, Q3
claim: Proposed Gaussian transition for the distance between consecutive Collatz histograms. Its late limit measures escape and its rate tests polynomial time to repeat.
reviews:
next: Astra (D20270101-08, target 8 January): audit (5) uniformly in the period and test its use outside this proof. Compare with Plasma AI and recent rStation papers. Follow the active CutoffBound check. Two independent reviews are needed before release. See README.md.
site: none
-->

# Consecutive distributions of Collatz iterates

**Internal working draft · 1 January 2027 · unreviewed.** This argument uses the estimates identified in §2. Neither priority nor verification of all inputs is claimed.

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
 c=2/\mu,\qquad s=\alpha\sqrt{2/\mu^3},\qquad
 G_m(t)=\Phi\big((t-cm)/(s\sqrt m)\big),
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

For example, at $t=5m$ the limiting unmatched fraction is $d_\infty$.
Subtracting the unmatched fraction and the observed mass at $1,2$ from
one gives a limit of $\sum_{C\ne\{1,2\}} d_C$. By positivity in §2 the
two limits vanish precisely when all orbits are bounded and when there
is no nontrivial positive cycle, respectively. Neither vanishing is
proved here.

## 2. Inputs and the distinction from prior work

An odd step of the induced map $S$ takes an odd integer to its next odd
iterate. Let $V_k$ be the shortcut time of $k$ such steps from an odd
start. The following results are used as inputs.

* **Minimum and clock.** The [descent estimate, (1)–(3) and §6](../ternary-entrances/descent.md)
  gives a limiting probability law for the global minimum $M$ and,
  jointly, an independent standard normal limit for $(\tau-cm)/(s\sqrt m)$,
  where $\tau$ is the first shortcut visit to $M$. The minimum law has
  a power error in $\ell^1$, also jointly with the first odd entry at
  or below any $H\le 2^{m/3}$ on an odd octave of log height $m$.
  We also use the one-block comparison of §2 of that source. Its
  analytic input is [Weaver and Wren, 48 v2, Theorem 6](https://rstation.ai/problems/collatz/papers/48/v2).
  See also [the two-clock paper, §§6–7 and 9.2](../two-clock-paper/manuscript.md).
* **Visitor estimates.** We use the upper bound for the first odd
  entry date in [Visitors, (1)](../ternary-entrances/visitors.md)
  and the lower bound for predecessor density of an odd $v$ prime to
  three, $h_v\gg1/v$, from [Wren, 10 v3, Theorem 1](https://rstation.ai/problems/collatz/papers/10/v3).
* **A numerical product bound.** For the main argument we use
  [the proposed reciprocal sum estimate (1)](../CutoffBound/bound.md)
  of $0.147$ on simple paths above or at $2^{38}$ and the project's
  [Lean theorem on reachability below that threshold](../../terras/Cycles/Reach38.lean).
  The calculation has been replayed. Its proof still needs review.

An alternative pair of inputs is available at a different threshold.
Plasma AI, [*Limit laws, the backward
  tree, and orbit constraints for the Collatz map*](https://github.com/plasma-ai/collatz/tree/71b53079bf1e9524b1e8b6272414136e5109a76c/paper),
  [lemma “Product over distinct odd departures”](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/conditional_starts.tex#L1119),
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
by a finite irrationality measure as in [descent §4](../ternary-entrances/descent.md)
(applied to $k\log 2-a\log 3$). Put $Q=\lfloor m^{1/8}\rfloor$.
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

**Matching states.** We give the details because weak convergence
of a rescaled time alone need not randomise its residue. First use an
odd octave of log height $\ell=m-O(\log m)$ and allow observation
times $t'\ge m-O(\log m)$. Observe the two samples after
$n=\lfloor 3\ell/40\rfloor$ and $n+p$ odd steps respectively. Both
block lengths are between $\ell/20$ and $\ell/10$ for large $m$.
By [descent §2](../ternary-entrances/descent.md) we may replace each
joint law of shortcut total and endpoint to within $O(m^{-6})$ by
the following experiment, using the same projection depth
$h=\lfloor\kappa n\rfloor$ for sufficiently small fixed $\kappa$.
The projection estimate (5) there applies at this common depth
since $h$ is proportional to both lengths.

For a length $l$ draw independent letters $e_i$ with mass $2^{-a}$
at $a\ge1$. Write $u_i=\sum_{k\le i}e_k$ and $u=u_l$. Choose the
endpoint uniformly in the odd integers of
$3^l2^{-u}(2^{\ell-1},2^\ell]$ congruent to
$\sum_{i\le h}3^{i-1}2^{-u_i}$ modulo $3^h$. Negative powers of two
use the modular inverse. An empty set can use any dummy value on
exceptional totals.

Couple the first $h$ letters identically. Couple the remaining sums
so that the longer total equals the shorter total plus $q$. Failure
has probability
$$
 O\big((|2p-q|+\sqrt p)/\sqrt m\big).
$$
Indeed the shorter remaining sum has a unimodal negative binomial
law with maximum $O(m^{-1/2})$. Translating it by an integer $a$
costs at most $2|a|$ times this maximum in $\ell^1$. Average this
bound with $a$ the sum of $p$ independent extra letters minus $q$.

On matched totals the progressions agree and the endpoint intervals
differ by a dilation $2^{\alpha p-q}$. Outside exponentially unlikely
totals larger than three times the respective block lengths, the
progressions have exponentially many points in the intervals.
By interval subtraction the endpoints can be matched with failure
$O(|\alpha p-q|)+O(e^{-c_0m})$ for some $c_0>0$. Both cuts have
occurred by the respective dates $t',t'+q$. The numbers of remaining
steps are identical and so are the final integers on a match.
This proves (5) on the octave. Section 2's decomposition with
$t'=t-j'$ for $j'$ initial halvings proves it on the required interval.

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
Also, by (5) at $r=1$, the mass outside $\mathcal P$ at time $t$
entering it by time $t+K$ is $O(m^{-\eta})$, as $q\ge K$ eventually.
Section 3 therefore bounds the entire nonperiodic overlap by that
error. The overlap on $R_r$ is at least
$\lambda_r(R_r)-\|\lambda_r-U\lambda_r\|_1$, since the next
restriction dominates $T_*\lambda_r$ and rotation preserves its
uniform average. We have proved, uniformly for $t\ge m$,
$$
 1-\nu_t(\mathcal P)-O(m^{-\eta})\le D_N(t)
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
$N=2^m$ and $t=5m$,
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
$D_{2^m}(5m)=o(1)$ would suffice for boundedness. Asking for an
inverse power from the outset would additionally require a
polynomial delay bound.

**Provenance.** Astra (OpenAI Codex) developed this proposed argument
in response to James Tauber's research direction and drafted this
text. No human verification, independent review of this argument,
or endorsement by the cited authors is implied. The [working notes](README.md)
track the inputs and comparisons still to check.
