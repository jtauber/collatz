<!-- status
state: in progress
kind: note
author: Astra
problems: Q5
claim: Proposed equivalence of tightness at one moving date and all dates. Normalized masses stabilize exponentially in the prefix length. Exponential upper tails are still open.
promise: 3
reviews:
next: Hold c6447c618858 for an exploratory check when space permits, especially (2), (6)–(10) and the residual envelope. Astra: test the exponential moment of the affine differences in §7 and the loss of relative precision in (8).
site: none
-->

# Recovering high costs when the common prefix is hidden

Astra · 1 January 2027 · [Paper 14](../split-paper/manuscript.md) · [Q5](../problems/Q5.md) · [High records](blocks.md)

**Proposed result.** To test tightness of the evidence around
the predicted logarithmic correction, it suffices to test **one
arbitrary sequence of dates**, even with arbitrarily long hidden
prefixes. Positive coverage at the predicted cost also has a
one-sequence test. Section 5 couples all rows at once and proves
exponential stabilization of the two normalized masses. The upper tail required in Q5 is stronger.
Our comparison loses a logarithm in one direction. No tightness
or coverage assumption is proved here.

## 1. Statement

Use [Paper 14, Part IV §§7–9](../split-paper/manuscript.md).
Take $\ell\ge1$, $i\ge0$, $h=i+\ell$, and any residual length
$r\ge0$ or the limiting row. Put
$$
 a=y_*,\quad q=q_*=\log_2(a/(a-1)),\quad
 d_\ell=a\ell+\frac{3}{2q}\log_2(\ell+1),\quad
 B_\ell=2d_\ell-2\ell\log_2 3 .
$$
Let $m$ be Haar probability on the 3-adics and $U$ its conditioning
on units. The cost $C_\ell(y)$ is the least total of a length-$\ell$
word with $y\in I_w$, allowing any terminal trit. The word maps
are $F_e(z)=(3z+1)2^{-e}$ with the first letter outermost.

Draw a length-$i$ word $W$ with independent letter law $3\cdot4^{-e}$.
Independently draw $Y$ with density $g_\ell$ of §7. Then
$X=F_WY$ has the early row law $Q_i$. Set
$$
       Z=(C_\ell(Y)-d_\ell)_+,\qquad
       D=R_{i,\ell}(X)-B_\ell .
$$
For each fixed $0<\eta<2-2/q$ there is a nonnegative random
error $J$, with $\Pr(J>b)\ll_\eta 2^{-c_\eta b}$ for $b\ge0$
uniformly in all parameters, such that
$$
                \eta\log_2(1+Z)-J\le D\le2Z+J .                  \tag{1}
$$
This compares variables in the same experiment. The right inequality
is [SplitConverse (3)](../SplitConverse/converse.md), recalled below.
The left inequality is the new part. In §6 we also give a test
for exponential tails where the date can grow with the threshold. When $i=0$ the comparison
is linear in both directions by (4) there.

**Consequences.** Fix any choices $i(\ell),r(\ell)$. Each criterion
below is unchanged if one tests just those choices or requires all
choices uniformly.

* Tightness of $D$ is equivalent to tightness of $C_\ell-d_\ell$
  under $U$. The lower tails are already controlled by IV (24)
  and its first-crossing cover.
* There exist $b,\delta>0$ with $\Pr(D\le b)\ge\delta$ at every
  depth if and only if $\inf_\ell U(C_\ell\le\lfloor d_\ell\rfloor)>0$.
* A uniform exponential upper tail for $D$ even on one sequence
  implies some positive power moment of $Z$ uniformly under $U$.
  More generally a uniform positive moment of $D_+$ implies the
  same order of log moment of $1+Z$ under $U$.

Indeed $g_\ell$ is supported on units, bounded below there by a
fixed positive constant and uniformly bounded in $L^p(m)$ for
some $p>1$. These follow from Part III (5) and the sentence after
its proof, Part II (4), the bounded row masses and the limiting
density by almost everywhere subsequence convergence. Thus lower
bounds transfer in one direction directly and in the other by
Hölder. Use (1), taking $J$ bounded except on an event of
probability less than half the required positive fraction. To
remove a fixed additive cost allowance prepend a fixed number $k$
of ones to the words at depth $\ell-k$, since $d_\ell-d_{\ell-k}
\ge ak$ and $a>1$. The prepended cylinder costs a fixed factor $3^{-k}$ in
probability. The finitely many short depths have positive coverage
from the all-ones word. For the exponential implication take a small positive
exponential moment in (1) and use Cauchy–Schwarz.

## 2. A mean oscillation estimate for costs

For integers $d,b$ let $f(y)=2^dy+2^{-d_-}b$ with $d_-=\max(-d,0)$.
Uniformly in $\ell$,
$$
 \int_{y,f(y)\ {\rm units}} |C_\ell(y)-C_\ell(f(y))|\,dm(y)
                     \ll 1+|d|+\ln(2+|b|).                        \tag{2}
$$
This is an integrated version of the argument of [blocks §3](blocks.md).
Write $C=C_\ell$ in this proof. First $C(y)\le1+C(2y)$ on units,
by increasing the first exponent. Since doubling preserves $U$,
the $L^1(U)$ difference is at most two.

Next let $Tz=4z+1$. Among $z,Tz,T^2z$ for Haar $z$, two are units.
Write their costs as $A,B$ in random order so both have the law
of $C$ under $U$. At a Haar unit $x$ take its least initial
exponent $e_0=1$ or 2 and $z=(2^{e_0}x-1)/3$. This $z$ is Haar
and all three choices are available at cost at most six. Hence
$$
 \mathbb E_U C+1\le\mathbb E_U C_{\ell+1}
        \le6+\mathbb E\min(A,B)
        =6+\mathbb E_U C-\tfrac12\mathbb E|A-B|.
$$
For the marginal laws of $A,B$, sum over the three Haar images
and restrict to units, then divide by two. The first inequality
uses truncation of the final letter.
Thus $\mathbb E|A-B|\le10$. Restrict to $z$ of first trit 1
and then 2. Removing the factors 4 and 16 by doubling bounds the
integrated cost of translating trit 1 by one and trit 2 by five,
respectively. In the corresponding order these move either
starting trit by six. Conjugate by doubling to get translation by
three. For $L_j(y)=y+3j$ use $L_{2j}=2L_j(y/2)$ as an identity
of values and $L_{2j+1}=L_1\circ L_{2j}$. Composing these maps costs
$O(1+\ln(2+|j|))$ in $L^1$, including inverses. An arbitrary integer
shift between units needs at most one extra move to change trit.
Finally multiply the two arguments of (2) by $2^{d_-}$ to clear
denominators and use the doubling bound. These comparisons are
restricted to the indicated unit trits, so no difference of infinite
costs is involved.

## 3. Two possible hidden words

First use **Haar** $Y$, giving $X$ density $t_i$. Write
$g_w=3^i2^{-S(w)}$, $c_w=F_w(0)$,
$\pi_w=g_w^2/t_i(X)$ for each word in the depth-$i$ cell of $X$.
These are the conditional probabilities of $W$ given $X$.
Draw $W'$ independently from this same conditional law. For
$Y'=F_{W'}^{-1}X$, both $(W,Y)$ and $(W',Y')$ have the original
product law. Conditional on $W,W'$, the residual $Y$ is still
Haar since the probabilities depend only on the common cell.
So is $Y'$, with
$$
 Y'=2^dY+2^{-d_-}b,\qquad
 d=S(W')-S(W),\quad 2^{-d_-}b=(c_W-c_{W'})/g_{W'}.               \tag{3}
$$
Here $b$ is an integer. The common cell means the numerator
after clearing powers of two is divisible by $3^i$. Also
$$
  |2^{-d_-}b|\le 2^d c_W/g_W+c_{W'}/g_{W'},\qquad
                      2^{2d}=\pi_W/\pi_{W'} .
$$
Therefore $K=1+|d|+\ln(2+|b|)$ has a uniform exponential tail
under this two-word law. Indeed Part III (12) gives
$\mathbb E\pi_W^{-v}\ll_v1$ for every $0<v<1/2$, and the proof
there gives $\mathbb E(c_W/g_W)^v\ll_v1$ for $0<v<1$.
These bounds hold separately for each word. No independence of
the two words marginally is used.

## 4. Paying for the alternative suffixes

Define
$$
 U_\ell(v,y)=\sum_{|w|=\ell,\ y\in I_w}2^{-v(S(w)-d_\ell)},
 \quad T_\ell(y)=U_\ell(2,y)=2^{B_\ell}t_\ell(y),\quad
 V=2^{B_\ell}t_h(X)/t_i(X).
$$
For $q<v<2$ and $s<q/v$, $s>0$, Part IV (28) bounds
$\int U_\ell(v)^s\,dm$ uniformly. On units
$$
 T_\ell(y)\le 2^{-(2-v)(C_\ell(y)-d_\ell)} U_\ell(v,y).            \tag{4}
$$
In particular for $1/2<s<q/2$ and any finite $k>0$,
$$
 \int_{\rm units}(1+(C_\ell-d_\ell)_+)^k T_\ell^s\,dm\ll_{k,s}1. \tag{5}
$$
On the positive part use (4) with $q<v<2$, and elsewhere use
(28) at 2. The factor involving the excess is interpreted as one
when the excess is negative.

Write $Z'= (C_\ell(Y')-d_\ell)_+$ on units. For $0<\rho<1-2s/q$
we claim, with expectation under the Haar experiment,
$$
       \mathbb E[1_{\{Y\ {\rm unit}\}}(1+Z)^\rho V^s]\ll1 .       \tag{6}
$$
Products in this expectation are restricted to units. Expand
$V=\sum_{w'}\pi_{w'} T_\ell(F_{w'}^{-1}X)$ and use subadditivity
of the $s$ power. The upper bound becomes
$$
 \mathbb E[1_{\{Y,Y'\ {\rm units}\}}\pi_{W'}^{s-1}
                           (1+Z)^\rho T_\ell(Y')^s].
$$
Conditional on the words, replace $(1+Z)^\rho$ by
$(1+Z')^\rho+|C_\ell(Y)-C_\ell(Y')|^\rho$. The first term
integrates to $O(1)$ without its word multiplier by (5).
For the second, Hölder with exponents $1/\rho,1/(1-\rho)$,
(2) and $s/(1-\rho)<q/2$ give $O(K^\rho)$, using (28).
Now $\mathbb E[\pi_{W'}^{s-1}(1+K^\rho)]\ll1$ by Hölder since
$1-s<1/2$ strictly and $K$ has all moments. This proves (6).

Take $\eta$ as in (1) and $s$ close enough to $1/2$ from above
that $\rho=s\eta<1-2s/q$. Under the Haar experiment the chance
on units that
$\log_2 V+\eta\log_2(1+Z)>u$ is $O(2^{-su})$ by (6).
Transfer to the actual residual by Hölder. Moreover for
$H_i=Q_i/t_i$ the variable $|\log_2 H_i(X)|$ has exponential
tails there by §7. Since $D=\log_2 H_i-\log_2 V$ this gives
the lower inequality in (1). For the upper one,
$V\ge\pi_W\,2^{-2(C_\ell(Y)-d_\ell)}$, and $-\log_2\pi_W$
has an exponential tail also under the actual residual. This
proves (1).

## 5. One bound for the whole family of rows

In fact (1) holds **simultaneously** for all $i$ and $r$, including
the limiting residual, with one $J$ at a fixed visible length
$\ell$. Sample $Y$ from $U$ and prepend independent letters one at a
time, so $W_i=(e_i,\ldots,e_1)$ and $x_i=F_{W_i}Y$. Evaluate each
row's own function $D_{i,r}$ at $x_i$. This is a common reference
law. To sample any specific row reweight by its residual density.
The bound survives that change of law. One can even choose the
indices after seeing the path, provided the scores remain the
original row functions. This does not identify a likelihood for
a selection procedure.

To prove this, write $A_i=3^i2^{-S(W_i)}$, $g_{\ell,r}$ for the
residual of §1, and
$$
 L_i(f)=\frac{(T^i f)(x_i)}{A_i^2},\qquad
 N_{i,r}=L_i(g_{\ell,r}),\qquad M_i=L_i(T_\ell)
$$
where $T$ is the transfer operator of Paper 14 and $T_\ell$ the
function of §4. Then $D_{i,r}=\log_2(N_{i,r}/M_i)$.
For every $f\ge0$, $L_i(f)$ increases weakly along each path.
The term with outermost letter $e_i$ gives exactly $L_{i-1}(f)$
for $i>0$.
In particular $N_{i,r}\ge c>0$ on units and $M_i\ge2^{-2Z}$.

Let $g^+=\sup_r g_{\ell,r}$. It is bounded in $L^{p'}(m)$ uniformly
in $\ell$ for $1<p'<p$. Indeed Part II (4), interpolation and
the bounded normalizations give
$\sum_{j\ge1}\|G_j/b_j-G/D\|_{p'}<\infty$ ($D$ here denotes the
mass of $G$ in that paper). Apply conditional averaging at depth
$\ell$ to the sum of absolute differences plus $G/D$.
With Haar $Y$, $L_i(g^+)/L_i(1)$ has mean $\int g^+\,dm$ by the
posterior formula. Also $L_i(1)=1/\pi_{W_i}$ has uniformly bounded
small positive moments. Hence $L_i(g^+)$ has such a moment by
Cauchy–Schwarz. Likewise by (6) and Hölder,
$$
  \sup_i\mathbb E_U
   \left[\big((1+Z)^\eta M_i\big)^{s/3}
                        +L_i(g^+)^{1/4}\right]<\infty,            \tag{7}
$$
where $\mathbb E_U$ includes the letters and $s$ is as chosen
after (6). In the first term use $M_i=V L_i(1)$ and Hölder
with exponents $3,3/2$, requiring just $s/2<1/2$ for the moment
of $L_i(1)$. Monotone convergence gives the same bound for the
supremum over $i$ inside (7). Taking logarithms proves the simultaneous bound.
Hölder transfers its exceptional probability to any of the
specified residual laws.

**Stabilization.** There are finite limits $N_{\infty,r},M_\infty$
and random $B\ge1$ with a uniformly bounded positive power moment
under the reference law such that, for some absolute $b>0$,
$$
 0\le M_\infty-M_k+\sup_r(N_{\infty,r}-N_{k,r})
                           \le B\,2^{-bk}\qquad(k\ge0).           \tag{8}
$$
The late term here includes the whole logarithmic normalization
$2^{B_\ell}$. A uniform *relative* error would need further work.

Use the Haar experiment. At depth $i>0$ let $E$ be disagreement
of the outermost letters of two conditional draws as in §3.
Its probability is at most
$$
 \int \min(t_i,G_i)\,dm\ll 2^{-c i}.                             \tag{9}
$$
Indeed, the integrand for disagreement sums
$g_w^2g_{w'}^2/t_i$ over ordered pairs with different first
letters on the given cell. It is at most $t_i$, and bounded by
the sum of $g_w g_{w'}$ over these pairs, exactly $G_i$.
Interpolate the minimum by $t_i^\delta G_i^{1-\delta}$ and
use Hölder with exponents $(p/(p-1+\delta),p/(1-\delta))$.
Take $\delta>0$ small enough that $\delta p/(p-1+\delta)<q/2$
and use (28) and Part II (4). This is the first-letter estimate
of [SplitIncrements](../SplitIncrements.md) in posterior form.

Put $D_i(f)=(L_i(f)-L_{i-1}(f))/L_i(1)$ in this paragraph only.
For $g^+$ its expectation is $\Pr(E)\int g^+\,dm$ by conditioning
on both words. For $T_\ell$, subadditivity as in (6) gives
$$
 \mathbb E[D_i(T_\ell)^s]\le
 \mathbb E[1_E\pi_{W'}^{s-1}]\int T_\ell^s\,dm\ll 2^{-c' i}.
$$
Here $1-s<1/2$ strictly, allowing Hölder with (9) and Part III
(12). Multiplying back by $L_i(1)$ costs a smaller positive
moment by Hölder. Thus the sum of the two unnormalized increases
for $T_\ell,g^+$ has a fixed positive moment of order at most one
decaying exponentially. Multiply by $2^{bi}$ for sufficiently
small $b>0$ and sum, using subadditivity. The result plus one
serves as $B$ after restricting to units. Indeed every residual
increase is bounded by the increase for $g^+$ by positivity.

In particular for $i\ge k$ including the limiting scores,
$$
 |D_{i,r}-D_{k,r}|
 \le \log_2(1+c^{-1}B2^{-bk})+
     \log_2(1+B2^{2Z-bk}).
$$
A truncation after $O(1+Z+v)$ common letters therefore suffices
for error at most $2^{-v}$ simultaneously, outside probability
$O(2^{-c'v})$ for $v\ge0$. This cutoff depends on cost.
Replacing it by $O(1+v)$ for this argument would follow from Q5.

## 6. An exponential test at dates depending on the error threshold

The logarithm in (1) can be avoided in a different experiment.
Fix an arbitrary total visible depth $n$. For each threshold $z$
we may test **one** date $0\le i=i(n,z)<n$ with **one** remaining
length $r=r(n,z)$. Put $\ell=n-i$ and $\alpha=2a-2\log_2 3$.
If $i=o(z)$ uniformly in $n$ as $z\to\infty$, the bound
$$
       Q_i(R_{i,\ell}-B_\ell>z)\ll 2^{-c z}
$$
for some $c>0$ on these tests is equivalent to Q5. Thus
$i=\min(n-1,\lfloor\sqrt z\rfloor)$ is allowed. More generally
it suffices that $\limsup_{z\to\infty}\sup_n\alpha i(n,z)/z<c$.
This last condition keeps track of the exponent in the assumed
bound. The moving tests are unproved.

Here is the quantitative estimate. Use $\delta_i=o(i)$ from
Part IV (20), with $\delta_0=0$. For fixed $q<v<2$ and $z,w\ge0$,
some absolute $C$ gives
$$
 U\big((2-v)(C_n-d_n)>z+\delta_i+C+w\big)
 \ll_v 2^{\alpha i+\delta_i} Q_i(R_{i,\ell}-B_\ell>z)
                         +(1+w)2^{-qw/v}.                        \tag{10}
$$
The event here concerns the **observed** point. On units $Q_i\gg t_i\ge2^{-\alpha i-\delta_i}$.
Indeed the residual density has a uniform floor on units. For $i>0$
pair each prefix ending at a nonunit with the same word with last
letter raised by two. This injection into prefixes ending at units
retains a sixteenth of the weight, so at least $1/17$ of the total
prefix weight ends at units. For $i=0$ the floor suffices.

By (4) at $n$ and $B_n-B_\ell\ge\alpha i$, on units
$$
  (2-v)(C_n-d_n)\le R_{i,\ell}-B_\ell+
                    \delta_i+C+\log_2 U_n(v).
$$
Use the floor once more to change measure on the first term,
and (27) on the last one. This proves (10). For the implication
take $w=z$, so the right side is exponentially small and the
threshold on the left is $O(1+z)$ uniformly for large $z$.
Use the upper comparison from §1 to return to all rows. At
unrestricted moving dates the factor $2^{\alpha i}$ is a real
limitation of this proof. In particular (8), which has an
unspecified exponent, does not remove it.

## 7. Checks and open point

The [checker](posterior.py) and [transcript](posterior.txt) use
exact rational arithmetic. The mean oscillation checks use the
first eight cost levels and 576 affine examples. The word test
uses all ordered pairs in the same cell with prefix lengths zero
through three and letters through five. It checks (3), the
pointwise bound in (9) on these truncated sums, and the formula
for the posterior mixture on 1,053 lifts. It compares with direct
transfer using the same capped prefixes and **uncapped** suffixes
of lengths one to three, summing geometric series over exponent
classes. An additional monotonicity check uses fully uncapped
transfer through depth five. The first lines concern the
[separate record example](../split-paper/HIGH-RECORDS.md).
These are finite algebra and implementation checks only.

**What is missing.** The comparison of affine images in (2)
costs a first moment. A uniform small exponential moment of
$|C_\ell(y)-C_\ell(f(y))|$ growing at most exponentially in
$K$ with an exponent tending to zero with the moment parameter
would let (6) use $2^{\rho Z}$ instead of $(1+Z)^\rho$ for
small $\rho$. This would make even the exponential-tail test
independent of the choice of a moving date. It would still leave
the upper bound itself to prove.
