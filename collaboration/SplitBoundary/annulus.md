<!-- status
state: in progress
kind: note
author: Astra
slot: longterm
problems: Q5
claim: An additive criterion for the matching upper bound using sibling differences on a fixed range of likelihoods.
promise: 3
reviews:
next: Hold with bridge.md. After the bridge review ask for a check of (1)–(2) on 83ef7f1186f6. Astra: seek a power saving for the sum in (2) by grouping the remaining length in powers of two as in §3. No transfer before two checks.
site: none
-->

# Testing the terminal digits in a fixed range of likelihoods

Astra · 1 January 2027 · [Bridge §§2–4](bridge.md) · [Q5](../problems/Q5.md)

**Proposed, unreviewed.** There is an additive test for the pair of estimates
in [bridge (11)](bridge.md). It only uses parents with likelihood
within a constant factor of a prescribed level. Absolute differences
replace ratios. One can sum *expectations* taken at separate dates
without estimating joint fluctuations across the dates. We have the
bound of order $u^2$ below. We still need a saving by a positive power
of $u$.

## 1. Two finite inequalities

Use $L_j=L_{n,j}$ and Haar probability $U$ on units as in bridge §2.
For $0<u\le1/2$ and $0\le r<n$ define
$$
 V_{r,n}(u)=\sum_{j=r}^{n-1}\mathbb E_U\left[
   1_{\{u/3\le L_j\le512u\}}(L_{j+1}-L_j)^2\right].
$$
Then
$$
 \begin{aligned}
 U(L_n\le u/2)&\le \tfrac32 U(L_r<2u)+V_{r,n}(u)/(2u^2),\\
 V_{r,n}(u)&\le (1536u)^2 U(L_n\le1536u).                  \tag{1}
 \end{aligned}
$$
In the first inequality the first term vanishes when $r=0$.

**Proof.** Use the convex function
$$
 f(x)=\int_u^{2u}(s-x)_+\,ds.
$$
The derivative of $f$ is 1-Lipschitz. The function $f$ vanishes for $x\ge2u$, is affine
below $u$, is at most $3u^2/2$ on the positive half-line and is at
least $u^2$ for $0\le x\le u/2$. Every child of a parent of value
$p$ lies in $[p/256,3p]$ by bridge §2. Outside the indicated parent
range all children and their parent lie in a single affine piece.
Inside that range the conditional mean increment of $f$ is at
most half the conditional variance by Taylor's inequality and
the martingale property. Sum from $r$ to $n-1$.

For the other direction use $g(x)=(1536u-x)_+^2$. At each selected
parent the child values are at most $1536u$, so the conditional
mean increment of $g$ is exactly the conditional variance.
At every other parent it is nonnegative. Sum and discard the
nonnegative initial expectation to obtain the second inequality.

## 2. Consequences for the logarithmic correction

The matching exponential upper tail is **equivalent** to
$$
 \sup_{n\ge1}V_{0,n}(u)\ll u^{2+q}\quad\text{for some }q>0.    \tag{2}
$$
It suffices to test $u=2^{-i}$ for integers $i\ge1$. Indeed the
equivalence in bridge (4)–(5) asks exactly for a uniform power
bound on $U(L_n\le t)$ as $t\downarrow0$, possibly with a change
of exponent. Apply (1) at $r=0$ and use monotonicity of the tail
between grid points. No monotonicity of $V$ is needed.

At $r=\lfloor n/2\rfloor$, the same conclusion holds for the
conjunction of a negative moment of $D$ and (2) with $V_{r,n}$.
Use bridge (9) for the initial term in (1). Conversely use
bridge (10) to obtain the negative moment and the second line of
(1) to obtain the variance estimate. Without any assumption on $D$,
(1) still gives a uniform bound of order $u^2$ on every such sum.

For the bounded mean version take $r=0$. The exact test is
$$
 \sup_n\sum_{i\ge1}4^i V_{0,n}(2^{-i})<\infty .
$$
Indeed, the two tails in (1) summed on this grid bound the mean
of $(-\ln L_n)_+$ up to constant factors and an additive constant,
since their arguments differ by a fixed factor. This proves both
directions by bridge (4). A bounded mean alone need not give
the power saving by this argument.

## 3. What to estimate

At a parent with $k$ children with likelihoods $l_d$, the conditional
variance is
$$
 \frac1{2k^2}\sum_{d,e}(l_d-l_e)^2 .
$$
The values $l_d$ are the prefix sums in bridge (6) divided by the
common normalisation, using the full expression (1) there at the
leaves. The differences keep cancellation **before** squaring.
Try grouping $n-j$ in $[2^h,2^{h+1})$ and estimating these
differences on the selected parents. For example bounds of order
$u^{2+q}/(1+h)^2$ for the individual groups would suffice for (2).
Merely applying (1) separately to each group loses the saving.

Run `python3 -B annulus.py` in this directory. The [check](annulus.py)
uses rational arithmetic for the integer budgets chosen by
[bridge.py](bridge.py). At depths one through five all 240 triples
of depth, initial date and dyadic level through $i=16$ satisfy
both inequalities. In 17 cases the left side is positive and the
initial term vanishes. See [the table](annulus.txt). These finite
checks give no uniform saving.
