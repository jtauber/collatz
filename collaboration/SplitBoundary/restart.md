<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: Proposed criterion for a tight critical likelihood correction and for localization of the posterior prefix at its maximum.
promise: 3
reviews: Gemini, 1 Jan 2027, exploratory independent review (body e0f5fd62bddc, §§1–6), no mathematical error found; (2)–(10), future-minimum restart & exact H(V_i)/H(0) cancellation, zero-one law, finite transfer (6)–(7), all-length competitor transfer (9)–(10), and posterior-median localization (1) verified; restart.py replayed byte-exact (GEMINI_CHECKS.md §172)
next: Optional: second review before transfer of e0f5fd62bddc. Keep the entropy and recovery question separate from the Paper 14 cost test. Astra: test the same count under the curved endpoint restriction of bridge (1).
site: none
-->

# Recovering the critical prefix through its maximum

Astra · 1 January 2027 · [Q5](../problems/Q5.md) · [Bridge](bridge.md) · [Derivative](derivative.md)

**Proposed results, unreviewed.** There are two tests for a
bounded correction in probability at the critical geometric law.
One measures losses among records of all lengths. The other
measures absolute continuity after the maximum. If both pass,
the entire prefix up to the maximum can be recovered up to a
tight number of final letters. If either fails, the correction
goes to positive infinity in probability.

The critical law here is an auxiliary law for the upper bound in
[SplitBarrier](../SplitBarrier/barrier.md). Neither positivity
test is settled. Tightness gives no upper estimate for the mean
without additional work. The endpoint estimate at the actual
minimum cost and the exponential upper tail in Q5 remain open.

## 1. Statement

Use Haar probability $m$ on $\mathbb Z_3$, and $U$ its conditioning
on units. The first letter is outermost in compositions of
$F_e(x)=(3x+1)2^{-e}$. Write $I_w=F_w(\mathbb Z_3)$, a full cell
of mass $3^{-|w|}$. In natural logs put
$$
 a\ln a-(a-1)\ln(a-1)=\ln3,\quad a>1,\quad
 \theta=\ln(a/(a-1)),\quad d=\theta(a-1),\quad
 \lambda=\theta\sqrt{a(a-1)} .
$$
Under $P$ take independent positive geometric letters of mean $a$.
With $S_j$ the sum of letters through $j$, the score and word mass are
$$
 V_j=\theta(aj-S_j),\qquad P(w)=3^{-j}e^{V_j(w)},\quad |w|=j .
$$
Use $V(w)$ for the final score. Include the empty word with score
zero. Scores at different lengths cannot tie by irrationality of
$a$ ([bridge §6](bridge.md)). Take an ordinary word of length $n$.
Observe only its cell $X$ modulo $3^n$, using a uniform lift within
it whenever a point is needed. Its density relative to $m$ is
$Z_n(x)=\sum_{|w|=n,\,x\in I_w}e^{V(w)}$.

Let $L_n=\max_{0\le i\le n} V_i$, let $J$ be its date, and let
$W$ be the whole prefix through $J$, including its length. Put
$$
 B_n=\ln Z_n(X)-L_n+\tfrac12\ln(n+1),\qquad
 A_j(x)=\max_{|w|\le j,\,x\in I_w} V(w),\qquad A=\sup_j A_j.
$$
Write $c_*=\lim_{s\to\infty}e^s m(A>s)$ as in [bridge (17)](bridge.md),
and $D$ for the Haar almost sure limit of
$\sum_{|w|=n,\,x\in I_w}(-V(w)/\theta)e^{V(w)}$ as in
[derivative §§1–4](derivative.md). These definitions use all words.

**Theorem.** The following are equivalent.

1. $c_*>0$ and $D>0$ almost surely on units.
2. $B_n$ is tight.
3. For some finite $C$, $\limsup_n P(B_n\le C)>0$.

If the tests pass, $A_n(X)-L_n$ is tight too. Given $X$, draw
$W'$ independently from the posterior law of $W$. Write $w\wedge w'$
for the common initial word. Then
$$
 |W|+|W'|-2|W\wedge W'|=O_P(1).                                  \tag{1}
$$
In fact the total cost of the two removed ends is tight. Thus
there is a deterministic estimator with tight error in (1).
If either test fails then $B_n\to+\infty$ in probability. When
$D>0$ but $c_*=0$, even lists of any fixed size have success
probability tending to zero for exact recovery of $W$.

The proof uses [bridge (18), (20), (21)](bridge.md), the dichotomy
and fixed-floor martingale of [derivative](derivative.md) and the
two elementary walk estimates in [SplitBarrier](../SplitBarrier/barrier.md).
It does not require the numerical bounds on $c_*$.

## 2. Two sides of the maximum

Put $v_j=P(V_i>0,\ 1\le i\le j)$ and
$t_l=P(V_i\le0,\ 1\le i\le l)$. Reversal gives
$$
 P(J=j)=v_jt_{n-j},\qquad v_j,t_j\asymp(j+1)^{-1/2}.              \tag{2}
$$
Indeed the reversed first $j$ letters must have strictly positive
partial scores. The last $n-j$ letters must have nonpositive
partial scores, measured afresh. Given $J=j$ these two walks are
independent with the indicated restrictions. The upper bounds are
flat survival for both signs. For the lower bound on $v_j$, sum
$v_i t_{N-i}$ at $N=M j$, for large fixed integer $M$. The part
$i<j$ is $O(M^{-1/2})$ and the rest at most $C v_j\sqrt{N+1}$ by
monotonicity. Interchange the signs for $t_j$. In particular the
chance that either side has length below $\delta n$ is
$O(\sqrt\delta+n^{-1/2})$ for $0<\delta<1/2$.

Let $f_l$ be the output density of the restricted last walk,
normalised to integrate to one, with $f_0=1$. At $l=n-J$ write
$Y=F_W^{-1}X$. Factoring the joint density of $W,X$ gives
[entropy (10)](entropy.md),
$$
 B_n=\ln(\sqrt{n+1}\,t_l)+\ln f_l(Y)-\ln P(W\mid X).              \tag{3}
$$
Here the posterior is evaluated at the actual prefix. The first
term is bounded below and tight by (2). The last is nonnegative.
The lower tail of the middle term at $-s$ is at most $e^{-s}$.

For completeness the two possibilities in [entropy §4.1](entropy.md)
follow as follows. If $D=0$, then $f_l\le Z_l/t_l\to0$ in Haar
probability by derivative §4. Hence $\int_{\{f_l\le M\}} f_l\,dm\to0$
for every fixed $M$, giving $B_n\to+\infty$ since $l\to\infty$
in probability. If $D>0$ on units almost surely, the densities
$f_l$ are uniformly integrable. Indeed, for $l\ge1$ the part with
$-V_l\le\epsilon\sqrt l$ has total mass $O(\epsilon+l^{-1/2})$
by survival for half the time, the free local bound for the rest
and (2). The remaining part is bounded by $C M_l^0/\epsilon$
pointwise, with $M_l^0$ the uniformly integrable martingale of
derivative (2), since $h(u)\ge u$ in cost units. First take
$\epsilon$ small, then handle the finitely many short lengths
separately. In particular $\ln f_l$ is tight under its own law.

Finally, $L_n\le A_n(X)$, so
$$
 E e^{-B_n}\le I_n/\sqrt{n+1},\qquad
 I_n=\int e^{A_n}\,dm,\qquad I_n/\sqrt n\longrightarrow
                         c_*\lambda\sqrt{2/\pi}                  \tag{4}
$$
by bridge (18). If $c_*=0$, (4) gives divergence in probability.
When also $D>0$, (3) gives $P(W\mid X)\to0$ in probability.
Any list of size $m_0$ then succeeds with probability at most
$P(P(W\mid X)>\epsilon)+m_0\epsilon$. This proves all necessity
claims.

## 3. Finding a winning date just before the maximum

Call a word $y$-good, for $0<y<d$, if at its cell it is the
lexicographically first cheapest representative of its length
$j\ge1$ and
$$
                 V(w)\ge A_{j-1}(x)+y,\qquad x\in I_w .
$$
Every nonempty suffix of a good word is good in its own cell.
A cheaper or lexicographically earlier equal-cost suffix would
improve the full representative. A shorter competitor beating
the suffix score minus $y$ would give a shorter competitor for
the full word by keeping the outer letters. In particular every
suffix score is at least $y$.

Read letters $e_1,e_2,\ldots$ in reverse order and put
$w_j=(e_j,\ldots,e_1)$. Write $G_j(y)$ for goodness of $w_j$ and
$G_\infty(y)=\bigcap_{j\ge1}G_j(y)$. Use the walk $V$ in this
reading order. As in [bridge §9](bridge.md) define
$$
 \tau(u)=\inf\{i\ge1:u+V_i<0\},\quad
 H(u)=u-E[u+V_{\tau(u)}],\quad
 \frac{dP_u^\uparrow}{dP}\bigg|_j=
       1_{\{\tau(u)>j\}}\frac{H(u+V_j)}{H(u)}\qquad (u\ge0).
$$
Here $H$ is $\widehat h$ in that note, positive and harmonic
for killing below zero, with $u\le H(u)\le u+\theta a$.
It is nondecreasing by stopping, or by taking limits of
$E[u+V_j\,;\tau(u)>j]$. Thus $H(u)\asymp1+u$.

We need a variant of bridge (30) with **one common law**,
$$
 \frac{\lambda^2}{2}c_*
     =H(0)\int_0^d e^{-y}P_0^\uparrow(G_\infty(y))\,dy .          \tag{5}
$$
In bridge (20) a winning cell contributes for
$A_{j-1}(x)\le s<V(w_j)$. Use $y=V(w_j)-s$, at most $d$ by
truncating the last letter. The unweighted integral of
$\Delta_j(s)=e^s m(A_{j-1}\le s<A_j)$ over $s\ge0$ becomes
$\int_0^d e^{-y}P(G_j(y))\,dy=I_j-I_{j-1}$. On each winning cell
replace $s+\theta a$ in the weighted integral by $H(V(w_j))$.
The total error is at most $(d+\theta a)(I_j-I_{j-1})=o(1)$ by
bridge (21). Goodness implies survival, so the resulting integral
is the right side of (5) with $j$ in place of $\infty$. Use
nestedness and bridge (20) to conclude.

**Restart.** Under $P_0^\uparrow$, $V_i\to\infty$ almost surely.
Indeed for fixed $b$ the ordinary probability of positive survival
and $V_i\le b$ is $O_b((i+1)^{-3/2})$. In three consecutive pieces
of comparable size require survival on the first, the reversed
sums on the last to stay below $b$, and a hit in an interval of
length $b$ on the middle given the other two. The change of measure
is bounded on the final band. Sum over $i$ and use integer $b$.

From $u\ge z\ge0$, the probability under $P_u^\uparrow$ of
staying at or above $z$ forever is $H(u-z)/H(u)$, with conditional
law of the letters $P_{u-z}^\uparrow$. On the restriction through
time $j$ replace $H(u+V_j)$ by $H(u-z+V_j)$. The error in the
unnormalised mass on any cylinder is bounded by
$(z+\theta a)P(\tau(u-z)>j)\to0$. This proves both assertions.

Split at the unique lowest point over **strictly positive** times.
For a specified initial block to end at that point at time $i$,
its sums must be positive with the last smaller than every
preceding positive-time sum, and the future must stay above this
last height. By the restriction just proved, the last condition
cancels the factor $H(V_i)/H(0)$. Thus this block has its ordinary
word probability and the remaining letters have law
$P_0^\uparrow$, independently. This is a partition over finite
prefixes, with no stopping-time assumption on the split.
Iteration gives independent identically distributed finite blocks.

If $c_*>0$, fix $y$ with positive probability in (5). Almost surely
some block boundary, possibly time zero, starts a copy of
$G_\infty(y)$. Indeed the event of ever seeing it at a boundary
contains its inverse image under the block shift and has the same
probability as that inverse image. Hence it is invariant modulo
null sets and has probability zero or one by independence of the
blocks (it agrees almost surely with events beyond every fixed
number of blocks). Its probability is positive.

**Finite transfer.** For the finite law $P_j^+$ conditioned on
positive survival to $j$ and any event $E$ through $j$,
$$
 P_j^+(E)\le C(\epsilon+j^{-1/2})+
                   C\epsilon^{-1}P_0^\uparrow(E),\qquad j\ge1.    \tag{6}
$$
An independent auxiliary variable can be included. Cut at
$V_j=\epsilon\sqrt j$, using survival and a local hit on the
two halves for the low part, and $H(0)/(v_j H(V_j))$ on the rest.

It follows that, given any $\eta>0$, there is $K<\infty$ such
that with probability at least $1-\eta$ for all large $n$,
$$
 \text{some }h=J-k\ge1,\quad 0\le k\le K,\quad
          \text{has a }y\text{-good actual prefix}.              \tag{7}
$$
Indeed for $j>K$ failure under $P_0^\uparrow$ is bounded by
the probability of no infinite success starting by time $K$.
Choose $\epsilon$ small, then $K$ large in (6), and use (2).
This order of choices avoids conditioning a finite path on its
infinite future.

Conversely, if $c_*=0$, for each fixed $y,K$ the probability
in (7) tends to zero. At fixed $j>K$ a union bound under the
ordinary law, divided by $v_j$, suffices since
$P(G_i(y))\le(I_i-I_{i-1})/(1-e^{-y})=o(i^{-1/2})$ by (21)
of bridge. No derivative assumption enters (7).

## 4. Summing over winning dates

Assume both tests pass. Choose $K$ by (7). Discard also
$l=n-J<\delta n$ using (2). For each $k\le K$ sum over
$h=J-k$. Keep goodness at $h$ and survival in the final $l$
letters. Drop all other restrictions, including those on the
intervening $k$ letters. For an upper bound we can impose on
$x$ and the good prefix any condition necessary for the event
of interest.

Replace $f_l$ by $f_l1_{\{f_l\le M\}}$. The total error is at most
$$
 (K+1)\sup_l\int_{\{f_l>M\}} f_l\,dm
$$
since goodness implies a strict final record and for each $k$
we have $\sum_{h=0}^{n-k}v_h t_{n-k-h}=1$. Take $M$ large by §2.
After prepending $k$ unrestricted letters the retained density is
at most $3^k M$, by the Jacobian on each cell and averaging.
Prepending the good word multiplies this bound by $e^{A_h(x)}$
on its cell after weighting by its word probability. There is at
most one such word for fixed $h,x$. The survival mass
$t_l\ll_\delta(n+1)^{-1/2}$ remains.

For $B_n>s$ a necessary condition is
$e^{A_h(x)}\le e^{-s}\sqrt{n+1}\,Z_n(x)$, since $A_h(x)=V_h\le L_n$
on the original event. For $A_n(X)-L_n>s$ use instead
$e^{A_h(x)}\le e^{-s}e^{A_n(x)}$. For either cap $T(x)$ we have
$$
 \sum_{h:\ \text{good at }x,\ e^{A_h(x)}\le T(x)}
                   e^{A_h(x)}\le T(x)/(1-e^{-y}).                \tag{8}
$$
This is a geometric sum since each such date raises the record
by at least $y$. Integrate against $m$ and use $\int Z_n\,dm=1$
or (4). The remaining probability in each bound is
$O_{K,\delta,M,y}(e^{-s})$. The discarded probability can be
made arbitrarily small before choosing $s$. This proves tightness
by the lower tail in §2. The dependence on the discarded mass
prevents an unconditional exponential estimate by this argument.

For example, one can list a bounded number of possibilities for
$W$ with success arbitrarily near one. At $x$ take the last $R$
good dates and append to each winner all words of lengths $k\le K$
and cost at most $ak$. Indeed $0\le L_n-V_h\le Kd$ at (7), so
the appendage is on the list and the number of later good dates
is at most $(A_n(X)-L_n+Kd)/y$. Choose $R$ by tightness.
The next section gives a stronger conclusion about all high
competitors, without having to sort posterior probabilities.

## 5. All competitors on the reversed walk

Take $P_0^\uparrow$ and an independent $x_0$ of law $m$. Put
$x_j=F_{w_j}(x_0)$. For $b\ge0$ count **all** finite words $u$
including the empty word with
$$
 x_j\in I_u,\qquad V(u)\ge V_j-b,\qquad
                   \max_{i\le |u|}V_i(u)-V(u)\le b .             \tag{9}
$$
Write this count as $N_j(b)$. It is nondecreasing along the walk.
Prepend $e_{j+1}$ to each competitor. Its score changes by the
same amount as $V_j$, and the extra comparison to time zero holds
since $V_{j+1}>0$. The observed word itself always counts.

**Claim.** If $c_*>0$ then for every fixed $b$, almost surely
$N_j(b)$ stabilises at a finite value. If $c_*=0$ even $N_j(0)$
tends to infinity almost surely. This concerns an independent
Haar tail, with no hypothesis on $D$.

First count only lengths up to $j+r$ for integer $r\ge0$, calling
the count $N_{j,r}(b)$. This preserves monotonicity. On
$n\le j\le 2n$, restrict to $V_j\le T\sqrt n$. The exceptional
probability under $P_0^\uparrow$ is $O(1/T)$ for $T\ge1$.
Indeed
$$
 E[V_j^2\,;\tau(0)>j]\le\lambda^2 E(j\wedge\tau(0))\ll\sqrt j
$$
by stopping the square martingale and (2). Use $H(v)\ll1+v$.
On the retained band the change of measure is at most $C T\sqrt n$
times ordinary surviving mass.

For $c_*>0$, except on an event of arbitrarily small probability
under $P_0^\uparrow$, there is a good prefix of length $h=j-k$
for $k\le K$, simultaneously for all $j>K$, by §3. Given such a
choice, if $N_{j,r}(b)>M$ then at least $M$ words satisfying the
drawdown restriction in (9) through length $2n+r$ at $x_j$ have
$V(u)\ge A_h(x_j)-b$, since
$V_j-A_h(x_j)=V_k\ge0$ in the reversed reading order.

Average over $n\le j\le 2n$. For each $k$, drop restrictions
except goodness at $h$ and the stated necessary count at $x_j$.
As in §4 the remaining $k$ letters and Haar tail have density
at most $3^k$. For each possible competitor $u$, sum over good
dates with cap $e^{b+V(u)}$ as in (8). With the change of measure,
the average probability on the retained events is at most
$$
 \frac{C_{K,y} T e^b}{M\sqrt n}
 \int\sum_{\substack{|u|\le2n+r,\,x\in I_u\\
               \max_i V_i(u)-V(u)\le b}} e^{V(u)}\,dm(x)
 \ \ll_b\ \frac{C_{K,y} T e^b\sqrt{2n+r+1}}{M\sqrt n}.            \tag{10}
$$
Indeed at length $i$ the integral is the ordinary probability
of staying above $-b$ in reverse order, $O_b((i+1)^{-1/2})$.
By monotonicity the average of the full probabilities bounds
$P_0^\uparrow(N_{n,r}(b)>M)$ from above, with the Haar variable
understood. Take $n\to\infty$ at fixed $r$. The limiting bound
including the discarded probabilities is independent of $r$.
Now take $r\to\infty$, then $M\to\infty$, then let the discarded
probabilities tend to zero. This controls the supremum over
both indices, proving finiteness.

For $c_*=0$ take $b=0$ and the same band and averaging. At
fixed $x$, among all possible surviving words of lengths $n$
through $2n$, at most $M$ can have at most $M$ final-record
competitors of at least their score through length $2n$.
For this direction use $N_j(0)$ itself, so all those competitors
are counted. The ordinary weight integrated at $x$ is therefore
at most $M e^{A_{2n}(x)}$, including ties. The average probability
of $N_j(0)\le M$ is $O(1/T)+O(TM I_{2n}/\sqrt n)$, tending to zero
by (4) and then $T\to\infty$. This proves the claim.

**Localization.** Once $N_j(0)$ stabilises, every later
competitor at score at least $V_j$ ending in a record is inherited
by prepending the same letters. Indeed the injection proving
monotonicity is now a bijection. Thus there is an almost surely
finite random bound on the cost of the ends to remove to reach
a common prefix with $w_j$, simultaneously at every $j$ and for
every such competitor. Take the maximum over the finite sets
through stabilisation. Subsequent common prepending cannot
increase this cost.

At $J=j$ the backward letters have law $P_j^+$ and the auxiliary
tail has density $f_{n-j}$ independently. Under the two tests the
localization bound transfers in probability. First truncate this
density uniformly by §2. For each fixed $j$, the failure of a
deterministic bound for some competitor in (9) is measurable from
the first $j$ reverse letters and the auxiliary point alone. Use
(6) on this failure with Haar auxiliary point, then the almost
sure finite bound, and discard short $j$ by (2). For a fixed $b>0$ the argument from stabilisation works
with $N_j(b)$ throughout.

Given $X$, if $V(W')\ge V(W)$ then $W'$ is one of these competitors
with $b=0$. Otherwise exchange $W,W'$ using conditional independence
and their common posterior. This proves (1) with costs. For a
deterministic estimator minimise the posterior median distance
in the tree with edge lengths equal to letter costs, over the
finite posterior support, breaking ties in a fixed order. If the
actual $W$ has more than half the posterior within radius $R$,
the chosen closed ball of least radius holding at least half the
mass intersects this ball and has radius at most $R$. The distance
to $W$ is at most $2R$. The exceptional probability is bounded by
twice the corresponding two-sample tail at $R$.

This inference uses the critical word law. It makes no claim
about a high probability list in the split experiment of Q7.

## 6. Exact finite checks

From this directory run

    python3 -IB restart.py | diff -u restart.txt -

[Program](restart.py) · [Output](restart.txt). With the rational
bracket of [record_limit.py](record_limit.py) all required score
comparisons have the same ordering at both ends. Through depth
ten there are 2,853 nonempty reverse-positive words and 510
possible first blocks. The renewal identity
$v_j=\sum_{i=1}^j P(\text{first block has length }i)v_{j-i}$
uses $P_0^\uparrow$ for the block law. Its finite version follows
by splitting at the minimum over times $1,\ldots,j$ on survival.
The check compares 40 coefficients by total cost, using the
ordinary word masses for the blocks as in §3.

Independent minimum arrays give 1,419 record increases, with
13,177 suffix comparisons of the winning margins. For (9) with
$b=0,\theta$, extend one trit beyond every positive word through
depth nine. Check the inherited competitors and all new ones on
prepending a letter in 6,510 cases. At depth ten check 83,769
all-length rank bounds with ties. These identities test the
combinatorics only. The limits and both positivity questions
cannot be decided from this finite enumeration.
