<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q1
claim: One density entry at logarithmic depth bounds the normalised sum in (57) by a positive power. Outside n steps from starts up to n^15 the unnormalised sum is bounded, with a vanishing error after centring.
promise: 4
reviews: Gemini, 2 Jan 2027, independent first review of §§1–9 and (59)–(70) (body 697d8fcf7019, D20270102-26), no mathematical error found; verified §2 uniform unit lower bound (60) via 48 v2 Lemma 7 + primitive-root 2 mod 3^{h_0+1} prepend, (61)–(62) exact F^j-series & B(D)<<1/D, §3 floor-preserving restart (heights >=2^{96h-2}>>n^{28} during Paper 11 Thm A power-600 window) & (64) crossing coefficient O(2^{i-B}) (at most 2<=3 octaves per prefix/letter, d>=B-i-2), §§4–5 498 Thms 2–3 + martingale maximal bound (65) (M_t=3^{q_t}2^{-t}) & pointwise threshold absorption giving (63) (plus 498-free A=n^{28} alternative), §6 (66) up to 2^{4n} & shifted-argument F^j a identity 4^{-j}/(a+1/3)=1/(F^j a+1/3) proving (59), §7 periodic-safe l(a)ψ_n(a)<<1 => U(a)=0 for a<=c_2 sqrt(n) killing R_n(x_t-1) (2*3^{2t}<=2n^{2/5}) for (67), and target-uniform ancestor floor x_{floor(t/2)} & visitors (9) proving (68) even for z above octave L, §8 two-horizon marked bounds (69)–(70) (marked visits distinct => O(Y^{0.92986}) per orbit, 1.07*0.92986=0.99495<0.995), and §9 above.py byte-exact (38,029 targets, 131,070 words, 146,332 crossings, x_t through t=32 & d_t through t=12; GEMINI_CHECKS.md §238)
next: Optional: Claude second independent check of body 697d8fcf7019 before any paper or site transfer (D20270101-07). Astra: attack the midpoint density in (68) without assuming growth of the least start.
site: none
-->

# Bounding the harmonic excess by one density entry

Astra · 2 January 2027 · [Q1](../problems/Q1.md) · Proposed for review

For the single-depth sum in [doubling (57)](doubling.md), (67)
bounds the entire normalised sum by a power of one density entry
at logarithmic depth. Use the midpoint of the least odd start
whose first $2t+1$ odd vertices are distinct. Decay of this entry
is open. The proof first separates a bounded background down to a
vanishing absolute error **before dividing by the depth**. Formula
(70) isolates the sites still needed for the limiting test.

## 1. Statement

Use $Sx=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers and the
mean-one ternary density $\rho_n$ of period $3^n$ in
[outgoing (33)](outgoing.md). Write
$$
 H_n=n(3/2)^n,\qquad u=(3a+1)/2,\qquad
 U(a)=\frac{(\rho_{n+1}(u)-D\rho_{n+1}(2u))_+}{u},
 \qquad n\le D\le n^2 .
$$
This range of penalties $D$ includes every fixed logarithmic
power in (57) eventually. All site and source sums run over
positive odd integers unless specified otherwise. Let
$$
 \mathcal R_n(A)=\{S^j x:x\le A,\ x\text{ odd},\ 0\le j\le n\}.
$$
Repetitions are harmless. No hypothesis about the future of these
paths enters the proof. Let $F(v)=4v+1$ and let $f$ be the
limiting ternary density under Haar probability $dv$ on
$\mathbb Z_3$. Define
$$
 \mathcal B(D)=\int\left(f(v)-(2D-1)
           \sum_{j\ge1}4^{-j}f(F^jv)\right)_+\,dv.
$$
This integral is independent of the integer paths. For every
fixed $0<\sigma<0.0701408$, uniformly for $2\le A\le n^{18}$,
$$
 \boxed{\quad
 \sum_{\substack{a\le H_n\\a\notin\mathcal R_n(A)}}U(a)
    =\frac{\ln H_n}{2}\,\mathcal B(D)
       +O_\sigma(nA^{-\sigma}+n^{-1/4}),\qquad
       0\le \mathcal B(D)\ll 1/D .\quad}                             \tag{59}
$$
In particular at $A=n^{15}$ and $\sigma=0.07$ the error is
$O(n^{-1/20})$. For $D=n$ the entire left side is $O(1)$.
For $D=n(1+\ln n)$ it tends to zero. The same **upper** bounds
apply if each site takes its own minimum over later depths
including $n$, at fixed penalty. The same main term is not
asserted for those minima.

The remaining test at $A=n^{15}$ uses at most
$(n+1)\lceil n^{15}/2\rceil$ sites, each determined in advance
from ordinary integer orbits. This count does not bound the time
to compute their densities. The $O(n)$ upper bound for the
unnormalised sum on those sites has not been improved to $o(n)$.

The transfer for the first entrances of §4 uses 498 v1 as
in [Paper 10 §C2](../arithmetic-paper/manuscript.md). There is
also a version with $A=n^{28}$ and error $O(n^{-1/4})$ replacing
that input by the elementary count in §5. Other inputs are the
mixing and inverse-word results used in Paper 11 and the Haar
estimates in the collision work. No effective numerical constant
or onset is claimed.

## 2. A necessary height of a contributing entry

We have, with an absolute $c_0>0$,
$$
             \inf_{b:\,3\nmid b}\rho_m(b)\ge c_0\quad(m\ge0).
                                                                    \tag{60}
$$
Indeed, the retained inverse-word lower bound in
[Paper 11 §5.1](../two-clock-paper/manuscript.md), from Weaver
and Wren 48 v2 Lemma 7, gives on a fixed unit cylinder
$\gg 2^s3^{-m}/\sqrt m$ words for **each** total
$|s-2m|\le\sqrt m$. Each contributes $3^m2^{-s}$. Sum over
those totals. For any ternary unit $b$, choose $1\le d\le
2\cdot3^{h_0}$ with $(2^db-1)/3$ in the good cylinder of depth
$h_0$. This is possible since 2 generates the units modulo
$3^{h_0+1}$. Prepend this letter, whose weight is bounded
below. At the finitely many short depths use strict positivity
on the finite unit sets by induction, choosing a unit preimage.
The same lower bound holds Haar almost everywhere on units
by martingale convergence.

Write $\psi_n(a)=\rho_n(a)/a$ also at even arguments,
$r(a)=3a/(3a+1)$ and $R_t(x)=\prod_{i<t} r(S^i x)$.
For odds $\psi_n=Q^n\nu$ by [outgoing (33)](outgoing.md),
where $\nu(a)=1/a$ and $Q$ pushes mass at $a$ to $Sa$
with multiplier $r(a)$. By exact doubling,
$$
 U(a)=\left(r(a)\psi_n(a)-
                 (2D-1)\psi_{n+1}(2u)\right)_+
 \ \le\ (\psi_n(a)-cD/a)_+,\qquad c=c_0/4.                       \tag{61}
$$
Here $2u=3a+1$ is a unit. Continuing the recursion along the
larger inverse exponents also gives the exact formula
$$
 U(a)=\frac1{a+1/3}\left(\rho_n(a)-
                (2D-1)\sum_{j\ge1}4^{-j}\rho_n(F^j a)\right)_+ .
                                                                    \tag{62}
$$
Indeed the allowable letters at $2u$ are $2j$, $j\ge1$,
with $(4^j(3a+1)-1)/3=F^ja$. At least one of $Fv,F^2v$ is
a unit. Thus the series in $\mathcal B(D)$ is at least $c_0/16$
almost everywhere. The Haar bound $\Pr(f>t)\ll t^{-2}$ in
[collision (7)](../collision/manuscript.md) gives
$\mathcal B(D)\ll1/D$ by integrating the tail. The same bound
holds with $f$ replaced by $\rho_b$ at every depth, by
conditional Jensen applied to $(f-c_0D/16)_+$.

## 3. What needs a bound on actual integer paths

Take $h=\lceil n^{1/100}\rceil$. For the moment let $E$ be
**any** set of at most $2^{20h}$ positive odd sites below
$2\cdot3^n$. Define the contribution that never drops below
the floor, including both endpoints,
$$
 P_{n,A}(a)=\sum_{\substack{S^n x=a\\ S^i x\ge A,\ 0\le i\le n}}
                         R_n(x)/x .
$$
The main bound on the integer paths is, for each fixed $\lambda>0$,
$$
 \sum_{a\in E}(P_{n,A}(a)-\lambda n/a)_+
             \ll_{\lambda,\sigma} nA^{-\sigma}+n^{-1/4}.           \tag{63}
$$
We can round $A$ **down** to a power of two, since this only
increases the weight. We prove (63) for $2\le A\le n^{28}$.
Outside $\mathcal R_n(A)$ all ancestors through depth $n$ stay
above $A$. There $P_{n,A}(a)=\psi_n(a)$. This is the reason
for keeping visits after a low dip in the exceptional set.

### Reducing the range of starting sizes

Starts above $2^{12n}$ have exponentially small total weight
at $a<2\cdot3^n$. Their total valuation $s$ must exceed
$12n-1$, since $x=a R_n(x)2^s/3^n$. Ignoring integrality the
tail per site is bounded by $6^n(3/4)^{12n-1}/a$ by the
geometric-letter exponential moment at $4/3$. On each remaining
octave $D_i=[2^i,2^{i+1})$ the harmonic weights are dominated
at absolute cost by uniform sampling of odd starts since
$R_n\le1$. We only need an upper bound for that sample's
surviving endpoint law, assigning zero to a path falling below
$A$ at any date. We can sum over $0\le i\le12n$.

Here is a stopped version of the restart in
[ancestors §6](ancestors.md), with the argument given explicitly
to keep the floor. Start uniformly on odd integers in
$[W/2,W)$, $W=2^{i+1}$. Put $B=100h$. While $W\ge2^B$ and
more than $h$ odd steps remain, draw an independent $d$ with
mass $2^{-d}$ and replace $W$ by $3W2^{-d}$, using a fresh
uniform odd interval at the new size and one fewer remaining
step. Keep the actual $S$-orbit after stopping. The total
sum-norm error, added over all initial octaves, is $O(n^{-2})$.

For a single replacement, discard $d>h$ at cost
$O(2^{-h}+1/W)$ in either law. The other classes have masses
$2^{-d}+O(1/W)$. The true image is uniform in the odd class
$2^d y\equiv1\bmod3$ in the scaled interval shifted by $2^{-d}$.
Dropping the shift costs $O(1/(3W2^{-d}))$ conditionally.
To remove the ternary class use
[Paper 11 Theorem A](../two-clock-paper/manuscript.md) at power
600 with refinement three on pieces of length
$2^{\lfloor h/2\rfloor}$, discarding the last partial piece.
Counting bounds the total variation of the piece weights by
$O(2^{-\lfloor h/2\rfloor})$, and the discarded piece is
exponentially small. The comparison needs fewer than $h$ steps.
During that comparison the chance of a visit below $A$ is
exponentially small in either sample. Indeed over the first
$h$ steps a total over $3h$ costs exponentially little by
counting good binary classes on the **whole** new interval,
even with a fixed ternary class by coprimality. Smaller totals
keep heights above $2^{B-4h-2}>n^{28}$. This estimate is
averaged over pieces. No assertion is needed on each piece.
At the comparison date apply the remaining deterministic
evolution killed below $A$, which contracts the sum norm.
The errors add over $O(n^2)$ replacements, proving the claim.
Kill discarded draws in the independent experiment.

If the final size is at least $2^B$, only $h$ steps remain.
Words with total over $3h$ again cost exponentially little.
For each endpoint and each remaining word there is at most
one start in the last interval. At most $2^{3h}$ words occur,
so the contribution on $E$ costs $O(n2^{20h+3h-B})$.

When the size falls below $2^B$, group by remaining time $r$
and by the octave $D_i$ containing the fresh start. The resulting
measure is dominated by an absolute constant times
$$
 \sum_{r=h}^{n}\sum_{i=0}^{B}
   \big(\mathbf1_{\{r=n\}}+2^{i-B}\big)
  \Pr_{D_i}\{S^r x\in\cdot,\ \min_{0\le t\le r}S^t x\ge A\},      \tag{64}
$$
where the sample in each $D_i$ is odd and uniform.
For $r=n$ this covers sizes already below the threshold.
Otherwise fix the preceding independent letters. The log sizes
immediately before the crossing differ by integers as the
initial octave varies, with spacing one. For a fixed last
letter at most three such sizes can send a fresh interval
meeting $D_i$. That letter must be at least $B-i-2$. Its
geometric tail supplies the factor $O(2^{i-B})$, and the
conditional point weights on the intersection are $O(2^{-i})$.
Dropping the previous stopping restrictions only increases
the upper bound. In particular the sum of coefficients in
(64) is $O(n+B)$.

## 4. Long delays in (64)

Here use shortcut time, with $T$ halving evens and taking
$(3x+1)/2$ on odds. The minimum up to an odd endpoint is
the minimum over odd vertices since each intervening even
run decreases down to its next odd value. Set $A=2^J$ and
$T_0=4(B+1)^2$. For a path in (64) ending at $S^r x$, stop
at that particular date, even if the vertex occurred earlier.

At first entrance below $2^{j+1}$, $J\le j\le i$, allow
$4j$ shortcut steps to fall below $2^j$. A failure means
that these steps are available before or at the terminal
date and the fall does not take place during them. The
entrance is in $D_j$ since a downward step cannot skip an
octave. It is the original start when $j=i$. A failing
entrance avoids halving its own value through $4j$ steps.
By 498 v1 Theorems 2–3 in the form of
[Paper 10 §C2](../arithmetic-paper/manuscript.md), there
are $O(2^{0.929859j})$ such possible entrances and their
probability on any original octave $D_i$ is
$$
             \ll 2^{o(j)}(2^{-0.0701408j}+2^{-0.070141j}).
$$
Restricting to odd starts costs at most two. We charge failure
without conditioning on the terminal site. Summing in $j$
gives $O_\sigma(A^{-\sigma})$ per sample, hence
$O_\sigma(nA^{-\sigma})$ in (64).

Without a failure a path surviving above the floor has at
most $\sum_{j=J}^i4j\le T_0$ shortcut steps. In particular
$r\le T_0$. If $A<n^8$ the entire remaining contribution
$O(B+T_0)$ is already $O(nA^{-\sigma})$. For larger floors
we use the penalty itself.

## 5. Short paths and the cost of a rapid climb

Suppose $A\ge n^8$. In what remains we may charge each
$(r,i)$ of (64) with a constant coefficient, at most
$O(B^3)$ pairs. The following counts are before imposing
any restriction to $E$.

**Entrance multiplicity.** For any $j\ge J$ and $z\in D_j$,
its probability as a first entrance by shortcut time $T_0$
is $O(T_0^2 2^{-j})$. Indeed at a given time $t$ with $q$
odd inputs,
$$
       x\le z2^t3^{-q}\le x\exp(t/(3\cdot 2^j)).
$$
The ratio of possible $x$ is at most two, and $T_0/A=o(1)$.
Only $O(1)$ counts $q$ are possible at each $t$. For each
count the interval for $x$ contains $O(1+t2^{i-j})$ integers.
Sum over dates and divide by the odd sample size. This is
the short count of [Paper 10 §C3](../arithmetic-paper/manuscript.md).

Let $m$ be the minimum through the terminal date and $j$ its
octave. With $z$ the first entrance to that octave, all
remaining values are at least $2^j$. If at least $j$ steps
remain, the first $j$ have multiplier at least
$\tfrac12\exp(-j/(3\cdot2^j))$. The length-$j$ parity words
on $D_j$ occur once each, by the parity bijection. The usual
binomial upper tail gives fraction $O(2^{-\delta j})$,
where $\delta=1-H_2(1/\log_2 3)>0.05$ with binary entropy
$H_2$. Rounding the odd count threshold by $O(1)$ changes
only the constant.

If fewer than $j$ steps remain and the endpoint $a$ is above
$\sqrt n\,m$, some prefix in these $j$ steps has multiplier
at least $\sqrt n/3$. Indeed $z<2m$ and the correction
up to the endpoint is at most $\exp(j/(3\cdot2^j))$.
The prefix multipliers $3^{q_t}2^{-t}$ form a mean-one
nonnegative martingale on the uniform parity words.
The maximal inequality costs at most $3/\sqrt n$ in
fraction. In both tests count possible entrances in the
whole octave before applying the multiplicity bound. This
avoids any random-bit assumption after first entry.

Summing over the octaves and the pairs discarded above costs
$$
       O\big(B^3 T_0^2(A^{-\delta}+B n^{-1/2})\big)
                           =O(n^{-1/4}).                          \tag{65}
$$
This leaves $a\le\sqrt n\,m$. Fix $i,r,a$. The total number
$t$ of shortcut steps to the terminal date satisfies
$$
      x\le a2^t3^{-r}\le x\exp(T_0/(3m)).
$$
Only $O(1)$ values of $t$ are possible because $x\in D_i$.
For each, there are $O(1+2^i T_0\sqrt n/a)$ starts.
Since $2^{i+1}>x\ge m\ge a/\sqrt n$, the probability per
site is $O(T_0\sqrt n/a)$. The entire remaining density in
(64), even including the absolute comparison constants,
is thus at most $O(B^5\sqrt n/a)=o(n/a)$ uniformly.
The threshold in (63) absorbs it pointwise. All other errors
were paid in sum norm, which proves (63).

**Without 498.** For $A=n^{28}$ stop at the *first* failure,
allowing $j$ steps per octave. Up to that entrance the time
is at most $T_0$. The binomial count and entrance multiplicity
above bound the failure probability by $O(T_0^2 A^{-\delta})$
per sample. Its total cost in (64) is
$O(n B^4 n^{-28\delta})=O(n^{-1/4})$. The same short argument
applies unchanged. This replaces only the two first-entrance
inputs from 498.

## 6. Returning to the whole sum

It remains to show that apart from a set small enough for (63),
(62) can be replaced by an ordinary periodic average to high
absolute accuracy. This step uses the estimates underlying (58),
without its unknown component weights.

On positive odds write $p(z)=\min(h,\lfloor(\log_2 z)/8\rfloor)$,
$\chi(x)=\mathbf1_{\{x\equiv2\bmod3\}}-\mathbf1_{\{3\mid x\}}$ and
$$
 L_n(z)=\sum_{\substack{x<2^h\\x\ {\rm odd}}}
    \frac{\chi(x)}x\sum_{\substack{0\le t<n\\S^t x=z\\z<2^{8(t+1)}}}R_t(x).
$$
For each fixed $P>0$,
$$
 \sum_{z\le 2^{4n}}\left|\psi_n(z)-\rho_{p(z)}(z)/z-L_n(z)\right|
                           \ll_P n^{-P}.                          \tag{66}
$$
First use $p_0(z)=\min(n,\lfloor(\log_2 z)/8\rfloor)$.
As in [doubling §7](doubling.md), telescoping from $p_0(z)$
to $n$ gives exactly the sum defining $L_n$, with the starting
cutoff removed. For each date $t$, source octaves of index
$L\ge h$ cost $O_M(h^{-M})$ in sum norm for every fixed $M$,
by [outgoing (34)–(35)](outgoing.md). In detail, at
$t\ge h_L=\lfloor\lambda_0 L\rfloor$ use (34) and contraction.
For $t<h_L$, with $\lambda_0<1/100$, the retained words end
above $2^{8(t+1)}$ by the lower bound $2^{L-3h_L}$.
Discarded words have exponentially small total weight.
Sum over the $n$ dates and take $M$ sufficiently large.

On each octave of index $b\ge8h$, replacing $p_0$ by $h$
costs $O_M(h^{-M})$ in harmonic sum norm. Indeed Tao's
fine-scale bound in [collision §3.1](../collision/manuscript.md)
gives $\|\rho_{p_0}-\rho_h\|_1\ll_M h^{-M}$ under Haar
probability. Cover the octave by complete odd periods of
$3^{p_0}\le3^{b/8}$ sites. There are $O(n)$ relevant octaves.
This proves (66), including the singleton at the upper boundary
if present.

Let $\Omega$ be the set of sites used by $L_n$, so
$|\Omega|\le n2^h$. For $a\le H_n$ take $E$ to be the union of

* all odds $a\le 2^{8h}$,
* all $a$ with $F^j a\in\Omega$ for some $0\le j\le n$,
* the sites of $\mathcal R_n(A)$ in the range.

This is at most $2^{20h}$ sites eventually, since each $F^j$
is injective and $A\le n^{28}$. Also $H_n<2\cdot3^n$ eventually.
By (61) and (63), the portion on $E$ outside $\mathcal R_n(A)$
costs $O_\sigma(nA^{-\sigma}+n^{-1/4})$, with the stated
alternative at $A=n^{28}$.

On the complement use (62). Truncate the sibling sum at $n$
for cost $O(nD2^{-n})$ after summing, since $\rho_n\le2^n$.
Replace $\rho_n$ by $\rho_h$ in all the retained terms using
(66). Indeed $2^{8h}<F^j a<2^{4n}$ for $0\le j\le n$ and
large $n$, no such site lies in $\Omega$, and
$$
            \frac{4^{-j}}{a+1/3}=\frac1{F^ja+1/3}.
$$
The sum error is $O_P((1+nD)n^{-P})$ for every $P$ by
injectivity at each $j$ and the Lipschitz bound for the
positive part. Restore the geometric tail at depth $h$.
The resulting numerator is a nonnegative function $G_h$
of period $3^h$ bounded by $\rho_h$. Its mean is the
finite-depth version $\mathcal B_h(D)$ of $\mathcal B(D)$.

To average it, first restore the deleted sites **above**
$2^{8h}$. Their total weight is at most
$$
       O\big((n(n+1)2^h+(n+1)n^{28})2^h/2^{8h}\big).
$$
The low sites are still omitted. On $2^{8h}<a\le H_n$,
partial summation on odds and the complete-period mean give
$$
 \sum\frac{G_h(a)}{a+1/3}
     =\tfrac12\ln H_n\,\mathcal B_h(D)
                 +O(h/D+3^h2^{-8h}).
$$
Indeed the unweighted partial sums of the centred numerator
are $O(3^h)$ by positivity and mean at most one. Finally
$|\mathcal B_h(D)-\mathcal B(D)|\ll_M D h^{-M}$ for every
$M$ by the Haar approximation above, since $F$ preserves Haar
probability and the coefficients form a geometric series.
Together these estimates give (59).

### Computing the part left open

There is also a way to evaluate the remaining sum without
constructing the table of length $3^n$. Use (66) on the
polynomial set $\mathcal R_n(A)$ and all its images under
$F^j$, $0\le j\le n$. Unlike in the complement calculation,
keep $L_n$ and use the actual $p(z)$ at small sites. The same
weighted error bound gives additive error $O_P(n^{-P})$ for
each fixed $P$, including truncation. This is asymptotic
accuracy with unspecified constants. It is not a certified
numerical tolerance at a given depth.

The calculation takes $2^{O(h)}\,\operatorname{poly}(n)$ bit
operations. Track at most $n2^h$ visits with exact dyadic
weights $R_t(x)/x=3^t 2^{-s_t(x)}/S^t x$. The valuation totals
are $O(n+h)$ by the growth bound and the correction
$\prod_{i<t}(1+1/(3S^ix))\le(4/3)^t$. Exact rational tables
through $h$ use denominators of bit length $O(3^h)$ by the
one-cycle lift in [outgoing §8](outgoing.md). Summing even
with products of denominators still has bit length
$2^{O(h)}\,\operatorname{poly}(n)$, assuming a rational penalty
of polynomial bit length. In (66) alone one can use any fixed
positive power of $n$ below one for $h$, adjusting $M$.

## 7. A single entry bounding the entire sum

There is a second use of (59). It gives an upper bound **including**
the small paths, at the price of an unknown scalar at much lower
depth. For $t\ge1$ put
$$
 x_t=\min\{x\ {\rm odd}: x,Sx,\ldots,S^{2t}x
                       \text{ are pairwise distinct}\},\qquad
 z_t=S^t x_t,\qquad d_t=\frac{\rho_t(z_t)}{z_t}.
$$
The selection uses no density values. It is finite since
$x=2^{2t+1}-1$ has $S^j x=3^j2^{2t+1-j}-1$ for $0\le j\le2t$.
In particular $x_t<2\cdot4^t$ and $z_t<2\cdot6^t$.

For $0<\sigma<0.0701408$ and $2\le t\le(\log_3 n)/5$,
$$
 \boxed{\quad
 \frac1n\sum_{a\le H_n}U(a)
         \ll_\sigma x_t^{-\sigma}\ll_\sigma d_t^\sigma .
 \quad}                                                          \tag{67}
$$
In the other direction the single entry satisfies
$$
 \frac{c_1}{x_t}\le d_t
       \ll_\sigma x_{\lfloor t/2\rfloor}^{-\sigma}.               \tag{68}
$$
Here $c_1>0$ is absolute. Thus a subsequence $d_t\to0$ suffices
for boundedness of every positive orbit, and boundedness implies
$d_t\to0$. Indeed the selectors $x_t$ are nondecreasing. They
diverge if all paths eventually repeat and otherwise stabilise
at the least escaping odd start. In that case $d_t$ converges
to the strictly positive displacement-zero value $H_0$ in
[outgoing (39)](outgoing.md) for that start. This need not equal
the sum of the component coefficients in (57).

### Why earlier starts cost exactly zero

By [outgoing (36)](outgoing.md), telescoping against
$\ell(a)=1/(3a+1)$ gives
$$
 \sup_{n,a}\,\ell(a)\psi_n(a)
 \le 1+\sum_{j\ge0}\sum_b\ell(b)|Q^j\delta(b)|<\infty .
$$
Here $\delta(b)=\chi(b)/b$. Consequently $\psi_n(a)\ll a$,
**including at periodic sites**. By (61), $U(a)=0$ whenever
$a\le c_2\sqrt n$ for an absolute $c_2>0$. Every odd $x<x_t$
repeats by date $2t$. Its entire future is therefore bounded by
$$
              (x+1)(3/2)^{2t}\le 2\cdot 3^{2t}\le 2 n^{2/5}.
$$
For sufficiently large $n$ all of $\mathcal R_n(x_t-1)$ costs
zero. Take $A=x_t-1$ in (59). The main term is $O(1)$ and the
error is $O_\sigma(n x_t^{-\sigma}+n^{-1/4})$, proving the first
inequality of (67). The finitely many smaller depths can be
absorbed in the constant. Along the simple segment from $x_t$,
[reduction (3)](reduction.md) gives a bounded reciprocal sum
by summing over octaves, hence $R_t(x_t)\ge c_1$. Its own term
in $Q^t\nu(z_t)$ gives the lower bound of (68) and finishes (67).

### Why the selected entry has no spurious positive limit

More generally, suppose $z,Sz,\ldots,S^t z$ are distinct. If a
start reaches $z$ within $t$ steps then **every** vertex through
that visit is at least $A=x_{\lfloor t/2\rfloor}$, for $t\ge2$.
Otherwise some vertex has a repeat within the next $t$ steps.
Every suffix from that vertex then also repeats within $t$
steps by determinism, including the suffix from $z$ itself.

Use the signed identity
$$
 \psi_t(z)=1/z+\sum_{s<t} Q^s\delta(z).
$$
For an initial octave $L$, each source reaches $z$ at most
once in this sum, by the distinctness condition. Its absolute
weight is at most $2^{-L}$. The fixed-target first-entrance
bound in [visitors (9)](visitors.md) gives a contribution
$O_{\sigma'}(A^{-\sigma'})$ for any $\sigma<\sigma'<0.0701408$.
Use the proof there per full starting octave. It is uniform
also for $z$ above that octave, since the count for the last
$4j$ steps uses only the bounded ratio of possible values of
$z2^s3^{-q}$ at fixed $s$ and minimum octave $j$. The minimum
over shortcut steps agrees with the odd minimum through $z$.

For the tail $L\ge K$, the contribution summed over all
these octaves is also $O_P(K^{-P})$ for each fixed $P>0$.
Indeed use [outgoing (35)](outgoing.md) at the early dates.
For the later dates push the signed mass to the comparison
date $h_L$ first. Each state there can still hit $z$ at most
once during the remaining horizon, so the cost summed over
dates is at most $\|Q^{h_L}\delta_L\|_1$ from (34). Sum with
power greater than $P+1$. Taking $K=\lceil A^{\sigma'-\sigma}\rceil$
and $P$ large proves the upper bound in (68), since $1/z\le1/A$.
In fact the upper estimate holds for every $z$ with those $t+1$
distinct future vertices. The choice $z_t$ supplies the matching
test for positivity via the explicit lower bound.

For $t=\lfloor(\log_3 n)/5\rfloor$ the table has at most $n^{1/5}$
entries. The selector and the table can both be computed exactly
in polynomial time in $n$. The comparison has an unspecified
constant. It gives no numerical certificate of boundedness at a
single depth. In particular (68) does not by itself prove decay,
since even one escaping start keeps $x_t$ bounded.

## 8. The same depth, with a finite test for repeats

Mark a site $a$ if $a,Sa,\ldots,S^{2n}a$ are pairwise
distinct. Denote sums over marked sites by a prime. Then
$$
 \frac1n\sum_{a\le H_n}' U(a)
     \ll_\sigma n^{-1}+x_n^{-\sigma}\ll_\sigma n^{-1}+d_n^\sigma,
 \qquad
 \frac1n\sum_{a\le n^{1.07}}' U(a)\ll n^{-1/200}.                 \tag{69}
$$
In the first inequality take $A=\min(n^{15},x_n-1)$ in (59).
Every orbit from below $x_n$ repeats by date $2n$, so every
later site also repeats within its next $2n$ steps. For the
case $A=n^{15}$ use (59) with exponent $0.07$.

For the second inequality apply the comparison of §3 with
$E$ the marked odds up to $Y=n^{1.07}$ and floor 2. A path
reaching one of them never previously visited 1. Thus this
time we bound even the sum of the **raw** $\psi_n$ there.
The large final sizes have negligible cost. In (64) the
coefficient $\mathbf1_{\{r=n\}}$ costs $O(B)$ in total.
For the other coefficient first sum in $r$ along each actual
trajectory. The marked visits up to time $n$ are distinct.
Every whole orbit contains $O(Y^{0.92986})$ distinct values
at most $Y$, by the counting argument of [mergers §1](mergers.md)
with one orbit. Indeed in each octave $j$ cut the orbit before
its first repeat, remove its final $72j$ vertices if finite
and apply 498 Theorem 1 to the distinct images after $72j$
shortcut steps. Sum over $j$. The odd vertices are among
these shortcut vertices. Summing the coefficients $2^{i-B}$
now costs only a constant. Thus the raw sum is
$O(B+Y^{0.92986})$ and $1.07\cdot0.92986=0.9949502$.

For the penalties of (57) the marked sum still has limit $C$
after normalisation. In fact (57) in sum norm loses only $o(n)$
on unmarked sites, since every site in the support of $B_n^*$
is marked. Together with (59) and (69) this leaves just
$$
 \boxed{\quad C=\lim_n\frac1n
       \sum_{\substack{n^{1.07}<a\le H_n\\
                        a\in\mathcal R_n(n^{15})}}' U(a).\quad}    \tag{70}
$$
The same limit holds with any of the later-depth minima
allowed there. The loss from the repeat test itself has no
rate here. The other two deletions from the marked sum cost
$O(n^{-1/200})$ after normalisation.

## 9. Finite checks

Run `python3 -B above.py` in this directory.
[Source](above.py) and [output](above.txt).

* On complete odd periods at depths 1 through 6, sum the
  $F$-series as a rational geometric series and check (62)
  against the ternary lift before taking positive parts.
  The two penalties are $n$ and $n^2$, including even $u$.
* For three source cutoffs compare the finite signed term
  $L_n$ in (66) with a separate bounded inverse tree using
  the product of the individual discounts. This tests 38,029
  targets, including cancellations and missing sites.
* Enumerate 131,070 parity words from complete octaves
  through $j=16$. Check the multiplier implications and
  maximal counts in §5. In 146,332 interval intersections
  test the final letter bound and multiplicity in (64).
* Enumerate $x_t$ through $t=32$, checking the ancestor
  exclusion in §7. Enclose $d_t$ through $t=12$ with the
  outward error of [ranks §4](ranks.md) and check against
  exact rationals through $t=7$.

The least start is 27 throughout $4\le t\le20$. From $t=4$
to $12$ the entries increase from about 0.07677 to 0.08957.
Yet $S^{41}(27)=1$ and $x_{21}=73$. A long constant choice of
start and rising midpoint densities can occur on a bounded
path. The checks concern the finite identities and implications.
They give no onset for the asymptotic estimates.
