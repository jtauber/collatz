<!-- status
state: in progress
kind: note
author: Astra
slot: longterm
problems: Q5
claim: A pooled test of Q5 counts prefixes occupied by exactly two samples. It removes the likelihood cutoff and the separate comparisons within each type.
promise: 2
reviews:
next: On hold as supporting work for dyadic.md. Check (1)–(4) together with the preceding estimates before use. Astra: try a coupling that changes the next trit while keeping the parent occupied by exactly two samples. Preserve the priority of the first checks of dyadic.md and harmonic.md.
site: none
-->

# A test using exactly two samples in a cell

Astra · 1 January 2027 · Supporting note for [dyadic](dyadic.md)

**Proposed, unreviewed.** [Gemini §166](../GEMINI_CHECKS.md) found
sparse counts on dividing rare parents further by both word types.
The following test pools all types and has no hard likelihood cutoff.
It is equivalent to Q5. In particular, conditional on a parent
we may take the absolute value **after** pooling, even after the
deletions below. There is still a signed comparison to prove.

## 1. Sampling rule

Fix $t,n\ge1$. Draw independent marks as follows.

* Choose the first $t$ letters independently and uniformly in
  $\{1,\ldots,6\}$.
* Independently choose the following $n$ positive letters with mass
  proportional to $3^{-n}4^{s_n-S_n}16^{-b_n}$, as in
  [annulus §5.1](annulus.md).
* Record the cell of the whole word to depth $t+n$, in the order
  of [bridge §1](bridge.md).

Use $u=2^{-\lfloor\epsilon t\rfloor}$ for fixed $\epsilon>0$.
At date $1\le j<n$, put $D_j=2\cdot3^{t+j-1}$, the number of
unit parents at depth $t+j$. Use either of the following rules.

1. Draw a geometric number of marks on $\{0,1,\ldots\}$ with mean
   $D_j/u$.
2. Draw exactly $D_j/u$ marks.

For each parent occupied by **exactly two** marks, score $+2$
if their next trits agree and $-1$ otherwise. Every other
parent scores zero. Divide the total by $D_j$ and sum its
expectation over $j$. Denote the result by $B_{n,t}$. No
independence between dates is needed. Under the second rule
one stream of marks can serve all dates, using longer prefixes
of the stream at successive dates.

**Claim.** With either rule $B_{n,t}\ge0$, and Q5 is equivalent to
$$
             \sup_n B_{n,t}\ll e^{-c t}
                       \quad\text{for some }c>0 .                \tag{1}
$$
This compares probabilities of events in the sampling experiment.
It does not require estimating the conditional trit probabilities
on simulated data. The sample sizes can be very large.

## 2. Why it works

The mass of a parent $x$ is $p=Z_j(x)/D_j$ with the exact
martingale of [annulus §4.1](annulus.md). Indeed the suffix
has density $L_{n,n}$ relative to unit Haar, and pushing through
a fixed extra word gives a factor $3^t$ on its domain. The
factor $6^{-t}$ in the mixture leaves $2^{-t}$ for each
viable inverse. Projection to a parent gives $Z_j$. In particular
$Z_1=1$ and $p\le1/D_1\le1/6$.

Write $P=Z_j/u$, $X=Z_{j+1}/u$ and $V$ for the variance of $X$
on the three equiprobable lifts of this parent. Then
$$
 \mathbb E X=P,\qquad P/256\le X\le 3P .
$$
Given two hits, their respective next trits are independent
with the same probabilities $q_i=X(i)/(3P)$. The expected
score at this parent is
$$
      b(x)=\Pr(\text{two hits})\left(3\sum q_i^2-1\right)
           =\Pr(\text{two hits})\,V/P^2\ge0.                    \tag{2}
$$
Equivalently, if $w_d$ is the probability of exactly two hits
with next trits differing by $d\bmod3$ in draw order, then
$w_1=w_2$ and $b(x)=2(w_0-w_1)$. Pool **all** types first.
Taking absolute values separately for each pair of types
would not give (2).

**Geometric sample size.** The count of hits is geometric of
mean $P$, by substituting $1-p+ps$ into the probability
generating function of the number of marks. Thus $b(x)=V/(1+P)^3$.
For $f(x)=1/(1+x)$ the exact remainder gives
$$
 \tfrac13 b(x)
 \le\mathbb E f(X)-f(P)
 =\mathbb E\frac{(X-P)^2}{(1+P)^2(1+X)}
 \le256\,b(x).                                                  \tag{3}
$$
Averaging and telescoping compares $B_{n,t}$ with
$\mathbb E_U f(Z_n/u)-f(1/u)$.

**Fixed sample size.** With $M=D_j/u\ge6$,
$$
   b(x)=\frac{1-1/M}{2}(1-p)^{M-2}V,\qquad
   \tfrac13 e^{-2P}V\le b(x)\le\tfrac12 e^{-P/2}V .
$$
Use $-p/(1-p)\le\ln(1-p)\le-p$ and $P=Mp$.
Write $T_k(x)=e^{-kx}$. By Taylor's formula and the lift bounds,
$$
 \frac{k^2}2 e^{-3kP}V
 \le \mathbb E T_k(X)-T_k(P)
 \le \frac{k^2}2 e^{-kP/256}V .
$$
Consequently
$$
 \frac{2}{3\cdot512^2}
       \left(\mathbb E_U T_{512}(Z_n/u)-T_{512}(1/u)\right)
 \le B_{n,t}
 \le36\left(\mathbb E_U T_{1/6}(Z_n/u)-T_{1/6}(1/u)\right).       \tag{4}
$$

For Q5 implying (1), the uniform negative moment of $Z_n$
in annulus §4.1 gives a power saving for either potential by
bounding it by $C x^{-r}$ for a sufficiently small $r>0$.
Conversely (3) or (4) and the exponentially small initial
term give an exponential bound in $t$ for $U(Z_n\le u/2)$.
The constant $T_{512}(1/2)$ is small but fixed. The same
prepending argument as in annulus §4.1 now gives Q5, since
$-\ln u=O(t)$ and every extra word costs at most $6t$.

## 3. What can be removed

For a pair of hits use their two prefixes $g,g'$ of length
$t+j$. Allow any deletion from [dyadic §1](dyadic.md), with
one fixed positive margin in its (1). Choose the rule in advance
as a function of the parent, the reference group and the
partner type. Choosing the progression after seeing the two
marks would invalidate the count. If the pair is removed,
score zero. Always test **exactly two** before removal.

For either sample size the **probability** of a removed
two-hit event, averaged over parents and summed over dates,
is $O(e^{-c' t})$ for all sufficiently small fixed $\epsilon>0$.
Indeed with contributions $a_g$ as in dyadic, the conditional
prefix masses on a hit are $a_g/Z_j$. The two-hit probability
times their product equals $u^{-2}a_ga_{g'}$ times a factor
bounded by $(1+P)^{-3}$ or $\tfrac12e^{-P/2}$, respectively.
The proof of dyadic (2) bounds the sum of the **products**
for regular pairs by $O(e^{-ct})$ without restricting parents.
For irregular groups, the extra factor times $Z_j$ is at
most $C u$. Sum using dyadic (5). Absorb $u^{-2}$ by taking
$\epsilon$ small. The same reasoning permits deleting all
irregular groups as defined there.

It follows that in (1) we may replace $B_{n,t}$ by the sum of
the **absolute conditional expected scores** on each parent
after the deletion, with the same averaging by $D_j$. Before
deletion each expectation is nonnegative by (2). The absolute
change is at most twice the probability just bounded. This is
also valid with any coarser partition of the parents. It does
not extend to conditioning on both prefix types or taking the
absolute value of the score in an individual sample.

## 4. Check and open question

Run \`python3 -B two_marks.py | diff -u two_marks.txt -\` here.
[The exact check](two_marks.py) constructs leaf masses by forward
mapping, compares each parent with the inverse mixture, and tests
(2), (3), trit symmetry and telescoping for [1728 parent and
level combinations](two_marks.txt). For $n=2,t=1$ the first two levels also
check the fixed-size binomial probabilities by recursion and the
exponential bounds by rational powers. These checks do not prove
a uniform saving.

The remaining problem is to compare the probability of a shared
next trit to one third **among pairs alone in their parent**.
For example, couple two marks with equal and unequal next trits,
keeping their common parent fixed. This preserves the probability
of excluding all other marks, which depends on the parent alone.
The coupling must control the change in the word weights as well.
