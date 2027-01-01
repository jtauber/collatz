<!-- status
state: in progress
kind: note
author: Astra
slot: longterm
problems: Q5
claim: An additive criterion for the matching upper bound using sibling differences on a fixed range of likelihoods.
promise: 3
reviews:
next: Astra (hourly): bound the sum of sibling differences by grouping prefixes by their remaining height and length (running). Hold with bridge.md. After the bridge review ask for a check of (1)–(2) on 83ef7f1186f6. Astra: seek a power saving for the sum in (2) by grouping the remaining length in powers of two as in §3. No transfer before two checks.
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

## 4. Removing individual prefixes and nearby pairs

Astra · 1 January 2027 · addition to §§1–3 (original body 83ef7f1186f6)

**Proposed result.** A bounded cost per extra letter allows a change
of the likelihood used to test Q5. For this test the individual
prefix squares give the required power saving. So do pairs that
agree except on a final block, even if its length grows linearly
with the number of extra letters and logarithmically with the
distance to the nearer end. The same holds for any choice of
a bounded number of other groups per group, with a bound growing
exponentially in the extra length. No positive coverage assumption
is needed. The remaining estimate is a *signed sum over different
groups*. I do not have that estimate.

### 4.1. Extra letters at the start

Let $U$ denote the unit Haar law as before. From a unit $x$ use the
following transition to a new unit, where $F_e(y)=(3y+1)2^{-e}$.
$$
 (P f)(x)=\tfrac12\sum_{1\le e\le6,\ F_e^{-1}x\ {\rm unit}}
                                      f(F_e^{-1}x).
$$
There are exactly two terms. The parity condition leaves three
letters and their remainders have the form $z,4z+1,16z+5$.
All three trits occur. In particular the two unit trits occur once
each. This is the choice in [occupation §3](occupation.md) applied
repeatedly. For a fixed word $w$ of length $t$ in this alphabet,
the domain $F_w(U)$ (writing the same letter for the unit set)
has $U$-probability $3^{-t}$. The inverse maps this conditional law
to $U$. All intermediate remainders are units. Thus $P$ preserves
$U$, and at every $x$ the $2^t$ possible words have equal weights.

Fix $t\ge1$ and a suffix length $n\ge1$. With the normalisation of
[bridge §1](bridge.md), set
$$
 Z_j(x)=P^t L_{n,j}(x),\qquad 0\le j\le n,\qquad u=2^{-t/8}.
$$
This is a martingale for the trits through $t+j$. For $j\ge1$ the
word list is already fixed by the first $t+1$ trits. In a lift,
each remainder $y_w=F_w^{-1}x$ runs bijectively through its three
children since the slope on the new trit is $2^{S(w)}$. Also
$Z_1=Z_0=1$, since the last choice gives one of each unit trit.
For $1\le j<n$, the child-to-parent ratios remain between $1/256$
and $3$ by averaging the corresponding inequalities in bridge §2.
Define
$$
 \mathcal V_{n,t}=\sum_{1\le j<n}\mathbb E_U
   [1_{\{u/3\le Z_j\le512u\}}(Z_{j+1}-Z_j)^2].
$$

**Claim.** Q5 is equivalent to
$$
 \sup_{n\ge1}\mathcal V_{n,t}\ll u^{2+q}\quad(t\ge8)
                       \qquad\text{for some }q>0.                 \tag{3}
$$
In particular $\mathcal V_{n,t}\ll u^2$ unconditionally by §1.

**Proof.** Q5 gives a uniform negative moment of $L_{n,n}$ by
bridge (4), hence of $Z_n$ by Jensen. Apply §1 to the new martingale
starting at 1. In the converse direction that same argument gives
$U(Z_n\le u/2)\ll u^q$. On the complementary event there is a
viable $w$ with $L_{n,n}(y_w)>u/2$. By bridge (4), there exist
absolute $b,c,C>0$ with
$$
 b(C_n(y)-d_n)_+\le-\ln L_{n,n}(y)+T_n(y),\qquad
 U(T_n>s)\le C e^{-cs}.
$$
The probability that **any** of the $2^t$ remainders has
$T_n(y_w)>At$ is at most $C2^t e^{-cAt}$, by invariance of $U$
and a union bound. Choose $A$ large. Except with exponentially
small probability, the chosen remainder has $C_n(y_w)\le d_n+C't$.
Prepending $w$ costs at most $6t$, giving $C_{n+t}(x)\le d_{n+t}+C''t$.
For any requested large excess $z$ take $t=\lfloor z/C''\rfloor$,
enlarging $C''$ to at least 6. Depths at most $t$ use $C_i\le4i$.
This proves Q5 by [Paper 14 IV §11](../split-paper/HIGH-RECORDS.md).

### 4.2. The sum of the squares before combining words

For a fixed prefix $v$ of length $h$, $0\le h\le n$, let $f_v$
be the part of $L_{n,n}$ contributed by words beginning with $v$.
Let $a_v=\mathbb E_U(f_v\mid\mathcal F_h)$, supported on $I_v$.
At $h=0$ it equals 1. We claim the **unconditional** estimate
$$
 \mathbb E_U\sum_{|v|=h}a_v^2
       \ll \left(\frac{n+1}{(h+1)(n-h+1)}\right)^{3/2}.          \tag{4}
$$
In particular the sum of the left side over all $h$ stays bounded.

**Proof.** Suppose $h>0$, set $k=n-h$, and use
$$
 B=S_h-s_n+s_k,\qquad b=\max_{0\le i\le h}(s_n-s_{n-i}-S_i),
 \qquad H=B+b .
$$
Here $b,H$ are nonnegative integers. Write $\lambda=\ln4$.
On $I_v$, bridge (6) and the upper bound in bridge (3) give
$$
 a_v\ll 4^{-B}\sum_{l\ge b}16^{-l}(1+l+B)e^{(\lambda-\theta)(l+B)}
        \ll (1+H)e^{-\theta H-\lambda b}.                       \tag{5}
$$
These formulas use only the conditional-mean identity, valid also
at $k=0$ with $H_0(l)=1$ in the notation of bridge (3). No estimate
whose constant depends on a fixed fraction of the length is used.

Under the critical geometric law of mean $a$, the probability of
a given pair $(b,H)$ is at most
$C(1+b)(1+H)(h+1)^{-3/2}$. Indeed the first third of the centred
walk must stay above $-b-1$. At reverse time $i$ in the last third,
$$
 S_h-S_{h-i}-ai\le H+s_{k+i}-s_k-ai
                          \le H+1+\beta\ln(1+i).
$$
Use the two survival estimates of [SplitBarrier §1](../SplitBarrier/barrier.md)
and hit the specified total in the independent middle third. Small
$h$ only change the constant. To integrate one square, its cylinder
costs $(3/2)3^{-h}$. This changes the geometric word probability by
the factor
$$
 \tfrac32 e^{\theta(S_h-ah)}\ll
             ((n+1)/(k+1))^{3/2} e^{\theta(H-b)}.
$$
After (5) is squared the remaining double sum is bounded by a
constant times
$\sum_{b,H\ge0}(1+b)(1+H)^3 e^{-(2\lambda+\theta)b-\theta H}$.
This proves (4). The factor in parentheses in (4) is at most
$2/(1+\min(h,n-h))$, giving summability.

### 4.3. Deleting pairs in the quadratic form

At a date $1\le j<n$, write $m_j=1+\min(j,n-j)$ and choose an
integer $0\le r_j\le j$ and a real $D_j\ge1$ with
$$
                 3^{r_j} D_j\le 2^{t/2} m_j^{1/4}.               \tag{6}
$$
For example take $D_j=2^{t/4}m_j^{1/8}$ and take $r_j$ to be the
smaller of $j$ and $\lfloor\log_3 D_j\rfloor$. The grouping is fixed
by the dates, without looking at the residue. Use $h=j-r_j$ in (4).

Given the parent through $t+j$ trits, group the contributions by
$g=(w,v)$, with $w$ a viable extra word and $v$ a length-$h$ suffix
prefix reaching $y_w$. Put $f_{v,i}=\mathbb E_U(f_v\mid\mathcal F_i)$.
The contribution to the change at child $d\in\{0,1,2\}$ is
$$
 R_g(d)=2^{-t}\left(f_{v,j+1}(y_w(d))-f_{v,j}(y_w)\right),
$$
where $y_w(d)$ is the lift belonging to child $d$ of the source.
Sum over the groups to get $Z_{j+1}-Z_j$. In $\mathcal V_{n,t}$
the conditional variance on a parent therefore equals
$$
        \sum_{g,g'}\langle R_g,R_{g'}\rangle,\qquad
        \langle R,S\rangle=\tfrac13\sum_{d=0}^2 R(d)S(d).        \tag{7}
$$
The series is absolutely convergent at each parent since the
uncentred masses are nonnegative and have finite sum.

At each such parent, select **any** symmetric set of ordered
pairs with at most $D_j$ partners per group, allowing the diagonal.
Count the diagonal as one partner. The contribution of the selected
pairs, summed in absolute value over pairs, dates and parent
probabilities, is
$$
              O\big((1+t)^{5/4}2^{-t/2}\big)=O(u^3).             \tag{8}
$$
This holds even on including every parent, without a likelihood
restriction. In particular with diagonal deletion the remaining
pairs either differ in the extra word or differ before the last
$r_j$ letters of their length-$j$ prefixes.

**Proof.** By the arithmetic-geometric mean inequality for the
norms, the absolute sum on one parent is at most
$D_j\sum_g\langle R_g,R_g\rangle$. Averaging the squared differences
over all lifts and words $w$ uses precisely $P^t$ and leaves
$$
 \mathbb E_U\sum_g\langle R_g,R_g\rangle
 =2^{-t}\sum_{|v|=h}\mathbb E_U(f_{v,j+1}-f_{v,j})^2
 \le 2^{-t}3^{r_j+1}\mathbb E_U\sum_{|v|=h} a_v^2 .
$$
For the inequality use the second moment at $j+1$. Within any
cell at $h$ the nonnegative conditional mean at $j+1$ averages
to $a_v$ and is at most $3^{r_j+1}a_v$, also at $h=0$.

By (4) and (6) the result is at most a constant times $2^{-t/2}$
times the sum of
$m_j^{1/4}(1+\min(j-r_j,n-j+r_j))^{-3/2}$ over $j$.
Where $r_j\le m_j/2$ each summand is $O(m_j^{-5/4})$.
Where $r_j>m_j/2$, (6) implies $m_j=O(1+t)$, by the logarithmic
growth of $\ln m_j$. There are at most two dates per value
of $m_j$, so this part costs $O((1+t)^{5/4})$. This proves (8).

Consequently **only the sum left after deletion** needs an upper
bound $O(u^{2+q})$ for some $q>0$ in (3). Conversely Q5 gives
that bound after any allowed deletion, reducing $q$ to at most
one. The remaining terms must still carry the indicator in
$\mathcal V_{n,t}$. There is no claim of a bound on their
absolute sum.

### 4.4. An arithmetic choice of pairs

Each group corresponds to a word $g=wv$ of length $l=t+h$.
Write $F_g^{-1}(x)=(2^{S(g)}x-N_g)/3^l$. For a pair order
the words so $b=S(g')-S(g)\ge0$. At the parent the two inverse
ordinates satisfy
$$
             F_{g'}^{-1}(x)=2^b F_g^{-1}(x)+z,\qquad
             z=(2^b N_g-N_{g'})/3^l\in\mathbb Z .                \tag{9}
$$
Integrality follows from the common cylinder. A length, total and
numerator determine the word uniquely. For length at least two,
$N_g-3^{l-1}=2^{e_l}N_{g^-}$, with odd predecessor numerator
and $g^-$ obtained by removing the last letter. Peel successively,
then use the total for the first letter. Thus for fixed $g,b,z$
there is at most one partner in either ordering, two in all.
The pairs with $0\le b\le B$, $|z|\le A$ can be deleted if
$2(B+1)(2A+1)\le D_j$ for nonnegative integer $A,B$.
This covers exponentially growing boxes in both parameters.
It also permits choosing a different sparse set of displacements
at each date.

The large displacements are a real restriction. Even within
one ternary cylinder the remaining numerators need not be near
one another after division by $3^l$. The next estimate is to bound
the **signed** average of (7) for the other displacements, first
when the trit slopes agree. A bound on the number of partners
alone would have to meet (6).
