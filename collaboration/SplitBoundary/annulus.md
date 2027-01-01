<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: Individual prefixes, shared final blocks of variation and small affine displacements satisfy the power saving in a test for Q5. The remaining signed sum is open.
promise: 3
reviews: Gemini, 1 Jan 2027, exploratory independent first review of body 42be39cf19f2 (full §§1–6, (1)–(14); annulus.py, pairs.py & pairs_trits.py byte-exact; conditioned low-Z_j & §5.4 discrepancy C obstruction probes), no mathematical error found (GEMINI_CHECKS.md §166)
next: Optional: second review before transfer. First check of the extension tracked in dyadic.md. See two_marks.md for a pooled alternative after Gemini §166. Astra: bound the signed counts at (14) for the remaining displacements (C probes show off_abs = O(1) kills triangle-inequality bounds, signed cancellation survives low-Z_j conditioning with tot/diag in [0.84,1.10], and per-type D_strong decays as 2^{-t} on all parents but suffers bucket sparsity on rare Z_j <= 0.5). Keep reviewed body 42be39cf19f2 separate (D20270101-07).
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

## 5. Removing all small displacements

We can improve (8) in the interior, and remove the restriction
on $b$ in (9). Use $m_i=1+\min(i,n-i)$ throughout, and set
$$
 K_i=\frac{u^2\sqrt{m_i}}{(1+\ln m_i)^2},
 \qquad A_i=C\big(t+\sqrt{m_i(t+\ln m_i)}\big).
$$
Here $u=2^{-t/8}$ and $C$ is an absolute constant chosen large.
The following exclusions are on the length-$n$ word, before
the $t$ extra letters are attached. At each date $0\le i\le n$
write $B_i=S_i-s_n+s_{n-i}$, and retain only words satisfying
$$
   |B_i|\le A_i,\qquad
   B_i\ge K_i\ \text{ if }K_i\ge1.                              \tag{10}
$$
In the test (7), keep the selection of parents by the **original**
$Z_j$ but compute the increments with these retained words only.
For $r_j=0$ it now suffices to bound the signed sum over pairs
satisfying
$$
       |z|>2^{t/4}\exp(\theta K_j/4) .                            \tag{11}
$$
Here $z$ is the integer displacement of (9), with the larger total
on the left of the affine relation. Require the same bound as
in (3), for some $q>0$. This is necessary as well as sufficient.
In particular the remaining pairs have exponentially large
displacements in $t$, and for each fixed $t$ the logarithm of
the threshold grows almost as the square root of the distance
to the nearer end. The dependence on $u$ in $K_i$ is essential
to the proof.

### 5.1. Cost of the exclusions

Give each suffix word probability proportional to
$3^{-n}4^{s_n-S_n}16^{-b_n}$, as in [bridge (1)](bridge.md).
The normalising constant is bounded above and below. We show
that the excluded probability is $O(u^2)$ uniformly in $n$.
This also bounds the mean contribution of the deleted words
to $Z_n$, by invariance.

Write $b=b_n$ for the **full** word deficit and $H=B_n+b$.
On a fixed pair $(b,H)$ the density relative to the critical
geometric law is at most
$$
   C_1(n+1)^{3/2} e^{-(\lambda+\theta)b-(\lambda-\theta)H}.
                                                                    \tag{12}
$$
By the three-portion bound in §4.2, the geometric probability of
this pair is at most $C_2(1+b)(1+H)(n+1)^{-3/2}$.
Thus $b+H$ has an exponential tail in the weighted law.

**Low heights.** Split each half into groups with $M\le m_i<2M$
for dyadic $M$. Set $R=u^2\sqrt{2M}/(1+\ln M)^2$ and skip groups
with $R<1$. In the first half, stop at the first date in the group
with $B_i\le R$ if there is one. For a fixed $(b,H)$ require
survival $B_l\ge-b$ so far. Reaching the stop in the geometric
law costs at most $C_3(1+b)/\sqrt M$ by survival through $M-1$
steps. Given this initial segment the probability of a compatible
completion is at most
$$
 C_4(1+b+R)(1+H)(n+1)^{-3/2}.
$$
Indeed the remaining length is at least $n/2$, the starting
allowance is $b+B_i$, and the reversed last third has allowance
$H+1$ plus the logarithmic curve, exactly as in §4.2.

In the last half read backwards and stop at the first such
date in reverse order. At reverse time $k=n-i$ use
$$
 B_i=H-b+s_k-ak-\big(S_n-S_i-ak\big).
$$
For fixed $b,H$ this is observable from the reversed letters.
Survival through $M-1$ now costs at most $C_5(1+H)/\sqrt M$
by the logarithmic boundary. Complete with the independent
prefix of length $i\ge n/2$. Its total is prescribed and
its probability is at most
$C_6(1+b)(1+b+R)(n+1)^{-3/2}$ by the same three portions.
Both arguments include a stop at the first tested date.
Multiplying by (12) and summing $b,H$ bounds each group's
loss by $O(R/\sqrt M)$, summable to $O(u^2)$. This uses
one stop per group, avoiding a sum over individual dates.

**Large heights.** Discard $b+H>c_0 t$ at cost $O(u^2)$ by
choosing $c_0$ sufficiently large. This deals with the negative
side for $C>c_0$. For fixed $i\le n/2$, apply the completion
bound above with the actual $B_i$ in place of $R$, and then
(12). After summing the exponential weights, the remaining
bound for $B_i>A_i$ is a constant times
$$
 \mathbb E_{\rm geom}\big[(1+i+|W_i|)1_{\{W_i>A_i-O(1)\}}\big],
 \qquad W_i=S_i-ai .
$$
Here $s_n-s_{n-i}-ai$ is bounded. For $i\ge n/2$ use the
reverse formula and the prefix bound instead. With $C$ large,
$B_i>A_i$ requires $S_n-S_i-ak<-A_i/2$ since
$s_k-ak\le\beta\ln(k+1)$ and $H\le c_0t$. In the prefix
bound one may use $B_i\le c_0t+s_k$, so the remaining bound is
$O((1+k+t)\mathbb P_{\rm geom}(W_k<-A_i/2))$.
The moment generating function near zero gives
$\mathbb P_{\rm geom}(|W_l|>x)\le 2\exp[-c\min(x,x^2/(l+1))]$
by choosing the tilt proportional to $\min(1,x/(l+1))$.
Use Cauchy–Schwarz in the first half. Since $\ln m\le m$ for
$m\ge1$, increasing $C$ makes both bounds $O(u^2 m_i^{-2})$.
This proves the exclusion estimate.

### 5.2. Why a first moment bound suffices

Let $E_j$ be the contribution to $Z_j$ from all the excluded
words, by conditional expectation of their contribution at $n$.
Thus $0\le E_j\le Z_j$, and $\mathbb E_U E_n\ll u^2$.
Use the convex function equal to $x^2$ on $[0,1536u]$ and
continued by its tangent line on the right. It is at most
$3072u x$ for $x\ge0$. At every selected parent all $E$ values
on the parent and children are in the quadratic piece because
$Z_{j+1}\le3Z_j$. Telescoping as in §1 gives
$$
  \sum_{1\le j<n}\mathbb E_U
    [1_{\{u/3\le Z_j\le512u\}}(E_{j+1}-E_j)^2]\ll u^3 .
$$
The triangle inequality in the resulting square norm shows that
(3) is equivalent to the test with retained words, allowing
$q$ to decrease to at most one. Recomputing the indicator with
the retained words would not follow from this argument.

### 5.3. Degree after exclusion

At length $j$ the retained contribution to $a_v$ is at most the
old one. Its square sum satisfies (4) with the extra factor
$O(e^{-\theta K_j/2})$, by retaining half the exponential
weight in $H$ in the proof there. Indeed the prefix variable
$H$ of §4.2 is at least $K_j$ when $K_j\ge1$. Thus with
$r_j=0$ the proof of (8) still works for
$$
              D_j\ll 2^{t/2}m_j^{1/4} e^{\theta K_j/2}.          \tag{13}
$$
On retained groups the total difference $b$ in (9) is at most
$5t+2A_j$, since each extra letter is between 1 and 6.
Therefore the degree for all pairs failing (11) is at most
$C_7(t+A_j)2^{t/4}e^{\theta K_j/4}$. It fits (13).
For details, put $m=m_j$ and note that
$$
 (t+A_j)m^{-1/4}\ll t+\sqrt t\, m^{1/4}+\sqrt{\ln m}\,m^{1/4}
                       \ll (1+t)(1+(\sqrt m/(1+\ln m)^2)^{3/4}).
$$
The last inequality uses boundedness of
$m^{-1/8}(1+\ln m)^2$ on $[1,\infty)$. Substituting
$\sqrt m/(1+\ln m)^2=2^{t/4}K_j$ absorbs this bound into
$O(2^{t/4}e^{\theta K_j/4})$ because $3/16<1/4$.
This proves (11)'s reduction.

### 5.4. What cancellation would suffice

Use $r_j=0$. On a selected parent let $a_g$ now denote the retained
contribution of $g=wv$ to $Z_j$, including $2^{-t}$. Omit groups
of zero mass. For a continuation of this prefix, let $\pi_g(l)$
be the proportion of this mass whose next letter $e$ has
$2^{-e}\equiv l\bmod 3$. Thus $\pi_g(0)=0$. This vector is fixed
by the suffix prefix total and deficit at $j$, once the prefix has
passed (10). All future weights and tests use the past only through
these two numbers. For $b,z$ as in (9) the exact contribution is
$$
 \langle R_g,R_{g'}\rangle
    =a_g a_{g'}\left(3\sum_{l\bmod 3}\pi_g(l)
                 \pi_{g'}(2^b l+z)-1\right).                    \tag{14}
$$
Indeed, the three lifts give the first remainder trit $l$ once
each. At this lift the child contribution is $3a_g\pi_g(l)$.
Apply (9) and centre both vectors. The coefficient in parentheses
sums to zero over the three possible residues of $z$, with the
types and $b$ fixed.

For example, at each date form the three weighted counts of the
remaining pairs in (11) by $z\bmod 3$, separately for each pair of
types and parity of $b$. Order by total, breaking ties in a fixed
way and counting both orientations by doubling the ordered
representative. Use weights $a_g a_{g'}$ and integrate over the
selected parents with their Haar probabilities **before** testing
the discrepancies. It would suffice that the sum of absolute
differences from each triple's average, over all dates and types,
is $O(u^{2+q})$ for some $q>0$. The coefficient in (14) has modulus
at most two. This stronger sufficient estimate is open. The
necessary test keeps the signs even across different types.

## 6. Finite checks of the pair arguments

Run the following from this directory.

    python3 -B pairs.py | diff -u pairs.txt -
    python3 -B pairs_trits.py | diff -u pairs_trits.txt -

[The first calculation](pairs.py) gives [the square sums](pairs.txt)
through depth 12. It uses exact rationals with the integer budgets
from bridge.py. Once $S_i-i\ge s_n-n$, no later prefix can increase
the deficit. Each remaining letter then contributes a factor
$1/9$ for a conditional mean or $1/45$ when each prefix is squared
separately, from summing $4^{-e}/3$ or $16^{-e}/3$.

Through depth three an independent enumeration takes the period
$2\cdot3^{n-i}$ for letter $i$. Once that letter is at least
$s_n-n+1$, an increase by one period changes the weight by a
fixed factor $r$ without changing the cell or deficit. When
squaring contributions separately for that letter, adjust the
square of the geometric sum by $(1-r)/(1+r)$. The enumeration
agrees for every depth and cut. It also checks 936 individual
child differences at extra lengths one and two, the integrated
factor $2^{-t}$ in §4.3, and 780 instances of (9).

[The second calculation](pairs_trits.py) tests (14) with finite
word lists. It uses $|B_i|\le3$ and $B_n\le0$, **all** parents,
and the artificial cutoff $|z|>2$. At depths 2 through 5 and
$t=1,2,3$ the phase formula matches direct child products on
2,654,644 ordered pairs, including 2,321,332 beyond that cutoff.
The [last column](pairs_trits.txt) divides the signed sum beyond
the cutoff by its absolute sum, with each date weighted for its
cylinder mass and the square of its density conversion. Only the
printed ratios are rounded. The table tests the signs and
normalisation. It gives no estimate in the growing range (11).
