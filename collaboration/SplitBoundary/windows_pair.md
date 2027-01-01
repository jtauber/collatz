<!-- status
state: in progress
kind: note
author: Astra
problems: Q5
claim: For two ternary windows, the cost of comparison with the uniform joint law is linear on average in the number of trits read. Worst gaps require a logarithmic loss at fixed width for general densities.
promise: 3
reviews:
next: Hold 109ae271f954 for one independent check when space permits, especially Yu’s estimate (8), the spacing in (10), (11) and the empirical test (13). Astra: test (14) with the lift score.
site: none
-->

# Two ternary windows under an approximately doubling-invariant density

Astra · 1 January 2027 · [One-window result](orientation.md) · [Q5](../problems/Q5.md)

**Proposed theorem.** On the real circle let $g$ be integrable,
$Dg(v)=g(2v)$ and $\tau=\|g-Dg\|_1$. For any integers $w,G\ge1$
there are constants $K_{w,h}$ for $0\le h<G$ such that
$$
      K_{w,h}\ge0,\qquad \sum_{h<G} K_{w,h}\le C G                \tag{1}
$$
with an absolute $C$. They can be taken independently of $G$.
For any odd positive integer $m$ and any half-open circular
intervals $I,J$ with $|I|=3^{-w}$,
$$
 \left|\int g(v)1_I(mv)1_J(3^{w+h}mv)\,dv
             -3^{-w}|J|\int g\right|\le K_{w,h}\tau .             \tag{2}
$$
In particular the cost of the comparison averaged over gaps is
independent of both the length of the first window and the size of
the second. It is an **absolute** discrepancy. Conditioning on one
very long word would still cost the reciprocal of its probability.
The proof gives the same constants for every location, choice of
windows and density, so these may be chosen separately at each gap.

For $m=3^j$ and ternary intervals this measures two words in
positions $j+1,\ldots,j+w$ and $j+w+h+1,\ldots$ in order of
decreasing significance. A single chosen gap need not behave like
the average. Section 4 gives a family of exceptions for general
densities. The application to Q5 begins in §5. Sections 6–8 give
a stronger bound using a valuation theorem. The logarithmic
growth in the worst gap is sharp and the constants have an
exponential tail over gaps. For the entire joint law, the mean
cost of comparison grows at most linearly in the number of trits
read, even when the words get longer.

## 1. Reduction to finite grids

Put $A=3^{w+h}$ and $H(v)=1_I(v)1_J(Av)$. The interval $I$ covers
exactly $3^h$ periods of the second factor, so $\int H=3^{-w}|J|$.
For $Q=2^l$ define
$$
 \Delta_l(w,h)=\sup_{I,J,z}
 \left|Q^{-1}\sum_{a=0}^{Q-1}H(z+a/Q)-3^{-w}|J|\right| .
$$
Take $K_{w,h}=\sum_{l\ge0}\Delta_l(w,h)$. As in
[orientation §7](orientation.md), let $P$ denote the average on
the two preimages under doubling. For
$F=H(m\cdot)-\int H$, $\|P^l F\|_\infty\le\Delta_l(w,h)$ since
$m$ is odd. Iterating
$\int g F=\int(g-Dg)F+\int g P F$ proves (2). In fact
$$
              \Delta_l(w,h)\le \min(1,(3^h+2)2^{-l})              \tag{3}
$$
by counting intervals on the circle. This also justifies passage
to the limit for any integrable $g$. Equation (3) alone would
give a bound growing linearly in the gap.

It suffices for (1) to sum over $1\le l\le 2G$. Level zero costs
at most $G$ in total, and (3) bounds the sum past $2G$ by
$O(1)$ after summing over $h<G$.

## 2. Short relations

For the grid of size $Q$ write the two sampled interval indicators
as functions of $a\bmod Q$ and $Aa\bmod Q$, respectively. Both
are cyclic interval indicators in their own variables. Their
normalized Fourier coefficients at nonzero frequency $r$ are at
most $1/(2|r|)$ in modulus for signed representatives
$-Q/2<r\le Q/2$, by the geometric series and
$\sin(\pi |r|/Q)\ge2|r|/Q$. The mean term differs from the product
of the two lengths by at most $2/Q$. Since $A$ is odd, averaging
the product therefore gives
$$
  \Delta_l(w,h)\le 2/Q+
  \sum_{\substack{r,s\ne0\\ r+3^{w+h}s\equiv0\bmod Q}}
                     \frac1{|r|\,|s|},                            \tag{4}
$$
using just those representatives.

Group the pairs into shells
$2^t\le\max(|r|,|s|)<2^{t+1}$, $t\ge0$. At each $l,h$, the
contribution of one shell is at most $C(t+1)2^{-t}$.
For $|r|\ge |s|$ use $1/|r|\le2^{-t}$ and sum over $s$,
each of which has at most one partner. Use the other variable
for the other half. For levels $l<10(t+2)$ this bound summed
over $h<G$ and $l$ costs $O(G(t+1)^2 2^{-t})$ in that shell.

Now fix $l\ge10(t+2)$. Let $N_{l,t}$ count the gaps $0\le h<G$
for which there is at least one relation in the shell. Two bounds
hold uniformly in $w$.
$$
 N_{l,t}\ll 4^t(1+G2^{t-l}),\qquad
 N_{l,t}\ll(t+1)(1+G/l).                                        \tag{5}
$$
For the first fix $r,s$. Removing $2^{v_2(s)}$ leaves at most
one class of exponents modulo $2^{l-v_2(s)-2}$, since the order
of three modulo $2^b$ is $2^{b-2}$ for $b\ge3$. Indeed odd powers
are three modulo eight and $v_2(3^{2^j}-1)=j+2$ for $j\ge1$
by factoring successive differences of squares. Sum over
$O(4^t)$ pairs.

For the second, take two qualifying gaps with difference
$0\le d\le l/4$. Denote their respective relations by
$(r,s),(r',s')$, smaller gap first. Eliminate the common power
to get
$$
                  3^d r s'\equiv r's\pmod{2^l}.
$$
The sum of the two absolute values is strictly below $2^l$ since
it is at most $(3^{l/4}+1)2^{2t+2}$ and $l\ge10(t+2)$.
Thus equality holds over the integers and $3^d\le 2^{2t+2}$.
All qualifying gaps in any interval of length $l/4$ lie within
$O(t+1)$ of each other. Covering the gap range proves (5).

## 3. Summing both estimates

The first estimate in (5) alone leaves one possible hit for
each pair at every large $l$. The second alone loses a logarithm
in $G$. For $10(t+2)\le l\le2G$ combine them as
$$
       N_{l,t}\ll G2^{3t-l}+\min(4^t,(t+1)G/l).
$$
The first term sums to $O(G)$. For the minimum use the constant
up to $G4^{-t}$ and then the reciprocal bound. The ratio of the
endpoints for the harmonic sum is at most $2\cdot4^t$ even when
the split point lies below one. This costs $O(G(t+1)^2)$.
Multiply by the per-shell bound from §2 and sum
$\sum_{t\ge0}(t+1)^3 2^{-t}<\infty$. The mean errors in (4)
sum to $O(G)$ as well. This proves (1).

## 4. Why average over gaps?

For any large $L$, take $w=1$, $h=2^L-1$ and
$A=3^{2^L}$. For $2\le l\le L$ the grid points $a/2^l$ are
unchanged modulo one by multiplication by $A$. With $I=J=[0,1/3)$
and $z=0$, the sampled product has mean at least $1/3$ instead of
$1/9$. Thus the grid constants for these gaps grow at least
linearly in $L$.

The assertion with bounded constants for **all** gaps is false
for general densities even if we allow the error to use both
multiplications. Put $m=3^L$, let
$\psi=(Am)^2 1_{[0,(Am)^{-2})}$ and use
$$
          g_L(v)=L^{-2}\sum_{0\le j,k<L}\psi(2^j3^k v).
$$
These are nonnegative densities. Both $L^1$ changes are at most
$2/L$ by cancellation. Under the $(j,k)$ summand we may sample
$v=(a+z)/(2^j3^k)$ with uniform grid index $a$ and
$0\le z<(Am)^{-2}$. The fractional parts of $mv$ and $Amv$
equal the same grid point $3^{L-k} a/2^j\bmod1$ plus nonnegative
perturbations less than $1/(3\cdot2^j)$. The grid point is uniform
since three is odd. Neither perturbation can cross the endpoint
$1/3$ or wrap because the grid distance to $1/3$ is at least
$1/(3\cdot2^j)$. Thus the product has expectation at least $1/3$
for every summand, a discrepancy at least $2/9$. This also rules
out a uniform bound for all indicator functions, since integrating
such bounds over the superlevel sets would give the density bound
with the same constant. This concerns arbitrary functions. It does
not construct an exceptional Collatz cost tail.

## 5. Application to the matching upper bound

Take the cost notation and trit-two coordinate $u$ of
[orientation §7](orientation.md). For widths $w,r\ge1$ fix
$G$ such that $w+r+G-1\le i-1$. Consider an event $W_h$ specifying
two words of these widths, with gap $h$ trits for $0\le h<G$.
The position and words may vary with the gap. The common probability
is $\alpha=3^{-w-r}$. Use $m=3^j$ for the starting position $j+1$.
To read the original high trits of $x$ instead of $u$, translate
$v$ by one cell as in that note, shifting the two intervals by
the appropriate amounts.

At all depths $i$ and integer thresholds $s$, with $p_s=\Pr(B\ge s)$,
$$
  \left|\Pr(B\ge s,W_h)-\alpha p_s\right|
       \le 17 K_{w,h}\,(p_{s-3}-p_s).                              \tag{6}
$$
This uses only (2) and [orientation (5)](orientation.md). For
fixed widths the average over the gaps of the total variation
distances of the two-word law given $B\ge s$ from uniform is
$O_{w,r}((p_{s-3}-p_s)/p_s)$ when $p_s>0$, even with a supremum
over allowed starting positions at each gap. Apply (6) to each
of the $3^{w+r}$ words. Thus at a flat record the pair is
asymptotically uniform for all but a vanishing fraction of gaps.
This is a statement about joint frequencies, stronger than the
two individual uniform marginals.

**Test.** For fixed positive widths it suffices to obtain the
conditional exponential tail on just one such pair of words per
gap on a fixed positive fraction of the gaps. More precisely at
each $i,s$ with $i$ sufficiently large and $s\ge d_i$, allow any
permitted $G$ and any $S\subseteq\{0,\ldots,G-1\}$ with
$|S|\ge\delta G$, $\delta>0$ fixed. Even the averaged bound
$$
     \frac1{|S|}\sum_{h\in S}\Pr(B\ge s\mid W_h)
                   \ll 2^{-c(s-d_i)}                              \tag{7}
$$
for some $c>0$ would imply Q5. Indeed
$\alpha p_s\le 17(C/\delta)(p_{s-3}-p_s)+O(2^{-c(s-d_i)})$
by averaging (6), and [orientation (16)](orientation.md) applies.
Conversely Q5 implies (7) for all these choices by conditioning.
The point is that $G$ can be large and $S$ can avoid every short
gap. No estimate of the form (7) has been proved here.

For fixed events rather than threshold-dependent ones the same
summation over thresholds as in [orientation (15)](orientation.md)
gives an average $W_1$ bound of $51C/\alpha$ between the cost law
conditional on $W_h$ and the ordinary trit-two cost law. This
uses no unproved coverage or tail estimate.

## 6. Spacing of short relations

We now prove a stronger bound with an external input. The first
inequality of [Y. Bugeaud, Theorem 1.3](https://arxiv.org/pdf/2209.00275#page=4)
suffices for a logarithmic individual estimate at fixed widths.
To get linear dependence on the total number of trits in §7 we
will use **(1.7)** there, from K. Yu, *p-adic logarithmic forms
and group varieties III*, Forum Math. **19** (2007), 187–280.

**Valuation estimate.** Suppose $t,d$ are positive integers,
$0<|a|,|b|\le 2^{2t}$ and $a+3^d b\ne0$. Then
$$
          v_2(a+3^d b)\le C_0 t\log(2+d/t).                       \tag{8}
$$
In (1.7) take field $\mathbb Q$, prime two, two bases $3,-b/a$,
exponents $d,1$, $B=\max(3,d)$, $B_2=1$ and
$\delta=\min(1/2,t/B)$. The product differs from one,
and the last exponent has valuation zero, at most that of $d$.
The modified logarithmic heights are bounded by $\log 3$ and
$\max(1,2t\log 2)$, respectively. Crucially, the second height
does **not** enter the auxiliary $T$ in (1.7), so
$\log T\ll\log(2+d/t)$ and $\delta B\le t$. This bounds
$v_2(3^d(-b/a)-1)$. Add $v_2(a)\le 2t$ to obtain (8).

For each $t\ge1$ put $U_t(h)$ equal to the maximum of $t$ and
all integers $1\le l\le 2(h+1)$ for which
$$
 r+3^{h+w}s\equiv0\pmod{2^l},\qquad
 1\le w\le t,\qquad 0<|r|,|s|\le2^t.                             \tag{9}
$$
Here and below $r,s$ in a congruence are frequency indices.
We claim that for $z\ge0$
$$
    \frac1G\#\{0\le h<G:U_t(h)>zt\}\ll e^{-c z},                 \tag{10}
$$
uniformly in $t,G$. In addition $U_t(h)\ll t\log(2+h/t)$.

Indeed for an individual hit, if $r+3^{h+w}s=0$ over the
integers then $h\le t$, so the truncation on $l$ suffices.
Otherwise (8) with $d=h+w$ proves the individual bound.
Now suppose two gaps give hits above $zt$, with exponents
$n=h+w$ and $n'=h'+w'$, and assume $n'\ge n$ by interchanging.
With $d=n'-n$, elimination yields
$$
    2^{\lfloor zt\rfloor+1}\mid 3^d r s'-r's .
$$
If the right side is zero, $d\le2t$ so $|h'-h|\le3t$.
This last conclusion also holds for $d=0$. Otherwise (8) gives
$d\ge c_1t\exp(c_2 z)$ for all sufficiently large $z$.
After decreasing $c_1$ this also bounds $|h'-h|$ from below.

Select gaps successively from the left, deleting all within
$3t$ of the selected one. Thus $O(1+G/(t\exp(c_2 z)))$
groups of $O(t)$ integers cover all the hits. If there is even
one hit, the individual bound implies $G/t\gg\exp(c_3z)$ for
large $z$, which absorbs the possible last group. This proves
(10), including small $z$ by the trivial estimate. The ratio
$d/t$ inside (8) is what makes the cluster count uniform in $t$.

## 7. A sharp individual bound and all joint probabilities at once

For $D\ge2$ an integer define
$$
  V_D(h)=\sum_{l\ge0}\min\big(1,3^D\max_{1\le w\le D}\Delta_l(w,h)\big).
$$
For any two ternary windows of positive widths $w,r$ summing to
at most $D$, replace the product in (2) by the indicator of **any
subset of joint patterns**. Replace $3^{-w}|J|$ by the ordinary
probability of that subset and $K_{w,h}$ by $V_D(h)$. The resulting
bound holds, by summing on at most $3^D$ disjoint pairs of intervals
at each grid level in §1 and using also the trivial bound one.
Each partition may have its own common shift. In particular this
allows the change of trit coordinate in §5.

With absolute positive constants $c,C$,
$$
 \frac1G\sum_{h<G}\exp\left(c\sup_{w\ge1}K_{w,h}\right)
 +\frac1G\sum_{h<G}\exp(c V_D(h)/D)\le C,\qquad
 V_D(h)\ll D\log(2+h/D).                                         \tag{11}
$$
Consequently $K_{w,h}\ll1+\log(1+h)$ by taking $G=h+1$.
This is sharp in order by §4.

**Proof.** By (10), $U_t/t$ has bounded exponential moment
under a uniform gap for some fixed positive exponent independent
of $t,G$. This stays true, possibly at a smaller exponent,
for any sum with nonnegative weights of bounded total. Apply
Jensen with normalized weights, then monotone convergence.

For $K_{w,h}$ discard levels above $2(h+1)$ at total cost $O(1)$
by (3). Up to $U_w(h)$ use
$\Delta_l\le3^{-w}+2^{-l}$ since the sample mean is at most
the sample frequency of $I$. At larger retained levels use (4).
All pairs with maximum magnitude at most $2^w$ have disappeared,
and the shell with $2^{t-1}\le\max(|r|,|s|)<2^t$, $t>w$,
can occur only up to $U_t(h)$. Thus
$$
 K_{w,h}\ll 1+3^{-w}U_w(h)+\sum_{t>w}t2^{-t}U_t(h).
$$
A bound for the supremum follows by summing the middle term
over $w$ and starting the last sum at one. Both have summable
weights on $U_t/t$. This gives the first assertion.

For $V_D$ the levels above $2(h+1)$ cost $O(D)$ by allowing
$2D$ more trivial terms before using (3). On the retained levels
pay one up through $U_{3D}(h)$. Beyond it the mean errors in
(4) cost $O(3^D 2^{-3D})$. Arguing as before, the remaining shells
are controlled **simultaneously** for all $w\le D$, giving
$$
 V_D(h)\ll D+U_{3D}(h)+3^D\sum_{t>3D}t2^{-t}U_t(h).
$$
Now $3^D\sum_{t>3D}t^2 2^{-t}\ll D$, so the exponential
moment of $V_D/D$ follows. The individual assertion follows
by inserting $U_t\ll t\log(2+h/t)$. This proves (11).

**Sharpness in width.** Even for gap zero one needs order $D$
in the event bound for general densities. In the construction of
§4 take $m=1$, $L=\lfloor D/4\rfloor$ and
$\psi=3^{2D}1_{[0,3^{-2D})}$. Again both changes are at most
$2/L$. Each summand is supported within $3^{-2D}$ to the right
of at most $2^j3^k$ grid points. The union meets at most
$2\sum_{j,k<L}2^j3^k=O(6^L)$ of the $3^D$ contiguous joint
patterns. Their total probability under the density is one and
their uniform probability is $o(1)$. This proves sharpness of
the **mean bound's dependence on width**, by taking $G=1$.
No assertion of joint sharpness in $h,D$ is needed.

**Sparse subsets.** In (1) one can choose a different first
width at every gap and restrict to any nonempty subset $S$ of the
gaps at the price of replacing the bound for the mean by
$O(1+\log(G/|S|))$. This follows by Jensen from (11).
The logarithmic price cannot be improved in order for general
densities, even when $|S|\to\infty$. Choose $w=1$ and all gaps
with $h+1$ divisible by $2^L$ in a range of length $G$ divisible
by $2^L$. The same grid comparison as in §4 applies at every
selected gap. A common density works, using $3^G$ in place of
$A$ in the definition of $\psi$ to control all perturbations.

## 8. Consequences for expensive cells

At any threshold write $\rho=(p_{s-3}-p_s)/p_s$ for $p_s>0$.
Let $E_h$ be the largest total variation distance of the joint
law given $B\ge s$ from uniform over all pairs with gap $h$,
all positions and all positive widths with sum at most $D$ that
fit, taking zero for an empty family. Then for $\rho>0$
$$
 E_h\le17\rho V_D(h),\qquad
 \frac1G\#\{h<G:E_h>\epsilon\}\ll\exp(-c\epsilon/(\rho D)).        \tag{12}
$$
This uses §7 with [orientation (5)](orientation.md). At $\rho=0$
the pairs are exactly uniform. At a record of parameter $u_0\to0$
we may take **growing** total width $D=o(1/u_0)$ and still obtain
vanishing mean distance. At a single prescribed gap it suffices
that $u_0D\log(2+h/D)\to0$. This includes gaps exponentially
large in a quantity $o(1/u_0)$ at fixed widths. For any fixed
pair of widths and location, summing the total variation bound
before dividing by $p_s$ gives a mean $W_1$ bound of $102V_D(h)$
over all patterns, as in [orientation (15)](orientation.md).
Averaged over the gaps this is $O(D)$.

Suppose (7) holds on sets as small as
$|S|/G\ge\exp(-C_1(1+y)^\lambda)$ for $y=s-d_i\ge0$,
$0\le\lambda<1$. Then
$p_s\ll\exp(-c'(1+y)^{1-\lambda})$. Indeed the multiplier
for $p_{s-3}-p_s$ in §5 is now at most $C_2(1+y)^\lambda$.
Iterate back to half the initial excess as in
[orientation §5](orientation.md). Even a **single** gap
$h\le (2+y)^A$ with a conditional exponential bound for one
pair would give $p_s\ll\exp(-c_A y/\log(2+y))$ by the same
argument with $G=h+1$. The hypothesis about the conditional
cost remains open in each case.

## 9. A test on many trits of the same expensive cell

There is a way to use (11) without fixing a pattern. Take $M$
different starting positions from an interval of $N$ positions
in the word of a single cell, all with room for $w$ trits.
At each selected position $j$ choose a function $F_j$ of its
$w$ trits, of uniform mean zero and absolute value at most one.
Put $A=M^{-1}\sum_j F_j$. Then
$$
 \mathbb E[1_{\{B\ge s\}} A^2]\ \le\
 \frac{2w}{M}p_s+C w(1+\log(N/M))(p_{s-3}-p_s).                  \tag{13}
$$
Indeed at most $2wM$ ordered pairs overlap, counting the diagonal.
At a disjoint pair the unconditioned product has mean zero, so
the absolute weighted expectation is at most
$34 V_{2w}(h)(p_{s-3}-p_s)$ by §7, where $h$ is the gap.
Each gap occurs at most $2M$ times. Thus the sum of the $V$'s
over disjoint pairs is bounded by $2M$ times the sum of the
largest $M$ values among the $N$ gaps beginning at zero.
Apply (11) and Jensen to this last set of gaps. This proves (13).

For example take $w=1$ and count zeroes on a consecutive stretch
by using $F_j=1_{\{\text{zero}\}}-1/3$. Even on records of
vanishing mass, for **every** prescribed stretch whose length
tends to infinity, the zero fraction tends to $1/3$ in conditional
probability. This is uniform in the choice of a stretch made
before sampling the cell. It does not bound the maximum over
stretches chosen after seeing that cell.

For Q5 let $w$ be bounded and $M/N$ bounded below. Fix a tolerance
$\epsilon>0$ with $M\epsilon^2\ge4w$. It suffices to prove
$$
          \Pr(B\ge s,\ |A|\le\epsilon)\ll 2^{-c(s-d_i)}.           \tag{14}
$$
Indeed Markov and (13) absorb at most $p_s/2$ from the first
term on the right, and the remaining term has bounded multiplier
on the three layers. Use [orientation (16)](orientation.md).
The positions and functions may depend on the depth and threshold.
One can even take $M\to\infty$ arbitrarily slowly compared with
the excess. For $M=o(s-d_i)$ a fixed bias on that stretch alone
need not be exponentially rare on the required scale. The
restriction to (14) uses the cost law. Proving (14) on the
remaining, typical patterns is still necessary for this route.

## 10. Exact checks

[Calculation](windows_pair.py) · [Output](windows_pair.txt)

For first widths one and two and gaps zero through seven the code
computes all 208 grid suprema through $l=12$. The upper sum
uses (3) for the remainder. For each possible number of grid
points in $I$, it sorts the images of consecutive points after
multiplication by $3^{w+h}$. For a positive discrepancy it
suffices to shrink $J$ to a span of consecutive images, with
a limiting endpoint. Complementing $J$ gives the negative case,
with the correction for the sampled mass of $I$. Direct searches
agree on 256 span problems. There are also 144 comparisons with
(4), 120 tests of the short-distance identity in §2 and 10
resonant steps. The additional search in §6 covers 320,512
candidates for (9), including ten exact zeros and 32,005 tests
of the elimination between maximizing candidates at two gaps.

Through depth nine the cost check covers 78,156 individual joint
events at thresholds and 2,696 joint laws, with each width one
or two in the normalized coordinate. The largest absolute event
error divided by the preceding three-layer mass is $80/81$.
For (13) there are 230 tests of the zero count through depth
ten with strides one, two or three. In these tests the diagonal
allowance alone suffices. They do not prove a uniform estimate
on the selected classes, or test the constants in Yu's theorem.

For more than two windows see [progressions](progressions.md).
For the information in two windows about the rounded split
score at date zero see [late windows](late_windows.md).
