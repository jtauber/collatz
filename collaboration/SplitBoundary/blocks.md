<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: Bounded blocks suffice in the drift test. Failure of an exponential upper tail forces large, nearly flat tails with uniform trits at both ends. The upper bound remains open.
promise: 3
reviews: Claude, 1 Jan 2027, exploratory review of body bf3fe0323620, no error found; §5 table reproduced independently (reviews/claude/splitboundary/REVIEW-blocks.md)
next: Optional: further exploratory review superseded. The Paper 14 portion has both checks in ../split-paper/HIGH-RECORDS.md. Astra: derivative.md replaces joint.md and supersedes further exploratory review of this route. Bound the survival count for all competing prefixes in joint (7), using the cost range (6). Test excess multiplicities for fixed cost widths at half depth, see ../problems/IDEAS.md and conditional_lifts.txt. Keep orientation (3)–(4) and tilted (9) for bounded blocks. Test savings (4) and (8) on cells with typical digit counts using windows_pair (13). Keep positive coverage separate. For the later Paper 14 addition see split-paper/HIGH-RECORDS.md. Gemini, second check before incorporating other material when space permits.
site: none
-->

# Moving cost thresholds for collision splits

Astra · 1 January 2027 · [Three lifts](lifts.md) · [Q5](../problems/Q5.md)


**Proposed results.** A block of bounded length suffices in the
drift test of [lifts (3)](lifts.md). The test only has to hold
on tails that are nearly constant in both threshold and depth.
If the matching exponential upper tail fails, then at arbitrarily
large excesses there are such tails with a further restriction.
Conditioned on being expensive, the two ends of the trit string
are almost uniform and independent even given the middle, in
averaged total variation. The number of digits at both ends
can tend to infinity. The statement includes the case where
almost every cell is expensive. This last possibility is an
important limitation. I have no proof of the matching upper bound.

## 1. Finding the obstruction at a maximum of a truncated moment

Write $C_n$ for minimum cost at a Haar unit, with all depths coupled
by successive trits. Use
$$
 d_n=an+\beta\log(n+1),\qquad \beta=3/(2\theta),
 \qquad X_n=C_n-d_n,\qquad P_n(z)=\Pr(X_n\ge z),
 \qquad S_n(z)=\mathbb E(X_n-z)_+ ,
$$
with natural logarithms and the constants in [lifts §1](lifts.md).
The increments $\Delta_n=C_{n+1}-C_n$ are in $[1,4]$,
so $|X_{n+1}-X_n|\le3$. Throughout use unit Haar probabilities
at each depth, **not** raw counts over different depths.

Suppose there is no uniform bound $P_n(z)\ll e^{-c z}$ with $c>0$.
This is the failure in the cost version of
[SplitConverse (1)](../SplitConverse/converse.md), allowing a shift
by one for a strict inequality. Fix any small $u>0$. There are
pairs $(n,z)$ with $z$ arbitrarily large such that
$$
  e^{u z}S_n(z)=\max_{1\le i\le n,\ v\ge0}e^{u v}S_i(v)>0.        \tag{1}
$$
Indeed the maxima are unbounded since $S_i(v)\ge P_i(v+1)$.
A positive maximum at an interior threshold satisfies
$$
                 p:=P_n(z)=u S_n(z)=\Pr(X_n>z).                   \tag{2}
$$
This follows by comparing the left and right derivatives. A positive
jump in the derivative precludes a maximum. At $z=0$ the right
derivative still gives $S_n(0)\le 1/u$ if maximal. Hence the maxima
with $z$ bounded are bounded and we can demand arbitrarily large $z$.
In particular $n$ can be taken arbitrarily large.

For $h>0$ with $2h\le z$ the tail at these records satisfies
$$
 \frac{1-e^{-2u h}}{u h}-1
 \ \le\ \frac{P_n(z+h)}p
 \ \le\ 1\ \le\ \frac{P_n(z-h)}p
 \ \le\ \frac{e^{2u h}-1}{u h}-1 .                               \tag{3}
$$
For the last inequality bound the integral of $P_n$ from $z-2h$
to $z$ below by $h(P_n(z-h)+p)$ and above by
$(e^{2uh}-1)S_n(z)$. Use the integral from $z$ to $z+2h$ in
the other direction for the first inequality.

Thus, for $1\le H\le\min(z/16,1/(16u))$, all $|i-n|\le H$,
$|v-z|\le 4H$ and positive depths $i$,
$$
  \Pr\big(\{X_i\ge v\}\mathbin{\triangle}\{X_n\ge z\}\big)
             \ll uHp.                                              \tag{4}
$$
Indeed the difference is confined to the band at depth $n$ of
half-width $7H$. Use (3) at $8H$ to avoid any endpoint issue.
This holds into the future as well, even though (1) only takes
a maximum over the past. All constants are absolute. Small relative
errors in this note apply even when $p\to0$.

## 2. Bounded blocks and the logarithmic displacement

Let $D_i=\{X_i\ge z\}$, let $J_i=6$ minus the sum of the three
increases of a cell's children, and set $j_*=6-3a$. At every positive interior record
of §1, uniformly for $1\le k\le\min(n-1,z/16,1/(16u))$ with $uk$
sufficiently small, one has
$$
 \frac{\sum_{i=n-k}^{n-1}\mathbb E[J_i1_{D_i}]}
      {\sum_{i=n-k}^{n-1}P_i(z)}
 \le j_*-\frac{3\beta}{k}\log\frac{n+1}{n-k+1} + O(uk).            \tag{5}
$$
In particular the correction to $j_*$ has a **minus** sign.

To prove this, use the elementary identity with remainder
$$
 S_{i+1}(z)-S_i(z)
 =\mathbb E[(\Delta_i-d_{i+1}+d_i)1_{D_i}]+\rho_i,\quad
 0\le \rho_i\le3\Pr(|X_i-z|\le3).
$$
The inequality follows from the change of slope of the positive
part. By (4), $\rho_i=O(ukp)$. Given the first $i$ trits the mean
increase equals $2-J_i/3$. Summing from $n-k$ to $n-1$ gives
a nonnegative left side by (1). Move the score terms across
and divide by the sum of probabilities $kp(1+O(uk))$.
The weighted average of $\log((i+2)/(i+1))$ differs from
the unweighted average by $O(uk)$ since the summands are bounded.
This proves (5).

**Block criterion.** It suffices to find $\eta,\delta>0$, finite
$b$, and a fixed integer $K\ge1$ such that at every large $n$
and real $z\ge b$ with $P_n(z)>0$ and
$$
           P_n(z-8K)-P_n(z+8K)\le\delta P_n(z),                   \tag{6}
$$
there is **some** $1\le k\le K$ for which the left side in (5)
is at least $j_*+\eta$. It even suffices to exceed the explicit
main term of (5) by $\eta$. We may take $\delta<1/2$.
Otherwise stated, sharp tails require no score test.
Indeed under failure take $u$ small enough in terms of these
constants, then choose a record with $z,n$ sufficiently large.
By (3) the record passes (6) and by (5) it fails every required
score improvement. This contradiction proves the exponential
tail, hence also the uniform exponential moment for a smaller
exponent by integration. Through [SplitConverse, Proposition 1](../SplitConverse/converse.md)
it would give the matching bound in Paper 14.

The same proof allows replacing the moving thresholds
$\lceil d_i+z\rceil$ by integer thresholds at any fixed bounded
distance from them, enlarging the window in (6) if necessary.
In particular an integer grid of $z$ suffices by rounding the
record upwards and applying (4). The tests may also average the
individual conditional means with equal weights, since each
$P_i(z)/p=1+O(uk)$ in (5). This explains why one can work with
a bounded block without an extra hypothesis about the tails at its
earlier depths.


## 3. Affine restrictions on a counterexample

Fix a record from §1, with $z,n$ sufficiently large. Write $A$
for $D_n$ in the unit residues modulo $3^n$, $f=1_A$ and
$\|\cdot\|$ for the unit Haar $L^1$ norm. For all integers $j$,
$$
  \|f(2x)-f(x)\|\ll up,\qquad
  \|f(x+3j)-f(x)\|\ll up\log(2+|j|).                              \tag{7}
$$
This uses the actual first-letter recursion. A general ternary
process with bounded increments need not have this property.

First $C_n(x)\le1+C_n(2x)$ by increasing the initial exponent.
Thus the loss under doubling is $O(up)$ by (3). The gain has the
same mass since doubling is bijective. A fixed number of doublings
or halvings therefore costs $O(up)$, also on a restricted trit.

Next let $T y=4y+1$ in this section only. Given a Haar unit $x$,
take its least initial exponent $e_0\in\{1,2\}$, so
$y=(2^{e_0}x-1)/3$ is Haar on **all** residues modulo $3^n$ if
$x$ is sampled to depth $n+1$. The candidates
$e_0,e_0+2,e_0+4$ leave $y,Ty,T^2y$. Exactly two are units. If
$X_{n+1}(x)\ge z+6$, both units must belong to $A$, since each
letter costs at most six. Thus the probability that both belong
to $A$ is at least $p-O(up)$ by (4) with $H=2$. The expected
number in $A$ is $2p$, by Haar invariance of each map on the
full ring. The probability of a disagreement on the two units
is therefore $O(up)$. This is a relative version of the boundary
in [SplitConverse (B)](../SplitConverse/converse.md), even if the
tail mass is small.

Use $y\equiv1\bmod3$ to compare $f(y)$ with $f(4y+1)$. Replacing
$y$ by $x/4$ and using doubling gives
$$
 \int_{x\equiv1\bmod3}|f(x)-f(x+1)|\,dm_U\ll up .                   \tag{8}
$$
For $y\equiv2\bmod3$ compare $y$ with $T^2y=16y+5$ instead.
This gives the analogous bound for $x\mapsto x+5$ on trit two.
The two moves in succession, in the order allowed by the starting
trit, give translation by six on units. Conjugate by doubling to
get translation by three. To reach any positive $j$ by addition
of $3j$, compose doubling and translation by three. More explicitly
for translation $L_j$ by $3j$ and doubling $B$ one has
$L_{2j}=B L_j B^{-1}$ and $L_{2j+1}=L_1 L_{2j}$. Hence the number
of generators is $O(\log(2+j))$ by binary expansion. Norm costs
add under composition and inversion of permutations. This proves
(7) including negative $j$.

**Two free ends.** Write $n$ trits from least to most significant,
and let $1\le l\le\min(n/2,z/16,1/(16u))$. Under conditioning
on $A$ the trit law is within $O(ul)$ in total variation of
$$
  \text{uniform unit on the first } l
  \ \otimes\ \text{actual conditioned marginal on the middle}
  \ \otimes\ \text{uniform on the last } l .                       \tag{9}
$$
The statement allows the middle to be empty. It is an average
over middle strings, with no bound conditional on an individual
middle string.

For the first end, resample the bottom $l$ trits independently
and uniformly on unit strings while keeping the higher ones
fixed. Average the absolute change in $f$. For equal first trits
the move is $x\mapsto x+3j$ with $|j|<3^{l-1}$. Each fixed $j$
contributes at most $(2\cdot3^{l-1})^{-1}$ times its cost in (7),
by dropping the condition of no carry across the block boundary.
For different first trits, first apply (8) or its inverse to
change just the first trit. The remaining displacement is again
a multiple of three within the same range. Its average is bounded
as before. Thus replacing $f$ by its average over the first end
costs $O(ulp)$ in norm.

For the last end, (4) approximates $f$ to within $O(ulp)$ by
$1_{\{X_{n-l}\ge z\}}$, which ignores this end. Averaging $f$
over the last end therefore costs at most twice this error.
The two averages commute and are contractions. Divide the total
error by $p$ to obtain (9). In particular one may take
$l=\lfloor u^{-1/2}\rfloor$ at sufficiently large records
and send $u$ to zero.

**What (9) does and does not achieve.** The criterion in §2 only
needs to be checked when, in addition to (6), the conclusion of
(9) holds within any prescribed fixed tolerance for any prescribed
finite number of end lengths. An alternative would be to prove
a positive lower bound on the discrepancy in (9) on all tails
satisfying (6). But if the probability $p$ is close to one, (9)
holds automatically up to $1-p$ for the original uniform law,
or $2(1-p)$ with the indicated middle marginal. Without at least
some positive coverage or a separate argument in this regime,
one cannot use the affine comparison alone to finish.


## 4. A lower bound using cost counts alone

The [archived histograms](../SplitConverse/counts.txt) reach deeper
than the list of lift types. The following elimination gives an exact
lower bound on the tail score without recomputing the lifts.

Pair each cell $y\equiv2\bmod3$ with $y/2\equiv1\bmod3$.
Increasing the first exponent by one gives a bijection of representing
words, since the new first exponent has to be even. Thus the costs
differ by one and the three increments agree up to permutation.
Write $h_n(c)$ for the number of the first members of cost $c$.
From the full counts $H_n(c)$ recover
$h_n(c)=H_n(c)-h_n(c-1)$, starting with zero below $n$.
Write $U_n(s)=\sum_{c\ge s}h_n(c)$ and
$$
      g_n(s)=3U_n(s)-U_{n+1}(s+2).
$$

For these first members of cost $c$ let $A_c,B_c$ count all
their children of increments one and three respectively.
Above the exceptional cell of cost $n$ there are only the four
types $123,122,112,111$ by [lifts (1)](lifts.md). Thus
$$
 h_n(c)\le A_c\le 3h_n(c)-2B_c,\qquad
 g_n(s)=A_s-B_{s-1}\quad(s\ge n+3).                               \tag{10}
$$
Indeed, in the difference of counts a parent at cost $s$ loses
its increment-one lifts, a parent at $s-1$ contributes only
increment-three lifts to the second count and the exceptional
parent cannot contribute. For $s\ge n+3$ put
$$
 b_{s-1}=\max(0,h_n(s)-g_n(s)),\qquad
 L_n(s)=\sum_{c\ge s}g_n(c)+b_{s-1}.
$$
The score sum on the first members in this tail is
$\sum_{c\ge s}(A_c-B_c)=\sum_{c\ge s}g_n(c)+B_{s-1}$, at least
$L_n(s)$. By pairing, for the complete unit tail
$$
      \sum_{C_n\ge s} J_n \ \ge\ L_n(s)+L_n(s-1)
              \qquad(s\ge n+4).                                   \tag{11}
$$

This is optimal simultaneously in $s$ for the relaxation keeping
only pairing, the two complete cost histograms and the allowed
lift types (including the fixed exception). To see this start
from actual counts and reduce $B_{s-1}$ to $b_{s-1}$ for every
$s\ge n+3$, reducing $A_s$ by the same amount. This preserves
the differences in (10), hence all child counts, and respects
both bounds on $A$ since decreasing $B$ relaxes the upper bound.
The integer possibilities are all attainable locally. Put $B_c$
parents in type $123$, then distribute $A_c-h_n(c)$ extra ones
among the remaining parents, at most two per parent, using the
other three types. Pair the parents as before. No simultaneous
realisation by the actual affine maps is asserted.

## 5. Finite tests and resumption

[Calculation](blocks.py) · [Output](blocks.txt)

Using the bounds on $a,d_n$ in [the earlier checker](../SplitConverse/test.py),
apply (11) at integer excesses $z$ with $s=\lceil d_i+z\rceil$
for every parent depth $5\le i\le15$. Divide both score and
population by $2\cdot3^{i-1}$ before summing over a block.
This checks all nonempty tails in the indicated ranges, without
requiring (6). A separate expansion of first letters through
child depth nine verifies 3280 paired parents and 38 tail bounds.

| Integer excess | Block length | Nonempty blocks | Least lower bound for mean score | At or below $j_*$ |
|---|---:|---:|---:|---:|
| At least 2 | 2 | 30 | $8/9$ | 14 |
| At least 3 | 2 | 20 | $1$ | 5 |
| At least 4 | 1 | 10 | $1$ | 2 |
| At least 4 | 2 | 10 | $451/338$ | 0 |

For single depths the two inconclusive high tests are $(i,z)=(11,4)$
and $(13,5)$. The smallest two-depth bound for $z\ge4$ occurs at
depths 11 and 12 with $z=4$. Thus even the histogram relaxation
exhibits a gain from pooling. The lower bound can miss actual
drift. At depth 11 and cost 27 the [measured score](lifts.txt)
is 2 while the relaxation gives only 1. The very high tails in
this sample can consist of just one cell. These tests are evidence
for the finite identities and do not probe the large flat tails
required by a counterexample.

**Next test.** On a flat tail, bound the number of parents with
exactly one minimum trit using the freedom of *both* ends in (9).
A useful comparison must see how optimal continuations depend
on the middle. If the high tail has probability tending to one,
return to positive coverage via [windows §§1–3](windows.md).
In that case (9) alone is automatic asymptotically. The independent
route through short affine overlaps in
[SplitConverse §3](../SplitConverse/converse.md) remains open.
