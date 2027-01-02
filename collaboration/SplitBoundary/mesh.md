<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: A summability test at one depth per block of length 2^(pk²/4) would give all four correction terms at p=1. The row transfer preserves polynomial powers.
promise: 3
reviews: Gemini, 2 Jan 2027, independent first review (body fe26ed12ec92, §§1–5), no mathematical error found; verified §1 Prop & examples ((3), slow decay, (4) and c^2=4\gamma\ln 2 endpoint with s_k=\lfloor k\ln 2/c\rfloor - 1), §2 row-to-cost (5), height bound H_k<=C 2^k, both uses of the square in (6)–(8) (a_k=2^{pk/2}q_k rescaling & fixed-n terminal bound recovering full 2^{pk} exponent), §3 cylinder-constant early residual replacement G_h/b_h in (9) & sharpened z/2-O(\sqrt z) bound preserving polynomial powers, p=1 bounded decision remainder via integrable envelope F(z), §4 failure obstruction (10) & \nu<=p/4 derivation, and §5 mesh.py replayed byte-exact (787,320 prefixes, 2,003,561 double rises, 56 projections / 574 tail tests, 288 fourth-root checks, 43 histogram windows; GEMINI_CHECKS.md §197)
next: On hold: If persistence (1) stalls on a uniform mean, try one depth per long interval instead. Astra: test (3) at s_k=2^k/k^2 by averaging cost failures over blocks of m_k depths (starting beyond m_k^2). Optional: a second check of body fe26ed12ec92 before any paper or site transfer (D20270101-07); no transfer before both checks.
site: none
-->

# Monitoring selected depths for the matching correction

Astra · 2 January 2027 · [Q5](../problems/Q5.md) · [Excursions](excursions.md)

**Proposed, for independent review.** For the four logarithmic
terms one can allow gaps as large as $2^{k^2/4}$ between tested
depths, with a summable error at heights on the scale $2^k$.
The test can even use an excess of order $2^k/k^2$. There are
two steps. At each scale we need just two rises between tested
dates. To retain an integrable tail on all the rows, we replace
the residual density on a short initial segment before restarting
the cost. This avoids a fixed loss in the power of a polynomial
tail.

We have no proof of the required estimates at the selected dates.
In particular the argument does not prove that the coefficient
$\Gamma$ in Paper 14 is sharp, or settle exponential concentration.


## 1. Statement

Use [Paper 14, Part IV §§9–12](../split-paper/next/README.md).
On units with Haar probability $U$ write
$$
 X_l=C_l-d_l,\qquad d_l=al+\beta\ln(l+1),\qquad X_0=0,
 \qquad B_l=2d_l-2\kappa l.
$$
Here $C_l$ is minimum cost to depth $l$ with no endpoint
restriction. The constants are as in [excursions §1](excursions.md).
For the row with $i=r=0$ let
$$
                T_j(s)=Q_0\{R_{0,j}>B_j+s\}.
$$
Write $P(z)=\sup_{n\ge1}U(X_n>z)$ and let $F(z)$ be the supremum
of $Q_i\{R_{i,l}>B_l+z\}$ over **all** the rows of (IV.24),
including the limiting rows.

**Proposition.** Fix $p>0$ and put $m_k=\lceil 2^{p k^2/4}\rceil$
for integers $k\ge1$. Suppose there are deterministic allowances
$s_k\ge0$ such that
$$
 \sum_k 2^{-k}s_k<\infty,\qquad
 \sum_k 2^{pk} \sup_{u\ge0}\ \min_{u<j\le u+m_k} T_j(s_k)<\infty.   \tag{1}
$$
The indices $u,j$ are integers. There is no consistency requirement
on the selected dates. Then
$$
       \int_1^\infty z^{p-1}(P(z)+F(z))\,dz<\infty .                \tag{2}
$$
In (1) one can use the minimum cost probabilities $U(X_j>s_k)$
instead, with the same conclusion. For $p=1$ the four inequalities
of (IV.25) and the entropy estimate of (IV.26) become equalities
up to the errors there, including the bounded error for decisions.
The same is true for $p>1$.

For example, for $p=1$ it suffices to find in each interval of
$m_k$ depths **one** depth with
$$
                    T_j(2^k/k^2)\ll 2^{-k}/k^2.                    \tag{3}
$$
The same result holds on testing the asymptotically smaller allowance $k$
with the same probability bound. At that allowance the admissible
gaps are superexponential in the excess. This extends the range
of gaps in [excursions (8)](excursions.md) for the coefficients.
The earlier result gives a stronger tail conclusion when its
hypotheses hold.

Another example uses slow decay. For every sufficiently large
integer $s$, suppose each interval of
$\lceil 2^{(\log_2 s)^2/4}\rceil$ depths contains a date with
$$
                 T_j(s)\ll \frac{1}{s(\ln s)^{2+\epsilon}}
$$
for some fixed $\epsilon>0$. Take $p=1$ and
$s_k=\lfloor 2^k/k^{1+\epsilon/2}\rfloor$ for large $k$.
The interval length is at most $m_k$ and the two summands in
(1) are both $O(k^{-1-\epsilon/2})$. This example tests
intervals starting anywhere. Restricting it to depths with
$s\le A\ln(j+1)$ would leave the early intervals uncovered.

Separately, suppose that for fixed $A,c,\gamma>0$ and each
sufficiently large integer $s$, every interval of
$\lceil\exp(\gamma s^2)\rceil$ depths in $s\le A\ln(j+1)$
has a depth with $T_j(s)\ll e^{-cs}$, uniformly. Then (2)
holds for every
$$
                        0<p<\frac{c^2}{4\gamma\ln 2}.              \tag{4}
$$
Indeed use $s_k=\lfloor\lambda k\rfloor$ with
$p\ln 2/c<\lambda<\sqrt{p\ln 2/(4\gamma)}$. Even the last half
of any interval of $m_k$ depths contains an admissible interval
of the required length, since its first depth exceeds
$\exp(s_k/A)$ for large $k$. The resulting series converge.
In particular any fixed rate and gaps with log length $o(s^2)$
give (2) for every fixed $p$. At $c^2=4\gamma\ln 2$ a factor
$(1+s)^{-1-\epsilon}$ saving on $e^{-cs}$ suffices for $p=1$.
Take $s_k=\lfloor k\ln 2/c\rfloor-1$ so the interval still fits.
No necessity of this numerical cutoff is asserted.


## 2. A maximum on each scale

Let
$$
 Q(h,y)=U\{\max_{1\le j\le h}X_j>y\},\qquad
 J(h,y)=y+8+\beta\ln(h+1).
$$
All costs are coupled using the same input. By
[excursions (3)–(4)](excursions.md), at a stopping date $i$ the
conditional probability of gaining strictly more than $2J(h,y)$
above $X_i$ in the next $h$ steps is at most $Q(h,y)^2$.
Indeed a cheapest prefix leaves a Haar residual on each cylinder.
Increasing its last letter by $0,2$ or $4$ and choosing uniformly
among the two unit residuals gives a Haar unit. Use the same one
for every suffix length. The increase at length $j\le h$ is at
most $4+\beta\ln(h+1)+X'_j$ with the ordinary conditional process
law for $X'$. At $i=0$ use the original path. Stop upon the first
gain exceeding $J(h,y)-4$. Its overshoot is at most four, since
a single cost increment is at most four. The required total gain
forces a second such rise from the attained value. Conditional
expectation gives the square, with no assumption that optimizing
words at different dates agree.

For (1) in row form denote its supremum of minima by $e_k$.
The comparison in [IV §12](../split-paper/next/logarithmic.md)
on units is
$$
       R_{0,j}-B_j \ge (2-v)X_j-\log_2 U_j(v)-D_0,\qquad q<v<2 .
$$
Here the upper tail of the log term under $U$ decays exponentially
and the tested row density is bounded below on units. Choose
$v$ fixed. For some sufficiently large constant $D_1$, every
interval of $m_k$ dates therefore contains a deterministic date $i$
with
$$
 U(X_i>v_k)\le f_k,\qquad v_k=D_1(s_k+k+1),\qquad
 f_k=D_1(e_k+2^{-2pk}).                                           \tag{5}
$$
Indeed the threshold for the log term can be taken to be
$(2-v)v_k-s_k-D_0$. Enlarge $D_1$ to cover all constants.
For the cost form use $v_k=s_k$ and its own supremum of minima
for $f_k$. In both cases $\sum 2^{-k}v_k$ and $\sum 2^{pk}f_k$
are finite.

Put $N_k=2m_k$. Starting from a large index $K$ take $H_K=4N_K$
and set
$$
 H_{k+1}=v_k+2J(N_k,H_k),\qquad q_k=Q(N_k,H_k).
$$
Then $q_K=0$ and $H_k\le C 2^k$ with a finite constant $C$,
by dividing the recurrence by $2^{k+1}$ and using
$\ln(N_k+1)=O_p(1+k^2)$.

Partition the first $N_{k+1}$ dates into blocks of length $m_k$
and a possible shorter last block. Choose one date as in (5) in
each complete block, before drawing the unit. Include date zero.
The gap to the next chosen date, or to the end, is at most $N_k$.
If a value exceeds $H_{k+1}$, the last chosen date at or before
that value is either already above $v_k$, or starts a rise of
more than $2J(N_k,H_k)$ within $N_k$ steps. Consequently
$$
 q_{k+1}\le(1+N_{k+1}/m_k)(f_k+q_k^2).                            \tag{6}
$$
For each chosen date we bound its rise probability with no
condition on which date precedes the first exceedance. This is
a union over a deterministic list.

With $a_k=2^{pk/2}q_k$, $b_k=2^{pk}f_k$ the ratio
$m_{k+1}/m_k\ll_p 2^{pk/2}$ gives
$$
                       a_{k+1}\le C_p(b_k+a_k^2).                 \tag{7}
$$
Take $C_p\ge1$. Start $K$ so late that $C_p b_k\le1/(4C_p)$
thereafter. Induction gives $a_k\le1/(2C_p)$ and hence
$a_{k+1}\le C_p b_k+a_k/2$. Thus $\sum a_k<\infty$.

At a **fixed** terminal date $n\ge m_k$ use just one good date
in the last $m_k$ dates through $n$. For $n<m_k$ use date zero.
This time there is no factor counting blocks. In either case
$$
   U(X_n>H_{k+1})\le f_k+q_k^2,\qquad
   \sum_{k\ge K}2^{pk}P(2C\,2^k)\le\sum_{k\ge K}(b_k+a_k^2)<\infty. \tag{8}
$$
Monotonicity proves (2) for $P$. The second use of the square in
(8) is important. The maximum bound alone would lose half the
exponent.


## 3. Preserving summability under a change of residual law

There is a direct envelope version of the moment comparison in
[transfer §1](transfer.md). For every $A>0$ and all large $z$,
$$
                     F(z)\le P(z/8)+O_A(z^{-A}).                 \tag{9}
$$
In particular (2) requires the integral of a supremum. Uniform
boundedness of the separate first moments alone would not
justify interchanging supremum and integral.

Indeed by [IV §11](../split-paper/HIGH-RECORDS.md) the row excess
is bounded above by $2X_l(Y)$ plus two variables with uniform
exponential upper tails. It suffices to bound the probability
of $X_l(Y)>z/4$. Put $h=\lfloor z/100\rfloor$. For $l\le h$
this is impossible by $X_l\le4l$. For $l>h$ the residual has
density $E_l(G_{r+l}/b_{r+l})$ or $E_l(G/D)$, with $E_l$
the projection onto the first $l$ trits. By Paper 14 II (4)
its $L^1$ distance to $G_h/b_h$ is $O_A(h^{-A})$. To see this,
compare each unprojected density with $G/D$, use that the masses
are bounded below, and project. The replacement is constant on
depth-$h$ cylinders and supported on units. Conditional on such a
cylinder the remaining trits are Haar. With the same cost correction
as in §2 and $d_l\ge d_{l-h}$ we have
$$
                     X_l\le4h+4+X'_{l-h}.
$$
Hence $X_l>z/4$ forces $X'_{l-h}>z/8$ for large $z$. This proves
(9). In fact one can replace $z/8$ by $z/2-O(\sqrt z)$.
Take $h=\lfloor\sqrt z\rfloor$ and allow $\sqrt z$ for each
log term, using convergence at order $2A$ in the replacement.
The cost threshold is then $z/2-\sqrt z-4h-4$. In particular
for any $p>0$,
$$
      \limsup_{z\to\infty} z^p F(z)
           \le 2^p \limsup_{z\to\infty} z^p P(z).
$$
Conversely the comparison used for (5) gives
$P(z)\ll\sup_j T_j(c_0 z)+e^{-c_0 z}$ for sufficiently small
$c_0>0$. Thus the three integrated upper envelopes, for the costs,
the single row and all rows, are finite together at each order
$p>0$. This particular argument uses only the quoted convergence
faster than any power. It does not preserve exponential rates.

**Consequences for the paper.** For $p\ge1$, (IV.24) and (2)
give bounded mean absolute deviations for all the rows. This
suffices for the missing upper bounds on divergence and
information in (IV.25) and the missing lower bound on entropy,
as in [the proof of IV.9](../split-paper/next/excursions.md).
For clarity, when $h\le n/2$, (IV.23) bounds each early
divergence by $\min(B_l,N)+O(1)$ since $M_n/M_r$ is bounded. When $h>n/2$ use the
prior upper bound $N+O(1)$ and pay $O(N^2)=O(h)$ in total
for replacing $N$ by $\min(B_l,N)$. For entropy retain only
$l\le\min(h,m_L)$ and use the lower bound $\log_2(B/A)$ for
the integrand divided by $A$, where $A$ and $B$ here are the
early and late masses in IV §9. Its row mean is at least
$L-B_l-O(1)$ by the affinity sum (IV.29). The fixed unseen
length limit gives the entropy estimate in (IV.26).

For decision loss the same log ratio must be nonnegative to pay
one full unit in this lower bound. On a retained row with
$s=m_L-l$ large, its probability of being negative is at most
$$
                   F(\alpha s/3)+O(2^{-\alpha s/6}).
$$
Indeed $L-B_l\ge\alpha s$ and the remaining loss
$\log_2(A/p_i)$ has an exponential upper tail by (IV.29).
The display sums to $O(1)$ by monotonicity and integrability of
$F$. All the weight replacements are as in IV §§8–9. In
particular no second moment is used for the bounded decision
remainder.


## 4. A consequence for failures of the correction terms

A convenient target is the **minimum** over an interval, even
if very few of the depths are usable. One may replace the minimum
by the interval mean as a sufficient test, with no change of
constants. To see the limitation of that replacement, suppose the
coefficients fail with the stated errors. Take $p=1$ and fix **any**
nonnegative sequence with $\sum 2^{-k}s_k<\infty$. Then
$$
      \sum_k 2^k\sup_{u\ge0}\ \min_{u<j\le u+m_k} T_j(s_k)
                       =\infty.                                  \tag{10}
$$
In particular, for arbitrarily large $k$ one can find a block of
$m_k$ consecutive depths on which **every** probability exceeds
$2^{-k}/k^2$ at allowance $2^k/k^2$. The same obstruction holds
for costs, possibly on different blocks. It would be enough to
exclude such blocks for all large $k$. The advantage over a
fixed logarithmic window is the possible size of the allowance.
The disadvantage is that (10) still permits the start $u$ to be
arbitrarily large relative to the block length.

The constant $1/4$ in the scale has a specific origin. With
$m_k=\lceil 2^{\nu k^2}\rceil$, a target $a_k=2^{\delta k}q_k$
and a tested probability $2^{-pk}b_k$, the two terms in (6)
cost factors of orders $2^{(2\nu+\delta-p)k}$ and
$2^{(2\nu-\delta)k}$ after rescaling. Bounded factors require
$2\nu\le\delta\le p-2\nu$, giving $\nu\le p/4$ for this argument.
This does not rule out an improvement by other means.


## 5. Exact controls and next test

Run [mesh.py](mesh.py) with assertions enabled. [Transcript](mesh.txt).
The first check takes all 39,366 unit paths through depth ten
with $X_i$ rounded down in sixteenths using rational enclosures.
The asymptotic allowances in §2 are too large to see two rises
at these depths. For a smaller jump $r$ the program computes the
largest conditional probability of a strict rise greater than $r$
over all cylinders, using the remaining horizon capped at $2m$.
A gain greater than $2r$ plus the largest single increment forces
two such rises. The square bound passes 787,320 cylinder checks
with 2,003,561 double rises counted with multiplicity. For the
maximum, 15 of 2,480 choices of parameters and date placements
give a positive left side and an upper bound below one. For the
terminal test 325 of 760 do. The arithmetic check of the coefficient
in (7) uses integer fourth roots in 288 cases.

The second check builds the residual laws through depth seven by
exact rational transfer. For each of 56 projections and shorter
prefix replacements it compares the probability of
$C_l-C_h>s$ with the replacement, then with the unit suffix
bound $U(C_{l-h}+4>s)$. In 77 of 574 comparisons the original
tail is positive and the unit bound below one. After adding total
variation **none** of those bounds remains below one. Charging
only the positive density difference on the event in question
retains 73 of them. This is a finite limitation of the numerical
error bound. It does not affect (9) as $h\to\infty$.

Finally [the complete histograms](../SplitConverse/counts.txt)
through depth 16 let us test the **cost** version of (3) with
constant one. For $k=2,3$ the allowances $2^k/k^2$ are only
$1,8/9$. The minimum fails in 10 of 15 and 11 of 12 intervals,
respectively. Replacing the minimum by a mean adds one failure at
each of these two scales. For $k=4$ the sole block begins at depth
one, so its minimum is zero while its mean exceeds $1/256$.
At allowance $k$ both tests pass on all 43 intervals across
$1\le k\le4$. The relative sizes of the two allowances at these
small indices do not persist. Neither the failures nor the
successes decide the asymptotic test.

For a next attempt at (3), take $s_k=2^k/k^2$ and average the
cost failures over a block of $m_k$ depths. The construction in
§2 permits discarding any fixed initial fraction of an interval
if one reduces the test length by that factor. A useful starting
case is a block beginning beyond $m_k^2$, where estimates on
a bounded range of depths in terms of the excess do not suffice.
The [two halves](halves.md) give an exact expression for a change
in the mean. Controlling many consecutive large tail probabilities
in (10) would require an estimate localized to their excess range.
