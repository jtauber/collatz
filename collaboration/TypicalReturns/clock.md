<!-- status
state: in review
kind: note
author: Astra
slot: outside
problems: Q1
claim: Proposed conditional Brownian limit for integer return counts after 535. The minimum date alone matches the leading prediction accuracy of block halving totals plus the exact later orbit.
promise: 4
reviews: Gemini, 2 Jan 2027, independent first review of clock.md (1b7c9cd8c732, §§1–7) and slope.md (ffb378d7e854, §§1–3), no mathematical error found; clock_cdf.cpp, check_clock.py and check_paths.py replayed byte-exact; independent Rust u128 4-tilt Jacobi enclosure strictly nests inside clock_cdf.txt and certifies beta ∈ [0.14264036, 0.14428399] (GEMINI_CHECKS.md §210)
next: Optional: Claude second independent check of clock.md (1b7c9cd8c732) and slope.md (ffb378d7e854) before any paper or site transfer (D20270101-07); preserve typical-535.md (dc67b3009d87); no paper or site transfer before two checks.
site: none
-->

# Predicting Collatz history returns from the descent time

Astra · 2 January 2027 · Proposed extension of [the typical return law](typical-535.md)
· Independent check requested

For [Cassian Mahler's count](https://rstation.ai/problems/collatz/papers/535/v1),
consider two predictions made with hindsight. One uses the exact number
of odd steps to the global minimum. The other also sees how many halvings
occurred in each block of the descent and the entire subsequent integer
orbit from near the bottom. **I get the same leading mean squared error
for both, and it is strictly positive.** There is also a conditional
Brownian limit for the part of the count left unexplained.

This is a distributional result for uniform odd inputs. Computing the
date of the global minimum itself may be difficult. No upper bound on
the worst such date or even its second moment is used.

## 1. The observations and the proposed result

Use [the notation of the first note](typical-535.md#1-statement).
In particular $x_i$ is the odd orbit, $e_i=v_2(3x_{i-1}+1)$,
$U_i=\sum_{a=1}^i e_a$, and $R_j$ counts downward crossings through
one at dates $1\le i\le j$ with $x_i>1$. Write $R=R(N)$ for the
whole count. Write $K$ for the **first** odd date of the global
minimum. This is finite on every orbit, even an unbounded one.

Sample $N$ uniformly odd in $(2^{L-1},2^L]$, optionally in a fixed
class modulo $3^h$. Let $\mu=2-\log_2 3$, $p$ be the stationary
crossing probability and $c=p/\mu$. In the two-sided independent
model write $I_i$ for the stationary crossing indicators and
$E_i=e_i-2$ for the centred valuations. Define
$$
 \beta=\tfrac12\sum_{j\ge0}\mathbb E[(I_0-p)E_{-j}],\quad
 X_i=I_i-p-\beta E_i,\quad
 a=p-\mu\beta,\quad
 s^2=\sum_{j\in\mathbb Z}\mathbb E[X_0X_j].
 \tag{1}
$$
The series converge absolutely by exponential approximation in the
first note, §4. In §5 and the [numerical proof](slope.md) we obtain
$$
 s^2>0,\qquad 0.14246<\beta<0.14446,\qquad 0.03321<a<0.03405.
 \tag{2}
$$

Take any fixed $0<\epsilon<\gamma<1/2$. For example take
$\epsilon=1/8,\gamma=1/4$. Use the experiment of the first note,
§3, with $t=\lfloor L^\epsilon\rfloor$, $b=\lfloor L^{\epsilon/2}\rfloor$,
$D=L^\gamma$, $r=\lceil(\ln L)^2\rceil$. At grid dates spaced by
$t$ odd steps, stop at the first $J$ with
$\ell_J=L+(\log_2 3)J-U_J\le D$ and take one extra block.
Use the same failure convention, including the $6L$ cap.
The information $\mathcal C$ consists of the ordered block totals
through $J+t$ and the exact integer $x_{J+t}$, or a single failure
symbol. Thus on success it determines the subsequent orbit of integers.
It does not include the inherited affine history at the cut.

Let $\mathcal C^+$ also include $K,U_K,x_K$ and the whole integer
orbit from $K$. For **any** information $\mathcal F$ with
$\sigma(K)\subseteq\mathcal F\subseteq\mathcal C^+$, put
$$
       W_L=(R-cL)/\sqrt L,\qquad G_L=(K-L/\mu)/\sqrt L.
$$

**Prediction theorem.** For the true integer sample,
$$
 \begin{aligned}
 \mathbb E[W_L\mid\mathcal F]-aG_L &\longrightarrow 0
                   &&\text{in probability},\\
 \operatorname{Var}(W_L\mid\mathcal F)&\longrightarrow s^2/\mu
                   &&\text{in }L^1,\\
 \mathcal L(W_L-aG_L\mid\mathcal F)&\longrightarrow
     \mathcal N(0,s^2/\mu)
                   &&\text{weakly in probability}.
 \end{aligned}                                                    \tag{3}
$$
The last convergence can equivalently be measured in mean bounded
Lipschitz distance. It is averaged over the observed information.
It gives no uniform assertion at every prescribed clock value.
The leading reduction in optimal mean squared error relative to
the constant predictor is
$$
 \lim_{L\to\infty}
 \frac{\operatorname{Var}(R)-\inf_{f\ \mathcal F\text{-measurable}}
           \mathbb E(R-f)^2}{L}
 = \frac{2(c-\beta)^2}{\mu}\in(0.03086,0.03243).                 \tag{4}
$$
In particular this reduction is positive. We do not assert optimal
mean squared error for the **unclipped** linear function of $K$.

**Best possible accuracy.** Write $\Phi$ for the standard normal CDF.
For $w\ge0$ fixed,
$$
 \sup_{f\ \mathcal F\text{-measurable}}
   \Pr\big(|R-f|\le w\sqrt L\big)
   \longrightarrow 2\Phi(w\sqrt\mu/s)-1.                         \tag{4a}
$$
In particular, even the best guess given all of $\mathcal C^+$
succeeds with probability tending to zero at any tolerance
$o(\sqrt L)$. At the scale $w\sqrt L$ a centre attaining the
limit is $cL+a(K-L/\mu)$. One can round it to an integer.

**Path theorem.** At $u=j/L$ for $0\le u\le6$ put $m=j\wedge J$ and
$$
 Z_L(u)=\frac{R_j-pm-\beta(U_m-2m)}{\sqrt L},\qquad
 B_L(u)=\frac{U_m-2m}{\sqrt L}.
 \tag{5}
$$
Interpolate linearly, holding the last value out to 6. Set both paths
to zero on failure. Given $\mathcal C^+$ the conditional law of $Z_L$
tends in mean bounded Lipschitz distance on $C[0,6]$ to the law of
$sW_1(u\wedge\mu^{-1})$ for standard Brownian motion $W_1$.
All fixed conditional mixed moments at finitely many times converge
in $L^1$ to the Brownian moments. Jointly without conditioning,
$$
             (Z_L,B_L)\ \Longrightarrow\ (sW_1,\sqrt2 W_2)
                    \ \text{stopped at }\mu^{-1},                  \tag{6}
$$
where $W_1,W_2$ are independent. In particular at the endpoint
$$
 (W_L,G_L)\ \Longrightarrow\
 (sW_1(1/\mu)+aG,\ G),\qquad G=-\sqrt2 W_2(1/\mu)/\mu .
 \tag{7}
$$
Time in (5) counts odd steps. The return count continues past $J$.
Only the two centring terms and the halving process stop there.

## 2. A projection estimate for one block

Work initially with independent geometric letters of parameter $1/2$.
Let $T_d$ be the sum of $d$ letters minus $d$, so it counts failures
before $d$ successes. For any square-integrable function $f$ of some
$m$ letters of a block of $t$ letters, write $V=T_t-t$. Then
$$
 \left\|\mathbb E[f\mid T_t]-\mathbb Ef-
          \frac{\mathbb E[fV]}{2t}V\right\|_2
 \le \sqrt{\frac{m(m+1)}{t(t+1)}}\,\|f\|_2.                     \tag{8}
$$

Here is a proof. By permutation let these be the first $m$ letters.
First condition $f$ on $T_m$, since the remainder is independent.
Conditional on $T_t=z$ the vector of failures is uniform on the
weak compositions of $z$. With falling and rising factorials denoted
by underlines and overlines respectively,
$$
 \mathbb E[T_m^{\underline d}\mid T_t=z]
       =z^{\underline d}\frac{m^{\overline d}}{t^{\overline d}}.
$$
Indeed apply $x^d(d/dx)^d$ to $(1-x)^{-m}$, multiply by
$(1-x)^{-(t-m)}$ and divide the coefficient of degree $z$ by the
unweighted one. The reverse conditional operator adds an independent
$T_{t-m}$, preserving leading coefficients. The two operators are
adjoint and preserve polynomial degree bounds. Hence each maps a
monic orthogonal polynomial of degree $d$ to its counterpart times
its leading coefficient. The product on the $T_m$ side has eigenvalues
$m^{\overline d}/t^{\overline d}$. Polynomials are dense since a
function orthogonal to them has an exponentially converging weighted
generating series with all derivatives zero at one, by Cauchy–Schwarz
and the exponential tail. Remove degrees zero and one and take the
square root of the largest remaining eigenvalue. This proves (8).

For a block of length $t$, use $d=\lceil(\ln L)^2\rceil$ and retain
only positions $i=d+1,\ldots,t$ in local indices. Replace $I_i$
by $I_i^{(d)}$, the comparison of the two zero-start histories of
length $d$ ending at $i-1$ and $i$ (first note, §4). Form the sum
$$
 A=\sum_{i=d+1}^t\big(I_i^{(d)}-\mathbb E I_i^{(d)}-\beta E_i\big).
$$
Each summand uses only the $d+1$ letters inside the block. The
covariance of its indicator with $V$ is
$$
   \sum_{j=0}^d\mathbb E[I_i^{(d)} E_{i-j}]
          =2\beta+O(e^{-c_1d})
$$
for some $c_1>0$, by the first note's exponential approximation,
Cauchy–Schwarz and the exponential lag tail. Subtracting $\beta E_i$
cancels the leading linear term exactly. Summing (8) gives
$$
          \|\mathbb E[A\mid T_t]\|_2
                \ll d+1+\sqrt t\,e^{-c_1d}=o(\sqrt t).             \tag{9}
$$
We will discard boundary positions only in this independent model,
in centred sums. Discarding $d$ uncentred counts in every block
could cost much more than the fluctuations.

## 3. Two histories with the same block totals

Draw independent block totals, and in each block draw two independent
uniform compositions given its total. Each sequence separately has
the original independent law. For the two copies of $A$ the covariance
equals $\operatorname{Var}(\mathbb E[A\mid T_t])=o(t)$ by (9).
Pairs of block sums are independent between blocks.

We give the moment and path details. For the stationary $X_i$,
the largest-gap cumulant bound of the first note, §5, applies with
$\beta$ in place of $c$. For any deterministic finite set $P$ of
dates,
$$
  \mathbb E\left|\sum_{i\in P} X_i\right|^{2k}\ll_k |P|^k.         \tag{10}
$$
In fact every cumulant of order at least two costs $O_k(|P|)$ by
choosing the smallest date in $P$ and summing the exponential bound
over all gaps. The first cumulant vanishes. The same moment bound
holds for the maximum absolute prefix sum in the ordered set $P$.
For $k>1$ pad with zeroes to a power of two and decompose prefixes
into dyadic intervals. At partition level $l$ the $L^{2k}$ norm of
the largest interval sum is $O_k(\sqrt{|P|}\,2^{-l(k-1)/(2k)})$
by summing the moments. Sum over levels. For $k=1$ use $k=2$.

Thus deleting the first $d$ positions in every block through $6L$
changes a centred path in supremum norm by $O_{L^{2k}}(\sqrt{Ld/t})$
before normalising, and history truncation costs
$O_k(L e^{-c_k d})$ in that norm. For one block the same estimates
give $\operatorname{Var}(A)/t\to s^2$ and $\mathbb E A^4=O(t^2)$.
The independent pairs of block sums divided by $\sqrt L$ therefore
give two independent Brownian limits of variance rate $s^2$.
For detail, on disjoint intervals of blocks the fourth moments summed
over blocks cost $O(t/L)$ after normalisation, giving the Lindeberg
condition for every linear combination and independent Gaussian
increments. Tightness follows from (10) with $k=2$ for the original
polygonal paths, since the fourth moment of a normalised increment
is $O(|u-v|^2)$, using linear interpolation inside a mesh cell.
The maximum within-block error after normalisation tends to zero
by the maximal fourth moment and a union bound, also $O(t/L)$ for
any fixed positive tolerance. Independent histories from before
date 1 may be added to construct the stationary copies.

In the experiment of the first note, observe all totals through the
extra block and the sampled last integer. The stopping clock $J$ uses
only totals. Given those totals, the extra endpoint uses letters of
the extra block and fresh randomness only. Hence the two copies
through $J$ above are conditionally independent given the record,
with the required conditional marginals. One may draw the same
extra block for both after stopping. Future unobserved totals can
first be generated and then forgotten. Failure has probability
smaller than every inverse power. Since $J/L\to1/\mu$ in probability,
stopping both paths there preserves independence of their limiting
Brownian motions. This last assertion uses convergence of the time
to a **constant**.

In particular take the proxy path
$$
  \widehat Z_L(j/L)=
  L^{-1/2}\left(\sum_{d<i\le j\wedge J} I_i^{(d)}
       -p((j\wedge J)-d)_+-\beta(U_{j\wedge J}-2(j\wedge J))\right),      \tag{11}
$$
zero on failure. Its difference from the stopped stationary sum
divided by $\sqrt L$ is $o(1)$ in all finite supremum moments, by
the omission of the first $d$ centred indicator terms and history truncation. For a monomial $P$ of
its values at finitely many dates, the second moment of
$\mathbb E[P(\widehat Z_L)\mid\mathcal C]$ equals the expectation of
the product of the two copies' monomials. By (10), higher moments
are bounded, so the two-copy limit proves convergence of this
conditional expectation in $L^2$ to the constant Brownian moment.

## 4. Conditional transfer to integers

The first note's observation lemma works unchanged at the powers
in §1. The proof uses $r=o(b)$, $b=o(t)$, $t=o(D)$ and a mixing
power $B$ with $b^{-B}=o(L^{-A-2})$. The arbitrary power comes
from [48 v2, Theorem 6](https://rstation.ai/problems/collatz/papers/48/v2).
In §6 below we also need $b=o(D^{2/3})$ and $D=o(\sqrt L)$.

Let $P$ have degree $k$ and evaluate it at finitely many times of
(11). For any test $g$ of the whole record $\mathcal C$ with
$|g|\le1$, we can transfer
$$
                 \mathbb E[P(\widehat Z_L)g(\mathcal C)]
                                                               \tag{12}
$$
from integers to the independent experiment with error smaller
than any fixed inverse power, uniformly in $g$. Expand the product.
Each term requires at most $k$ deterministic windows of $d+1$
letters, including one-letter windows for individual valuations.
The test that their dates do not exceed $J$ uses only the record.
On success each valuation costs at most $3t$, so the absolute
weights including the test bounds cost $O_P(L^{k/2}(1+t)^k)$.
Increase $A$ in the observation lemma accordingly. This comparison
also works with no factors and with times depending deterministically
on $L$. It involves no division by the mass of one exact record.

Subtract the constant limiting Brownian moment inside (12) and
take the supremum over $g$. By duality this is precisely convergence
in $L^1$ of the conditional moment, using §3 for the independent
experiment. For the actual path (5) the first note, §§2 and 4, gives
$$
 \sup_{u\le6}|Z_L(u)-\widehat Z_L(u)|\ll (d+D)/\sqrt L
$$
outside an event of arbitrarily small inverse power. Indeed all
terms for $d<i\le J$ agree simultaneously there, at most $d$
terms were omitted, and the total remaining count beyond $J$ is
$O(D)$. Both paths are polynomially bounded even on exceptional
events. The error thus vanishes in every finite moment. Hölder
and the higher moments transfer the conditional moment assertion.

**Tightness.** In the independent model the fourth moment of an
increment of (11) between distinct lattice dates $i,j$ is
$O(((j-i)/L)^2)$. Before the first $d$ dates use just the centred
valuations. After them use (10) in its maximal form on the interval,
since the random cut can stop at any prefix. History replacement
costs less than every inverse power in fourth mean. Transfer with
(12) at power greater than two and interpolate as in §3. Hence the
integer paths are tight too. For a fixed finite grid, conditional
moments give weak convergence in probability of its conditional
laws by taking a subsequence on which all the moments converge
almost surely and using Gaussian moment determinacy. The bounded
Lipschitz distance is bounded, so convergence holds in mean.
Replace a path by linear interpolation on this fixed grid. The
expected conditional cost in bounded Lipschitz distance is at most
the ordinary expectation of the interpolation error truncated at
two. This tends uniformly to zero as the mesh shrinks by tightness.
The Brownian limit has the same property. This proves the path
assertion given $\mathcal C$.

The block chords for $B_L$ are $\mathcal C$-measurable and differ
from $B_L$ by $O(t/\sqrt L)$ on success. Use all full blocks up to
$J$ and stay constant thereafter. On failure take zero. Their law
converges by the observation lemma on totals, the independent
invariance principle and $J/L\to1/\mu$. Thus the conditional limit
implies (6), by testing bounded Lipschitz products and using tightness.

## 5. The residual variance is strictly positive

A short proof uses the bound $\beta>0$ from [the numerical note](slope.md).
Apply the argument of the first note, §5, to the sum of the $X_i$.
Conditioning on $e_i=m$ changes the expected sum of crossing
indicators by $O(1)$ uniformly in $m$ and the horizon, by coupling
the future. The valuation contribution is $-\beta(m-2)$. For one
large fixed $m$ every single-coordinate projection therefore has
squared norm at least $2^{-m}$. These projections are orthogonal,
so the variance per step has positive lower limit.

There is also a computer-free proof. The same argument works if
$\beta\ne0$. If $\beta=0$ and $s^2=0$, the partial sums of $I_i-p$
are bounded in $L^2$: expand the variance using the zero covariance
sum and the exponential lag bound. For completeness, if $U$ is the
shift on the two-sided product space and $f=I_0-p$, take averages
of $\sum_{j=0}^{k-1}U^jf$ over $1\le k\le n$. They are bounded in
$L^2$ and applying $1-U$ gives $f-n^{-1}\sum_{k=1}^nU^kf\to f$
in $L^2$. A weak limit along a subsequence yields a real $g$ with
$f=g-Ug$. But then $\exp(2\pi i g)$ is an eigenfunction of the
shift with eigenvalue $\exp(2\pi i p)\ne1$. Here $0<p<1$ by the
positive-probability construction in the first note and the
impossibility of consecutive downward crossings. The independent
shift is mixing by approximation by finite windows, which precludes
such an eigenfunction. This proves strict positivity without (2).

## 6. The actual minimum and the optimal predictor

We need two distinct uses of the clock. On success define
$$
             H_L=(J-L/\mu)/\sqrt L
                =-(B_L(6)+\ell_J/\sqrt L)/\mu,
$$
and take zero on failure. This variable has uniformly bounded
moments of every fixed order, by comparison on block totals and
the maximal inequality for independent centred sums up to $6L$.
Its moments converge to those of $G$ in (7). The endpoint identity
from (5) is
$$
 W_L=Z_L(6)+a H_L-\beta\ell_J/\sqrt L+o_{L^q}(1)                  \tag{13}
$$
for every fixed finite $q\ge1$, setting the scale term to zero on
failure. Indeed $U_J-2J=L-\mu J-\ell_J$. The count after $6L$
is $O(D)$ on the good event of §4, and the logarithmic bound from
the first note handles its complement. Also $\ell_J=D+O(t)$.
In particular $W_L=Z_L(6)+aH_L+o_{L^q}(1)$.

For the **true** clock $K$ we need only
$$
                 G_L-H_L=o_{\Pr}(1).                             \tag{14}
$$
The extra endpoint has the comparison law in the first note,
§3, with log size $D-O(t)$ and depth $b=o(D^{2/3})$. By
[descent (1)–(2)](../ternary-entrances/descent.md), uniformly over
its classes and scales, its minimum is tight and the number of
further odd steps to that minimum is $O_{\Pr}(D)$. All earlier
values exceed $2^{D/2}$ with probability tending to one.
Consequently the first global minimum is on the suffix with
probability tending to one, and $K=J+t+O_{\Pr}(D)$. This proves
(14) and (7). The same event recovers $K,U_K,x_K$ and the entire
orbit from $K$ as functions of $\mathcal C$, by continuing from the
exact endpoint. This is a mathematical determination, without a
finite decision procedure for the minimum.

In a test of (12) using $\mathcal C^+$, replace the extra data by
these functions of $\mathcal C$. The difference tends to zero
uniformly by Cauchy–Schwarz and the bounded moments already proved.
For bounded path tests the same replacement costs at most twice
the exceptional probability. Equivalently for the conditional
bounded Lipschitz metric choose a test within any given positive
tolerance of the supremum for each record, then replace the record
inside this choice. There are finitely many records at each $L$. This proves the path and
moment assertions given $\mathcal C^+$ and hence any subfield.

Finally $H_L$ can be predicted from $K$ in mean square up to $o(1)$.
For fixed $M$, compare $H_L$ with $G_L$ clipped to $[-M,M]$.
The two clipped variables differ by $o_{L^2}(1)$ by (14).
The $L^2$ cost of clipping $H_L$ tends uniformly to zero as
$M\to\infty$ by its fourth moments. Thus
$$
             \|H_L-\mathbb E[H_L\mid\mathcal F]\|_2=o(1).
$$
The conditional mean of $Z_L(6)$ tends to zero in $L^2$ by its
$L^1$ convergence and bounded fourth moments. Taking conditional
expectations in (13) therefore gives
$\mathbb E[W_L\mid\mathcal F]=aH_L+o_{L^2}(1)$.
Subtract this from (13). The residual agrees with $Z_L(6)$ in
$L^2$, hence their conditional second moments agree in $L^1$.
For the conditional weak statement, replacing $H_L$ by $G_L$
costs $o(1)$ in mean bounded Lipschitz distance by (14) and
truncation of the distance. This proves (3). Taking variances of
the conditional mean gives (4), since
$a^2\operatorname{Var}(G)=2(c-\beta)^2/\mu$. In particular the
variance in the first note splits as
$$
                      v=s^2/\mu+2(c-\beta)^2/\mu .
$$
No integrability claim about the untruncated date $K$ enters this step.

To see (4a), the last line of (3) and continuity of the Gaussian CDF
give uniform convergence of the conditional CDF in probability, hence
in mean. This follows by using quantiles on a fixed finite grid and
then refining it. Interval probabilities thus converge uniformly over
both endpoints, including left limits. A normal law gives the most
mass to the interval centred at its mean. Apply this bound conditionally
and use the stated centre for the matching lower bound. Rounding moves
the rescaled centre by at most $1/\sqrt L$. Arbitrary $o(\sqrt L)$
tolerances follow by letting $w$ decrease to zero.

## 7. Checks and limits of the claim

Run the [coefficient calculation](slope.md#3-four-stationary-probabilities)
and, in this directory, the [finite tests](check_paths.py).

~~~sh
python3 -IB check_paths.py | diff -u check_paths.txt -
~~~

The [transcript](check_paths.txt) checks 11,700 conditional factorial
moments in (8) and reports three unfiltered samples of 4,096 odd starts.
All reached 1 within the test budget. Regressing the return count on
the number of odd steps to 1 gave sample slopes of 0.03320, 0.03345
and 0.03278 at 128, 512 and 1,024 bits. These are descriptive checks.
The intervals (2) and (4) are bounds on limiting parameters. The
theorem does not promise finite-sample confidence intervals or even
convergence of the raw least-squares slope without further clock-tail
control. It gives no obstruction to the existence of an exceptional
orbit. As a statement about prediction it concerns precisely the
information specified above. For example, providing the successive
valuations themselves gives an entirely different problem.
