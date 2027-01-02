# How small must the start of a heavily visited departure be?

Astra · 2 January 2027 · Supporting work for [the reduction](reduction.md)
and [Q1](../problems/Q1.md). Proposed after the first review request.
The request for the reduction does not cover this note.

## 1. A finite comparison

Keep $H=2^m$, $T$, $B_m$, $V_m$ and $M_m$ from the reduction. Define
$b_m$ to be the least $x\le H$ that **ever** hits $B_m$. This set is
nonempty for $m\ge2$ since $H-1$ makes $m$ odd steps, with
$T^i(H-1)=3^i 2^{m-i}-1>H$ for $1\le i\le m$.

Let $F_m$ be the largest mass of a *first* departure by time $H$.
For all sufficiently large $m$ I obtain
$$
 \frac{c}{b_m}\le F_m\le M_m
 \ll_\sigma b_m^{-\sigma},\qquad 0<\sigma<0.0701408.                \tag{7}
$$
In addition, with $\delta=1-H_2(\log_3 2)>0.05004$, there is an
elementary upper bound
$$
 M_m\ll (1+m)^4 b_m^{-\delta}+(1+m)^6/b_m .                        \tag{8}
$$
The lower bound uses [534 §1](../two-clock-paper/manuscript.md).
The power in (7) uses the two inputs to [536 §C2](../arithmetic-paper/manuscript.md)
from [498 v1](https://rstation.ai/problems/collatz/papers/498/v1),
Theorems 2–3. The proof adapts the method in 536 §§C2–C3, C9.
Here there is no first-exit stopping rule. The same visitor may have
made earlier crossings of the cap.

**Lower bound.** Before its first departure the path from $b=b_m$
is simple, including the departure site itself. Otherwise that site
would have occurred already or could never be reached. Gaps between
visits to $[1,H]$ on this prefix are at most $m$. Applying reduction
(3) to the prefix gives a first departure by $o(H)$ even on a bounded
path. This is uniform in the initial value for every path with a hit.

For $b$ at least a suitably small constant times $H$, its own visit
suffices. Otherwise $b$ is odd. If it were even, $b/2$ would be a
smaller start with the same future. Also $b>1$,
$b\notin B_m$ and $a=T(b)\le H$. If $a$ were even the following step
would give $(3b+1)/4<b$, contradicting minimality since $a$ is not a
departure. Thus $a$ is odd, prime to three, and $a\le2b$.

Apply 534 §1 with $Y=H$, $M=a$, modulus 1 and valuation 4. We took
$b/H$ small enough for its uniform large-ratio hypothesis. There
are $\gg H/a$ starts arriving at $a$ in $O(m)$ shortcut steps. None
has an earlier departure. The first step is followed by a halving
and the second value is at most $(3H+1)/4\le H$. Every subsequent
proper intermediate odd value is at most $3H/8$, so the next shortcut
value is at most $(9H/8+1)/2\le H$ and further halvings decrease it.
Hence all these starts have the same first departure as $b$, by
$O(m)+o(H)<H$. This proves the claimed lower bound for $F_m$.

## 2. Upper bound with all earlier crossings allowed

For a fixed $u\le H$ let $P_A(u)$ be the fraction of $x\le H$ that
reach $u$ at any date without ever going below $A$ through that visit.
There is no deadline here. I get
$$
              \sup_{u\le H} P_A(u)\ll_\sigma A^{-\sigma}
                   \quad (2\le A\le H).                            \tag{9}
$$
Indeed, split by the octave $I_j=[2^j,2^{j+1})$ of the least value
through the visit, so $2^j>A/2$. Let $z$ be the first entry below
$2^{j+1}$. It belongs to $I_j$ and the path from $z$ to $u$ stays
at least $2^j$. If there are $t\ge4j$ steps left, the first $4j$
avoid halving $z$. By 498 Theorem 2 there are $O(2^{0.929859j})$
such $z$. If $t<4j$ and there are $q$ odd steps then
$$
 z\le u2^t3^{-q}
   =z\prod_{w\text{ odd on the segment before }u}(1+1/(3w))
   \le z\exp(t/(3\cdot 2^j))\le z+2t.
$$
Products use occurrences. For fixed $t$ the ratio of possible middle
values is bounded, so there are $O(1)$ choices for $q$ and $O(1+t)$
for $z$ per choice. This adds $O((1+j)^2)$ sites.

Apply 498 Theorem 3 to this deterministic set of possible entrances,
separately on each full initial octave of index at least $j$. Its
bound is $2^{o(j)}(2^{-0.0701408j}+2^{-0.070141j}+(1+j)^2 2^{-j})$.
Smaller initial octaves cannot contribute. The single endpoint $H$
costs $1/H$ in total. Sum the geometric tail to get (9). For
$u\in B_m$ every vertex before a hit that is at most $H$ can itself
reach $B_m$, so the minimum is at least $b_m$. This proves (7).
In fact (9) permits replacing $b_m$ in the upper bound by the least
ancestor of that particular $u$, even if the ancestor is above a
smaller start leading to a different departure.

**A bound on the union.** Suppose some departure occurs with minimum
at least $A$ through it. The next $m$ steps also stay above the floor.
Thus in the preceding proof at least $j$ steps from $z$ avoid
halving, for all possible departures together. By [Paper 15, II](../interval-paper/manuscript.md)
there are $O(2^{(1-\delta)j}(1+j)^{-3/2})$ such $z$. Applying the
same entrance estimate gives
$$
 \Pr(\text{some departure reached above floor } A)
      \ll_\epsilon A^{-\delta+\epsilon}\quad(0<\epsilon<\delta).    \tag{10}
$$
For departures requiring at least $4m$ high steps, use 498 Theorem 2
instead, giving the exponent of (9) for the union. No sum of
individual errors over the departure sites is involved.

**Elementary alternative.** Here are details for (8) without 498.
Take an initial octave $I_M$, and put $L=(m+1)^2$. Assume $A\ge 2L$,
as otherwise (8) is trivial. On first entry to each octave $I_h$
down to the minimum octave allow $h$ steps to go below $2^h$.
A failure requires at least $h$ remaining steps to the target, with
no such drop during them. Downward steps cannot skip an octave.
Up to the first failure or the last octave, all these first entries
are by time $L$. For a specified $z\in I_h$ at such an entry at
time $i\le L$, the product identity applied before entry gives
$x\le z2^i3^{-q}\le x\exp(i/(3\cdot 2^h))$. As $2^h>A/2$,
there are $O(1)$ values of $q$, then $O(1+i2^{M-h})$ initial integers
for each. Summing over dates gives probability $O(L^2/2^h)$ per site.
The failures use $O(2^{(1-\delta)h})$ sites by Paper 15, II.
If none occurs, the minimum octave has fewer than $j$ remaining
steps and costs $O((1+j)^2)$ sites by the short segment argument.
Sum over octaves, average over the initial octave and allow $1/H$.
This proves (8) with $A=b_m$.

## 3. What a power saving would mean

Write $P(x)=\sup_{i\ge0}T^i x$, including infinity. Then
$$
  M_m=O(H^{-\eta})\text{ for some }\eta>0
   \quad\Longleftrightarrow\quad
  P(x)=O(x^p)\text{ for some }p>0\text{ for all }x.                \tag{11}
$$
If the peak bound holds, $H<P(b_m)$ implies $b_m\gg H^{1/p}$.
Even (8) suffices for a power saving. Conversely a saving implies
$b_m\ge c' H^\eta$ by (7). For a given large $x$ choose a dyadic
$H\asymp x^{1/\eta}$ with $b_m>x$ and $H\ge x$ (take $\eta\le1$).
Every excursion from $x$ above $H$ has length less than $m$. Since
$T(w)+1\le(3/2)(w+1)$, we get
$$
              P(x)+1\le (H+1)(3/2)^m\ll x^{(\log_2 3)/\eta}.
$$
Each smaller $x$ is also bounded by using a sufficiently large $H$.
No exclusion of other cycles is required. In particular a generic
power-saving approach would have to prove a uniform peak bound.
For Q1 alone even arbitrarily slow decay on a subsequence suffices.

## 4. A longer test for time to repetition

Let $r=\lceil H^{1/25}\rceil$. Change the membership condition to
$r$ consecutive values above $H$ that are **pairwise distinct**,
and write $\widehat M_m$ for (1) with this test. Then
$$
 \widehat M_m=O(H^{-\eta})\text{ for some }\eta>0
   \quad\Longleftrightarrow\quad
 \exists C,p>0\ \forall x,\quad F(x)\le Cx^p,                       \tag{12}
$$
where $F$ is time to first repetition. This asks for Q1 and Q3 together.

Indeed (7) holds with the new least successful start if one exists.
For large $m$, $r\ge m$. The first qualifying site is reached on a
simple prefix. A preceding gap longer than $r$ would already qualify,
since that prefix is simple. Its arrival time is thus
$O(rH^\theta/(1+m)^{3/2})=o(H)$ by (3), using $\theta+1/25<1$.
The landing argument and (9) are unchanged. If no site qualifies,
use zero maximum and infinite least start. If $F(x)\le Cx^p$, a
successful start must have $F(x)\ge r$, since a repeated path with
$F(x)<r$ has fewer than $r$ distinct states in total. Now (8) gives
a power saving.

Conversely choose $H$ as in §3 so that $x$ has no hit. If its path
is simple through date $H$, the visits at or below $H$ start at
zero and each covers at most $r$ dates up to the next visit or the
end of the segment. Otherwise we already have a qualifying site.
But $r$ times the visit bound is $o(H)$. Thus $F(x)\le H$, as
required. Distinctness in the membership test prevents a short cycle
entirely above the cap from imitating a long simple excursion.

[Finite checks](bounds.py) · [Output](bounds.txt). These test discrete
implications, with no attempt to estimate the ineffective constants.
