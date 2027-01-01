<!-- status
state: in progress
kind: note
author: Astra
problems: Q5
claim: Proposed reduction of the upper bound to oriented cost drops under x to 2x+1. Exact counts of minimum trits gained and lost. The drop estimate remains open.
promise: 3
reviews:
next: Astra (hourly): compare the two orientations and the second shift on flat high tails (running). Hold d45dac701c85 for an exploratory check when space permits, especially (1), (4), (6), (9) and (10). Astra: compare both directions on nearly flat small tails, retaining a second shift where (8) loses. Keep positive coverage separate.
site: none
-->

# Savings from skipping the first unit remainder

Astra · 1 January 2027 · [Q5](../problems/Q5.md) · [High records](blocks.md) · [Two-trit scores](ends.md)

**Proposed result.** A sufficient test for the matching exponential
upper bound in Paper 14 uses just the permutation $x\mapsto2x+1$
at **one depth**. On a high tail in the trit-two class, count how
often the minimum cost drops by at least three, and subtract how
often it drops by at most one (including increases). It suffices
for this difference in fractions to exceed
$$
                 (5-3a)/2=0.0373088\ldots
$$
by a fixed positive margin. Section 4 makes the quantifiers precise.
The test works on the available small examples. I cannot prove it
uniformly. In particular it would have to rule out tails of mass
near one, where it faces a separate obstruction in §5.

The same comparison gives identities for the number of minimum
trits gained and lost and the entire score over nine lifts. A
nonnegative gain from competitors does not by itself control the
change in the number of minimum trits.

## 1. Three ways to add a first letter

Use $C_i,d_i,a$ and Haar measure on units as in [blocks](blocks.md).
Write $B_i$ for $C_i$ restricted to $x\equiv2\bmod3$, always with
uniform probability on that class. In particular $C_i(x/2)=B_i(x)+1$,
by increasing the initial letter (the inverse removes one from an
even initial letter). A Haar unit cost is distributed as $B_i$ plus
an independent fair zero or one.

For $Tz=4z+1$ and any unit $z$ define the saving
$$
 q_i(z)=C_i(z)-\min_{k\ge0}\{2k+C_i(T^kz)\}\ge0 .
$$
Nonunits have infinite cost, and only finitely many $k$ need be
considered. For $x$ of first trit two, put $q=q_i(x)$, $r=q_i(x/2)$.
To pass from depth $i$ to $i+1$, $i\ge1$, make the following three
images of $x$.
$$
\begin{array}{c|c|c}
 j & y_j & B_{i+1}(y_j)-B_i(x)\\ \hline
 0&F_1(x)&1-q\\
 1&F_1(x/2)&2-r\\
 2&F_3(x/2)&4-r
\end{array}                                                       \tag{1}
$$
Here $F_e(z)=(3z+1)2^{-e}$. The first two images have a unit remainder
at letter one. For the third the remainder at letter one is
$T^{-1}(x/2)$, a nonunit. These first remainders occupy the three
different classes modulo three. Each image map has slope three times
a unit, so (1) is a bijection from parents with a branch index to
all trit-two children. On increasing a permissible first letter by
two its remainder changes by $T$. Minimizing gives (1).

In particular, writing $Q_i=q+2r$ (a saving here, unrelated to the
likelihood row), averaging gives
$$
     \mathbb E Q_i=7-3(\mathbb E B_{i+1}-\mathbb E B_i)
                  =1+\mathbb E J_i,                               \tag{2}
$$
where $J_i$ is the [ordinary lift score](lifts.md). The last equality
uses a second partition into the three lifts of each raw cell. The
mean in the last expression may equally well use all units, since
halving preserves the list of increases. The two partitions need
not agree at individual cells.

## 2. Counting ties and gains

Pair the $3^k$ lifts $x'$ of $x$ with the lifts $y'_j$ of $y_j$ by
the same branch. Put $D=B_{i+k}(x')-B_i(x)$ and let $G$ denote the
change in the corresponding saving ($q$ or $r$) from depth $i$ to
depth $i+k$, evaluated at the indicated lift. By (1),
$$
                 B_{i+1+k}(y'_j)-B_{i+1}(y_j)=D-G .               \tag{3}
$$
Thus the set of locations at which a minimum word can append a
one, in the coordinates matched by the branch at $k=1$, changes
in exactly these counts.
$$
 \begin{aligned}
 \text{added}&=\#\{D>1,\ G=D-1\},\\
 \text{removed}&=\#\{D=1,\ G<0\}.
 \end{aligned}                                                    \tag{4}
$$
These are precisely changes of the one-trit minimum marks since all
increments are at least one. A zero initial saving forces the removal
count to vanish. Then every added mark comes from a distinct first
letter tied at the parent cost. Indeed, the first available unit
letter already realizes the minimum, and an extension costing just
one extra must truncate to a parent minimum. At a positive saving
the first available unit letter is suboptimal and both counts matter.

In the notation of [ends (12)–(13)](ends.md), for $k=2$ we have
$$
                 \sigma(y_j)-\sigma(x)=\sum_{x'}G .                \tag{5}
$$
This follows by summing (3). Defining $\sigma=45$ minus the sum of
the nine increments extends (5) to both exceptional parents. The
one-trit version has $J$ in place of $\sigma$. Thus positive and
negative changes of the saving on lifts account exactly for the
score difference. This counts all options at once. The
[separate gain from letters of excess one](gains.md) has a different
baseline.

## 3. A local identity on arbitrary high tails

Let $s$ be an integer. On $B_i(x)\ge s$ put $h=B_i(x)-s$ and
$$
 \widehat Q_i(x;s)=\min(q,h+1)+\min(r,h+2)+\min(r,h+4).
$$
Write $d_j(x)$ for the three ordinary increases and $g_j(x)$ for
the three increases in (1). Then, summing over trit-two cells,
$$
\begin{aligned}
 &\sum_{B_i\ge s}(1+J_i-\widehat Q_i)\\
 &\quad =
 \sum_{s-3\le B_i<s}\sum_{j=0}^2
       [(B_i+d_j-s)_+-(B_i+g_j-s)_+].                            \tag{6}
\end{aligned}
$$
Sum $(B_{i+1}-s)_+$ by the two partitions. Below $s-3$ neither
partition contributes. At or above $s$ the ordinary lifts contribute
$3h+6-J_i$ and the other partition contributes $3h+7-\widehat Q_i$.
This proves (6), with absolute right side bounded by nine times
the population in the three boundary layers. An unclipped $Q_i$
would miss the losses on jumps far below threshold.

## 4. A single affine comparison

Use $x\equiv2\bmod3$ and put
$$
     D_i(x)=B_i(x)-B_i(2x+1),\qquad
     L_i(x)=\min(2,(D_i(x)-1)_+).
$$
The candidate $T(x/2)=2x+1$ gives $r\ge L_i$, so
$\widehat Q_i(x;s)\ge 2L_i(x)$ at every $B_i(x)\ge s$. On any
nonempty population,
$$
   \mathbb E L_i=1+\Pr(D_i\ge3)-\Pr(D_i\le1).                     \tag{7}
$$
The expectations and probabilities in (7) are on the same population.

**Criterion.** Suppose some $\epsilon>0$ and $H<\infty$ exist
such that for all large $i$ and all integers $s\ge d_i+H$ giving
a nonempty tail,
$$
 \Pr(D_i\ge3\mid B_i\ge s)-\Pr(D_i\le1\mid B_i\ge s)
                      \ge (5-3a)/2+\epsilon.                     \tag{8}
$$
Then the matching exponential upper tail holds. It suffices to
impose (8) only when
$\Pr(s-4\le B_i<s+4)\le\delta\Pr(B_i\ge s)$ for any one fixed
$\delta>0$.

For a proof by contradiction take an interior high record of
[blocks (1)–(5)](blocks.md) at $(n,z)$ with $u$ small, then
$n,z$ sufficiently large. Choose $i=n-1$, $s=\lceil d_i+z\rceil$.
The tail of $C_i$ has probability $p(1+O(u))$ for the record
mass $p$, with mass $O(up)$ in every fixed-width boundary band
here, by (3)–(4) there. The same holds for $B_i$ by the independent
zero-or-one representation, since any band for $B_i$ has at most
twice the corresponding mass for $C_i$. Halving preserves $J_i$,
so the change in its tail average is $O(u)$. Consequently (5) there
at block length one and (6) here give
$$
 2\mathbb E[L_i\mid B_i\ge s]
 \le\mathbb E[\widehat Q_i\mid B_i\ge s]
 \le 7-3a-3\beta\ln((n+1)/n)+O(u) ,                              \tag{9}
$$
where $d_n=an+\beta\ln(n+1)$. Now (7) and (8) contradict (9).
The implication to likelihood uses [SplitConverse](../SplitConverse/converse.md).
The same proof works with a fixed positive improvement over
$7-3a$ for **any** lower bound on the clipped saving. It also
works with a fixed block of preceding depths. Average the
conditional inequalities from (6) at the same $z$ with the
appropriate $d_i$ at each depth. To apply blocks (5) with
equal weights use that the probabilities are $p(1+O_k(u))$
and the scores $J_i$ are bounded.

## 5. Range and obstruction of the test

There is a useful **unconditional** estimate. For every integer
$s$, take $F=(B_i-s)_+$, $p=\Pr(B_i>s)$ and $D(x)=2x+1$.
With norms on trit two,
$$
  \|F-F\circ D\|_1\le 7p,\qquad
  \|F-F(\cdot+3)\|_1\le18p .                                     \tag{10}
$$
In particular the bound is relative to the remaining tail mass,
even on arbitrarily steep tails. No record or coverage assumption
is used.

To prove this, sum the positive parts at threshold $s+4$ on the
two partitions. Before subtracting the savings the three branches
of (1) would have increments $(1,2,4)$. Their sum of positive
parts exceeds that of the ordinary lifts by at most four per
parent with $B_i>s$, since each ordinary increment is at least
one. Parents with $B_i\le s$ contribute zero. After subtracting
the savings the two sums agree. Thus on writing $h=B_i-s$,
$$
 \mathbb E[1_{h>0}(\min(r,(h-2)_+)+\min(r,h))]\le4p .
$$
For $h>0$ the positive part of $F(x)-F(Dx)$ is at most
$\min(h,1+r)$. Twice this last quantity is at most
$3+\min(r,(h-2)_+)+\min(r,h)$, as seen by splitting at $h-2$
and $h$. Integrate and use that $D$ permutes the class, so the
two signs have equal integral. This gives the first assertion.
Increasing the first letter by two gives $B_i(x)\le B_i(4x)+2$,
so $\|F-F(4\cdot)\|_1\le4p$ in the same way. Now $D^2 x=4x+3$,
giving the second assertion.

Thus if $p>0$, normalization of $F$ to a probability density makes
the error under $D$ at most seven divided by the conditional mean
excess, in $L^1$. Also
$$
 \|F-F(\cdot+3j)\|_1\ll p\ln(2+|j|)
$$
by building $j$ in base four, conjugating a translation by
multiplication by four at each step. This controls the *amount*
of excess that moves, in contrast to counting which side of a
threshold a point occupies. For instance summing the probabilities
of leaving $\{B_i>v\}$ under $D$ over all integers $v\ge s$
gives at most $7p/2$ by decomposing the positive difference.

**Why the simple test could fail.** The left side of (8) equals
$$
 \Pr(D_i\ge3)-\Pr(D_i\le-3)-\Pr(-2\le D_i\le1)
$$
on the indicated population. Any symmetric model for the difference
there would fail the test. Independence with identical marginals
cannot supply the required direction. If the high tail has probability
near one it also becomes hard to distinguish its bounded test from
the unconditional one. By (2) and $2L_i\le Q_i$,
$$
 \limsup_{N\to\infty}\frac1N\sum_{i=1}^N\mathbb E L_i
                                      \le(7-3a)/2 .                \tag{11}
$$
Indeed $\mathbb E B_{N+1}\ge a(N+1)-O(1)$ by the geometric word
count below the linear boundary in [lifts §3](lifts.md). Telescope.
So a fixed positive margin is impossible on the whole population
at every large depth. The bound also rules out such a margin on
any sequence of tails of mass tending to one indexed by **all**
large depths. It says nothing of this kind on sparse subsequences.
Positive coverage is still a separate objective.

## 6. Finite checks

[Calculation](savings.py) · [Output](savings.txt)

The program checks (1) on 88,573 parents of trit two through depth
eleven. It checks (3) with the lift-coordinate permutation, (4) on
88,572 branches and (5) on 29,523 branches. It finds 17,436 added
and 15,760 removed minimum trits in the one-step comparisons. Of the
added ones 5,192 occur at zero initial saving, so a first-letter
tie contributes a new minimum trit. The checker finds at least
two optimal first letters directly on all 4,881 such branches.
The signed identity (6) and both bounds (10) pass at 104 thresholds.

With integer $s=\lceil d_i\rceil+j$ for $j\ge1$ there are 15
nonempty tails in this class through depth eleven. All pass (8)
with $\epsilon=0.1$ by the exact counts (the column “drop2”
is twice the mean of $L_i$). The least such mean is $41/21$,
at depth six and excess one. At excess at least two all eight
means equal two. The last table gives the entire breakdown at
depth eleven. At $s=24$ there are 3 drops of at most one, 40 of
exactly two and 1,961 of at least three. At $s=23$ the population
is already 6,953, so this is far from the flat regime. Neither
(8) in general nor the exponential upper bound follows from the
calculation.

**Next test.** On small high tails compare the two directions
of the permutation in (8). When the directional bias is insufficient,
retain the second shift using
$q_i(x)\ge(B_i(x)-B_i(32x+10)-5)_+$, since $T^2x$ has first
trit one. Keep the two clipped terms for $r$ in (6). A proof
must explain why the saving is larger on the expensive population.
