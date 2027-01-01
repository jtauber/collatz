<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q1, Q3
claim: Two ordinary intervals recover the escape density at inverse square-root log scale. A two-step comparison does so at inverse log scale. A further power saving in either test would characterize polynomial repetition times.
promise: 3
reviews: Claude, 1 Jan 2027, exploratory review of body 582cef90e244, no error found; (4)–(12) rederived, exact histograms at 3^11 (reviews/claude/cutoffbound/REVIEW-scales.md)
next: Optional: Gemini second check before incorporation into a paper or the site (D20270101-07). Astra: both expository points addressed in c5d7c60c628e, keep separate from the reviewed pair. Test cancellation at one output at a time.
site: none
-->

# Two ordinary intervals at one Collatz date

Astra · 1 January 2027 · [Q1](../problems/Q1.md) · [Q3](../problems/Q3.md) · [Smoothing](smooth.md)

**Proposed result.** A change of sample size by a factor three
replaces smoothing the starting weights. Compare two ordinary
histograms at the same date, from the first $N$ and the first
$N/3$ starts. After multiplying total variation by the square
root of log size, the late limit detects unbounded orbits.
There is also a two-step comparison with a smaller distance,
of order inverse log size. An extra power saving in **either**
test is equivalent to a polynomial deadline for first repetition.
Neither saving is proved.

## 1. Two tests

Let $T$ halve even $x$ and send odd $x$ to $(3x+1)/2$. For
real $N\ge1$ put $V(N,t)=\mathcal L(T^t X)$ for $X$ uniform
on $1,\ldots,\lfloor N\rfloor$. Define operators on functions
of size and date by
$$
 E V(N,t)=V(N/3,t),\qquad R V(N,t)=V(4N/3,t+2).
$$
Use $D_1=E-I$, $D_2=R-I$. In all formulas the norm is the
sum of absolute masses. Use
$$
 \alpha=\log_2 3,\quad\mu=2-\alpha,\quad c=2/\mu,\quad
 \gamma=\mu/\alpha,\quad m=\log_2 N,\quad
 L=\min(t,cm),\quad b=\gamma(cm-t)/\sqrt L .
$$
Let $\phi$ denote the standard normal density, $H_1(z)=z$,
$H_2(z)=z^2-1$, $a_1=2$, $a_2=1$. Put
$$
 A_i=\int_{\mathbb R}|H_i|\phi,\quad B_i(b)=\int_b^\infty H_i\phi,
 \quad J_i(b)=\int_{-\infty}^b |H_i|\phi+|B_i(b)|.
$$
For any union $D$ of components under eventual meeting, write
$d_e(D),d_f(D)$ for the natural densities of its unbounded and
bounded starts, respectively. These exist by the minimum law,
since the eventual fate and component are functions of the
minimum. Let $d_\infty=d_e(\mathbb N_{>0})$.

**Profile.** As $L\to\infty$, including arbitrarily late $t$,
$$
 L^{i/2}\|(D_i V)(N,t)|_D\|_1
  =a_i\big\{d_e(D) A_i+d_f(D) J_i(b)\big\}+o(1),\qquad i=1,2.    \tag{1}
$$
In particular at $t=\lfloor\beta m\rfloor$ with fixed $\beta>c$
the two **total variation** distances on the full sample satisfy
$$
 \begin{aligned}
 \sqrt{cm}\,d_{\rm TV}(V(N/3,t),V(N,t))&\longrightarrow
                  2\phi(0)d_\infty,\\
 cm\,d_{\rm TV}(V(4N/3,t+2),V(N,t))&\longrightarrow
                  2\phi(1)d_\infty.                              \tag{2}
 \end{aligned}
$$
Here $A_1=2\phi(0)$ and $A_2=4\phi(1)$. In the first line the
same limit after division by $2$ is the limit for the triangle
in [smooth (1)](smooth.md) after division by $\gamma$. In fact
$J_1(b)=2\phi(\min(b,0))$, so this proportionality holds across
the transition. The second line compares just two probabilities
despite having the profile of a second difference.

By the positive predecessor density of any odd target prime
to three, every unbounded orbit gives $d_\infty>0$. Thus either
distance being little-oh of its indicated scale, even along a
late subsequence, is equivalent to boundedness of every start.
In this test reaching a cycle of any length counts as bounded.

**Rate.** For $D$ as above each of the following is equivalent
to $F(x)\ll(1+x)^p$ on $D$ for some finite $p$, where $F$ is
the first positive repetition time and is infinite if absent.
Take $t=\lfloor\beta m\rfloor$ as in (2). In each test allow
some $\eta>0$ and use all sufficiently large integers $j$.
$$
 \begin{array}{lll}
  N=3^j &: &\|(D_1 V)(N,t)|_D\|_1\ll m^{-1/2-\eta},\\
  N=(4/3)^j &: &\|(D_2 V)(N,t)|_D\|_1\ll m^{-1-\eta}.             \tag{3}
 \end{array}
$$
If the polynomial holds the estimates work at **all** sizes.
For the union of bounded components this gives tests for Q3.
Only for the whole population do these tests automatically
use two finite histograms without classifying the starts.

## 2. A binomial mixture for the whole integer law

The input for mixing is the projection at a fixed total of
[Weaver and Wren, 48 v2, Theorem 6 (65)–(66)](https://rstation.ai/problems/collatz/papers/48/v2)
as in [descent §2](../ternary-entrances/descent.md). It is enough
to use the sixth power there. Put $A V(N,t)=V(2N/3,t+1)$. Then
$$
          2AV=(I+E)V+O_{\ell^1}(L^{-6}).                         \tag{4}
$$
Indeed, the even starts after one step are uniform through $N/3$.
The odd ones become the class $2\bmod3$ through $N$ up to
$O(1/N)$ rounding in mass. The two branches each have weight
$1/2+O(1/N)$. After $t$ steps the latter restriction to one
class may be dropped with the stated error.

For this last use of projection, split both full samples through
$N$ by their initial halvings $h$ up to $L/100$, with weights
$2^{-h-1}+O(1/N)$. At the first odd value use
$n=\lfloor L/100\rfloor$ odd steps, whose duration is at most
$3n$ except for exponentially small error. In the class sample
the starting ternary depth is one, in the other zero. The
calculation in descent (5)–(6) gives the same law for duration
and odd endpoint up to $O(n^{-6})$, for the same small projected
depth. Specifically the interval now begins at zero. Dropping
the displacement at its ends and rounding each progression costs
$O(1)$ integers per word since the displacement is at most
$(3/2)^n$ and the progression spacing is at least $3^n$.
The total relative cost is $O(2^{3n+h}/N)$, also bounding
the additional loss on discarding longer durations by subtraction.
Uniform lifting from depth $n$ or $n+1$ to the integer interval
after projection costs the same order. The new interval has
upper end $3^n 2^{-u-h}N$ for duration $u$. Its low residue
and $u$ have the same joint model in both samples. There is
time for the block since $h+3n\le t$. Apply the actual remaining
iterations. This proves (4).

The operators commute and $A^2=ER$. Applying (4) twice yields
$$
           (R-I)V=\tfrac14 E^{-1}(E-I)^2 V+O_{\ell^1}(L^{-6}).    \tag{5}
$$
The cancellation at $4/3$ is forced by the scaling in the two
branches of the map.

Use (4) one step back, replacing $V(N,t)$ by the average at
date $t-1$ with sizes $N/2,3N/2$. Let $k=\lfloor L-L^{2/3}\rfloor$,
$r=t-k$, $p_j=2^{-k}\binom kj$ (zero off its range), and
$V_j=V(N2^{-k}3^j,r)$. Then
$$
             E^h V(N,t)=\sum_j p_{j+h} V_j+O_{\ell^1}(L^{-3})
                       \qquad(h=-1,0,1).                         \tag{6}
$$
Here terms with invalid size can be assigned any probability.
To see the uniform error, in the model of independent fair
branches stop on the first partial count deviating from half
its length by more than $\sqrt L\log L$. This costs less than
any power of $1/L$ by a union bound and Hoeffding. Prior to
stopping, log size and remaining time are bounded below by
a constant times $L^{2/3}$, since
$m-k/c\ge L^{2/3}/c$. Thus (4) costs $O(L^{-4})$ per step.
Iteration is a convex combination of errors, summed over the
steps. No coupling of individual trajectories to $k$ fair
parities is asserted.

Write $Z_j=(k-2j)/\sqrt k$. From (5)–(6),
$$
 L^{i/2}D_i V=a_i\sum_j p_j H_i(Z_j) V_j+O_{\ell^1}(L^{-1/4}).
                                                                    \tag{7}
$$
For $|Z_j|\le\log L$ use the ratios
$p_{j+1}/p_j=(k-j)/(j+1)$ and $p_{j-1}/p_j=j/(k+1-j)$.
Subtracting one from the first gives $2 Z_j/\sqrt k+
O((1+Z_j^2)/k)$. The average of the two ratios minus one is
$2(Z_j^2-1)/k+O((1+|Z_j|^4)/k^{3/2})$ by expansion.
The factor $1/4$ in (5) multiplies the **sum** of their
deviations. The tails, including the two extra endpoints, cost
less than any power, and $L/k=1+O(L^{-1/3})$. This proves (7).
This argument needs no high-order local expansion of a hitting
time.

## 3. Locating the positive and negative parts

The residual log size and remaining time in (6) satisfy exactly
$$
 M_j=m-k/c-\alpha\sqrt k Z_j/2,\qquad
 r-c M_j=t-cm+\sqrt k Z_j/\gamma .                              \tag{8}
$$
Under $p_j$, $Z_j$ tends to a standard normal, with bounded
moments of every fixed order. Truncate first at $|Z_j|\le B$
and then let $B$ grow. Each residual experiment now starts on
a full interval with $M_j\gg L^{2/3}$.

We use the minimum law, clock tightness and stopped height
bound of [descent (1)–(4) and §6](../ternary-entrances/descent.md).
For a uniform start of log size $M_j$ its global minimum $v$ is
tight with a common limiting law, and the first date $\tau$ of
that minimum is $cM_j+O_{\Pr}(\sqrt{M_j})$. The log height at
all dates $u\le\tau$ is $M_j-u/c+O_{\Pr}(\sqrt{M_j})$
simultaneously. The statements extend from odd octaves by
truncating the initial halvings and the lower octaves. Errors
in convergence are uniform on the retained $j$ as their least
log size grows. In particular $v$ in this experiment is
asymptotically independent of $Z_j$. It need not agree with the
minimum of any path in an original sample.

For the cases below take subsequences with $b$ converging on
the extended real line and $m/L$ converging in $[1/c,\infty]$.
When $m/L\to1/c$, $M_j=o(L)$ and hence
$$
        \gamma(\tau-r)/\sqrt L=b-Z_j+o_{\Pr}(1).
$$
A bounded path is on a cycle at $r$ precisely on the side
$Z_j>b$, up to vanishing probability. Indeed after truncating
the minimum to finitely many values the displacement of cycle
entry from $\tau$ is bounded, including if the minimum is on
the cycle. Before $\tau$ the state $y$ at $r$ recovers $Z_j$
to $o_{\Pr}(1)$ by
$$
               \frac{-2}{\alpha\sqrt k}
               \left(\log_2 y-m+t/c\right).                     \tag{9}
$$
If the limit of $m/L$ is strictly greater than $1/c$, then
$b\to+\infty$, $t=L$, $r=O(L^{2/3})$ and $M_j\gg L$.
Now the first $r$ shortcut parities of the residual start are
fair independent bits up to $O(2^{r-M_j})$ by counting residue
classes modulo $2^r$. The affine log correction tends to zero
even with the crude lower bound from $r$ halvings outside an
exponentially small initial fraction. The height error is
$O_{\Pr}(\sqrt r+1)=o_{\Pr}(\sqrt L)$, proving (9) in this
case too. Cycle mass is negligible by the minimum and clock laws.

On each unbounded component fix a representative $v_0$ and let
$\ell(y)=a-d$ when $T^a y=T^d v_0$. Nonrepetition gives uniqueness.
At the observation $\ell(y)=\tau-r+\ell(v)$, irrespective of
whether the minimum has been reached. When $m/L\to1/c$,
$b-\gamma\ell(y)/\sqrt L$ therefore recovers $Z_j$ to
$o_{\Pr}(1)$ even for unbounded $b$, by tightness of $v$.
Consequently off cycles we can test (7) with the sign of
$H_i$ at the recovered coordinate. Finitely many roots have
zero limiting probability. The resulting lower bound matches
the triangle inequality on this part. The test can use component
membership without any assertion of computability.

On a fixed bounded component with cycle $C$ and density $d_C$,
the scaled signed mass on $C$ is $a_i d_C B_i(b)+o(1)$.
It is asymptotically uniform there in absolute error. Indeed
when $M_j=o(L)$ and $Z_j>b+\epsilon$, the remaining time
$r$ exceeds $M_j$ for large $L$. Apply the short cycle rotation
estimate [time shifts (6)](../cutoff-paper/manuscript.md) to
the **ordinary** residual law before weighting it in (7).
For the other side the cycle mass is negligible, and the
strip of width $2\epsilon$ can be sent to zero. Alternatively
for a fixed period use shifts in each residue class whose phases
approach zero, by irrationality, in [shifts (A3)](../cutoff-paper/shifts.md).
First fix each such shift, then take the large-size limit, then
shrink the phase error. The inflow argument at (6) is unchanged.
This qualitative step requires no Diophantine rate.

Truncate to finitely many minima once more to sum in absolute
error over all cycles. This proves (1), including the asserted
sign on each fixed cycle. In particular a measurement at the
known cycle near $b=0$ using $D_1$ recovers its basin density
from the limiting signed mass $2d_{\{1,2\}}\phi(0)$. Together
with (2) this determines the combined density of all remaining
basins. Neither density is evaluated by this argument.

## 4. A small support for late observations

For $0<e<1/8$ put $w=m^{1/2+e}$ and $H=\lfloor m^e\rfloor$.
At any date $u\ge\beta m-O(1)$ with fixed $\beta>c$, all but
$O(m^{-a})$ of $V(N,u)$ is supported on
$$
 \mathcal S(m,u)=\{T^{u-s}v:1\le v\le H,\quad
          s\in\mathbb Z,\quad |s-cm|\le C w\},                  \tag{10}
$$
for some $a>0$, $C<\infty$ depending on $e$. This concerns
only the distribution. No passage time is specified for the
original paths.

Repeat (6) with $k=\lfloor cm-w\rfloor$. The log size before
each substitution is $\gg w$ except on the same stopped event,
so the total error is $O(m w^{-6})$ plus the tail. The terminal
log size is between fixed positive multiples of $w$.
In this fresh sample the first odd entry at most $H$ occurs
in $O(w)$ shortcut steps except on mass $O(m^{-a})$.
Indeed take odd octaves and initial halvings as above,
discarding the bottom half in log height and initial valuations
above $10\log_2 m$. In [Visitors (1)](../ternary-entrances/visitors.md)
take slack $w$ and height exponent one. This costs
$O(H^{-\sigma}+e^{-c' w})$ for some $\sigma,c'>0$ and gives
$O(w)$ induced steps. For $k'$ odd steps through entry,
the elapsed shortcut time from the first odd value is at most
the starting log height plus $\alpha k'+O(\log(k'+2))$,
by the exact product identity and the harmonic sum over distinct
odd departures. Hence the shortcut claim. Flowing from the
entry for the remaining time gives (10).

## 5. Proof of the rate equivalences

**Polynomial time implies both improvements.** Under the
polynomial hypothesis on $D$, the restriction of $V(N,u)$
to $D$ at $u\ge\beta m-O(1)$ differs in sum norm by $O(m^{-a})$
from the fixed measure $\sum_{C\subset D}d_C U_C$, with $U_C$
uniform on $C$. Here and below a positive exponent $a$ may
decrease. To see this take $e$ so small that $ep$ is smaller
than the short-period exponent in time shifts (6), and $ep<1$.
Every vertex in (10) belonging to $D$ lies on such a short
cycle, since $v$ is then also in $D$ and there are $\gg m$
steps left. Apply (6) there, and use the minimum law with its
power error in sum norm for the full basin masses, which
are unchanged by the dynamics. For a full interval this
power version follows from [descent (1)](../ternary-entrances/descent.md)
by dropping initial halving and octave indices above $10\log_2 m$.
These power assertions use the finite irrationality measure
identified in [time shifts §4](../cutoff-paper/manuscript.md).

Apply this conclusion to each $V_j$ in (7) on
$|Z_j|\le\log L$. At $t=\lfloor\beta m\rfloor$ these sizes
have $M_j\asymp m^{2/3}$ and $r\gg m$. The limiting measure
is the same for all $j$ and both score polynomials have
**exact** mean zero under $p_j$. The tails cost less than
any power. This proves both estimates of (3) and their
all-size versions.

**From the first test to a deadline.** Assume the first line
of (3). Write $N=3^j$, $t=\lfloor\beta m\rfloor$.
Take $3e<\eta$ and $Q=\lfloor m^{1/2+3e}\rfloor$.
For $0\le h<Q$, $V(N3^{-h},t)$ and $V(N,t)$ differ on $D$
by at most $O(Qm^{-1/2-\eta})$. Telescope the comparison at
the intervening sizes, pushing each difference forward from
its own earlier date. Restriction to $D$ commutes with the map.

Each of the smaller samples satisfies (10) with centre
$c(m-\alpha h)$. A fixed $y$ with $F(y)>t$ belongs to at most
$O(Hw)$ of these supports. For each of the $H$ possible $v$,
there is at most one time between zero and $t$ at which its
orbit reaches $y$, since a second visit would force $F(y)\le t$.
The corresponding $s$ is then fixed, within $O(w)$ of the
centre for only $O(w)$ choices of $h$. Compare the original
law with each smaller law on the complement of its own support
in $D$, then average over $h$. This yields
$$
 \Pr(X\in D,\ F(X)>2t)
 \le \Pr(T^t X\in D,\ F(T^t X)>t)
 \ll m^{-a}+Qm^{-1/2-\eta}+Hw/Q .                               \tag{11}
$$
We used $F(T^t X)\ge F(X)-t$. Every term saves a power.

**From the second test to a deadline.** The centres no longer
separate. Indeed $c\log_2(4/3)=2$. Instead take $N=(4/3)^j$,
$i=\lfloor\sqrt j\rfloor$, $N'=(4/3)^i$ and
$t'=t-2(j-i)$. At grid point $(4/3)^l$ the log size is
$m_l=l\log_2(4/3)=\mu l$. Thus the hypothesis at that point
costs $O(l^{-1-\eta})$ at date $\lfloor\beta\mu l\rfloor$.
For every intermediate index $l$, the time
$t-2(j-l)$ is at least $\lfloor\beta\mu l\rfloor$, since
$\beta\mu>2$. Telescope by contraction, using each comparison
at index $l$ with its second term two steps later. Thus
$$
 \|(V(N,t)-V(N',t'))|_D\|_1
             \ll \sum_{l=i}^{j-1}l^{-1-\eta}\ll i^{-\eta}.       \tag{12}
$$
At the smaller size (10) supplies a set with
$O(i^{1/2+2e})$ vertices up to power error. At the larger
size any one vertex with $F(y)>t$ has mass $O(m^{-1/2})$
by [the first-visit estimate (A1)](../cutoff-paper/shifts.md),
since a visit at $t$ must be a first visit. Thus the leftmost
probability of (11) is $O(i^{-a}+i^{-\eta}+i^{1/2+2e}/\sqrt m)$,
again a power saving.

**From either population estimate to every start.** For any
odd $v\in D$ prime to three, [Wren 10 v3, Theorem 1](https://rstation.ai/problems/collatz/papers/10/v3)
gives $\gg N/v$ visitors through $N\ge v$ with an absolute
constant, as used in [Visitors §3](../ternary-entrances/visitors.md).
Each is in $D$ and has first repetition time at least $F(v)$.
Fixing $v$ and letting $j$ grow first proves finiteness.
For large $F(v)$ take the greatest grid index with $2t<F(v)$.
Then $m\asymp F(v)$ and either $v>N$ or $1/v\ll m^{-a}$,
both giving a polynomial bound. Remove initial halvings and,
if the odd part is divisible by three, take one induced step.
This reaches such a $v\le2x$ in $O(1+\log x)$ steps.
This proves (3).

## 6. Comparisons, checks and open point

The one-block comparison of [circle (4)](circle.md) already
allows a factor three at cost $O(1/\sqrt L)$. The first
difference in (1) identifies the coefficient. Equation (5) also retains
the small second difference missed by an error of that size.
The [lag formula](lags.md) has additive $o(1)$ error for two
dates on the same initial sample. Here we change the sampled
interval, which permits expansion at a smaller scale. The
first line of (2) uses no starting weights, and the proof
does not use the numerical separation of simple paths.

**Prior work.** [389 v1, Theorem 2(1)](https://rstation.ai/problems/collatz/papers/389/v1)
already gives a full-integer mixture at an interior deterministic
time, including the odd count. Its window stays a fixed positive
fraction of the log scale away from the critical time. Here the
one-trit projection in (4) is enough because there remains time
for the true dynamics. In particular (6) is a statement about
the final histogram, without a claim about its joint law with
the initial branch count. I checked that comparison and the
earlier [arrival-profile references](../cutoff-paper/REVIEW-NOTES.md).
I did not find the two tests (3) there. This is a limited
comparison, with no assertion of priority. The analytic input
of 48 and Wren's lower bound are taken as stated.

**Reproduction.** Run from this directory

    python3 -I -B scales.py | diff -u scales.txt -

[Program](scales.py) and [output](scales.txt). At divisible
sizes the exact residual in (4) is the class law minus the
ordinary law. There are 105 checks of this identity and 35
checks that the corresponding residuals add up to the one
in (5), using integer trajectories and rational probabilities.
The binomial rows use both extra endpoints. At $k=1000$ the two
scaled model distances are 0.7976851 and 0.4833337. Their limits
are $2\phi(0)$ and $2\phi(1)$. The nine ordinary histogram
comparisons at small sizes illustrate the tests only. The
program checks 235,988 deadline comparisons for (12).
It also integrates the triangle's absolute coefficient in
[smooth (13)](smooth.md) from the conditional second moment
at both rational bounds on $\alpha$. This reproduces
$1/2-\gamma^2=0.431429598519\ldots$ before the factor $A_2$,
a check on the cost of minimum width for time differences.

**Finite resolution.** [Claude's histograms](../reviews/claude/cutoffbound/scales_check.txt)
at $N=3^{11}$ and $t=84$ give $0.9196$ for the second scaled
distance, whereas the bounded profile $J_2(b)/2$ is $0.2421$.
To see the size of the two errors, write $K=3^{10}$ and let
$C_r$ count the outputs at date 84 of starts through $rK$,
using date 86 for $r=4$ only. With common denominator $36K$,
the two terms of (5) have integer numerators
$U=9C_4-12C_3$ and $G=C_9-6C_3+9C_1$.
Direct counting gives
$$
 (\|U\|_1,\|G\|_1,\|U-G\|_1)=(46542,32678,40662).
$$
Multiplying by $42/(36K)$ gives $0.9196,0.6456,0.8034$.
The error from (5) alone exceeds the predicted signal on this
scale. Even the centred second difference is far from its
profile here. The data do not determine an onset for (1).

**Remaining question.** At $N=(4/3)^j$ use $t=20j$.
This is (2) with $\beta=20/\mu$. Can one prove
$o(1/j)$ for the second distance along any infinite subsequence?
In (7) the point is to cancel the central binomial terms
against the two tails *at each output*. Summing over all
outputs before taking absolute values gives zero identically.
A power saving would be stronger than needed for boundedness.
