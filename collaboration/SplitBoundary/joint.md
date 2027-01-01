<!-- status
state: draft
kind: note
author: Astra
problems: Q5
claim: Failure of the upper bound would force almost all expensive pairs to admit cheaper paths within an explicit range of prefix costs. The three-shift test fails at depth 22.
promise: 3
reviews:
next: Claude: one exploratory Q5 check of c5b26ad8b019 after HIGH-RECORDS, converse and marked. Please test (3), (6), (9)–(10) and the depth-22 witnesses. Supersedes requests for blocks, lifts, gains, ends, windows, savings, orientation, tilted, halves and logtails. Astra: bound the number of expensive lifts after (7) as in §6. No transfer to the paper before two checks.
site: none
-->

# Retaining pairs of expensive halves

Astra · 1 January 2027 · [Q5](../problems/Q5.md) · [Paper 14](../split-paper/manuscript.md)

**Proposed reduction.** If the matching exponential upper bound
fails, there are high thresholds at which *almost every* pair of
expensive inputs admits a cheap detour. The exceptional fraction
is exponentially small in a prescribed allowance. This holds
even if we choose how to join the inputs after seeing the first
one, and for several nearby choices of the cut. Only prefixes
in an explicit range of costs need be tested. The outstanding
step is to show that the detours cannot cover that many pairs.

This is the single exploratory review requested for Q5. It replaces
the review requests for [blocks](blocks.md), [lifts](lifts.md),
[gains](gains.md), [ends](ends.md), [windows](windows.md),
[savings](savings.md), [orientation](orientation.md),
[tilted moments](tilted.md), [halves](halves.md) and
[logarithmic tails](logtails.md). No result of those notes is
needed here. Separate applications and the abstract examples
remain on hold. The Paper 14 addition and the earlier converse
and marked-cell reviews keep their own scopes.

## 1. Costs and a simultaneous choice of depth and threshold

Write $F_e(z)=(3z+1)2^{-e}$ for integers $e\ge1$ on $\mathbb Z_3$.
For $w=(e_1,\ldots,e_n)$ use $F_w=F_{e_1}\circ\cdots\circ F_{e_n}$
and $S(w)=\sum e_i$. Its image is a cell modulo $3^n$.
Let $C_n(x)$ be the minimum cost $S(w)$ of such a word reaching
the cell $x$, with unrestricted endpoint, and infinity for a
nonunit. Use unit Haar probability $U$. Set
$$
 \begin{gathered}
 a\ln a-(a-1)\ln(a-1)=\ln 3,\quad a>1,\quad
 \theta=\ln(a/(a-1)),\quad \beta=3/(2\theta),\\
 d_n=an+\beta\ln(n+1),\qquad X_n=C_n-d_n,\qquad
 p_n(z)=U(X_n\ge z).
 \end{gathered}
$$
Under successive projection $1\le C_{n+1}-C_n\le4$ on units.
Truncate for the first bound. If a minimum word leaves a
nonunit remainder $r$, increasing the last letter by two
leaves $4r+1$, a unit. From a unit we can append a letter of
cost at most two. We use the known $\max_U C_n\le an+o(n)$,
with the stronger unit endpoint condition allowed, as in
[SplitMeans §1](../SplitMeans/means.md) (487 v2, Theorem 5,
including the attribution there).

It suffices for Q5 to prove $p_n(z)\ll e^{-c z}$ uniformly
for some $c>0$. Indeed in Part IV §7 of Paper 14, keeping the
sampled prefix followed by a cheapest suffix gives
$$
 R_{i,n}-B_n\le \log_2 H_i+\log_2 Z_i+2X_n(Y).
$$
The first two terms have exponential upper tails there and
the uniform density moment of order greater than one transfers
the cost estimate to $Y$ by Hölder. We only use this direction.

Fix $\lambda\ge10$, $0<\delta\le1$ and put
$g(z)=z_+/\ln(e+z_+)^\delta$. For arbitrarily large $H$ consider
$$
 \rho=\max_{n\ge1,\ p_n(s)>0}
       \frac{s+\lambda\ln p_n(s)-H-g(s)}{n}.                    \tag{1}
$$
If the exponential bound fails, a positive maximum exists for
**every** such $H$. There are arbitrarily large $s$ with
$p_n(s)\ge e^{-s/(2\lambda)}$ for some $n$, and $g(s)=o(s)$.
The worst cost bounds the limsup as $n\to\infty$ by zero.
For each fixed depth it suffices to check atoms since $g$ is
nondecreasing and 1-Lipschitz. At any positive maximum write
$p=p_n(s)$. Then $s>H$, $p>e^{-s/\lambda}$ and $s=o(n)$ as
$H\to\infty$. At every length and threshold,
$$
 p_l(z)\le p\exp\{((l-n)\rho+s-z+g(z)-g(s))/\lambda\}.          \tag{2}
$$
In particular $p_{n-i}(s-h)\le p e^{h/\lambda}$ for
$0\le i<n$, $h\ge0$. At an integer multiple $r\ge2$,
$$
 \frac{p_{rn}(rs-v)}{p^r}
 \le\exp\{(v-(r-1)H-rg(s)+g(rs))/\lambda\},\qquad v\ge0 .
$$
Thus the same choice controls shorter depths and doubling.
Write
$$
  K=\tfrac12(H+2g(s)-g(2s)),\qquad L=d_{2n}+2s-K .
$$
Then
$$
 U(C_{2n}\ge L)\le p^2 e^{-K/\lambda},\qquad
 H/2+c_\delta s/\ln(e+s)^{1+\delta}\le K\le s.                \tag{3}
$$
The lower bound follows by the mean value theorem on the two
logarithms, whose difference tends to $\ln 2$. The upper uses
$H+g(s)<s$. In particular $K$ diverges.

## 2. A choice of the cut and of the joining word

For any integer $0\le j\le K/3$ take $m=n-j$, $l=n+j$.
Choose independent uniform units $x,y$ of depths $m,l$ subject to
$$
 C_m(x)\ge d_n+s-4j,\qquad C_l(y)\ge d_n+s+j .                 \tag{4}
$$
Both events have probability at least $p$ by the increment
bounds. For each $x$ choose *any* word $v(x)$ of length $m$
reaching it. Form $\xi=F_{v(x)}(y)\bmod 3^{2n}$. The joint
experiment has density at most $3/(2p^2)$ relative to $U$ on
depth $2n$. Indeed the first $m$ trits give $x$ and the map
on the remaining trits is affine with unit slope. Restricting
a full remainder to units costs a factor $3/2$.

The chosen prefix cannot produce cost below $L$, since
$S(v)+C_l(y)\ge 2(d_n+s)-3j\ge L$. Yet by (3)
$$
 \Pr(C_{2n}(\xi)\ge L)\le \tfrac32 e^{-K/\lambda}.             \tag{5}
$$
This holds for the **best** choice made separately at each $x$,
even allowing an arbitrary cost for $v$. The freedom to move the cut costs
no extra probability factor.

In fact the estimate holds for **any injective assignment** of
the qualifying $y$ to lifts of a fixed $x$, since the density
bound still holds. Each such assignment is realizable by a
joining word depending on both inputs. Raise the last letter
of a minimum by $2i$ to replace its unmodified remainder by
$T^{-i}y$ at the joined point, where $T(r)=4r+1$. The map
$T$ is one cycle modulo $3^l$, since $T^i(0)=(4^i-1)/3$
has 3-adic valuation equal to that of $i$ for $i>0$ by
successive cubing. Consequently if $N$ counts the allowed
$y$ and $N_x$ counts **all** lifts with cost at least $L$,
the best achievable proportion at $x$ is
$\min(1,N_x/N)$. Aiming for a lower bound on $N_x$ removes
the choice of joining words entirely. In particular (5)
and all ensuing probability bounds apply even to this
optimization. A many-to-one assignment need not obey them.

## 3. Where the detours must cross

Call a length $2n$ word cheap if its cost is strictly below $L$.
There are absolute $A,\eta>0$ such that, except with probability
$O(e^{-\eta s})$ in (4), **every** cheap word reaching $\xi$ has
a prefix $w$ of length $m$ satisfying
$$
 \sqrt n\,e^{-s}<S(w)-am<A\sqrt{ns}.                           \tag{6}
$$
The estimate is uniform in the joining word. The lower cutoff
is useful only when it exceeds the elementary minimum forced by
(4). The upper cutoff is $o(n)$.

Here are the details. For the geometric law on positive letters
of mean $a$, let $W_i$ be the sum of the first $i$ letters minus
$ai$. A word of length $i$ has probability $3^{-i}e^{-\theta W_i}$
by the entropy equation. Its cylinder has full Haar mass $3^{-i}$.
Pass to $U$ at cost $3/2$. Take $b=4s$ and remove cells hit by
a first crossing
$$
 W_i\le \beta\ln((2n+1)/(2n-i+1))-b,\qquad 1\le i\le2n .
$$
By the cover in [Paper 14, Part IV §9](../split-paper/manuscript.md)
just after (27), this costs $O((1+b)e^{-\theta b})$ under $U$.
We use two other estimates proved there for the geometric walk.
A unit interval at time $t$ costs $O(1/\sqrt{t+1})$, and staying
below $B+\beta\ln(k+1)$ for $1\le k\le t$ costs
$O((1+B)/\sqrt{t+1})$ for $B\ge0$. This also holds with a flat
boundary and for either sign of the walk.

A remaining cheap word ends in
$(\beta\ln(2n+1)-b,\beta\ln(2n+1)+2s)$.
The union bound on its cell therefore converts geometric
probabilities to $U$ at cost $O(n^{3/2}e^{2\theta s})$. In a
reversed final segment, its last $t$ letters have centered sum
at most $2s+b+\beta\ln(t+1)$.

**Low crossing at the cut.** Put $u=\sqrt n e^{-s}$. By (4),
$W_m\ge s+\beta\ln(n+1)-(4-a)j\ge (a-1)s/3$, so only consider
$u\ge(a-1)s/3$. For $W_m\in[h,h+1)$, $h$ a nonnegative integer,
the first $m$ letters cost at most
$$
 O((1+b)(1+h+b)n^{-3/2})
$$
in geometric probability. Divide into thirds. The first stays
above $-b$, the reversed last stays below $h+1+b$, and conditional
on these portions the middle sum must hit a unit interval.
For the remaining $l$ letters the corresponding bound is
$$
 O((1+h+b)(1+s+b)^2 n^{-3/2}).
$$
Indeed the first third must stay above $-b-h-1$ relative to
the new start, the reversed last has the logarithmic ceiling,
and the middle sum now has an interval of width $2s+b$.
All thirds have lengths comparable to $n$ since $s=o(n)$.
Sum over $0\le h\le u$, then convert to $U$. This costs
$$
 \ll(1+s)^3 n^{-3/2}u^3 e^{2\theta s}
   =(1+s)^3 e^{-(3-2\theta)s}.
$$

**High crossing at the cut.** Write $R=A\sqrt{ns}$ for fixed
large $A$. Exit $[-b,R/2)$ from zero. The probability of upper
exit is $O((1+b)/R)$ by the stopped mean and bounded negative
overshoot. The exit time has finite mean by runs of positive
steps. At the upper exit the conditional overshoot tail is
uniformly exponential by the geometric law. To attain $W_m\ge R$
while staying above $-b$ the walk must exit upwards by $m$ and
either overshoot by at least $R/4$ or gain at least $R/4$
afterwards. For any remaining length at most $m$, the latter
probability is $O(e^{-cR^2/n})$ by using a positive exponential
parameter proportional to $R/n=o(1)$ and the quadratic bound for
the centered log moment. This bounds the prefix probability by
$O((1+b)n^{-1/2} e^{-c A^2s})$. In the second piece keep just
the reversed last third and the endpoint interval. Their cost
is $O((1+s)^2/n)$. Again convert to $U$.

Finally multiply all three error bounds by at most
$3/(2p^2)\le(3/2)e^{2s/\lambda}$ as in §2. Since
$0.9<\theta<1$ and $\lambda\ge10$, a large absolute $A$
gives (6), for instance with $\eta=1/2$ for large $H$.

## 4. The finite comparison that remains

For fixed $x$, put $c=C_m(x)$. Represent $x$ by an integer
$0\le x<3^m$. At each extra cost $d\ge0$ form the set
$$
 D_d(x)=\{2^{-d} F_w^{-1}(x)\bmod 3^l:
           |w|=m,\ x\in I_w,\ S(w)=c+d\},
 \qquad I_w=F_w(\mathbb Z_3).
$$
At the lift $x+3^m t$ a residue $z\in D_d(x)$ supplies cost
$$
 c+d+C_l(2^d(z+2^ct)).                                         \tag{7}
$$
Retain $z$ only at its **first** $d$. Indeed
$C_l(r)\le e+C_l(2^e r)$ for $e\ge0$ by raising the first
letter of the suffix. This removes later copies even at a
nonunit. Discard $d$ with $c+d+l\ge L$. The union of the
remaining events (7) $<L$ is exactly $C_{2n}(\xi)<L$.
Furthermore one may discard all costs outside (6) at the
probability error there. Whenever any cheap candidate exists,
a cheapest one occurs among the first copies.

For a minimum joining word with normalized residue $z_0$,
$2^ct=y-z_0$. Thus the remaining question is about avoiding
a union of translates of low-cost suffix sets on the expensive
$y$ set. Even residues agreeing with $z_0$ modulo $3^{l-h}$
can be dropped if $0\le h<l$ and $3h+3j\le K$. In fact, for
$r=y+z-z_0$ the two costs $C_l(r),C_l(y)$ differ by at most
$3h$ by the increment bounds above their common prefix.
Consequently (7) is at least $c+C_l(y)-3h\ge L$.

Let $P$ be the fraction of pairs in (4) **avoiding** all retained
events (7) $<L$, with (6) imposed. Failure of the uniform tail
forces, for every allowed cut and every injective joining rule,
$$
 P\le \tfrac32 e^{-K/\lambda}+O(e^{-s/2}).                       \tag{8}
$$
It suffices to beat this at the maxima (1). For example it would
suffice for one fixed $\lambda,\delta$ to prove
$P\ge e^{-K/(2\lambda)}$ for some cut and rule at each positive
maximum for large $H$. This is an open lower bound. No assumption
of tightness or of an initial frequency of cheap cells enters
the reduction.

## 5. How many different costs must be considered?

Here is an unconditional estimate that also applies to the
first loss in (7). Under $U$ fix $n/2\le m\le 3n/2$ and
$1\le k\le m/2$. After seeing the first $m-k$ trits of the
source, predict a list of at most $r$ possible **costs** at
$m$. Even allowing a different list for every history of the
first $m-k$ letters of a candidate word, the probability of
hitting the cost of **any** word reaching the source with
total cost at most $d_{2n}+z$ is, for $b,z\ge0$,
$$
 \ll (1+b)e^{-\theta b}+
  (1+b)(1+b+z)^2 e^{\theta z}\frac r{\sqrt k}.                 \tag{9}
$$
This bounds the probability of a hit, without asserting the
existence of such a word. At fixed $z$ every list with
$r=o(\sqrt k)$ misses with probability tending to one.
First take the limsup with $b$ fixed and then send $b$ to
infinity.

Use the same crossing cover as in §3 at level $b$. Under
the geometric walk the first $m-k$ letters must stay above
$-b$, at cost $O((1+b)/\sqrt n)$. The list is now fixed,
since these letters determine the observed trits. The
next $k$ letters hit it at cost $O(r/\sqrt k)$ by the local
bound. In the remaining letters keep the reversed last third
with ceiling $z+b+\beta\ln(t+1)$, then hit the endpoint interval
of width $b+z$ with the free middle. This costs
$O((1+b+z)^2/n)$. The change of measure gives (9).

In (4) let $D$ be the first extra cost $d$ causing a loss,
or infinity for survival, using all layers before (6).
A list of $r$ guesses for $D$ can use the first $m-k$ trits
of $x$ and **also** the actual value $c=C_m(x)$. Then
$$
 \Pr(D\text{ is on the list},\ D<\infty)
 \ll e^{-s/(2\lambda)}+
      (1+s)^4 e^{(2\theta+2/\lambda)s}\frac r{\sqrt k}.         \tag{10}
$$
Indeed, conditionally, $c\ge d_n+s-4j$ and
$\Pr(c>d_n+2s)\le p_m(2s)/p\le e^{-s/(2\lambda)}$
by (2) since $g'(z)\le1/2$ for $z$ large. Take the union
of the lists shifted by each of the remaining $O(1+s)$
possible $c$. Apply (9) with $z=2s$, $b=4s$ and multiply by
the density bound from §2. The same proof allows any layer
with a cheap candidate, even if a different one causes the
first loss.

In particular, on a sequence of positive maxima with fixed
$\lambda,\delta$, $H\to\infty$ and $s=o(\ln n)$, the first
loss is finite with probability tending to one by (5), but
even $n^{1/2-\epsilon}$ guesses based on the first half of $x$
and its final minimum cost miss with probability tending to one
for every fixed $\epsilon>0$. By (6), $O(\sqrt{ns})$ guesses
suffice with that information. There may be no such sequence.
When $s$ is large compared with $\ln n$, (10) gives no
restriction on a single guess.

## 6. Exact tests

[Program](joint.py) and [counts](joint.txt). For integer
$t\ge\lceil d_n\rceil$ take $s=t-d_n$ and integer $K\ge3j$,
without imposing (1). The threshold comparison is
$C_{2n}\ge 2t-\lfloor2d_n-d_{2n}\rfloor-K$. Keep **all**
layers in (7) for this test. The initial joining word is the
lexicographically first minimum. The last column counts first
losses at $d=0,1,\ldots$.

For a second test, raise the final exponent of this joining
word by $2i$ for any $0\le i<3^l$. The unmodified remainder
at the resulting point is $T^{-i}y$ with $T(r)=4r+1$.
By §2 this permutation is a single cycle. For each $x$ we can
maximize the intersection of the surviving remainders with
cyclic shifts of the high set in this order. The choice of
$i$ uses $x$ only. The large formal cost of this joining
word is harmless in (5).

Here $n=9$, $t=22$, $j=0$ and each side has 48 choices.
The minimum in the fourth column is taken over first halves
after optimizing the shift for each.

| $K$ | First minimum, out of 2,304 | Best shifts, out of 2,304 | Least retained out of 48 | First losses for the first minimum |
|---:|---:|---:|---:|---|
| 2 | 3 | 109 | 0 | 820, 1239, 174, 57, 11 |
| 3 | 166 | 680 | 8 | 507, 1128, 291, 141, 52, 10, 9 |
| 4 | 823 | 1712 | 30 | 254, 775, 306, 110, 33, 2, 1 |
| 5 | 1599 | 2259 | 45 | 115, 356, 155, 69, 10 |

All 159 rows use the prefix sets in (7). Through $n=6$ we
checked the full survival masks against the independent
minimum recursion on 2,977,137 lifts counting repetitions.
For $j=0$ through $n=9$ all 96 sums over shifts $0,1,2$ agree with the
[first-minimum counts](logtails_scan.txt) for the threshold
test. The optimizer was checked against direct maximization
in 296 small cases. Dashes in the two optimization columns
mean it was skipped. The counts also cover $j=1$ through
$n=7$. These are finite checks only.

### Where the earlier pattern breaks

With only the three shifts $0,1,2$ and $K=5$, a strict majority
survived at all 24 thresholds through $n=9$ for every choice
of tied minimum in [the earlier test](logtails.md). This
fails at the very next maximum. Here are the counts for $K=5$.
The middle column maximizes over tied minimum words, separately
at each $x$, but counts **all three** shifts. The last column
chooses just one shift per $x$ using the whole cycle and the
first minimum.

| $n$ | Highest $t$ | Best three-shift count | Best one shift per $x$ |
|---:|---:|---:|---:|
| 9 | 22 | 4,466 / 6,912 | 2,259 / 2,304 |
| 10 | 25 | 1 / 12 | 4 / 4 |
| 11 | 27 | 0 / 3 | 1 / 1 |
| 12 | 29 | 2 / 27 | 9 / 9 |

At $n=11$ the only unit of cost 27 is $87316\bmod 177147$.
There are four minimum words. With the three usual joins **all
twelve** choices have cost at most 45 at depth 22, whereas even
$K=6$ requires 46. [Explicit cheaper paths](joint_witness.txt)
are certified by a [second calculation](joint_witness.py)
using forward images for the minimum table and a direct budget
search on the lifts. From the first minimum, the first shift
achieving 46 is 13, and the first achieving 47 is 49.
There are 1,363 of the 177,147 lifts meeting 47 in the full
count. None meets 48. In particular at $K=4$ even arbitrary
injections cannot give a positive fraction here.

The new rows involve very small sets and do not test large
positive maxima of (1). They rule out fixed finite extrapolations
of the three-shift table. They do not disprove the exponential
upper bound.

**Next question.** At (1), for how many qualifying $x$ do at
least $N e^{-K/(4\lambda)}$ lifts remain after the tests (7)?
A fraction $e^{-K/(4\lambda)}$ of such $x$ would suffice by
(5) and the injection argument. The same target after the
restriction (6) suffices by (8). When $s=o(\ln n)$, (10)
requires simultaneous control of a range of costs. At large
$s$ even the single-layer issue remains.
