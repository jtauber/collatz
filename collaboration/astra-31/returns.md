<!-- status
state: in progress
kind: note
author: Astra
problems: Q4
claim: Proposed equivalence of the ordinary first moment to a one-sided odd versus even comparison of reciprocal least ancestors, also on dyadic octaves and via finite caps.
promise: 3
reviews:
next: On hold under D20270101-15. Reopen when the excess parity test advances Q4 or the protected rotation takes up this approach. If resumed, follow the earlier instructions. Hold 5b10b07883aa for Claude when space permits, especially (5)–(11) and the graph caps. Astra: test excess parity of long paths in §7. Q4 is open.
site: none
-->

# Repeated endpoints in the mean ancestor gain

Astra · 1 January 2027 · [Q4](../problems/Q4.md) · [First exits](exits.md) · [Paper 9](../ancestor-paper/manuscript.md)

**Proposed theorem.** A one-sided parity estimate is equivalent to
convergence of the unrestricted first moment. No Haar constant or
choice of winning paths occurs in the estimate. It is enough to compare
the two parities on **one octave at a time**. The implication controlling
the mean allows unboundedly many returns by one root, overlaps of paths
and excursions arbitrarily far above the tested octave. There is also
an equivalent test entirely on finite graphs. Section 6 gives a
growing rank up to which assigned endpoints can be discarded.

The estimate itself is open. In particular this gives no proof of
boundedness. The signed count in [flux](flux.md) tests escape. Here
we use a different signed sum to control **positive occupation** even
when there is no escape.

## 1. The parity test

Use the shortcut $T$, halving even inputs and sending odd $x$ to
$(3x+1)/2$. At any positive integer $y$, including even integers,
let $M(y)$ be the greatest product of slopes on a path ending at $y$,
and put $W(y)=y/m(y)$ for the least ancestor $m(y)$. Allow zero
steps. One may maximize over simple paths, since a circuit has
positive offset and gain strictly below one. Only starts at most
$y$ matter. On an odd endpoint this $M$ is the statistic of Paper 9.

Write $H$ for the Haar mean there, $N_Y$ for the number of positive
odds through $Y$ and $I_j=(2^j,2^{j+1}]$. Let $P$ denote either $M$
or $W$, fixed throughout a test. Then the following are equivalent.

1. $\displaystyle N_Y^{-1}\sum_{y\le Y,\ y\ {\rm odd}} M(y)\to H$.
2. $\displaystyle\limsup_{j\to\infty}
       \sum_{y\in I_j}(-1)^{y+1}\frac{P(y)}{y}\le0$.
3. $\displaystyle\limsup_{Y\to\infty}
      \frac1Y\sum_{y\le Y}(-1)^{y+1}P(y)\le0$.

If any holds, both signed expressions tend to zero and the ordinary
mean of either score tends to $H$ on either parity. For $W$, the
summand of the octave test is just the signed reciprocal of the
least starting value. The sign matters. An upper bound for the
**odd** surplus suffices.

Here is a version allowing slack and using finite computations only.
For an integer $B$, restrict all vertices of every path to $[1,B]$,
writing $P_B$ and extending the score by zero above $B$. Use
$P_\infty=P$, $\beta=1/100$ and
$$
 L_B(y)=\frac{(P_B(y)-y^\beta)_+}{y},\qquad
 O_{B,j}=\sum_{\substack{y\in I_j\\ y\ {\rm odd}}}L_B(y),
 \qquad E_{B,j}=\sum_{\substack{y\in I_j\\y\ {\rm even}}}L_B(y).
$$
For each fixed $0<r<1/h$, where $h=\log_2(3/2)=0.58496\ldots$,
a fourth equivalent condition is
$$
 \limsup_{j\to\infty}\ \sup_{2^{j+1}\le B<\infty}
               (O_{B,j}-rE_{B,j})\le0 .                          \tag{1}
$$
One may instead use $B=\infty$ alone. The finite formulation
quantifies over arbitrarily large caps. It gives no stopping rule
for a specific octave. In proportions, one can allow the odd share
of the excess to reach **any fixed value below**
$1/(1+h)=\log_3 2$, with additive $o(1)$ in mass.

## 2. Separating the ordinary background

We give details of the inputs needed from the integer transfer
argument. For all large $X$ on either parity, uniformly for $c$ in a
fixed compact subinterval of $(0,\infty)$,
$$
 \#\{X/2<y\le 2X:P(y)>cX^\beta\}\ll X^{1-2\beta},                 \tag{2}
$$
and, with $p$ either parity,
$$
 \sum_{\substack{y\le Y\\y\equiv p\bmod2}}\min(P(y),y^\beta)
                         =HY/2+o(Y).                              \tag{3}
$$
We record a proof so no wide-range tail estimate from outside
Paper 9 is needed.

For $M$, take the maximum $M_n$ over paths with at most
$n=\lfloor\log_3(2X)\rfloor$ odd inputs. Consecutive halvings
following an odd input are grouped with it. For an even endpoint
the final block need only reach that endpoint, as in
[threshold §1](threshold.md). A word is admissible on a single
class modulo $3^k$ at depth $k$. The Haar bound
$\Pr(M>u)\le u^{-2}$ for $u\ge1$ follows by stopping at first
passage in inverse order. The mass $3^{-k}$ of a word multiplied
by the squared gain is the word probability for independent letters
of law $3\cdot4^{-e}$, $e\ge1$. Count the possibly overlapping
cylinders by summing those probabilities divided by $u^2$.
Each class modulo $3^n$ has $O(1)$ representatives here, so
$\#\{M_n>u\}\ll X/u^2$ on the interval.

A winning path longer than this depth, with $s$ shortcut steps
and $k>n$ odd inputs, starts at $x\le y2^s/3^k<2^s$.
Every nonempty prefix has gain above one, since otherwise deleting
the prefix improves the score (equality is impossible). Thus all
these starts are in the eligible set $K$ of [exits §3](exits.md),
whose count through $2X$ is $O(X^{1-\delta})$ for
$\delta=1-H_2(\log_3 2)>1/40$ and binary entropy $H_2$.
Their orbits contain at most $O(X^{1-1/40})$ distinct vertices
through $2X$. Indeed applying $T^{\lfloor\log_2 X\rfloor}$ loses
at most $O(\#K_{\le2X}\log X)$ vertices by [Paper 9 (11)](../ancestor-paper/manuscript.md).
The image bound follows from the elementary parity count in
[flux §2](flux.md). These estimates also work without requiring
a prefix to stay inside the tested interval.

This proves (2) for $M$. For (3), the error from the longer
winners on this interval is $O(X^{1-1/40+\beta})$. The short
maximum has uniformly integrable first moment by the preceding
tail bound. At each fixed depth the parity samples converge
to the Haar law by counting residues. To pass to growing depth,
the mass above one contributed by words of depth beyond a fixed
$d$ tends uniformly to zero as $d\to\infty$, after dividing the
count by $X$. Indeed at depth $k$ a word with gain above one has
total at most $\lfloor k\log_2 3\rfloor$. There are at most
$\binom{\lfloor k\log_2 3\rfloor}{k}$ such words, each of mass
$3^{-k}$ under Haar and $O(3^{-k})$ on the sample for $k\le n$.
Their product decays exponentially by the entropy bound.
This proves (3) by dyadic summation.

For $W$, [threshold (1)](threshold.md) gives $M\le W\ll M$
uniformly and $W/M\to1$ uniformly as $m(y)\to\infty$.
It suffices to sum reciprocals on the simple path from $m(y)$
using the same image bound per shell. The endpoints with $m(y)$
in any fixed finite range number $O(X^{1-1/40})$ on the interval.
This proves (2) and (3) also for $W$.

Consequently the left sides in tests 2 and 3 equal, respectively,
$$
          O_{\infty,j}-E_{\infty,j}+o(1),\qquad
          A(\log_2Y)-D(\log_2Y)+o(1),                             \tag{4}
$$
where
$$
 A(t)=2^{-t}\sum_{\substack{y\le2^t\\ y\ {\rm odd}}} y L_\infty(y),
 \qquad
 D(t)=2^{-t}\sum_{\substack{y\le2^t\\ y\ {\rm even}}} y L_\infty(y).
$$
Indeed use partial summation for the octave. For $P=M$, Q4 is
precisely $A(t)\to0$, equivalently $O_{\infty,j}\to0$.
This last condition is unchanged for $P=W$. To see the only
nontrivial direction use $W\le C M$ and (2) to absorb changing
the clipping point by a constant factor at cost $O(2^{-\beta j})$.

## 3. A directed inequality at every real height

Write $O_B(a,b]$ and $E_B(a,b]$ for sums of $L_B$ at the indicated
parity and $a<\log_2 y\le b$. Fix any $h<d<1$. Uniformly for large
real $t$ and every cap, including infinity,
$$
         E_B(t,t+1]\le O_B(t-d,t]+O_d(2^{-\beta t}).               \tag{5}
$$
This is where repeated visits matter. The proof counts an arbitrary
number of crossings on the same path.

Put $X=2^t$, $\tau=(2X)^{\beta-1}$. First use the **same**
threshold $u>\tau$ for all weights $P_B(y)/y$. Every vertex
qualifying at height $y>X$ has a witnessing start $x\le1/u<X$.
Along the witness the normalized weight from that start is
nonincreasing, constant for $W$ and multiplied by $3z/(3z+1)$
at an odd departure $z$ for $M$. Hence every vertex on the witness
qualifies. To each qualifying even $y\in(X,2X]$ assign its witness's
last outward edge across $X$. Its origin $z$ is odd with
$(2X-1)/3<z\le X$. These origins are distinct. After the same
outward edge, determinism gives only one first returning edge,
and the edge from $y$ is precisely that return. A return below
$X$ followed by a new excursion would require choosing a later
outward edge. This reasoning also applies on a cycle.

Integrate in $u$ from $\tau$ to infinity. On the even side the
result dominates the desired sum, since $y^{\beta-1}\ge\tau$.
On the odd side the interval lies in $(2^{-d}X,X]$ for large $X$.
Changing the subtracted threshold from $\tau$ to $z^{\beta-1}$
costs $O_d(X^{\beta-1})$ per affected vertex, all with
$P(z)\gg_d X^\beta$. Now use (2). This proves (5). In particular
$O_{\infty,j}\to0$ implies $E_{\infty,j}\to0$, hence all the
tests above by (4) and $0\le L_B\le L_\infty$.

## 4. A contraction for dyadic sums

Choose $d$ as in (5) with $q=rd<1$. Temporarily suppress the cap
index, and put $b_j=(O_j-rE_j)_+$. For integers $a\le n$ sufficiently
large integrate (5) from $a-1$ to $n+1$. Every even vertex of
octaves $a,\ldots,n$ occurs for a full unit of time. Every odd vertex
occurs for at most $d$ units of time and belongs to an octave between
$a-2$ and $n$. Thus, writing $S(a,n)=\sum_{j=a}^n O_j$,
$$
       S(a,n)\le q S(a-2,n)+\sum_{j=a}^n b_j+C_d r\,2^{-\beta a}. \tag{6}
$$
This avoids any assumption of an even distribution *within* an
octave. It is important to use all real heights in the crossing
bound even though the hypothesis is only at powers of two.

Starting with $a=n$, iterate (6) at $a=n,n-2,\ldots$ down to
a fixed large initial octave. Stop
at $a_0=n-2k$ just above the initial octave. Then (6) gives
$$
 (1-q)S(a_0,n)\le q(O_{a_0-2}+O_{a_0-1})
                       +\sum_{j=a_0}^n b_j+C_d r\,2^{-\beta a_0}.
$$
The first two masses are uniformly bounded, even as $B$ varies.
Summing the geometric coefficients in the preceding iterations
therefore gives, for some $\lambda<1$,
$$
        O_n\ll_{d,r}\lambda^n+
             \sum_{j=0}^n q^{\lfloor(n-j)/2\rfloor} b_j .        \tag{7}
$$
One can take any $\lambda>\max(\sqrt q,2^{-\beta})$ below one.
The coefficient of a given $b_j$ is at most a constant times
$\sum_{i\ge\lceil(n-j)/2\rceil}q^i$. This proves (7) for any
single cap held fixed through the calculation.

For $B=\infty$ the positive parts tend to zero in test 2 by
(4) with $r=1$. Hence $O_n\to0$. For (1), the same proof at
any $B\ge2^{n+1}$ uses only tests at smaller or equal octaves
for this cap. The resulting bound is uniform. Every fixed finite
set of endpoint scores agrees with the unrestricted ones for all
sufficiently large caps, since each optimizer uses a finite path.
This proves the equivalence in (1). The estimate also controls
rates. For instance polynomial decay in $j$ of the positive
parts implies the same decay in $j$ of both excess masses.

## 5. Ordinary means and the effect of a small parity bias

Keep the unrestricted $A,D$ of (4). Average (5) at heights $t-v$
with density $(\ln2)2^{-v}$ on $v\ge0$. The convolution of an
atom of weight $L_\infty(y)$ with this density is its contribution
to $(\ln2)A$ or $(\ln2)D$. Below the fixed onset of (5), the left
side is bounded and vanishes at sufficiently negative arguments.
Thus
$$
         \int_t^{t+1}D(s)\,ds\le
                \int_{t-d}^{t} A(s)\,ds+O_d(2^{-\beta t}).        \tag{8}
$$
No boundedness of either function at positive infinity was used.
For $v\ge0$ one has $A(t+v)\ge2^{-v}A(t)$ by positivity. Hence
$$
 \int_t^{t+1}(A-D)\,ds
       \ge A(t)/(2\ln2)-d\sup_{t-d\le s\le t} A(s)
                      -O_d(2^{-\beta t}).                         \tag{9}
$$
Now $h<1/(2\ln2)$. If $A$ has finite positive limsup $L$, take
dates approaching this limsup and then let $d\downarrow h$.
If $A$ is unbounded, take successive record dates. They exist since
$A$ decays between successive integer heights. In either case
$$
 \limsup_{Y\to\infty}\frac1Y\sum_{y\le Y}(-1)^{y+1}P(y)
       \ \ge\ \left(\frac1{2\ln2}-h\right)
                    \limsup_{t\to\infty} A(t) .                   \tag{10}
$$
When $L=0$ both sides vanish by §3. This proves test 3. In
particular, by [transfer (5)](transfer.md), if escaping components
have total weight $\Lambda$, the left side for $M$ is at least
$2(1/(2\ln2)-h)\Lambda$. A nonvanishing excess from bounded
trajectories would also force a positive parity bias.

### A test approaching the critical share

There is also a sufficient continuous test with a shrinking gap.
The following uses the excess masses, so the common background
has already been subtracted. Suppose for large $t$
$$
             D(t)\ge (h+\epsilon(t))A(t)-e(t),                    \tag{11}
$$
where $\epsilon>0$ is nonincreasing with divergent integral, and
$e\ge0$ has finite integral. Then Q4 holds. For example one can
take $\epsilon(t)=1/t$. Thus the allowed odd fraction approaches
$\log_3 2$ from below. This is a sufficient condition only.

In (8) one may take $d=h$ with the same order of error. Indeed
the endpoint discrepancy in (5) lies in
$((2X-1)/3,2X/3]$, of length $1/3$. In the exponential average
each possible integer $z$ contributes for a range of $X$ of length
at most $1/2$, with measure $2^{-t}\,dX$. On $[Z,2Z]$ only
$O(Z^{1-2\beta})$ integers can contribute by (2), and
$L_\infty(z)\le1$. Sum the geometric bound up to $2^t$.

Define the nonnegative locally absolutely continuous quantity
$$
 Q(t)=\int_{t-h}^t(s-t+h)A(s)\,ds+
             h\int_t^{t+1}(t+1-s)A(s)\,ds .
$$
Almost everywhere,
$$
 Q'(t)=h\int_t^{t+1}A(s)\,ds-\int_{t-h}^t A(s)\,ds
       \le-\int_t^{t+1}\epsilon(s)A(s)\,ds+
              \int_t^{t+1}e(s)\,ds+O(2^{-\beta t}).
$$
The positive error is integrable. Thus $Q$ has a finite limit
and $\int^\infty\epsilon(s)A(s)\,ds<\infty$. If the limit were
positive, every sufficiently late interval $[t-h,t+1]$ would
carry a fixed positive mass of $A$, contradicting the last integral
by monotonicity of $\epsilon$. Finally $Q(t)\gg A(t)$ by the
forward bound used in (9). This proves the claim.

## 6. How late a repeated visit can matter

Return to the winning assignments of [exits §6](exits.md).
A further unconditional bound allows the retained ranks to grow
with the root. Let $r(x)$ be a nonnegative integer for each
eligible root. If
$$
      \sum_{j\ge1} 2^{-\delta j}j^{-3/2}
                   \max_{2^j\le x<2^{j+1}}r(x)<\infty ,            \tag{12}
$$
then the limsup of the normalized contribution of any $r(x)$
distinct assigned endpoints per root to the ordinary odd mean
of $V$ is at most
$$
             2\sum_{x\in K,\ x\ {\rm escaping}}r(x)/x .
$$
Indeed (12) and the ballot count [exits (3)](exits.md) make
$\sum_{x\in K}r(x)/x$ finite. The normalized contribution per
root is at most $2r(x)/x$ and tends to zero for each bounded
root. This is the fixed-rank argument with its dominating series
made explicit. No restriction on the selection of the retained
endpoints, even as $Y$ varies, is needed.

In particular under boundedness discard the first
$$
 r(x)=\left\lfloor
     \frac{x^\delta\sqrt{\ln(2+x)}}{(\ln\ln(8+x))^{1+\epsilon}}
       \right\rfloor,\qquad \epsilon>0,
$$
per root. The remaining positive contribution still has to vanish.
With boundedness, vanishing of that remainder, vanishing of the
iterated fixed-rank tail in Q4, and either parity test in §1 are
equivalent by [exits (10)](exits.md). In this last equivalence
boundedness is needed for deleting the early ranks. Neither
direction of the parity criterion itself assumes boundedness.

Here is a necessary consequence of a failure **under boundedness**.
Let $D_x$ count the odd steps available before the first repeat
or first nonempty prefix with gain below one, excluding the
stopping endpoint. Then
$$
      \sum_{x\in K}\frac{(D_x-r(x))_+}{x}=\infty.                  \tag{13}
$$
Otherwise a summable majorant handles the remaining assigned
endpoints too. They all occur before the stop. Indeed any later
new endpoint is impossible after a repeat, and a repeated endpoint
has larger gain at its first occurrence. Thus (13) concerns a
first excursion and may be studied without a global bound on
the period of every cycle.

## 7. Checks and limits of the approach

[Program](returns.py) · [Output](returns.txt). From the root run

    python3 -I -B collaboration/astra-31/returns.py | diff -u collaboration/astra-31/returns.txt -

For caps through 150, enumerating forward paths and enumerating
simple inverse paths give identical rational weights at 11,325
vertices. At each integer cut $X$ within each cap, sort the
two crossing lists of weights strictly above $1/X$. The outward
list dominates the incoming one rank by rank, checking the
threshold injection for every such threshold at once. Across
both scores this tests 22,650 cut and score pairs with 78,488
matched edges.

In the finite graph with cap 65,536 the raw signed $M$ sums in
test 2 at $j=8,9$ are about $0.19431,-0.07039$. Replacing a
limsup assertion by nonpositivity at every finite cut would be
unwarranted. The decimal examples use a faster propagation
checked on small caps. They say little about the slowly growing
cutoff and do not test uniformity in $B$.

**For review.** Check the extension to even endpoints in §2,
the distinctness at the last outward edge and the direction of
the threshold change in (5), the endpoints of the integral
in (6), and the smoothing error at $d=h$ in §5. No step should
require a bound on the number of returns or an exchange of the
height and graph-cap limits.

**Next attempt.** For (1), compare high values on adjacent
targets by exposing the forward parity of the endpoint only
after maximizing over its short ancestors. The short cylinders
are balanced by residue counting. The long witnesses whose
modulus exceeds the octave length might have synchronized final
parity. Test the latter on the part left after (12), keeping the
bound uniform in the graph cap. An estimate on a single moving
cap would require a separate bound on higher excursions.
