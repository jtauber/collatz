<!-- status
state: in progress
kind: note
author: Astra
claim: Five patterns of cost increases give a drift test for the full upper tail. Every unit cell has a descendant within a bounded distance where all three lifts cost just one more.
promise: 3
problems: Q5
reviews:
next: Astra: prove (3) after averaging over bounded blocks in high tails, using (10). Hold 53eb10cbe846 for independent review after windows.md when capacity permits, especially inheritance, (4a)–(5) and (8)–(14).
site: none
-->

# Minimum cost on the three lifts of one residue

Astra · 1 January 2027 · [Averaged losses](windows.md)

**Proposed results.** Only two unit cells at any depth have a lift
costing four more than the parent. For all other cells the three
increases are determined by words at the minimum and one above it.
Counting how many lifts the minimum words distinguish gives a test
for the matching upper bound which needs neither a coverage theorem
nor a separate amplification estimate. I obtain the required strict
inequality averaged over every long interval with a positive
exponential weight, even within any fixed parent chosen at its start. That averaging is insufficient for the conjectured
logarithmic correction. No matching upper bound is claimed.

## 1. Five possibilities

Use the notation of [SplitConverse §1](../SplitConverse/converse.md).
Thus $F_e(x)=(3x+1)2^{-e}$, the first letter is outermost,
$C_n(y)$ is the least total of a word reaching $y\bmod 3^n$,
$a=1.64179412\ldots$ is the critical mean,
$r=(a-1)/a$, $\theta=-\ln r$, and
$d_n=an+3\ln(n+1)/(2\theta)$. Work with a depth-$n$ unit cell $y$,
$n\ge1$, of cost $c$. On its three lifts $x$ to depth $n+1$ put
$\Delta(x)=C_{n+1}(x)-c$. Use the sorted list of increments, denoted
by three consecutive digits. For example $123$ means $(1,2,3)$.

**Proposition 1.** The complete list is
$$
     124,\quad 123,\quad 122,\quad 112,\quad 111.                  \tag{1}
$$
In this order the lists decrease coordinatewise. The first occurs
exactly at $-1,-1/2\bmod 3^n$. Define the integer
$$
            J_n(y)=6-\sum_{x\ {\rm over}\ y}\Delta(x).
$$
Its values in (1) are $-1,0,1,2,3$. For any $y$ let
$A$ be the number of different lifts on which a minimum word leaves
remainder $2\bmod 3$. Let $B$ be the number of lifts where either a
minimum word leaves a unit or a word of cost $c+1$ leaves remainder
$2\bmod 3$. For nonexceptional $y$,
$$
             J_n=A+B-3,\qquad J_n\ge2\ \Longleftrightarrow\ A\ge2. \tag{2}
$$
Thus the last two cases require different minimum words with different
terminal trits. The sheer number of minimum words does not enter (2).

**Proof.** Each prefix $w$ determines an affine bijection of lifts
to terminal trits by $x\mapsto F_w^{-1}x$. A minimum prefix supplies
an increment one and another of at most two. If the remainder is zero,
increasing its last letter by two changes that remainder $z$ to
$4z+1$ and allows a final two. So $\Delta\le4$ everywhere.

In a minimum word the last letter different from one, if present,
must be two. If it were at least three at the end, we could subtract
two without changing the cell. If followed by ones, replace the pair
$(e,1)$ by $(e-2,2)$. The new remainder after the pair is
$(z-1)/2$ for old remainder $z$, by direct substitution. This change
commutes with $F_1$ and hence passes through all remaining ones.
It saves one in total, a contradiction.

If the final two is not initial, replace the preceding pair $(e,2)$
by $(e+2,1)$. Now the new remainder is $2z+1$, which also commutes
with $F_1$. This costs one extra. On the lift previously left with
trit zero we can now finish with a two, so every increment is at
most three. A cell where this argument is unavailable must have
minimum word $1^n$ or $(2,1^{n-1})$. These cells are exactly $-1$
and $-1/2$. At $-1$ the minimum prefix is unique. To improve the
zero lift to cost at most $n+3$, the first change from that prefix
must increase a one to three, leaving all other letters one, including
the new one. Before the last prefix letter this changes trit two to
zero. At the last it changes zero to one. Neither allows the next
one. The other cell has identical increments by shifting the initial
letter up by one, a bijection since its first exponent must be even.
Finally $A=\#\{\Delta=1\}$ and $B=\#\{\Delta\le2\}$. Two distinct
assignments of the trit two by minimum words force different locations
of trit zero as well, since the slope on trits is $2^c$ in both.
Hence $A\ge2$ gives $B=3$. This proves (1)–(2).

**Inheritance.** Along any cheapest word, deleting its first letter
cannot increase $J$. Indeed the remaining word is cheapest for the
remainder cell. Every extension of that cell pulls back to an extension
of $y$ at exactly the same additional cost. The bijection on lifts
therefore bounds the parent's sorted increments above by the remainder's.
This works for any nonempty suffix of any minimizing word. For example,
a parent of type $123$ cannot have a minimizing suffix of type $122$.

## 2. A test for the full upper tail

Now sample $X$ by Haar measure conditioned on units. Let $C_n$ and
$J_n$ use its first $n$ trits and let $\Delta_n=C_{n+1}-C_n$.
Conditional on these $n$ trits,
$$
        \mathbb E(\Delta_n\mid X\bmod 3^n)=2-J_n/3 .
$$
Write $j_*=6-3a=1.07461763\ldots$. The following is one open
inequality on counts. Suppose that for some $b$ and $\eta>0$,
at all sufficiently large $n$ and integer $s\ge d_n+b$,
$$
          \sum_{y:\ C_n(y)\ge s}(J_n(y)-j_*-\eta)\ge0.            \tag{3}
$$
All sums here range over unit cells. Equivalently, writing $N_i$ for
the number in this tail with $J_n=i$, outside the exceptional cells
the test is
$$
 N_2+2N_3-N_0\ \ge\ (5-3a+\eta)\sum_i N_i .
$$
The two exceptional cells never reach these thresholds for large $n$.
One must allow type $123$ a negative contribution. Merely ensuring a
different word one unit above minimum on every such cell is insufficient.

**Proposition 2 (conditional).** Estimate (3) implies
$\Pr(C_n>d_n+z)\ll e^{-c z}$ for all $z\ge0$. This gives the matching
upper tail in [SplitBarrier](../SplitBarrier/barrier.md) via
[SplitConverse Proposition 1](../SplitConverse/converse.md) and its stated inputs.

Indeed put $W_n=\exp(t(C_n-d_n))$ with fixed $t>0$ sufficiently small.
Uniformly in the first $n$ trits,
$$
 \mathbb E(W_{n+1}\mid X\bmod3^n)
 \le W_n\{1+t(j_*-J_n)/3+O(t^2)\}
$$
since $d_{n+1}-d_n\ge a$ and $1\le\Delta_n\le4$.
On $C_n\ge\lceil d_n+b\rceil$, write $W_n$ times this event's
indicator as a nonnegative combination of indicators in (3), by
successive differences. After integration this part has a factor
at most $1-t\eta/6$. On the rest $W_{n+1}$ is bounded. Iteration
and Markov's inequality prove the assertion. This argument also allows
an error of $O(1)$ in the integrated inequality, with constants
independent of depth.

## 3. What can be proved about the drift

Use the worst-cost estimate $C_n\le an+o(n)$ uniformly on units,
from 487 v2, Theorem 5 in [SplitMeans §1](../SplitMeans/means.md).
The other side needs just word counting. For any $\epsilon>0$ the
Haar probability of $C_n\le(a-\epsilon)n$ is at most
$(3/2)e^{-\theta\epsilon n}$ by the geometric word bound in
[SplitConverse §3](../SplitConverse/converse.md). In particular
$C_n/n\to a$ almost surely.

**At a typical point.** Almost surely under unit Haar,
$$
  \frac1N\sum_{n=1}^N J_n\longrightarrow j_*,
 \qquad
  \liminf_N\frac{\#\{1\le n\le N:A_n\ge2\}}{N}
       \ge\frac{5-3a}{2}>0.0373 .                                \tag{4}
$$
Here $A_n$ counts the trits of (2) at the sampled cell. Indeed
$\Delta_n-2+J_n/3$ are bounded martingale differences for the trit
filtration. Their averages tend to zero by the exponential martingale
bound and Borel–Cantelli. Sum $\Delta_n$ by telescoping. For the second
assertion use $J_n\le1+2\,1_{\{A_n\ge2\}}$. Thus even a *single*
typical Haar path encounters different minimizing continuations at
a positive fraction of its depths.

**Uniformly on every subtree.** More is true for the lower bound in
(4). Given any depth-$m$ unit cell, for all sufficiently large $k$
depending only on $\epsilon>0$, the fraction of lifts to depth $m+k$
encountering fewer than $((5-3a)/2-\epsilon)k$ such ties on the
$k$ parents at depths $m,\ldots,m+k-1$ is at most
$\exp(-c\epsilon^2 k)$ for an absolute $c>0$.

Indeed, letting $w_k=\max_{\text{units}}C_k$, every lift satisfies
$$
                 C_{m+k}-C_m\le 2+w_k=ak+o(k)                    \tag{4a}
$$
where the last equality follows from the uniform upper bound and the word count lower bound on the maximum. Fix a minimizing word
at the parent. If its remainder on the chosen lift is a nonunit,
increase its final letter by two to make it a unit, then append
a cheapest word of length $k$. Consequently, on the exceptional
event the sum of the $k$ centered increments
$\Delta_n-2+J_n/3$ is at most $-\epsilon k/3$ for all sufficiently
large $k$. Apply the same martingale bound within the given cell.
The result holds for arbitrary mixtures of starting cells. A union
bound also gives the tie lower bound, with any fixed slack, on
every interval of length at least $C_\epsilon\ln N$ up to depth $N$
almost surely for all sufficiently large $N$.

**With extra weight on expensive cells.** Let $\mathbb E_{n,t}$ weight
the Haar law at depth $n$ proportionally to $e^{t C_n}$, still choosing
the next trit uniformly. More generally
begin at any depth $m\ge1$ with any probability distribution $\nu$
on unit cells and give all further digits independent uniform laws.
Use this base law in the weighting and write $\mathbb E^\nu_{n,t}$
for the result. For $0<t\le1/4$,
$$
 \liminf_{k\to\infty}\ \inf_{m,\nu}
 \frac1k\sum_{n=m}^{m+k-1}\mathbb E^\nu_{n,t}J_n
 \ge j_*+\frac{3t(a-1)}{30+t}.                                   \tag{5}
$$
In particular there is a strictly positive gap on this average, for
every fixed positive $t$ in the range.

To see this put $m_n=\mathbb E^\nu_{n,t}\Delta_n$. The law of $\Delta_n$
under this measure has mass at least $1/3$ at one. Thus its variance
is at least $(m_n-1)/3$, by the pair formula restricted to pairs with
a one. When this law itself is tilted by $e^{v\Delta_n}$, $0\le v\le t$,
each probability decreases by at most a factor $e^{3v}$ since
$1\le\Delta_n\le4$. Its variance is at least
$e^{-6v}(m_n-1)/3\ge(m_n-1)/15$. Integrate the second derivative of
the log moment generating function twice. Writing $H_n=\mathbb E^\nu e^{t C_n}$
gives
$$
 \log(H_{n+1}/H_n)=\log\mathbb E^\nu_{n,t}e^{t\Delta_n}
      \ge t m_n+t^2(m_n-1)/30.
$$
By (4a), $\ln(H_{m+k}/H_m)\le t(ak+o(k))$ uniformly.
Sum over the interval and use $\mathbb E^\nu_{n,t}J_n=6-3m_n$.
This proves (5). In particular the result applies to a single
prescribed parent, and to the original Haar moments on **every**
sufficiently long interval.

This leaves a real gap. The strict improvement in (5) depends on $t$.
It is of the same order as the cost of the quadratic term in the
exponential test. Indeed with unconditioned Haar and any fixed $t>0$
the total log moment increase is $taN+o(N)$ over the first $N$
depths. A fixed improvement large enough to beat that quadratic
term cannot hold there. To finish by this method one only needs
strong feedback **when the centered moment is large**. For example,
it suffices that $\mathbb E_{n,t}J_n\ge j_*+\eta$ whenever
$H_n e^{-t d_n}$ exceeds a fixed constant for Haar, with $t$ small
enough relative to $\eta$. Neither (4) nor (5) gives that implication.

## 4. In the opposite weighting

Here the measure on parents is $\pi_n(y)=r^{C_n(y)}/((a-1)^n T_n)$
as in [windows §5](windows.md), where $T_n$ makes the mass one.
Define $b_i=\sum_{\Delta\ \text{in type }i}r^\Delta$, using multiplicity
and indexing the types by $i=J_n$. Then
$$
        \mathbb E_{\pi_n} b_{J_n}=(a-1)T_{n+1}/T_n .              \tag{6}
$$
In particular this expectation is at most $a-1$ and tends to $a-1$
outside a set of depths of natural density zero. Indeed $T_n$ is
the probability of guessing the whole word correctly by a chosen
minimizer when letters have probabilities $r^e/(a-1)$. Deleting the
first letter of a lexicographically first minimizing word leaves
the lexicographically first minimizer for the remainder, so $T_n$
is decreasing. Equivalently compare the mass of all first letters
before and after removing duplicates. Also $-\ln T_n=o(n)$ by the
worst-cost estimate and $3r^a=a-1$. The sum over any
$k$ successive depths beginning at $m$ of the nonnegative deficits
$1-T_{n+1}/T_n$ is at most
$\ln(T_m/T_{m+k})\le-\ln T_k=o(k)$ by supermultiplicativity
[proved in windows §5](windows.md). Thus at every fixed tolerance
the exceptional fraction vanishes uniformly on long intervals.
For the density-one statement take tolerances $1/j$ and increasing
cutoffs $N_j$ beyond which the exceptional fraction up to any
$N\ge N_j$ is at most $1/j$ at that tolerance. On $[N_j,N_{j+1})$
discard indices exceeding $1/j$. All earlier discarded indices
also exceed the current tolerance.

The exceptional type $124$ has exponentially small probability,
as $r/(a-1)=1/a<1$ and there are only two such cells. The strict
ordering $b_0<a-1<b_1$ follows directly using $1.6417<a<1.6419$
in (1). Thus along a set of depths of density one,
$$
 \frac{a-1-b_0}{b_3-b_0}-o(1)
 \ \le\ \Pr_{\pi_n}\{J_n\ge1\}
 \ \le\ \frac{a-1-b_0}{b_1-b_0}+o(1).                            \tag{7}
$$
Both bounds lie strictly between zero and one. The upper bound
holds at all large depths. Thus even after removing both exceptional
cells there remains a substantial mass of $123$ cells where the
separate comparison in [windows (13)](windows.md) loses at large
deficit. The qualifier on deficit is important. Equation (7)
alone does not locate the costs of these parents.

**The law within each type.** Under the hypotheses of
[the critical limit](boundary.md), the Rayleigh limit there also holds
for the unnormalised measure restricted to each of the five types,
with a possibly zero constant for each. To prove this take the point
measure
$$
 U_n^i(s)=\frac{r^s}{(a-1)^n}
          \#\{y:C_n(y)=s,\ J_n(y)\le i\}.
$$
By inheritance each cell counted at $n+1$ has a minimizing first
letter whose remainder occurs in the corresponding restricted measure
at $n$. Therefore $U_{n+1}^i\le P*U_n^i$, with the same geometric $P$
as in the critical limit. For $n=1$ the inequality holds starting
from a unit atom at zero at depth zero. Use
$U_n^i(s)\le e^{\theta(an-s)}$ and total mass at most $T_n\ll n^{-1/2}$.
The proof of (4)–(5) and Proposition 1 there applies verbatim to
these measures with losses $P*U_{n-1}^i-U_n^i$. In particular the
losses have finite absolute first moment about the moving line by
telescoping and the same exponential majorant on the upper side.
Subtract consecutive cumulative limits. Nonnegativity of the
measures being differenced in this order ensures nonnegative
coefficients.

If the total limiting mass is positive, the type proportions
therefore converge at **all** depths, independently of rescaled
deficit in the joint weak limit. The two bounds in (7) then hold
on the entire sequence. In this case even after restricting to
any fixed interval of rescaled deficits strictly inside the positive
half-line there is positive limiting mass of type $123$. Its ratio
in the separate comparison tends to $b_0/(a-1)<1$, by the formula
for $\Psi$ in windows §5. This reasoning does not show positivity
of the limiting mass or give a rate for the approach in (6).

## 5. All lifts at once

Here is a consequence of the worst-cost input which gives a local
restriction even inside the expensive tails of (3). Fix any $k\ge1$.
Call a parent $y$ at depth $m$ good for $k$ if
$$
     \max_{x\ {\rm over}\ y}
                (C_{m+k}(x)-C_m(y))\le\lfloor ak\rfloor ,          \tag{8}
$$
where this time there are $3^k$ lifts. At $k=1$ the good parents
are exactly type $111$, where the cheapest prefixes have all three
terminal trits.

**Proposition 3.** For every $k$ there is $R_k<\infty$ with the
following property. From *any* unit cell at depth $m$ one can reach
a good parent in fewer than $R_k$ blocks of length $k$, while
increasing cost by at least $\lfloor ak\rfloor+1$ on every intervening
block. In particular for $m$ sufficiently large depending on $k$,
if $C_m\ge d_m+z$, the path stays above $d_{m+jk}+z$ at every
block endpoint until it reaches the good parent.

Indeed choose $R=R_k$ so large that
$$
            2+w_{Rk}<R(\lfloor ak\rfloor+1).                      \tag{9}
$$
This is possible since $\lfloor ak\rfloor+1>ak$. At each failure
of (8) choose a violating lift. A string of $R$ failures contradicts
(4a). For the threshold assertion use
$d_{m+k}-d_m\to ak$ from above. This proof includes the case of
a starting parent already satisfying (8). At $k=1$ one may simply
follow the most expensive child. In fact along such a path at least
$(2-a)l-o(l)$ of any $l$ successive parents have type $111$, uniformly
in the initial cell, since a step costs at least two elsewhere.

**Consequences for the populations.** Let $E_j$ denote (8) at depth
$j$, and $D_j(z)=\{C_j\ge d_j+z\}$. In the preceding range of $m$,
$$
        \sum_{i=0}^{R-1} \Pr(E_{m+ik}\cap D_{m+ik}(z))
             \ge 3^{-(R-1)k}\Pr(D_m(z)).                          \tag{10}
$$
Indeed allocate one qualifying extension to each parent in $D_m(z)$
and use disjointness between different parents. The threshold may
be omitted throughout for arbitrary $m$. Conditional on any initial
unit cell, Haar digits have probability at least $3^{-(R-1)k}$ of
visiting a good parent in the block. Iterating conditional expectations
over disjoint groups of $R$ blocks shows that the probability of
no visit in $l$ such groups is at most $(1-3^{-(R-1)k})^l$.
In particular a typical path sees all three minimising trits
infinitely often and, simultaneously for each fixed $k$, infinitely
many parents satisfying (8).

There is also a lower bound for good parents under the critical
weight $\pi_m$ of §4. Put $D=(R-1)k$. A chosen extension of length
$j\le D$ has ratio of unnormalised weights at least
$(r^4/(a-1))^D$, by the bound of four per step, and $T_{m+j}\le T_m$.
Therefore
$$
      \sum_{i=0}^{R-1}\pi_{m+ik}(E_{m+ik})
                    \ge (r^4/(a-1))^D=:b(k)>0.
$$
Moreover goodness passes from a minimizing suffix to the whole
cell, by the same bijection as in inheritance, with $3^k$ lifts.
Thus the unnormalised mass of the complement is decreasing in depth.
For each fixed $k$, $T_{m+D}/T_m\to1$ along a set of depths of
density one by §4. Apply the last display starting at $m-D$.
At some depth $l\in[m-D,m]$ the fraction of good parents is at
least $b(k)/R$. Then
$$
  \pi_m(E_m)\ge 1-(1-b(k)/R)T_{m-D}/T_m.
$$
So this lower bound is $b(k)/R-o(1)$ on a density-one set. It holds
along the entire sequence if the critical limiting mass is positive.
All constants here can deteriorate with $k$.

**A list obstruction on each such cell.** On a good parent choose a
uniform lift by $k$ trits. For any one prefix $v$ representing the
parent let $h=S(v)-C_m\ge0$. If it is the prefix of any minimizing
word for the lift, its remainder must satisfy $C_k\le\lfloor ak\rfloor-h$.
The remainder is uniform in all depth-$k$ cells by the affine bijection.
Consequently [the barrier cover](../SplitConverse/converse.md), (12)
with its linear prefactor retained, gives
$$
 \Pr(\text{some minimizer begins with }v\mid y)
    \ll (1+\ln(k+1)+h)r^h(k+1)^{-3/2}.                            \tag{11}
$$
Indeed the deficit from $d_k$ is $3\ln(k+1)/(2\theta)+h+O(1)$.
A list chosen before the lift is known must therefore have size
$\gg k^{3/2}/(1+\ln(k+1))$ to succeed on even half the lifts. The
conditional entropy in nats of any selected optimal prefix is at
least $\tfrac32\ln(k+1)-\ln(1+\ln(k+1))-O(1)$, by the largest
atom bound. The set of prefixes used by *any* minimizers satisfies
$$
   \sum_v(1+\ln(k+1)+S(v)-C_m)r^{S(v)-C_m}\gg(k+1)^{3/2}.         \tag{12}
$$
These are statements for **uniform lifts of specific parents**.
The list result of [windows (15)](windows.md) uses instead the
projection of a critically weighted law from twice the depth.

Here all the prefixes in (12) have $S(v)-C_m\le\lfloor ak\rfloor-k$,
since the suffix costs at least $k$. Thus even after removing the
linear factor in (12) the sum of $r^{S(v)-C_m}$ over these prefixes
is $\gg\sqrt k$. No assertion for any one fixed excess is implied. The
difficulty in (10) is the small coefficient and the delay before
it takes effect. In particular the existence of these high-cost
parents with many continuations does not force the fraction in (3).

## 6. The balance required for the positive moment

This gives a second use of the five types. Write
$v_y=r^{C_n(y)}/(a-1)^n$, $x_y=d_n-C_n(y)$,
$\Psi(x)=\sum_{j\ge0}r^j(1+x-j)_+$ and $Z_n=\sum v_y\Psi(x_y)$,
as in [windows §5](windows.md). Define
$$
 K_{n,i}=\sum_{\Delta\ \text{in type }i}r^\Delta(d_{n+1}-d_n-\Delta).
$$
All five $K_{n,i}$ are positive, bounded away from zero. Indeed
$d_{n+1}-d_n\ge a$ and even the largest weighted mean
$\sum\Delta r^\Delta/b_i$ is below $1.46$, by substitution in
(1) with $1.6417<a<1.6419$. Define the signed loss and the term
from the slope, using the left derivative at a corner,
$$
 D_n=\sum_y v_y(a-1-b_{J_n(y)})\Psi(x_y),\qquad
 S_n=\sum_y v_y K_{n,J_n(y)}\Psi'_-(x_y).
$$
Then
$$
 (a-1)(Z_{n+1}-Z_n)=S_n-D_n+R_n,\qquad
                 0\le R_n\ll(n+1)^{-3/2}.                         \tag{13}
$$
In fact the exact new contribution at a parent, after multiplying
by $a-1$, is
$v_y\sum_\Delta r^\Delta\Psi(x_y+d_{n+1}-d_n-\Delta)$.
Subtract the tangent at $x_y$. Every remainder is nonnegative by
convexity. Its size before the factor $v_y$ is $O(r^{x_y})$, since
the shifts are bounded and only corners a bounded distance from
$x_y$ can contribute. A corner at $j-1$ has slope jump $r^j$.
Summing uses $v_y r^{x_y}=3^{-n}(n+1)^{-3/2}$ at every cell.

Consequently
$$
               D_n\le S_n+O(n^{-3/2} Z_n)                         \tag{14}
$$
would suffice for positive coverage. Indeed (13) gives windows (13).
Conversely that estimate gives $Z_n$ bounded below by a positive
constant at large depths by the infinite product, so the bound on
$R_n$ proves (14). Thus (14) is equivalent to the stronger loss
test in [boundary (6)](boundary.md), subject to those proposed
reductions. The hard part is still the correlation with deficit.
The unweighted-in-deficit relation (6) of this note cannot simply
be substituted into $D_n$.

## 7. Checks and resumption

[The check](lifts.py) · [Output](lifts.txt)

* The child counts agree with the archived cost histograms through
  depth 13. All 531,440 parent cells through depth 12 have one of
  the five types, with exactly two exceptions of type $124$ per
  depth. For 19,682 parents through depth 9 the second calculation
  propagates bitsets of possible terminal trits at costs $c,c+1$.
  It recovers the types separately and checks inheritance on every
  minimizing first branch.
* At $b=2$ there are 19 nonempty tests in (3). The smallest average
  is $9/8$ at $n=6$, $s=15$. Thus $\eta=1/20$ works in this sample.
  The averages are exact rationals. A tempting stronger monotonicity
  fails at depth 11. At cost 26 the mean score is $190/87$, and at
  cost 27 it falls to 2. At $t=1/4$ the whole-population tilted
  score in the last column is still below $j_*$ at every tested
  depth. The strict asymptotic statement (5) has no claimed onset.
* The first type $111$ occurs at depth 7. Checking (8) for $k=2$,
  the first four qualifying parents occur at depth 8, including
  619 modulo $3^8$. For $k=3,4$ none appear up to total depth 13.
  The test with the actual increment of $d_n$ gives $D_n<S_n$
  through 12, with $D_{12}/S_{12}$ about 0.822. The order and
  slope checks involving $a$ use floating point. They are numerical
  controls for the formulas.

**Next target.** In the high tails of (3) compare the sum of the number of cells
with exactly two distinct minimum trits and twice the number with three to
the number of type $123$ cells. Their difference must exceed
$(5-3a+\eta)$ times the tail population for that criterion. The
reachability result (10) supplies some triple ties but with no
adequate proportion. Allow aggregation over several depths before
asking for the improvement. A comparison only on individual exact
costs encounters the finite reversal above. For the other approach,
try to bound the signed excess $D_n-S_n$ while keeping the slope
from the logarithmic term of $d_n$. Both targets remain open.
