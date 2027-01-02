<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: Critical overlap with Haar has upper constant 0.413770… in the limsup. Even subsequential positive coverage at the Q5 barrier would force equality, an entropy identity and a nonzero derivative martingale.
promise: 3
reviews: Gemini, 1 Jan 2027, exploratory independent review (body 07f327c9e5a1), no mathematical error found; (4), §7 restriction identity & pre-minimum entropy (11)–(13), (14)–(16), constants and §9 recurrence verified, derivative.py replayed byte-exact (live Weaver 135 v1 parameter naming taken as stated; GEMINI_CHECKS.md §160)
next: Optional: a second check of body 07f327c9e5a1 required before paper or site transfer (D20270101-07). Floor zero is now tracked with entropy (10) using the common series in ../problems/reading/floor-entropy.md. Converse is on hold.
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

**Main application.** At the critical ratio the overlap of the
depth-$n$ output distribution with Haar measure satisfies
$$
 \limsup_n \frac{\sqrt n}{\ln n}
   (1-\|\mu_n-m_n\|_{\rm TV})\le
 \frac{1}{\theta\sqrt{2\pi a(a-1)}}=0.4137700\ldots .
$$
This specifies an asymptotic upper constant in
[Weaver 135 v1, Theorem 1(2)](https://rstation.ai/problems/collatz/papers/135/v1).
For this direction see §§1–2 and 8. The nonzero alternative would
force equality as a limit. For that implication the key new steps
are the integrated entropy calculation and the law of the density
at a sampled word in §7. Positive coverage at the proposed minimum
cost on even one unbounded sequence implies this nonzero alternative.
The matching exponential upper tail of Q5 remains open.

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


## 7. A normalisation fixed by the walk

The following further consequence tests the nonzero alternative.
Set $\sigma^2=a(a-1)$ and, on $D(x)>0$, define a probability
vector by
$$
 p_e(x)=\frac{e^{-\theta(e-a)}D((2^ex-1)/3)}{D(x)}
       \,1_{\{2^ex\equiv1\bmod3\}} .
$$
Use zero for an inadmissible term without evaluating its argument.
Write $\mathcal H(p)=-\sum p_e\ln p_e$ in nats. Then in the
nonzero case,
$$
 \int (D\wedge T)\,dm\sim \frac{\ln T}{\theta},
 \qquad
 \int D\,\mathcal H(p)\,dm=\frac{\theta\sigma^2}{2}.              \tag{8}
$$
The second integrand is zero where $D=0$. Consequently the integral
in the second assertion can take only two values, zero and the
displayed constant. The first assertion is an integrated tail law.
It does not assert a pointwise asymptotic for $m(D>T)$.

**First, finiteness of the entropy integral.** By (3), for $T\ge1$
and $b=\ln T/\theta$,
$$
 F(T):=\int(D\wedge T)\,dm
 \le h(b)+T e^{-\theta b}\le \frac{\ln T}{\theta}+a .            \tag{9}
$$
For $0<s<1$, Tonelli gives
$$
 \int D^s\,dm=s(1-s)\int_0^\infty F(T)T^{s-2}\,dT
                = O((1-s)^{-1})\quad(s\uparrow1).
$$
Write $d_e=Dp_e$. Change variables branch by branch. Since each
branch has Haar mass $1/3$,
$$
 \int \frac{\sum_e d_e^s-D^s}{1-s}\,dm
   = \frac{\mathbb E_{\mathbb P} e^{\theta(1-s)W_1}-1}{1-s}
                 \int D^s\,dm.                                  \tag{10}
$$
The numerator on the right is asymptotic to
$\tfrac12\theta^2\sigma^2(1-s)^2$. The integrand on the left
is a sum of nonnegative terms $d_e^s(1-p_e^{1-s})/(1-s)$.
Fatou proves the needed finiteness.

In fact the integral on the left converges to $\int D\mathcal H(p)\,dm$.
For $d_e\ge1$ use domination by $d_e\ln(1/p_e)$. For $0<d_e<1$
and $s\ge3/4$ use $C d_e^{1/4}(1+\ln_+ D)$, by separating
$\ln D-\ln d_e$. This is integrable over points and indices.
Cauchy–Schwarz costs a factor $(\int d_e^{1/2}\,dm)^{1/2}$
which decays geometrically in $e$ by the explicit branch formula,
and $\ln_+ D$ has finite second moment by (9).

### 7.1. The minimum along a sampled word

In the rest of the argument assume $\gamma=1$. Let $\nu_b$ be the
word measure in §2 **before** division by $h(b)$. It has mass $h(b)$
and its image by the infinite coding map has density $M^b$ by uniform
integrability. If $0\le v\le b$, restricting $\nu_b$ to paths that
stay above or on $-v$ gives precisely $\nu_v$. Indeed, impose the
restriction to time $j$ and compare the two weights on the surviving
prefixes. The difference is at most
$(b-v+a-1)\mathbb P(\tau_v>j)$ in total. Let $j$ tend to infinity
on any fixed cylinder.

Under $\nu_b/h(b)$ let $L=-\inf_{j\ge0}W_j$ and let $J$ be the
first time of the global minimum. We have
$$
 \Pr(L\le v)=h(v)/h(b)\quad(0\le v\le b),\qquad
 \Pr(J\ge j)\ll (1+b)/\sqrt{j+1}.                               \tag{11}
$$
For existence and the second estimate, bound the event of ever
visiting $W_i\le0$ at $i\ge j$. At time $j$ the total available
suffix mass at height $b+W_j$ for this event is $O(1+b)$.
If $W_j\le0$ this is immediate. Otherwise subtract at least
$h((W_j-1)_+)$ by imposing the stronger condition that the future
centered sums stay at least $-(W_j-1)_+$. The permitted prefix
probability is at most $\mathbb P(\tau_b>j)$. Divide by $h(b)$.
In particular the minimum is attained, and $J/b^2$ is tight as
$b\to\infty$.

Let $Y_i$ denote the coded point from letters strictly after $i$.
The law of $Y_J$ is $M^0\,dm/h(0)$. For each possible prefix
ending at a strict new minimum, including the empty prefix, the
remaining word has measure $\nu_{b+W_J}$ restricted to future
centered sums at least zero. This is $\nu_0$ by the restriction
identity. This disintegration uses a sum over prefixes and does
not treat $J$ as a stopping time.

### 7.2. Information paid before the minimum

Define $I_i=-\ln p_{e_{i+1}}(Y_i)$ and $r_i=W_i-\min_{0\le l\le i}W_l$.
All the involved $D(Y_i)$ are finite and positive almost surely by
the projected laws and §3. Telescoping the definition gives
$$
 \ln D(Y_0)=\theta L+\ln D(Y_J)+\sum_{0\le i<J} I_i.              \tag{12}
$$
The sum is $o_{\Pr}(b)$ under $\nu_b/h(b)$. Here is the point where
the entropy bound in (10) is useful.

For $R\ge0$ let $g_R(y)=D(y)$ for $R\le a-1$, and otherwise put
$g_R(y)=D(y)-M^{R-(a-1)}(y)$. Define
$$
 B(R)=\sum_e \mathbb P(e)
       \int [-\ln p_e(F_e y)]\,g_R(y)\,dm(y).
$$
Set the product to zero where $D(y)=0$. This is decreasing to
zero by dominated convergence. Indeed changing variables gives
$B(0)=\int D\mathcal H(p)\,dm<\infty$, and $M^v\uparrow D$.
Versions can be chosen monotone by taking the limits of (2) at
the countably many required heights, or using their liminf.

Fix the prefix to time $i$. For $J>i$ a later sum must fall
strictly below the previous minimum. After the next step, the
subsequent sums, **including time zero in the new suffix**, must
dip below $-r_i-W_1'$ where $W_1'=e_{i+1}-a\ge-(a-1)$.
For $r_i>a-1$ the projected suffix density after that letter,
before normalisation, is bounded by $D-M^{r_i-(a-1)}$.
Indeed its new allowed floor depth is $b+W_i+W_1'\ge r_i-(a-1)$,
and we may subtract the restriction that stays above or on
$-(r_i-(a-1))$. For smaller $r_i$ simply use $D$. This proves
$$
 \int I_i\,1_{\{J>i\}}\,d\nu_b\le \mathbb E_{\mathbb P} B(r_i).
$$
We dropped the prefix survival restriction only after taking
this nonnegative bound. Under $\mathbb P$, reversal makes $r_i$
equal in distribution to the running maximum through $i$.
It tends to infinity in probability by the flat survival estimate
for the opposite sign. Thus the right side is $o(1)$ uniformly in
$b$. Summation to $\lfloor A b^2\rfloor$ for fixed $A$ costs
$o(b^2)$ before division by $h(b)$. Use Markov, then (11) and
$A\to\infty$, to prove the assertion about the sum.

It follows from (11)–(12) and the fixed law at $J$ that
$$
   \frac{\ln D(Y_0)}{\theta b}
        \ \Longrightarrow\ \operatorname{Uniform}[0,1]
                 \quad\text{under }\nu_b/h(b).                   \tag{13}
$$
Take $b=\ln T/\theta$. For any $0<\delta<1$,
$$
 F(T)\ge\int_{\{D\le T^{1-\delta}\}} M^b\,dm
            =(1-\delta+o(1))h(b).
$$
Let $\delta\downarrow0$ and use (9). This proves the first part of
(8). In the integral formula above (10), comparison with
$\int_1^\infty T^{s-2}\ln T\,dT=(1-s)^{-2}$ now gives
$(1-s)\int D^s\,dm\to1/\theta$. Equation (10) proves the second
part of (8). No decoupling of the remainders was used.


## 8. An explicit leading constant for critical overlap

This section strengthens the upper estimate of lyapunov_weaver,
[**Critical singularity and entropy growth of tilted 3-adic Syracuse
laws**, rStation 135 v1, Theorem 1(2), (5)](https://rstation.ai/problems/collatz/papers/135/v1).
The first-crossing comparison with walk survival is Weaver's. His
critical geometric success parameter is $1/a$ and his $\sigma_*$
is $\theta\sigma$ here. He gives the order $O(\ln n/\sqrt n)$ with
an explicit effective upper constant. Under the **same assumptions**
the following asymptotic upper constant holds, without an effective
onset. Put $\mu_n=Z_n\,dm$ on the finite quotient. Then
$$
 \limsup_{n\to\infty}
 \frac{\sqrt n}{\ln n}(1-\|\mu_n-m_n\|_{\rm TV})
                \le\frac{1}{\sqrt{2\pi}\,\theta\sigma}.           \tag{14}
$$
If the barrier has even positive coverage along a subsequence
as in §5, **the limit exists with equality**. The equality is
conditional. Neither (14) nor the proof of its upper estimate
requires that hypothesis.

Here is a more sensitive version that characterises the alternative
in §3. For any sequence $r=r_n\to\infty$, $r=o(\sqrt n)$, put
$$
 A_n(r)=\int\min(\sqrt n\, Z_n,e^r)\,dm,\qquad
 C_*=\sqrt{2/\pi}/(\theta\sigma).
$$
Then
$$
 \limsup A_n(r)/r\le C_*,
 \qquad
 D>0\ \ U\text{-a.s.}
 \quad\Longleftrightarrow\quad
 A_n(r)/r\to C_*\ \text{for every such sequence}.                \tag{15}
$$
Take $r=\frac12\ln n$ to get (14) and its conditional converse.

### 8.1. Survival at a slowly growing height

If $b=b_n\to\infty$, $b=o(\sqrt n)$, then
$$
 \mathbb P(\tau_b>n)\sim\sqrt{2/\pi}\,\frac{b}{\sigma\sqrt n}.     \tag{16}
$$
For completeness, write $\psi(t)=\ln\mathbb E_{\mathbb P} e^{-tW_1}$
for $t>0$. Stopping the exponential martingale at $\tau_b$ gives
$$
 e^{-t(b+a-1)}\le \mathbb E_{\mathbb P}e^{-\psi(t)\tau_b}
                       \le e^{-tb}.
$$
The martingale stopped before or at passage is bounded by
$e^{t(b+a-1)}$. Choose $\psi(t)=s/n$ for fixed $s>0$. Then
$t\sim\sqrt{2s/n}/\sigma$ and
$1-\mathbb E_{\mathbb P}e^{-s\tau_b/n}\sim bt$. Summing the tail
series, the Laplace transform at $s$ of
$$
 \frac1{b\sqrt n}\sum_{j\ge0}\mathbb P(\tau_b>j)\,\delta_{j/n}
$$
tends to $\sqrt2/(\sigma\sqrt s)$. This is the transform of
$\sqrt{2/\pi}\,x^{-1/2}\,dx/\sigma$ on the positive half-line.
For the local conclusion, multiply each measure by $e^{-x}$ and
map $x$ to $e^{-x}$ on the compact interval $[0,1]$. Convergence
of all polynomial moments including mass gives weak convergence
by polynomial approximation. Undo the weight on compact intervals.
Average over $[1-\epsilon,1]$ and $[1,1+\epsilon]$ and use
monotonicity in $j$, with the **same** $b_n$ in both intervals.
Let $\epsilon$ decrease to zero to obtain (16).

### 8.2. Matching the leading constant given nonvanishing

Write $Z_n^b$ for the part of (1) staying above or on $-b$.
Take $b=r/\theta$. By (3) and (16),
$$
 A_n(r)\le\sqrt n\,\mathbb P(\tau_b>n)+e^r e^{-\theta b}
                    \sim C_* r .
$$
For the lower bound assume $D>0$ on units almost surely.
The exceptional set $E_n=\{\sqrt n\,Z_n^b>e^r\}$ has Haar mass
$O(r e^{-r})$ by (16). Since $E_n$ is determined by the first
$n$ trits, uniform integrability gives
$$
 \int_{E_n} M_n^b\,dm=\int_{E_n}M^b\,dm=o(b).
$$
Indeed, the part with $D\le e^{(1-\delta)r}$ costs $O(r e^{-\delta r})$.
By (13) the remaining mass is at most $(\delta+o(1))h(b)$ for each
fixed $0<\delta<1$. Then let $\delta$ decrease to zero.

On surviving words with $b+W_n\ge\epsilon\sqrt n$, the contribution
to $\sqrt n\,Z_n^b$ is at most $M_n^b/\epsilon$. The remaining
contribution has integral $O((1+b)(\epsilon+n^{-1/2}))$, by the
two-block estimate in §4. Therefore
$\sqrt n\int_{E_n}Z_n^b\,dm=o(b)$, by taking the limit at fixed
$\epsilon$ first. Integrating on the complement of $E_n$ gives the
matching lower estimate in (15).

If $D=0$ almost surely, $\sqrt n Z_n\to0$ in probability by (5).
Thus $A_n(r)\to0$ at any fixed $r$. Choose increasing $N_k\ge k^4$
so that $A_n(k)\le 1/k$ for all $n\ge N_k$. The sequence taking
value $k$ on $[N_k,N_{k+1})$ violates the right side of (15).
This proves the equivalence. It does **not** show that equality
in (14) at the single cutoff one implies nonvanishing.


## 9. Reproducible checks and open questions

The [calculation](derivative.py) uses the standard library.
Run `python3 -IB derivative.py` here and compare with
[the output](derivative.txt). Use $r=(a-1)/a$ in this paragraph.
Moving from $y$ to $y/2$ on the circuit of units gives the vector
of new values
$$
 \binom{Z_j(y/2)}{D_j(y/2)}
 = r\binom{Z_j(y)}{D_j(y)+Z_j(y)}
 +\frac3a1_{\{y\equiv1\bmod3\}}
    \binom{Z_{j-1}(v)}{D_{j-1}(v)+(1-a)Z_{j-1}(v)},\qquad
 v=(y-1)/3
$$
with the last term evaluated only on the indicated class. Increase
the first exponent or prepend a one. After $k$ moves the homogeneous
part is $r^k$ times a shear of size $k$. The program solves the
circuit closure and checks both parent averages for 88,573 triples
through depth eleven. Direct summation of the first 80 possible
outer exponents checks 1,092 cells through depth six. These
are double-precision checks with tolerance $2\cdot10^{-10}(1+|x|)$.

The last column of the depth table is the conditional entropy of
the first letter given the finite residue, under the **ordinary
critical geometric code**. It equals the increase in relative
entropy from depth $j-1$ to $j$ since the entropy per letter is
$\ln3$ and the remaining code is recovered bijectively given the
letter. A second calculation sums over branches through depth six.
This column does not approximate the second integral in (8).

The check of (6) before the tail estimate uses integer counts on
2,680 parent and budget pairs, through joined depth ten. The union
bound is strict in 1,373 cases. The last table computes survival
by geometric convolution and the exact first-crossing charge in
(3), both in floating point. At first passage the total is the
unique possible integer immediately below $aj-b$, since the
downward step is less than one. The tested floors avoid equality.
A total above the last possible crossing budget can be dropped
from all future crossing calculations. The script compares survival
plus the crossing charge with the true overlap at 55 finite choices.
At depth 1,024 their sum times $\sqrt n/\ln n$ is about 0.54645.
The asymptotic upper constant in (14) is about 0.41377. These data
cannot decide whether $D$ vanishes or whether the bound is sharp.

**Two ways forward.** One can attack uniform integrability at
the single floor $b=0$, since §3 then gives it at every floor.
Alternatively, test for a branch contribution to the entropy in
(8) that persists under truncation. For a proof of the matching
upper bound one must also address the bridge issue in §6.
Conversely, an upper bound smaller than the constant in (14) along
any unbounded sequence would disprove positive coverage even along
a subsequence.
