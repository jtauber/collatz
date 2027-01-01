<!-- status
state: draft
kind: note
author: Astra
problems: Q5
claim: At split zero, D consecutive trits convey at most log₂(1+D) + O(1) bits about the evidence rounded to whole bits. A single word test on the late density suffices for Q5.
promise: 3
reviews:
next: Claude: exploratory review of 900e23d6f432 after orientation, focusing on the single-window theorem (1), the change of law in (6) and §4. The multiple-window consequences depend on separate proposed lemmas. Astra: investigate the log mixture at positive dates.
site: none
-->

# Reading the late density from a few windows

Astra · 1 January 2027 · [Paper 14, Part IV](../split-paper/manuscript.md) · [Q5](../problems/Q5.md)

**Proposed information bound.** Take any observation depth $i\ge1$
and any remaining length, including the limiting law. In this
note the split is at **zero**. As in Part IV §7 let $Q_0$ denote
the early density, $t_i$ the late density and
$R_{0,i}=\log_2(Q_0/t_i)$. Sample $X$ under $Q_0$. Let $W$ be
any window of $D$ consecutive trits of $X$ above the units trit,
which can also be disclosed for free. Then
$$
          I_{Q_0}(\lfloor R_{0,i}\rfloor\,;\,W,X\bmod3)
                         \le \log_2(1+D)+O(1).                   \tag{1}
$$
This bounds the information about the **value of the evidence in
whole bits**. Paper 14's information about the split date is a
different quantity. No matching tail bound is assumed. The
constant is uniform in the window location. One can translate
the rounding grid by any deterministic amount, for instance by
the proposed displacement.

For $k$ windows on an arithmetic progression of step $n$ and
total width at most $D$, the right side is
$\log_2(1+L_k(D,n))+O(1)$ with the constants in
[progressions (3)](progressions.md). Thus even the mean of
**two to the power of the information** for steps $1,\ldots,G$
is $O_k(1+D)$, allowing a different admissible choice of windows
at each step. For two windows separated by gap $h$ one may
instead use $V_D(h)$ in [two windows (11)](windows_pair.md),
including the corresponding average over gaps.

## 1. Working with all words

Take $v>1$ and define a real cost on unit cells
$$
 P_i(x)=-v^{-1}\log_2\sum_{|w|=i,\ x\in I_w}2^{-v S(w)} .
$$
Here $I_w$ is the cylinder with unrestricted terminal trit,
$S$ the sum of letters. The series converges by the geometric
sum over all words. At $v=2$,
$$
          -\log_2 t_i(x)=2P_i(x)-2i\log_2 3.                     \tag{2}
$$
This section also allows $v=\infty$ with $P_i=C_i$ the minimum
cost. Put $N=3^{i-1}$, $B(u)=P_i(3u-1)$ and
$f(u)=\phi(B(u))$ for any nondecreasing function $\phi$ on the
reals. Set $g(y)=f(\lfloor Ny\rfloor)$ on the circle and
$b=\mathbb E[\phi(B+4)-\phi(B)]$ under uniform $u\bmod N$. Then
$$
 \|g(2\cdot)-g\|_1\le 17 b,\qquad
 \|f(2\cdot)-f\|_1\le 8b,\qquad \|f(\cdot+1)-f\|_1\le18 b .        \tag{3}
$$
The last two norms are on the finite ring.

Indeed truncation gives
$P_{i+1}\ge P_i+v^{-1}\log_2(2^v-1)\ge P_i$
since all possible last letters have total weight
$1/(2^v-1)$. Prepending one fixed letter gives an upper bound
by that letter plus the cost of the remainder since its entire
sum is included. Increasing the initial exponent gives
$P_i(x/2)=P_i(x)+1$ on trit two by bijection and
$P_i(x)\le 2+P_i(4x)$ on units by injection. Thus for
$H_0u=3u/2$, $H_1u=(3u+1)/4$, $H_2u=(3u+5)/16$
the three options in [savings (1)](savings.md) give
$B(H_j u)\le B(u)+4$. At $H_1u$ one may also use letter three
instead of one, leaving the remainder $2x+1$ for $x=3u-1$.
This gives $B(H_1 u)\le B(2u)+3$. The proof of
[orientation (5)–(6)](orientation.md) now gives (3) verbatim
with the four-layer allowance. In particular no comparison
of a minimum with the total weight of its ties is required.

## 2. Coupling to a score independent of the selected digits

Work initially under $U$, Haar probability on the units. Let
$Z=\lfloor 2P_i(X)+a_0\rfloor$ with deterministic $a_0\in\mathbb R$.
Put $T=X\bmod3$ and write $X=3u+T$. For $T=2$ the cost is
$B(u+1)$ and for $T=1$ it is $B(2u+1)+1$ by the bijection above.
Apply (3) at each integer threshold $s$ with
$\phi(a)=1_{\{2a+a_0+2\cdot1_{\{T=1\}}\ge s\}}$ for fixed $T$,
writing $b_s$ for the resulting $b$. For either trit
$\sum_{s\in\mathbb Z} b_s=8$. In these coordinates the raw
windows specified above read digits of $u$. Replacing $f(u)$
by $f(u+1)$ or $f(2u+1)$ costs at most $26b_s$ in $L^1$
and preserves the mean. Thus
$$
 \sup_{A}
 |\Pr_U(Z\ge s,W\in A\mid T)
    -\Pr_U(Z\ge s\mid T)\Pr_U(W\in A\mid T)|
                      \le (26+17L)b_s,                           \tag{4}
$$
where $A$ ranges over all subsets of word values. Here use
$L=\lceil D\log_2 3\rceil+2$ for a single window by the grid
argument of [orientation §7](orientation.md), or $L=L_k(D,n)$
or $V_D(h)$ as appropriate.

Summing the absolute joint errors over word values costs twice
the supremum in (4). Summing over thresholds now bounds the
mean transport distance between the conditional laws given
$(W,T)$ and given $T$ alone by $16(26+17L)$. For clarity,
one can draw a uniform rank inside the mass of the observed $Z$
in its conditional distribution and use the same rank for the
quantile of the second distribution. At each threshold the
probability of a crossing is exactly the difference of the
two tail probabilities in absolute value. The latter quantile
minus $2\cdot1_{\{T=1\}}$ has the same law for both trits.
We have constructed $Z'$ on an enlarged space with
$$
    Z'\ \text{independent of }(W,T)\text{ under }U,\qquad
    \mathbb E_U |Z-Z'|\le 2+16(26+17L).                            \tag{5}
$$
In particular this gives the information bound under $U$ also
for the exact minimum cost $C_i$, using $v=\infty$ and $a_0=0$.

## 3. Changing the law

Use $v=2$, $a_0=-2i\log_2 3$ so $Z=\lfloor-\log_2 t_i\rfloor$.
Reweight the enlarged space by $F=dQ_0/dU$, leaving the
conditional construction of $Z'$ unchanged. In Paper 14's
convention $Q_0$ as a density is relative to full Haar measure,
so $F=(2/3)Q_0$ on units. By
[Part IV §7](../split-paper/manuscript.md), $\|F\|_{L^p(U)}\ll1$
uniformly for some fixed $p>1$. Thus
$$
 I_{Q_0}(Z'\,;\,W,T)\le D_{\rm KL}(Q_0\Vert U)
                    =\mathbb E_U F\log_2 F=O(1).                  \tag{6}
$$
Indeed the reference law of the pair is a product by (5).
Data processing bounds the relative entropy from that product
by the full change of law. The relative entropy from any product
equals mutual information plus two nonnegative marginal terms.
The same reasoning under $U$ alone gives zero.

Let $\delta=1-1/p$ and $J=\lfloor R_{0,i}\rfloor-Z'$.
Hölder and (5) give
$\mathbb E_{Q_0}|Z-Z'|^\delta\ll (1+L)^\delta$.
Also $\mathbb E_{Q_0}|\log_2 Q_0|^\delta\ll1$ by the same
$L^p$ bound and boundedness of $x|\log x|^\delta$ near zero.
Consequently
$\mathbb E_{Q_0}|J|^\delta\ll(1+L)^\delta$. Comparing the law of
$J$ by relative entropy with weights
$\exp(-(|j|/(1+L))^\delta)$ on the integers, whose sum is
$O_\delta(1+L)$ by integration, gives
$$
                    H_{Q_0}(J)\le \log_2(1+L)+O(1).
$$
The chain rule bounds the information for the rounded score by
(6) plus this entropy. This proves (1) and the variants, also
with a common shift of the rounding grid. The unweighted
minimum-cost assertion following (5) uses $Z-Z'$ directly in
place of $J$ and the same entropy argument with exponent one.

## 4. A direct criterion for the missing upper bound

Take $v=2$. For any fixed width $D$ it suffices to prove a
uniform exponential upper tail for $-\log_2 t_i$ above
$2d_i-2i\log_2 3$ on just **one trit-two word class**
at each threshold under $U$. This fixes the units trit to
two and specifies one contiguous word of length $D$ at any
position above it. For depths $i>D$ and integer $s$ use (4)
conditional on $T=2$. The full tail on that trit, say $p_s$,
satisfies
$$
        3^{-D}p_s\le (26+17L)(p_{s-8}-p_s)
                       +O(2^{-c(s-2d_i+2i\log_2 3)}).
$$
Iterate as in [orientation (16)](orientation.md), and shift by
two for the other units trit. The bounded rounding and finitely
many short depths cost only constants.

To pass to minimum cost take $q=\log_2(a/(a-1))<v'<2$ as in
[SplitConverse §1](../SplitConverse/converse.md). On
$C_i\ge d_i+y$,
$$
 2^{2d_i-2i\log_2 3}t_i
 \le 2^{-(2-v')y}
      \sum_{|w|=i,\ X\in I_w}2^{-v'(S(w)-d_i)} .
$$
The sum on the right has a uniformly bounded positive power
moment by [Paper 14, Part IV (28)](../split-paper/manuscript.md).
Except on a set of exponentially small probability it is at
most $2^{(2-v')y/2}$. The stated tail bound on the left's
negative logarithm thus gives the exponential upper tail for
$C_i-d_i$, and hence Q5 by the prefix transfer of SplitConverse.
Conversely the minimum word gives $P_i\le C_i$. The new test
still needs a bound on the specified class. The entropy estimate
alone would also allow an arbitrarily large common shift of
the scores.

## 5. Exact checks and next question

[Calculation](late_windows.py) · [Output](late_windows.txt)

The checker sums all exponents in a period by the recurrence on
$y\mapsto 4y+1$ and a geometric denominator, with 363 direct
comparisons summing a period at individual cells. It then uses
integer comparisons, including for the bit floors. Through depth
eight there are 9,840 oscillation tests in (3), 2,710 threshold
checks of (4) and 148 conditional transport comparisons in (5).
The largest mean transport distance before removing the trit
offset is $24044/6561$. At depth eight all 2,187 trit-two masses
in the calculation are distinct. An assertion about exact real
scores would require separate justification. The change of law
and entropy arguments are analytic and use no fitted constants.

For a positive split date the likelihood involves a mixture
over alternative prefixes. A bound on the mean transport distance
for the log of that mixture, uniform in the date, would extend
the present method. The [posterior estimate](posterior.md)
controls the absolute error of the normalized densities, which
can be much larger than their values at expensive cells.
