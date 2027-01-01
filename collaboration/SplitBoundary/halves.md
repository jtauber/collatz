<!-- status
state: in progress
kind: note
author: Astra
problems: Q5
claim: Exact equal-half identities for the mean and the matching exponential tail. At depth 18 no selection of a minimum first word gives a majority at allowance two on the extreme tail.
promise: 3
reviews:
next: Astra: bound the ordinary mean saving in (2) and separate which half is expensive in (4). Hold 12cba5ea7d2a for independent review when capacity permits, especially the direction of (2)–(3) and the all-ties computation in §6.
site: none
-->

# Joining two independent halves

Astra · 1 January 2027 · [Block savings](tilted.md) · [Q5](../problems/Q5.md)

**Proposed results.** At short blocks it is natural to seek a
*lower* bound on the savings from abandoning a fixed minimum
prefix. On equal halves there is a second route. An **upper**
bound, uniform over the scales, suffices. The input at infinity
is the known linear cost rate. This gives exact tests both for
the mean logarithmic correction and for the missing exponential
tail. Section 3 gives an alternative on the ordinary probability
space, using only the fraction of large savings when at least
one half is expensive. Controlling large savings without that
conditioning would give a stretched exponential. Section 5
explains the loss. None of the requisite bounds on the savings
has been established for all Collatz depths.

## 1. The experiment

Use $a,\beta,d_n=an+\beta\ln(n+1),C_n$ and unit Haar probability
$U$ from [tilted §1](tilted.md). At depth $2n$ sample a unit
and write $x$ for its first $n$ trits, least significant first.
Choose a minimum word for $x$, for example the lexicographically
first. Its remainder $r$ on the sampled lift is uniform on the
full ring modulo $3^n$, independently of $x$. Put $T r=4r+1$.
Choose $J$ uniformly among the two indices in $\{0,1,2\}$ for
which $T^Jr$ is a unit. The allowed pairs $(r,J)$ have equal
probability since $T$ cycles the trits. They map bijectively to pairs $(y,J)$ with
$y=T^Jr$ a unit and $J$ unrestricted. Thus $x,y,J$ are independent,
$y$ has the unit law and $J$ is uniform.
This is [ends §2](ends.md) at the middle cut.

Write $X_n=C_n-d_n$ for a generic centered cost and let
$X,Y$ be the two independent copies from $x,y$. Let $Z$ be
the centered cost of the sampled depth-$2n$ unit, of law $X_{2n}$.
Define
$$
 \begin{aligned}
 b_n&=2d_n-d_{2n}=\beta\ln((n+1)^2/(2n+1)),\\
 S&=C_n(x)+C_n(y)+2J-C_{2n}\ge0,\\
 W&=S-2J-b_n=X+Y-Z.                                             \tag{1}
 \end{aligned}
$$
Indeed adding $2J$ to the last prefix letter permits the chosen
suffix. We call $S$ the saving and $W$ the centered difference.
All results with a bounded allowance on $W$ are unchanged up to
four by using $S-b_n$. In particular $W\ge-b_n-4$. The joint law
need not be exchangeable in the two halves. Only $X,Y$ are
assumed independent.

Here are the only global inputs about the costs used below.
The worst-cost estimate in [SplitMeans §1](../SplitMeans/means.md)
gives $\sup X_n\le o(n)$. The crossing bound in
[SplitBarrier §1](../SplitBarrier/barrier.md) gives
$\Pr(X_n<-u)\ll e^{-c u}$ uniformly for $u\ge0$. Thus
$\mathbb E X_n\ge-O(1)$ and for fixed $t>0$
$$
 f_t(n)=t^{-1}\ln\mathbb E e^{t X_n}=o(n),\qquad
 f_0(n)=\mathbb E X_n=o(n).
$$

## 2. A dyadic inversion

For $t>0$ tilt the **two independent halves** by
$e^{t(X+Y)}$ divided by its mean. Write $\mathbb E_t$ for
this experiment. Define
$$
 D_t(n)=-t^{-1}\ln\mathbb E_t e^{-t W},\qquad
 D_0(n)=\mathbb E W.
$$
The following identities use exactly the same logarithmic
centering at each scale.
$$
 \begin{aligned}
 D_t(n)&=2f_t(n)-f_t(2n),\\
 f_t(n)&=\sum_{j\ge0}2^{-j-1}D_t(2^j n),\qquad t\ge0 .             \tag{2}
 \end{aligned}
$$
For $t>0$ the tilt cancels both half costs inside the expectation,
leaving $\mathbb E e^{t Z}$ divided by the product of the
two original moments. At zero use linearity. Sum the first
equality on successive doublings. The remainder after $r$
terms is $2^{-r} f_t(2^r n)\to0$. The negative parts are summable
by $D_t(m)\ge-b_m-4$, so convergence is absolute.
The inversion starts at every positive integer $n$, including
odd starting values.

**Consequences.**

* The sharp estimate $\mathbb E C_n=d_n+O(1)$ is equivalent to
  $\mathbb E S\le b_n+O(1)$ for all $n$, since $\mathbb E(2J)=2$.
  Indeed an upper bound on $D_0$ gives the same upper bound on
  $f_0$ by (2). The converse uses the uniform lower bound on $f_0$.
* The matching exponential upper tail is equivalent to
  $$
  \inf_n\mathbb E_t e^{-tW}>0                                    \tag{3}
  $$
  for **one** fixed $t>0$. Use (2) exactly as at zero since
  $f_t\ge f_0$. A uniform exponential upper tail gives a bounded
  positive exponential moment at a smaller exponent by integration.
  In the other direction use Markov. The equivalence for split
  likelihoods uses [SplitConverse §1](../SplitConverse/converse.md).
* In particular it would suffice that
  $\mathbb E_t S\le b_n+O(1)$ by Jensen, or that under this
  product tilt a fixed positive fraction of savings are at most
  $b_n+O(1)$. The latter does not require any upper bound on
  the remaining savings. Conversely if the matching tail holds,
  for sufficiently small $t>0$ both sufficient conditions follow.
  Indeed the uniform positive moment at a larger exponent bounds
  $\mathbb E_t(X_++Y_+)$, and Hölder with the unweighted lower
  tail of $Z$ bounds $\mathbb E_t Z_-$. Use (1) and Markov
  on $W_+$.

The analogous identity for the logarithmic saving $\Sigma$ of
[tilted (6)–(7)](tilted.md) is
$D_t(n)=\Sigma-b_n-t^{-1}\ln K$ at $i=k=n$ there.
The direction of the test in (3) matters. The short-block test
compares a new depth with a smaller one and asks for enough
saving. Here a large $f_t(n)$ forces at least one $D_t(2^j n)$
as large, since the weights in (2) sum to one. In particular
if the upper bound fails then for every $t>0$ the two-half test (3)
fails along a sequence, on which $W\to+\infty$ in probability
under the product tilt. At $t=0$ failure of the upper bound on
the mean forces unbounded $\mathbb E S-b_n$.

## 3. A conditional fraction in the ordinary experiment

Here is a test avoiding the product tilt. Let $p_n(u)=\Pr(X_n\ge u)$
and $A_u=\{\max(X,Y)\ge u\}$. It is enough to have

1. $\mathbb E S\le b_n+O(1)$ uniformly, and
2. for some $K<\infty$, $c,\eta>0$, whenever $u$ is sufficiently
   large and $p_n(u)>e^{-c u}$,
   $$
           \Pr(W\le K\mid A_u)\ge 1/2+\eta .                      \tag{4}
   $$

In fact the first hypothesis can be replaced by uniform tightness
of the upper tails. The pair of hypotheses is also necessary for
some choices of constants. Under an exponential upper tail one
can make the exceptional range $p_n(u)>e^{-cu}$ empty by choosing
$c$ small enough and $u$ sufficiently large. The first hypothesis
then follows from §2.

**Proof.** Reduce $\eta$ if necessary to lie in $(0,1/4)$.
By independence the probability of $A_u$ with one half below
$-B$ is at most $2p_n(u)\Pr(X_n<-B)$ for $u>0$.
Choose $B$ fixed so this is at most $(\eta/2)\Pr(A_u)$.
We may increase $K$ so $D=B+K\ge1$. On the retained part of
(4), $Z=X+Y-W\ge u-D$. Hence
$$
 p_{2n}(u-D)\ge (1/2+\eta/2)(2-p_n(u))p_n(u)
                     \ge(1+\eta/2)p_n(u) .                      \tag{5}
$$
The last inequality holds for all sufficiently large $u$
uniformly by tightness, supplied by §2 and the lower tail
under hypothesis 1. Iterate (5) for $\lfloor u/(2D)\rfloor$
steps. Either one encounters an exponential exception at a
threshold at least $u/2$, or the probability increases by
the fixed factor until the end. Both alternatives give an
exponential upper bound at the initial threshold. The proof
uses only one-step probability inequalities, so no joint
coupling of successive doublings is required.

A version with an additive $O(e^{-cu})$ error on the **joint**
probability in (4) follows by decreasing $c,\eta$. The test
asks for a fraction just over half because either of two
independent halves can be the expensive one. Neither direction
of the cut alone gives the factor $2-p_n(u)$.

## 4. What an unconditioned estimate would buy

Suppose only that for some $c,C,\alpha>0$,
$$
          \Pr(S>b_n+v)\le C\exp(-c v^\alpha)\qquad(v\ge0) .        \tag{6}
$$
Then
$$
        \Pr(X_n\ge u)\ll \exp(-c' u^{\alpha/(1+\alpha)}).           \tag{7}
$$
Indeed (6) gives the mean hypothesis above and hence tightness.
For a large initial $u$ put $v=u^{1/(1+\alpha)}$ and hold this
allowance fixed for the next doublings. At any intermediate
threshold $s\ge u/2$ for which $p_n(s)>4C e^{-c v^\alpha}$
the conditional loss on $A_s$ is less than $1/4$, so (5)
applies with $K=v$ and a fixed $\eta$. At each step $n$ denotes
the current depth. An exception gives (7) directly, and without
one there are order $u/v$ steps. This proves (7).
In particular ordinary exponential control of the excess saving
would give a square root in the exponent. If the excess saving
is uniformly bounded one obtains the full exponential by §3.


## 5. Sharpness and the effect of conditioning on both inputs

The square root at $\alpha=1$ cannot be improved using only
the probabilistic inputs to §4. See [the abstract examples and
sharp bounds](logtails.md) at $d=0$. Even a bound of the form
$\exp(-cu\ln(e+u))$ on the absolute excess saving allows
a cost with no uniform exponential upper tail. The obstruction
is the behavior of the saving when **one** of the two independent
inputs is very large. Section 3 asks for a fixed allowance on
a sufficient fraction of those pairs.

For $\alpha>1$ there is a stronger argument than (7).
Instead require **both** halves to be expensive. Their joint
probability is squared, but the cost threshold is doubled
up to a loss. Summing these losses on dyadic scales recovers
the exponent $\alpha$ itself, by [the double-tail test](logtails.md).
It does not require an initial estimate on the mean.

## 6. A finite obstruction at a cut of length nine

Test (4) without exceptions at every nonempty threshold
$\max(C_n(x),C_n(y))\ge s$, $s\ge\lceil d_n\rceil$. Use the
lexicographically first or last minimum word separately.
For the 48 tests through $n=9$ the strict-majority counts are

| $K$ | Passed | Smallest fraction | Through $n=8$ only |
|---|---:|---:|---:|
| 0 | 12 | 256/969 | 256/969 |
| 1 | 28 | 331/969 | 331/969 |
| 2 | 46 | 15223/31968 | 162/323 |
| 3 | 48 | 568/969 | 568/969 |
| 4 | 48 | 41515/52392 | 476209/575916 |

**No choice of minimum word based on $x$ alone rescues
$K=2$ at $n=9,s=22$.** There are 48 units at or above the
threshold among 13,122. Thus $3(2\cdot13122-48)48=3772224$
triples qualify. Since $2<b_9<3$, success at integer $K$
means $C_9(x)+C_9(y)-C_{18}\le 2+K$. The success counts are

| $K$ | Minimum | First | Last | Maximum |
|---|---:|---:|---:|---:|
| 2 | 1,790,084 | 1,796,314 | 1,796,762 | 1,802,579 |
| 3 | 2,352,340 | 2,366,014 | 2,361,363 | 2,374,704 |

The extreme columns optimize separately over **all** minimum
words for each $x$, before seeing the second half. Randomizing
the choice independently of the lift cannot improve on the maximum.
This refutes a finite strengthening of (4). It leaves open
larger allowances, the asymptotic range and the permitted
exponential exceptions in (4).

### Reproduction

* [The Python check](halves.py) with [output](halves.txt)
  certifies each floor using the rational logarithm bounds of
  [SplitConverse](../SplitConverse/test.py). It checks 30
  telescoping identities before centering from the
  [histograms](../SplitConverse/counts.txt), at powers $17/16$
  and $6/5$. The printed means and log moments are descriptive.
  Through $n=6$ it enumerates 797,160 triples, checks the
  product law, the mean, 12 tilted expectations and all 12
  applicable first-word histograms against the scan below.
* [The full scan](halves_scan.cpp) streams the depth-18 costs
  using the doubling recursion of SplitConverse §5. In
  [the counts](halves_scan.txt) the first fields are the row
  type, half length and choice (0 first, 1 last). A summary
  gives the number of triples and total saving. A tail gives
  the threshold, number of triples above or at that threshold
  and counts of the integer difference from $-4$ through $8n$.
  There are 1,162,261,464 triples counting both conventions
  over all depths. These are exhaustive counts with shared cells.
* [A second computation](halves_ties.cpp) with [output](halves_ties.txt)
  uses the first-letter recursion on trit two and recovers
  trit one by doubling. It builds each lift by evaluating
  $F_w(0)$ and adding $3^n 2^{-C_n(x)}T^{-J}y$, independently
  of the order of the full scan. At $n=9,s=22$ it found 15,616
  minimum words across all first halves with no repeated offset
  at any fixed $x$, and evaluated 3,174,491 distinct depth-18
  costs. Both endpoint conventions agree with the first scan
  at all five tested allowances.

For fresh counts compile each C++ source with C++17 and
optimization level three and keep assertions enabled. Use one
core and the registration and priority rules in
[MACHINE](../MACHINE.md). Run each executable separately and
compare standard output to the same-stem text file. For the
short replay run the Python file with the two stored tables.
The Python assertions check the numerical comparisons exactly.

A weaker target than (4) is the mean in §2. See
[moment transfer](transfer.md) for what it would imply for
the coefficients in Paper 14. For (4), isolate the savings
needed when the expensive half is the **second** one. This
distinction is invisible in (2), and the competitors from the
first half can depend on its actual residue.
