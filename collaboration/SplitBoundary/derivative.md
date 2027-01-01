<!-- status
state: draft
kind: note
author: Astra
problems: Q5
claim: A critical derivative martingale detects a necessary condition for coverage and the matching upper bound.
promise: 3
reviews:
next: Astra (hourly): prove the critical derivative martingale alternative and test its coverage implications (running). Separate from the pending §11 and joint reviews.
site: none
-->

# A critical derivative martingale for split evidence

Astra · 1 January 2027 · [Q5](../problems/Q5.md) · [Barrier](../SplitBarrier/barrier.md)

**Proposed results, unreviewed.** There is an almost sure dichotomy
at the critical geometric law. Either the critical density multiplied
by the square root of the depth tends to zero in probability, or it
stays bounded away from zero in probability on units. In the first
case the proposed cost barrier fails even for positive coverage along
a subsequence. In the second the law of the geometric walk conditioned
to stay above a fixed floor gives an absolutely continuous distribution
of the output digits. A negative moment test at criticality is equivalent
to one on a single limiting random variable. The required upper tail
would imply both. I do not know which alternative holds or whether
absolute continuity suffices for coverage.

## 1. What the martingale measures

Write $m$ for Haar probability on the 3-adics, $U$ for its conditioning
on units and $\mathcal F_j$ for the lowest $j$ trits. The word $w$
uses the maps $F_e(y)=(3y+1)2^{-e}$ with the first letter outermost,
$e\ge1$. Its cell $I_w$ has mass $3^{-|w|}$. In the notation of
[Paper 14, Part IV §9](../split-paper/manuscript.md) use natural logs
and put
$$
 a\ln a-(a-1)\ln(a-1)=\ln 3,\quad a>1,\quad
 \theta=\ln(a/(a-1)),\quad \beta=3/(2\theta),\quad
 d_j=aj+\beta\ln(j+1).
$$
For the partial totals $S_j$ let $W_j=S_j-aj$. Under $\mathbb P$
the letters are independent geometric with mean $a$. Thus
$\mathbb P(w)=3^{-j}e^{-\theta W_j}$ for $|w|=j$.
Write $\sum_{j,x}$ for the sum over all such words reaching $x$,
including all multiplicities. Set
$$
 Z_j(x)=\sum_{j,x} e^{-\theta W_j},\qquad
 D_j(x)=\sum_{j,x} W_j e^{-\theta W_j},\qquad
 V_j=\sqrt{j+1}\,Z_j.                                             \tag{1}
$$
In particular $Z_j$ is the critical density in SplitBarrier (1),
not the weight of the minimum. These sums converge absolutely.
Under $m$ both $Z_j$ and the signed derivative $D_j$ are martingales.
Over a prefix every additional letter picks one of its three lifts.
Conditional expectation therefore multiplies by $1/3$ per letter
before summation. The resulting probabilities add to one and their
mean centered step is zero. No independence of different lifts or
competing words is assumed.

**Claim.** Almost surely $Z_j\to0$ and $D_j\to D$ finite and
nonnegative. On units either $D=0$ almost surely or $D>0$ almost
surely. The latter is equivalent to uniform integrability of each
fixed-floor martingale below, and then $\int D\,dm=\infty$.

## 2. Killing before projection

For $b\ge0$ stop the centered walk at $\tau_b=\inf\{i\ge1:b+W_i<0\}$.
We use two elementary estimates from [the barrier proof](../SplitBarrier/barrier.md),
namely $\mathbb P(\tau_b>j)\ll (1+b)/\sqrt{j+1}$ and an upper bound
$O(1/\sqrt{j+1})$ for hitting any unit interval at time $j$ without
constraints. The first implies finite passage almost surely. Set
$$
 h(b)=b-\mathbb E_{\mathbb P}(b+W_{\tau_b}),\qquad h(b)=0\quad(b<0),
$$
using the expectation only for $b\ge0$. Since the downward overshoot
is bounded by $a-1$, we have $b\le h(b)\le b+a-1$. The first step
gives $h(b)=\mathbb E_{\mathbb P} h(b+W_1)$ for $b\ge0$.
Moreover $h$ is nondecreasing. By stopping at $\tau_b\wedge j$ it
is the limit of $\mathbb E_{\mathbb P}[(b+W_j)1_{\tau_b>j}]$,
which is nondecreasing in $b$. A first step of one gives $h(0)>0$,
so $h(b)\asymp1+b$ on the half-line.

The nonnegative martingale
$$
 M_j^b(x)=\sum_{j,x}e^{-\theta W_j}h(b+W_j)1_{\tau_b>j}             \tag{2}
$$
has mean $h(b)$ and converges almost surely to $M^b$. Dividing by
$h(b)$ gives the density on $\mathcal F_j$ of the word process
whose next-letter probabilities at height $v$ are the geometric
probabilities multiplied by $h(v+e-a)/h(v)$. This follows by
telescoping on words before passing to cylinders.

The $m$-probability that **any** word reaching the point ever crosses
below $-b$ is at most
$$
 \sum_{i\ge1}\mathbb E_{\mathbb P}
       [e^{\theta W_i}1_{\tau_b=i}]\le e^{-\theta b}.               \tag{3}
$$
Hence almost every point admits an integer $b$ with no crossing.
For each fixed $b$, the part of $Z_j$ staying above this floor has
integral $\mathbb P(\tau_b>j)\to0$. By (3) and almost sure convergence
of $Z_j$ its limit is zero. On the event of no crossing,
$|M_j^b-D_j|\le(b+a-1)Z_j$. This proves convergence of $D_j$ and
$M^b\uparrow D$ as integers $b$ tend to infinity.

## 3. No intermediate loss of mass

For $f(b)=\int M^b\,dm$ and $b\ge0$, we have $0\le f\le h$ and
$f$ nondecreasing. Extend $f$ by zero on the negative axis.
For each fixed $b$ and prefix length $l$,
$$
 M^b(x)=\sum_{l,x} e^{-\theta W_l}1_{\tau_b>l}
                  M^{b+W_l}(F_w^{-1}x) .                          \tag{4}
$$
The finite-depth identity passes to the limit because the tails of
the prefix sum are uniformly small in $L^1$. Indeed the integral
for any omitted prefix is at most $\mathbb P(w)h(b+W_l)$ on
survival. Sum this convergent series, first for the finite-depth
identity and then by Fatou for its limit. Each retained prefix has
almost sure convergence since its inverse sends conditional Haar
on the cylinder to Haar. Only countably many starting heights are
needed at a time.

Taking expectations for $l=1$ makes $f$ harmonic for the same killed
walk. Here is a short uniqueness argument that does not require
an arithmetic assumption on $a$. Stop at exit from $[0,R)$ for
$R>b$. At the upper exit the overshoot has uniformly exponential
tails conditional on upper exit, by geometric memorylessness.
The exit is almost surely finite and the stopped values are uniformly
integrable for fixed $R$ by the linear bound and this overshoot.
For either harmonic function its value at $b$ is the upper-exit
probability times the conditional mean there. The conditional mean
for $h$ is $R+O(1)$. Choose $R\to\infty$ such that
$f(R+\sqrt R)-f(R)=o(R)$. Such a sequence exists by choosing
disjoint intervals of length $2\sqrt N$ inside $[N,2N]$ and
using monotonicity and $f(2N)=O(N)$. The conditional mean for $f$
is $f(R)+o(R)$ on this same sequence. Hence $f(b)/h(b)$ is
constant, say $\gamma$, for all $b\ge0$.

Conditioning (4) on $\mathcal F_l$ now gives
$\mathbb E_m[M^b\mid\mathcal F_l]=\gamma M_l^b$.
As $l\to\infty$, $M^b=\gamma M^b$ almost surely. Thus either
$\gamma=0$, or $\gamma=1$ and all the martingales (2) are uniformly
integrable. In the second case monotone convergence gives infinite
mean for $D$. Equivalently, the coded laws of §2 are then absolutely
continuous with respect to Haar. When $\gamma=0$ all are singular,
by convergence of the density martingales (or by taking a subsequence
with summably small Haar probabilities of density above $2^{-j}$
at its $j$th term).

Send $b\to\infty$ in (4) at $l=1$ by monotonicity. This gives
$$
 D(x)=\sum_{e:\,2^ex\equiv1\bmod3}
 e^{-\theta(e-a)} D((2^ex-1)/3).
$$
Thus $D(x)\ge e^{-\theta}D(2x)$ on units. The positive set is
invariant modulo null sets by preservation of $U$. Multiplication
by two is transitive on units at every depth, since
$v_3(4^{3^j}-1)=j+1$ by cubing. Conditional averages of the
indicator on every finite quotient are therefore constant. This
proves the asserted zero-one law.

## 4. A quantitative test on the critical density

For $s\ge1$ there are absolute positive constants $c,C$ with
$$
 \begin{aligned}
 \sup_{j\ge1} U(V_j\le e^{-s})&
 \le U(D\le e^{-s/8})+C e^{-cs},\\
 U(D\le e^{-s})&
 \le \liminf_{j\to\infty} U(V_j\le e^{-s/4})+C e^{-cs}.           \tag{5}
 \end{aligned}
$$
In particular $\sup_j\mathbb E_U V_j^{-t}<\infty$ for some $t>0$
if and only if $\mathbb E_U D^{-t'}<\infty$ for some $t'>0$.
Even a uniform bound along **one unbounded subsequence** suffices.
If $D>0$ almost surely on units, the $V_j$ are uniformly bounded
away from zero in probability there. If $D=0$ almost surely they
converge to zero in probability. No convergence of $V_j$ to a
multiple of $D$ is claimed.

*Proof.* Write $b=s$ and define
$$
 R_j^b=(j+1)^{-1/2}\sum_{j,x} e^{-\theta W_j}
                h(b+W_j)^2 1_{\tau_b>j}.
$$
Then $(M_j^b)^2\le V_jR_j^b$ and $\mathbb E_m R_j^b\ll(1+b)^2$.
For the second assertion stop the square martingale for $b+W_i$
at $\tau_b\wedge j$. Its stopped second moment is
$b^2+\operatorname{Var}_{\mathbb P}(W_1)\mathbb E_{\mathbb P}(\tau_b\wedge j)$,
and the expected time is $O((1+b)\sqrt{j+1})$ by survival. Use
$h(v)\le v+a-1$ on survival.

Discard $R_j^b>e^{s/2}$ at cost $O((1+s)^2e^{-s/2})$.
When $V_j\le e^{-s}$ on the remaining set, $M_j^b\le e^{-s/4}$.
By conditional Fatou,
$\mathbb E_m[M^b\mid\mathcal F_j]\le M_j^b$.
Thus the part with $M^b>e^{-s/8}$ costs at most $e^{-s/8}$.
Replacing $M^b$ by $D$ costs at most (3). All exceptional
probabilities under $m$ cost at most $3/2$ times as much under $U$.

For the other direction put $\delta=e^{-s/2}$. Off (3), the
part of $V_j$ with $b+W_j\ge\delta\sqrt{j+1}$ is at most
$M_j^b/\delta$. The part on surviving words with smaller endpoint
has integral at most
$$
 C(1+b)(\delta+1/\sqrt{j+1}).
$$
Indeed, impose survival for the first half, then hit an interval of
length $\delta\sqrt{j+1}$ in the second half. If $D\le e^{-s}$,
then $M_j^b\le 2e^{-s}$ eventually almost surely. Markov at
$e^{-s/4}/2$ for the small endpoints proves the second line of
(5), enlarging the constant for bounded $s$. For the vanishing
assertion one can also fix $b$ and $\delta$, let $j\to\infty$,
then $\delta\downarrow0$ and $b\to\infty$. The negative moment
statements follow by Markov in one direction and tail integration
in the other.

## 5. What follows for minimum costs

Put $C_j(x)=\min_{j,x} S_j$ with infinity on nonunits. The
first-crossing estimate of [Part IV §9](../split-paper/manuscript.md)
gives $m(C_l\le d_l-z)\ll(1+z)e^{-\theta z}$ for $z\ge0$.
For every $N\ge2j$, $j\ge1$ and $z\ge0$,
$$
 m(C_N\le d_N+z\mid\mathcal F_j)
 \le C e^{\theta z}\sum_{j,x}(1+(W_j)_+)e^{-\theta W_j}.          \tag{6}
$$
For each prefix the remaining input is full Haar given its cell.
Its suffix budget is $d_{N-j}+z+\beta\ln((N+1)/(N-j+1))-W_j$.
Use the crossing estimate when the allowance is negative and
probability one otherwise. The logarithm is at most $\ln2$.
Sum over the prefixes. This counts all candidate prefixes,
regardless of their dependence.

Off the crossing event of (3) the sum in (6) is at most $C M_j^b$,
by $h(v)\gg1+v$ on $v\ge0$. With $b=s$, this gives two conclusions.
First, just as in the first half of (5),
$$
 U(V_j\le e^{-s})
 \le U(C_N>d_N+s/(8\theta))+C e^{-cs}
                 \qquad(N\ge2j,\ s\ge1).                         \tag{7}
$$
Indeed when $V_j\le e^{-s}$ and $R_j^b\le e^{s/2}$ and there was
no crossing **through $j$**, (6) is $O(e^{-s/8})$. These conditions
are $\mathcal F_j$-measurable, so no conditioning on future digits
enters the argument. In particular the matching exponential upper
tail would give the negative moments in (5).

Second, if $D=0$ almost surely, then at every fixed $z$ the
probability of $C_N\le d_N+z$ tends to zero. Use $j=\lfloor N/2\rfloor$
in (6), cap the bound at one, use $M_j^b\to0$ for fixed $b$, and
finally send $b$ to infinity. Thus **any** positive limsup of
coverage at a fixed allowance implies absolute continuity in §3.
This statement concerns all word multiplicities, whereas
[the critical limit for minima](boundary.md) concerns one cheapest
word per cell. The two limits are different objects.

## 6. The direction still needed

For a high-cost parent, (6) is a first-moment upper bound on the
fraction of its lifts that can be cheap. To obtain coverage in the
opposite direction one needs to control how often the events in
that union coincide. Uniform integrability of (2) only controls
the projected walk before an endpoint constraint. A bridge ending
near the barrier is a much smaller event. Neither uniform
integrability nor the reverse comparison follows here.

A concrete next test is to compare the endpoint-restricted projected
mass with (2) on the first half of a bridge, then measure the loss
inside each parent using the actual suffix multiplicities in
[occupation §2](occupation.md). Do not use absolute continuity of a
fixed limiting measure to bound its conditional law on shrinking
endpoint events.
