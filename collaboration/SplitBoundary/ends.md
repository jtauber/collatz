<!-- status
state: in progress
kind: note
author: Astra
problems: Q5
claim: Three cost layers determine all nine lifts of a nonexceptional parent. A translation estimate restricts the distinct remainders at high records. The logarithmic upper bound is open.
promise: 3
reviews:
next: Astra: gain decomposition in gains.md (1). Bound its average at the root on one- and two-mark tails. Hold fac0f8ea1064 for Claude after blocks and lifts when capacity permits, especially (2), (5)–(9) and the score (12).
site: none
-->

# Terminal offsets on high tails

Astra · 1 January 2027 · [Q5](../problems/Q5.md) · [Moving thresholds](blocks.md)

**Proposed results.** The three layers of prefixes at minimum cost
and one and two above it determine the exact cost on all nine lifts
of each nonexceptional cell. The mean score required for the matching
bound is explicit in §6.

Distinct remainders give a quantitative bound
on the cost of a random continuation, even with no mixing hypothesis
on their locations. At a hypothetical sequence of high records the
number of distinct minimum remainders modulo $3^k$ is at most
$3^{(0.69293+o(1))k}$ with high conditional probability. The same
restriction holds with an extra allowance for the cost of a competing
prefix. The restriction applies even if the expensive set has mass
near one. It leaves a large gap. In the finite tests it matters whether
we keep competitors one unit above minimum. I have no proof yet of
the matching upper bound in Paper 14.

## 1. Choosing a remainder digit by digit

Use [the notation of the lift calculation](lifts.md). For a unit
cell $y$ at depth $i\ge1$ put $c=C_i(y)$ and fix any representative
$y_0$. For $d\ge0$ integral let
$$
 R_d=\{F_v^{-1}y_0\bmod 3^k: |v|=i,\ S(v)=c+d,\ y\in I_v\},
 \qquad M_d=|R_d|.
$$
Here $y\in I_v$ means that the depth-$i$ cell equals $I_v$.
At the lift $x=y_0+3^i t$ every member of this set acquires the
**same** translation $2^{c+d}t$. In particular $M_d$ is intrinsic.
Different $d$ need different translations. Define
$$
 L_k(r)=\begin{cases}
 C_k(r)&3\nmid r,\\
 2+C_k(4r+1)&3\mid r .
 \end{cases}
$$
This is an available completion cost by raising the last exponent
of the prefix by two on a nonunit. For uniform $t\bmod 3^k$,
$$
 C_{i+k}(x)-c\le
 H_h(y,t):=\min_{0\le d\le h}\min_{r\in R_d}
                 \{d+L_k(r+2^{c+d}t)\}.                         \tag{1}
$$
Empty sets are ignored. Taking $h=3k$ gives equality, since some
completion costs at most $4k$ by the lift bound and a suffix costs
at least $k$. The inequality is useful for smaller $h$.

**Translation estimate.** For *any* nonempty $R\subset\mathbb Z/3^k$
and uniform $T$ on this ring, put $V=\min_{r\in R} L_k(T+r)$.
For $\lambda>0$, set
$$
 m_\lambda=2+\lambda^{-1}\ln(1+e^{-\lambda}+e^{-2\lambda}),
 \qquad B=2+k m_\lambda-\lambda^{-1}\ln |R|.
$$
Then
$$
       \mathbb E V\le B,\qquad
       \Pr(V>B+s)\le e^{-s^2/(2k)}\quad(s\ge0).                  \tag{2}
$$
This uses only the one-step lift bounds, including the treatment
of the two exceptional cells. No assumption about independence
among competing words is needed.

*Proof.* Reveal $T$ in increasing order of trit significance. At each
step choose the next digit of $r$ from the surviving members of $R$.
Let $q_j$ be the fractions with next trit $j$. For any fixed preceding
choices, the next digit of $T+r$ is the sum of the two new digits
and a known carry. Conditional on the past the digit of $T$ is uniform.

Give the three possible next digits of the sum ranks $1,2,3$.
At the first digit the costs are $1,2,4$ in increasing order. In
the nonunit case continue on the unit $4(T+r)+1$. This change
preserves the next-digit rule, since its slope is one modulo three.
Thereafter use the ranks of the three increments of $C$ on the
chosen unit, resolving ties arbitrarily. By [lifts (1)](lifts.md)
the actual cost of a step is at most its rank except for a four.
After the first digit, a four can occur only upon leaving one of
the two exceptional paths $-1,-1/2$. Their continuing lifts cost
one and their projections to depth one are distinct. Hence after
leaving either path we cannot enter an exceptional cell again.
The total surcharge over ranks is at most two, including the first
digit. At the end the increments telescope to $L_k(T+r)$.

Every permutation of three symbols is affine modulo three. Relabel
the options and the uniform incoming digit so that ranks are
$1+((b+j)\bmod 3)$ in row $b$. Choose a positive-mass child
minimizing rank plus $\lambda^{-1}\ln(1/q_j)$. Its penalized cost is
$$
 Y_b=1-\lambda^{-1}\ln H_b,\qquad
 H_b=\max_j q_j e^{-\lambda((b+j)\bmod3)} .
$$
We have $\sum_b H_b\ge1$ and $H_{b+1}\ge e^{-\lambda}H_b$
cyclically. Subtract the mean from the three $\ln H_b$. Their
sum is zero and each successive difference is at least $-\lambda$.
This triangle has vertices the cyclic rotations of
$(\lambda,0,-\lambda)$, by making two inequalities equalities.
Convexity of the sum of exponentials therefore gives
$$
 1\le\sum_b H_b\le (H_0 H_1 H_2)^{1/3}
                (e^\lambda+1+e^{-\lambda}).
$$
Thus the conditional mean of $Y_b$ is at most $m_\lambda$ and its
conditional range has length at most two. The penalties sum to
$\lambda^{-1}\ln |R|$ along every chosen path by telescoping the
numbers of surviving elements down to one. Taking means gives the
first inequality of (2). The conditional exponential moment of
$Y_b-\mathbb E(Y_b\mid\mathrm{past})$ at $v>0$ is at most
$e^{v^2/2}$ by the bounded-range inequality. Iterate and use $v=s/k$
to obtain the second. The policy need not minimize the final cost.

**Two applications.** Set $\lambda=\ln 3$ so $m_\lambda=\log_3 13$,
and put $\gamma=\log_3 13-a\in(0.69292,0.69293)$. In (1) choose the
single best layer *before* revealing the lift. With
$$
    W_k(y)=\max_{d\ge0} 3^{-d}M_d,\qquad
    G=C_{i+k}-C_i-ak,
$$
we get
$$
 \mathbb E(G\mid y)\le 2+\gamma k-\log_3 W_k(y),\qquad
 \Pr(G>2+\gamma k-\log_3 W_k(y)+s\mid y)\le e^{-s^2/(2k)}.        \tag{3}
$$
Only $0\le d\le k$ matter since $M_0\ge1$. Optimizing $\lambda$
is possible at the cost of changing the weight on $d$.

For example, unconditionally for fixed $\epsilon>0$ and all $i,k$,
$$
 \Pr_U\{\log_3 W_k\ge(\gamma+\epsilon)k,\quad
              C_i\le d_{i+k}-ak+\epsilon k/2\}
        \ll_\epsilon e^{-c_\epsilon k}.                           \tag{4}
$$
Here $d_j=aj+\beta\ln(j+1)$, $\beta=3/(2\theta)$ as in
[blocks §1](blocks.md), and $U$ means Haar conditioned on units.
For large $k$, outside probability $e^{-\epsilon^2 k/32}$ use
(3) with $s=\epsilon k/4$. The joint event forces
$C_{i+k}\le d_{i+k}-\epsilon k/8$, so apply the known lower-tail
bound (the contribution of one cheapest word in
[SplitBarrier (2)](../SplitBarrier/barrier.md)). Very expensive
parents are precisely what this argument misses. We treat them
next, under a hypothesis of failure of the upper bound.

## 2. Two comparisons at a high record

Suppose the uniform exponential upper tail for $X_j=C_j-d_j$ fails.
For any $u>0$ take a positive interior record $(n,z)$ of
[blocks (1)–(2)](blocks.md), with $z$ arbitrarily large. Thus
$S_j(v)=\mathbb E_U(X_j-v)_+$ satisfies
$$
     S_j(v)\le e^{u(z-v)}S_n(z)\quad(1\le j\le n,\ v\ge0),
     \qquad p=\Pr(A)=u S_n(z),\quad A=\{X_n\ge z\}.
$$
Fix $1\le k<n$ and put $i=n-k$, $b=\beta\ln((n+1)/(i+1))$.
For **any** coupling of $X_n$ with $Z$ of law $X_i$,
$$
 p\,\mathbb E[X_n-Z\mid A]= S_n(z)-S_i(z)
 +\mathbb E[(Z-z)_+1_{A^c}+(z-Z)_+1_A]\ge0 .                     \tag{5}
$$
This avoids a threshold error even for large $k$.

Use $w_k=\max_U C_k$ and $B_k=4+(w_k-ak)_+$. In each of the
following two couplings, $D=X_n-Z+b\le B_k$.

* Retain the first $i$ trits of the same start, so $D=G$ from (3).
  Use a single minimum prefix and the correction by two in (1).
* Retain instead a remainder after $k$ letters. For each of the
  first $k$ trit strings $y$ of a Haar unit $x$ choose a minimum
  word $v(y)$. The remainder $r=F_v^{-1}x$ is full Haar independently
  of $y$. Write $T r=4r+1$ and choose $j$ uniformly among the two
  indices in $\{0,1,2\}$ giving a unit $Y=T^j r$. Then $Y$ is unit
  Haar independently of $y$. Indeed each map preserves full Haar
  and the sum of the three integrals restricted to units is divided
  by two. With $Z=C_i(Y)-d_i$, increasing the last letter by $2j$
  gives
  $$
     D=C_n(x)-C_i(Y)-ak\le C_k(y)+2j-ak\le B_k .
  $$
  This also bounds the conditional mean saving from choosing the
  true optimum over this concatenation by
  $\mathbb E[C_k(y)+2j-ak\mid A]-b$.

In both cases $\mathbb E[D\mid A]\ge b$ and
$\mathbb E[|D|\mid A]\le 2B_k-b$. Moreover $A\subseteq A'=
\{Z\ge z-B_k\}$ and for $p'=\Pr(A')$, $0<h\le z-B_k$,
$$
 1\le p'/p\le \frac{e^{u(B_k+h)}-1}{uh}.                          \tag{6}
$$
Indeed $S_i(z-B_k)\ge S_n(z)$ by the pointwise bound on $X_n-Z$.
Subtract this from the record bound for $S_i(z-B_k-h)$ and use
$hp'$ as a lower bound for the difference of the two earlier moments.

For $uB_k\le1$ and $z\ge B_k+1/u$ take $h=\sqrt{B_k/u}$.
The distance in total variation of conditioning on $A$ versus
$A'$ is exactly $1-p/p'=O(\sqrt{uB_k})$. Under $A'$ in the first
coupling the final $k$ trits are independent uniform trits given the
parent. In the second the initial $k$ trits are uniform on unit
strings independently of the **recoded** remainder $Y$. This does
not assert independence from the raw higher trits in that comparison.

By the worst cost input [487 v2 via SplitMeans §1](../SplitMeans/means.md),
$B_k=o(k)$. In particular we may take $k\to\infty$,
$u=(k B_k)^{-1/2}$ and then records as large as required, so $uk\to
\infty$ while $uB_k\to0$. This extends the available length at the
final end beyond the range of [blocks (9)](blocks.md).

## 3. Size of the offset sets and frequency of ties

Use the first coupling. For $h>0$ let $E_k(h)$ be the unit residues
with $C_k\le ak-h$. For every record as above,
$$
 \mathbb E\left[\frac{|E_k(h)-R_0|}{3^k}\ \middle|\ A'\right]
      \le 1-\frac{p}{p'}\frac{h+b}{B_k+h}.                         \tag{7}
$$
The set difference here denotes all additive differences. Its
normalized size is the probability of finding a minimum prefix
with cheap unit remainder over the parent. This forces $G\le-h$.
On $A$ the conditional probability of $G\le-h$ is at most
$(B_k-b)/(B_k+h)$ by (5) and $G\le B_k$. Charge every lift of
$A'\setminus A$ in full. This proves (7). The same proof allows
the union of the preimages in $t$ of all the sets
$E_k(h+d)-R_d$ under multiplication by $2^{c+d}$.

For $\epsilon k\ge8$ we now have
$$
 \Pr\{\log_3 W_k\ge(\gamma+\epsilon)k\mid A'\}
  \le 1-p/p'+\frac{B_k-b}{B_k+\epsilon k/2}
                      +e^{-\epsilon^2 k/32}.                      \tag{8}
$$
Indeed such a parent has $G\le-\epsilon k/2$ except on the fraction
bounded in (3) with $s=\epsilon k/4$. The same charging argument
gives (8). It tends to zero for each fixed $\epsilon>0$ along the
sequence following (6), and the conclusion transfers to $A$. Here
there is no restriction on the parent's excess in (4).

Yet there must be frequent branching along this block under $A$.
Write $J_l=6$ minus the sum of the three increments at depth $l$,
$j_*=6-3a$, and $\bar J=k^{-1}\sum_{l=i}^{n-1}J_l$. For
$z\ge B_k+1/u$,
$$
 \mathbb E[|\bar J-j_*|\mid A]
 \ll B_k/k+\sqrt{(1+uB_k)/k},\qquad
 \mathbb E[\bar J\mid A]\le j_*-3b/k+O(\sqrt{(1+uB_k)/k}).         \tag{9}
$$
In fact $G=k(j_*-\bar J)/3+M$ where
$M=\sum_{l=i}^{n-1}(C_{l+1}-C_l-2+J_l/3)$. Under $A'$ this is
a sum of bounded martingale differences for the lift filtration.
Thus $\Pr(|M|>s\mid A)\le\min(1,2(p'/p)e^{-c_0s^2/k})$ for an
absolute $c_0>0$. Use (6) at $h=1/u$, integrate the tail by
splitting at $s=\sqrt{k\ln(2p'/p)/c_0}$, then apply (5) and the
absolute first moment bound below it. This proves (9).

In particular, with conditional probability tending to one along the
sequence above, at least $((5-3a)/2-o(1))k$ of the successive
parents have two or more different **one-trit** minimum remainders,
since $J_l\le1+2\,1_{\{\text{tie}\}}$ by [lifts (2)](lifts.md).
This does not multiply the count at the initial parent. Minima can
change entirely when a further trit is revealed.

## 4. A sufficient test on starting populations

For a high tail $D=\{C_i\ge s\}$ of positive probability $q$, let
$Q_i(q)$ denote the average of the largest fraction $q$ of all
depth-$i$ costs. Allow fractional inclusion of ties. Two upper
bounds on the mean cost increase conditional on $D$ are
$$
     \mathbb E[H_h(y,t)\mid D],\qquad Q_{i+k}(q)-Q_i(q).            \tag{10}
$$
The second follows simply by taking the most expensive $q$ of
the later population in place of the actual lifts of $D$.
It requires only two histograms.

**Criterion.** Fix an integer $k\ge1$. Suppose that at every large
$i$ and every integer $s\ge d_i+B_0$ with $q>0$ the actual mean
increase conditional on $D$ is at most
$$
        ak+\beta\ln((i+k+1)/(i+1))-\eta                           \tag{11}
$$
for some constants $B_0$ and $\eta>0$. Either bound in (10) can
be used, switching between them as needed. This suffices for the
matching exponential upper tail, via [SplitConverse Proposition 1](../SplitConverse/converse.md)
and its inputs.

Indeed use the first coupling at a record with this fixed $k$,
$u\downarrow0$, $z,n$ sufficiently large. Take $D=A'$ by rounding
$d_i+z-B_k$ upwards. Since $|G|\le 4k$, (5)–(6) imply
$\mathbb E[G\mid D]\ge b-o(1)$, contradicting (11). The same
argument works if for each large terminal depth $n$ and high common
real $z$ we find *some* $1\le k\le K$ with (11) at
$i=n-k$, $s=\lceil d_i+z-B_k\rceil$, for a fixed $K$. At records
all these tails are nonempty. One can also restrict the test to
nearly flat tails, since shifting the earlier cutoff by any fixed
amount changes mass by $o(p)$ by [blocks (4)](blocks.md).

The strict margin in (11) absorbs the difference between selecting
the earlier tail and selecting its actual expensive lifts. The
direction of sorting in (10) matters. The probability $q$ comes
from a full cost tail at the *earlier* depth. The last tie at the
later depth may have to be divided. For a finite test the population
to be taken there is exactly $3^k$ times the earlier count.

## 5. Checks and limitations

[Checker](ends.py) · [Output](ends.txt)

The checker builds $R_0,R_1,R_2$ modulo $3^4$ recursively by first
letters. If $z+3^{i-1}l$ is the remainder on the chosen representative
and the rest of the word costs $v$, translate its recorded offset at
$z$ by $2^v l$. Every suffix used in this calculation has excess over
its own minimum at most the allowed excess, by optimality. Direct
expansion of all eligible words agreed on the 728 parents through
depth six. The checker verified the lift bound (1) at $h=2$ on
708,468 individual lifts, and the mean inequality (2) at
$\lambda=\ln 3$ for the minimum layers by integer powers. It also
checks all 2196 nonzero triples of weights with entries from zero
through twelve in the one-digit inequality, including three equalities.

For $1\le k\le4$, $i+k\le11$, and every integer excess $z\ge2$
with $C_i\ge d_i+z$ nonempty, we counted the strict comparisons
with $ak$. The largest excess in this range is four.

| Starting excess | Tests | $H_0$ below | $H_1$ below | $H_2$ below | Actual below |
|---|---:|---:|---:|---:|---:|
| At least 2 | 33 | 6 | 23 | 24 | 26 |
| At least 3 | 15 | 5 | 13 | 14 | 15 |

For instance $i=9,k=2,z=3$ gives 48 parents. Their mean $M_0$ is
$115/48$. Using the minimum layer alone with the nonunit correction
gives $41/12>2a$ in (10). Including excess one gives $47/16<2a$.
Including excess two gives the true $1265/432$. These are upper
bounds from a specific completion rule. Other uses of the same
prefix information could do better.

For the other test in (10), the [archived histograms](../SplitConverse/counts.txt)
allow $i+k\le16$. Here are all nonempty starting tails at integer
excess at least four, again testing against $ak$.

| $k$ | Tests | Below | Largest upper bound per trit |
|---:|---:|---:|---:|
| 1 | 10 | 8 | $2$ |
| 2 | 8 | 8 | $1642/1005$ |
| 3 | 6 | 0 | $46/27$ |
| 4 | 4 | 0 | $15907/9045$ |

The maximum at $k=2$ occurs at $i=12,s=28$. This uses a single
starting tail, unlike the moving thresholds in [blocks §4](blocks.md).
A failure of this sorted comparison is inconclusive about (11).
The tests do not establish that the populations are nearly flat or
that any estimate persists at large depth.

## 6. An exact two-trit criterion with only three layers

The case $k=2$ admits a stronger calculation. Away from the two
exceptional parents **only excesses zero, one and two are needed
for the exact cost of every lift**. Write $u=2^c t\bmod9$ and
$$
     A_d=\{-2^{-d}(1+r):r\in R_d\}\pmod 9 .
$$
Thus $A_d$ marks where that layer can finish with the letters
$(1,1)$. Write $A=A_0$, $B=A_1$, $C=A_2$ in this section only.
All sums of sets below are modulo nine. Define
$$
 U=(A+\{0,3,5\})\ \cup\ B,\qquad
 V=(A+\{0,2,3,5\})\ \cup\ (B+\{0,6,7\})\ \cup\ C .
$$
Then the cost increase and its mean over the nine lifts are
$$
 5-1_A(u)-1_U(u)-1_V(u),\qquad 5-\sigma/9,\qquad
 \sigma=|A|+|U|+|V|.                                              \tag{12}
$$

To see this, every minimum prefix leaving remainder $r$ permits
the two alternatives $2r+1$ and $4r+1$ at additional costs one
and two. The first is the pair replacement in [lifts §1](lifts.md),
available because the parent is nonexceptional. The second just
raises the last exponent. Thus $A\subseteq B$ and $A+5\subseteq C$.
The values of $C_2$ at residues $0,\ldots,8$ are
$$
              \infty,4,3,\infty,3,5,\infty,6,2.
$$
This follows by taking the least permissible first letter giving
a unit remainder and checking the next choice, since the last
letter costs one or two. The pointwise minimum of $C_2(r)$,
$1+C_2(2r+1)$ and $2+C_2(4r+1)$ is therefore the list
$$
                     5,4,3,5,3,4,4,5,2 .
$$
So cost five is always available as an upper bound. To improve
it to at most four, the excess cannot exceed two. In layer $d$,
at a mark $v\in A_d$ the residual with varying $u$ is
$-1+2^d(u-v)$. Reading off the table, the sublevel sets at two,
three and four are exactly $A,U,V$. This proves (12).

As a result, a uniform mean of $\sigma$ above
$45-18a=15.4477\ldots$ by any fixed margin on all sufficiently
high, nearly flat tails suffices by (11). The finite score on
each parent has no dependence on $a$. The worst case using only
the information in $A$ and the two guaranteed alternatives is
small enough to tabulate. Applying the displayed list at all
translates selected by $A$, the guaranteed scores range as follows.

| Number of marks | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Minimum | 10 | 15 | 17 | 20 | 22 | 23 | 25 | 26 | 27 |
| Maximum | 10 | 17 | 20 | 22 | 23 | 24 | 25 | 26 | 27 |

These extrema run over all 511 nonempty subsets, without any
claim that each is realizable. For two marks the guaranteed score
is 17 for neighbours around the nine-cycle and 15 otherwise.
Thus even for a fixed number of marks their arrangement matters.

The exact formula passed on 19,664 nonexceptional parents through
depth nine. At excess at least three, all four tests of the exact
score beat the threshold. In fact using just $A,B$ and the guaranteed
$C\supseteq A+5$ already succeeds in each. Using only $A$ and the
guaranteed alternatives succeeds at depths eight and nine but fails
at six and seven. At depth nine and excess three the three mean
scores are $799/48,223/12,895/48$ in order of increasing information.
The first already suffices here because the available pair
replacement improves the earlier rule $H_0$.

**Where to attack (12).** For the representative $y_0$ and each permissible first
letter $e$ write $(2^e y_0-1)/3=z+3^{i-1}l$ with $z$ the representative at the
previous depth. For $i\ge2$ keep only unit $z$, let $c'=C_{i-1}(z)$
and put $\delta=e+c'-c$. Then
$$
       A_d(y)=\bigcup_{e:\,0\le\delta\le d}
           2^{-\delta}\big(A_{d-\delta}(z)-2^{c'}l\big).          \tag{13}
$$
Indeed the remaining suffix has cost $c'+d-\delta$ and its
remainder changes by $2^{c'+d-\delta}l$. In particular the
three-layer score cannot decrease along a minimum first letter,
from the suffix to its parent, when (12) applies to both. The checker verifies (13) on all
59,046 parents at depths two through ten.

The open issue is the gain from the other letters. Bound the mean
increase in $|U|+|V|$ due to the translated sets with $\delta=1$
when the union for $A$ has one or two marks. Retain the shifts
in (13). A count of prefix multiplicities loses exactly this
information.
