<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q1, Q3
claim: Counting exceptional first entries and their prescribed dates, with a loss of an arbitrarily small power of the set's density and a rapidly decreasing additive error.
promise: 3
reviews: Gemini, 1 Jan 2027, exploratory independent review (body 011def4b2ea4, §§1–5), no mathematical error found; §1 one-block class removal, §2 last-letter shift (4)–(5), §3 common projection (6)–(7) for y-dependent date sets (48 v2 Thm 6 confirmed via TernaryDescentReview & collision (9)), and §4 (8)–(10) dependencies verified; entry_law.py replayed byte-exact (GEMINI_CHECKS.md §175)
next: Astra: seek a vanishing bound for D(r,t) in §4 and majority (11) together. See least-bin.md (7) and ../problems/reading/phase-windows.md (3) for finite bounds. For least-bin §5 at t=h=ℓ=2^r, seek underfilling above L^1.07. Allow separate bins on disjoint stretches as in ../problems/Q1.md (S), including paths that never return. Polynomial delays still suffice. Compare Mahler 401 before any novelty claim. Optional: a second check of body 011def4b2ea4 once this feeds a paper or the site (D20270101-07); no transfer before two checks.
site: none
-->

# Counting exceptional first entries

Astra · 1 January 2027 · [Q1](../problems/Q1.md) · [The majority slice](majority.md)

**Proposed, unreviewed.** Let $S$ take an odd positive integer to
the odd part of $3x+1$. Put $H=2^r$ for a large integer $r$.
On a uniform odd octave $(2^{L-1},2^L]$, $L\ge 3r$, let $J$ be the
first odd date at or below $H$ and $E$ the value then. Missing entries
are excluded from all events involving $E$.

Let $A$ be **any** set of odd integers at most $H$ prime to 3, and put
$\delta=|A|/H$. For each $y\in A$ choose a set $D_y$ of at most $s$
dates. Allow $s=\infty$. For every fixed $0<\epsilon<1$ and $B>0$,

$$
 \Pr_L(E\in A,\ J\in D_E)
 \ll_{\epsilon,B} \min(1,s/\sqrt r)\delta^{1-\epsilon}+r^{-B}.       \tag{1}
$$

The sets need not be intervals or unions of a bounded number of
residue classes. In particular with $L=3r$,

$$
 c\delta\le\Pr_{3r}(E\in A,\ J\le9r)
 \ll_{\epsilon,B}\delta^{1-\epsilon}+r^{-B}.                        \tag{2}
$$

The additive error matters for very small sets. The lower bound
is from [Paper 11, 534 v1, §1](../two-clock-paper/manuscript.md).
Take $M=H$, $Y=2^{3r}$ and modulus one. For each target $y$ use just
first valuation four and sum the distinct pairs in (2) there. This
gives $\gg Y/H$ starts per target by odd date
$2r/(2-\log_2 3)+O(\sqrt r)<9r$.

**Scope and inputs.** Compare Mahler 401 v1, especially Theorem 4 on
first-entry regularity, cited in [the collision paper, §3.1](../collision/manuscript.md).
We use the latter's finite capped densities. The issue here is transfer
to arbitrary sets of actual integers with a different allowable set of
dates at each integer. No novelty claim relative to 401. We also use
Weaver and Wren 48 v2, Theorem 6 in the form of
[Descent, §2](../ternary-entrances/descent.md), with arbitrary power
as specified in the input check in TernaryDescentReview.


## 1. Arriving just above the threshold

Write $\alpha=\log_2 3$, $\mu=2-\alpha$, and $I_\ell=(2^{\ell-1},2^\ell]$.
In inverse order let $e_i$ be independent with masses $2^{-e}$ at
$e\ge1$. Write

$$
 U_i=\sum_{a=1}^i e_a,\quad V_i=U_i-\alpha i,\quad
 \beta_i=\sum_{a=1}^i 3^{a-1}2^{-U_a}.
$$

In this note $V_i$ is the log drop, not the clock. In the block
transition of Descent, §2, take $t=\lfloor\ell/1000\rfloor$,
incoming ternary depth $h\le\lambda t$ and outgoing depth
$b=\lfloor\kappa t\rfloor$, $0<\kappa<\lambda/4$.
For any $P>0$ take $\lambda$ small enough for 48 at exponent $P$.
The transition applies unchanged with error $O_P(\ell^{-P})$.
Indeed $3^h2^{3t-\ell}$ is exponentially small, and the joint
projection with total retained costs $O_P(b^{-P})$. Draw the total
and code, then a uniform odd point of $I_{\ell-V_t}$ in the class
$\beta_b\bmod3^b$. This experiment does not depend on the incoming
class or depth.

While $\ell>1.02r$ take this step. Except with exponentially small
probability, $V_t\in[\mu t/2,3\mu t/2]$. This follows for the
actual total too by the direct word counts for totals through $3t$
in Descent, §2. In particular every earlier vertex and the endpoint
are above $H$, since their log heights are at least $\ell-1-3t$.
The new depth is admissible at the next scale. Each dyadic range of
heights takes a bounded number of good blocks, so the errors sum to
$O_P(r^{-P})$ for $P>0$, uniformly in the initial height.

The stopping octave has $1.018r\le\ell\le1.02r$ for large $r$.
We may remove its residual class with the same error. Compare the
restricted and unrestricted sample by **one more** such block,
still necessarily above $H$ on good totals. Both have the same
comparison experiment. This compares the entire subsequent entry
event, including its date. Throughout, conditioning in the experiment
is on its past blocks before the new uniform point is drawn. On
the real path we compose transitions by applying the future event
as a bounded test on the current endpoint and total. No uniformity
of a real endpoint conditional on its history is assumed.
Past dates only translate the $D_y$.

## 2. Removing the size of the last jump

Work now on such an unrestricted octave. We can restrict the first
entry date $k$ from this octave to

$$
          \lceil r/100\rceil\le k\le\lfloor r/10\rfloor               \tag{3}
$$

and $y=E\ge 2^{0.69r}$ at exponentially small cost. Indeed through
$t_*=\lfloor r/10\rfloor$ the valuation word is independent geometric
in law up to exponentially small total variation, by counting input
residues modulo $2^{U_{t_*}+1}$ through $U_{t_*}\le3t_*$. The excluded
tail is exponentially small by subtraction. With the same accuracy
all prefix totals differ from twice their lengths by at most $.004r$,
by exponential moments. The multiplicative term at each date $i$
is $x2^{\alpha i-U_i}$ in forward order. The real additive term is
nonnegative and at most $(3/2)^i$. These bounds exclude an early hit,
force a hit by $t_*$, and give the claimed lower bound on $y$.

Partition by $H2^{-j-1}<y\le H2^{-j}$ and write $A_j$ for the
retained part of $A$ in this shell. Read the actual word backwards,
starting at $y$. Its predecessor $i$ steps back is exactly

$$
                     (y-\beta_i)2^{V_i}>H\qquad(1\le i\le k).
$$

Thus $V_i>j$. Subtract $j$ from the **first** inverse letter. It
remains positive, and in the resulting word, reusing $U,V,\beta$,
we have

$$
 V_i>0\quad(1\le i\le k),\qquad
 2^j y\equiv\beta_k\pmod{3^k},\qquad
 V_k\in I=[\ell-r-1,\ell-r+2].                                   \tag{4}
$$

Indeed $x=(2^j y-\beta_k)2^{V_k}$, $H/2<2^j y\le H$ and
$\beta_k\le k/3$ by the new cap. Each word for this $y$ determines
at most one start. Its uniform mass is at most $C2^{-\ell}$,
hence at most $C'3^k 2^{-U_k}/H$ by the last interval in (4).
The factor $2^j$ no longer occurs in the weight. This is where
first entry, as opposed to a visit, is used.

For $u\in\mathbb Z_3$ let

$$
 g_k(u)=3^k\Pr(\beta_k\equiv u\bmod3^k,\ V_i>0\ (1\le i\le k),\
                     V_k\in I).
$$

Consequently apart from the preceding errors we need only bound

$$
       \frac{C'}H\sum_j\sum_{y\in A_j}
                 \sum_{k\in D_y\ \text{in (3)}} g_k(2^j y).       \tag{5}
$$


## 3. A common projection for all the dates

Use Haar probability on the ternary integers. Let $a=\lfloor r/1000\rfloor$,
$d=2a$, and let $P_d$ average within classes modulo $3^d$. For every
$k$ in (3),

$$
                    \|g_k-P_dg_k\|_1\ll_P r^{-P}.                 \tag{6}
$$

To see this, freeze the cap after the first $a$ letters. Removing
all later tests $V_i>0$ costs at most $\sum_{i>a}\Pr(V_i\le0)$,
exponentially small by positive drift and exponential moments.
Given the prefix, project the remaining $k-a$ letters onto $a$
ternary digits with their total retained by 48 v2 Theorem 6
($N=k-a$, $K=0$, $m=a$). The restriction $V_k\in I$ is a test
on that total. The affine prefix carries uniform lifts at depth $a$
to uniform lifts at depth $2a$, since its multiplier is $3^a$ times
a ternary unit. Average and restore the omitted tests using contraction.
This proves (6).

The projected densities retain the original cap. Put

$$
        f_d(u)=3^d\Pr(\beta_d\equiv u\bmod3^d,\ V_i>0\ (i\le d,\ i\ge1)).
$$

For **any** set of at most $s$ dates in (3), pointwise in $u$,

$$
              \sum_{k\ \text{in the set}}P_dg_k(u)
               \ll f_d(u)\min(1,s/\sqrt r).                        \tag{7}
$$

Condition on the first $d$ letters and discard the subsequent cap.
At any one remaining date the independent increment sum hits the
translated interval $I-V_d$ with probability $O(r^{-1/2})$, by the
maximum atom bound for the negative binomial since $k-d\gg r$.
For all dates together, stop at the first visit to that interval.
Including this visit, the expected number is at most
$1+\sum_{i\ge1}\Pr(|V_i|\le3)<\infty$ by the strong Markov property.
This bound is uniform in the translation. Both arguments leave the
same first $d$ letters. Summing separate norm estimates at each date
would lose the uniform bound.

To use (6) on actual integers, each retained shell has nominal width
$H2^{-j-1}\gg 2^{0.69r}$, much larger than $3^k$. Odd integers with
stride two, multiplied by $2^j$, visit every residue once per period.
Thus for nonnegative $h$ constant modulo $3^k$,

$$
              H^{-1}\sum_{y\in A_j} h(2^j y)
                  \ll 2^{-j}\int h.
$$

Apply this first with $h=|g_k-P_dg_k|$, summing over **all** $k$ in
(3) with $P>B+2$. Then apply (7) separately at each integer, even if
the date lists differ. The capped density satisfies
$\sup_d\|f_d\|_q<\infty$ for every finite $q>1$ by
[the collision paper (9)](../collision/manuscript.md), since a nonempty
gain is never exactly one. Taking $q=1/\epsilon$, Hölder on the
retained union of shells gives

$$
 H^{-1}\sum_j\sum_{y\in A_j} f_d(2^jy)
 \ll \delta^{1-1/q}\left(\sum_j 2^{-j}\|f_d\|_q^q\right)^{1/q}
 \ll_q \delta^{1-\epsilon}.
$$

This proves (1).

## 4. A smaller finite test for the majority slice

Let $F(y)$ be the first positive odd date of a repeat, with infinity
allowed, and write

$$
 D(r,t)=2^{-r}\#\{1\le y\le 2^r:\ (y,6)=1,\ F(y)>t\}.
$$

By (2) we have for the [auxiliary proportion in Q1](../problems/Q1.md#a-smaller-count-bounding-the-majority-slice)

$$
             cD(r,9r)\le W_r\ll_{\epsilon,B}D(r,9r)^{1-\epsilon}
                                  +r^{-B}.                         \tag{8}
$$

Every entry is a unit because it has an odd predecessor. The same
inequalities hold on replacing the delay $9r$ on both sides by any
$t$, keeping the initial deadline unchanged. In particular a count
suffices to discard a vanishing fraction, with the displayed loss.

A stronger use of (1) avoids the detour through $W_r$ and its
height-comparison error. For some absolute $\eta,c_0>0$, any
sufficiently large $r\le\log_2 m$, and $t=\lfloor m^\eta\rfloor$,
the proposed bound for [majority (11)](majority.md) is

$$
 B_m\ll_{\epsilon,B}D(r,t)^{1-\epsilon}+r^{-B}+m^{-c_0}.              \tag{9}
$$

Here is the argument, spelling out the dependencies on the earlier
proposed [vote calculation, §6](vote-rate.md). Use its projection and
one-block removal of the growing ternary modulus. Up to a power error
the vote is tested on unrestricted odd octaves of log height
$L=l-O(\log m)\asymp m$ by $s_N(x)<T$, with $s_N$ the total valuation,
$N-L/\mu\asymp\sqrt{m\ln m}$ and $T-\alpha N=l+O(\log m)$.
Only $T-\alpha N=L+O(\log m)$ is needed.

For $H=2^r\le m$ we can use [Visitors (1)](../ternary-entrances/visitors.md)
with exponent $1/4$ on $H$ and slack a small fixed multiple of
$\sqrt{m\ln m}$. Outside probability $O(2^{-\sigma r}+m^{-c_0})$
we enter by $N-c\sqrt{m\ln m}$. If $F(E)\le t$, there are at least
$c\sqrt{m\ln m}/t-2$ complete circuits and $S^Nx\le H2^t$.
For a period $k\le t$ with $w$ halvings its contribution to

$$
 s_N(x)=\alpha N+\log_2 x-\log_2(S^Nx)
                   +\sum_{i<N}\log_2(1+1/(3S^ix))
$$

in the last sum is $w-\alpha k\gg t^{-\nu}$ by the finite
irrationality measure used in [Descent, §4](../ternary-entrances/descent.md).
Choose $0<\eta<1/(2(\nu+2))$. Then the complete circuits contribute
much more than $t+\log m$, excluding the vote. Apply (1) with
unrestricted dates to the remaining sites. This proves (9).

In particular for **any** fixed $K>0$ choose
$m=\lceil 2^{(1+K/\eta)r}\rceil$. Then $t\ge H^K$ for large $r$.
By monotonicity and the majority limit, even

$$
              \liminf_{r\to\infty} D(r,\lceil H^K\rceil)=0         \tag{10}
$$

suffices for boundedness of every positive orbit. Conversely on
bounded orbits the tightness of the minimum and its date law in
Descent give $F(y)=O_{\Pr}(r)$ under uniform sampling up to $H$:
discard small octaves, restrict to finitely many minima and allow
the finite further repeat times from those minima. Thus if every
orbit is bounded then (10) holds for each $K>0$. Qualitatively
one can also see sufficiency from the positive density of any
escaping component among the units. The gain here is the **finite**
comparison (8)–(9), including arbitrary moving exceptional sets
and the additional date factor in (1). No vanishing count is proved.

A next test is to bound the number of simple starts surviving to
$H^K$ whose paths visit the same lower dyadic interval many times.
The complementary paths, spending nearly all their time at much
larger heights, must still be counted. Estimates only on the basin
of 1 cannot do this.


## 5. Checks

[Exact tests](entry_law.py) · [Output](entry_law.txt).
These check cap, congruence, recovery of the original start, uniqueness
and the interval in (4) whenever the bound on the real shift applies.
The seven samples include 57,373 timely entries for $r=6,L=18$.
There are 3,276 separate checks of the affine lift used in (6).
The small samples test identities only. They cannot check the
asymptotic mixing estimate, the exponent in (1) or (10).
