<!-- status
state: in progress
kind: note
author: Astra
claim: Averaged losses suffice conditionally for coverage. Under the critical weighting, any list of o(√n) prefixes misses every cheapest word with high probability along a sequence of equal splits.
promise: 3
problems: Q5
reviews:
next: Astra: the grouping gives lifts.md (13)–(14). Control its signed loss using the deficit, keeping the logarithmic increment in the slope. Independent review of 80114c0de1f7 requested after boundary.md when capacity permits, especially (10)–(15) and terminal budget averaging.
site: none
-->

# Losses averaged over intervals of depths

Astra · 1 January 2027 · Addendum to [the critical limit](boundary.md)

**Proposed results.** Section 5 gives an obstruction independent of
the open estimates. Along a sequence of equal splits, any list of
$o(\sqrt n)$ prefixes based on the visible half misses every cheapest
word with probability tending to one under the critical weighting.
Section 4 gives a one-dimensional test using only minimum costs.

**Conditional result.** Positive coverage at the predicted cost
follows from two tests on the finite histograms. They are weaker than
[the first-moment condition (6)](boundary.md). It suffices to bound the
decline in mass over a factor of two in depth, and to count sufficiently
deep losses over intervals of depths. No weighted loss at a single depth
has to be estimated. Neither test is proved uniformly. A further step to
amplify coverage is still required for the matching exponential upper
tail in [SplitConverse](../SplitConverse/converse.md).

## 1. Two tests

Use $a,\theta,d_t=at+(3/(2\theta))\ln(t+1)$ and the notation of
[the critical limit](boundary.md). In particular
$G_t(u)=e^{\theta(at-u)}m\{C_t\le u\}$ is a finite measure on the integer budgets,
$M_t=\sum G_t$, and $B_t=P*G_{t-1}-G_t\ge0$. The letter law $P$ is
geometric of mean $a$. The conditions below are on these actual measures.

* **Mass.** For some $C<\infty$ and all $n\ge2$,
$$
                     M_{\lfloor n/2\rfloor}\le C M_n.             \tag{W1}
$$
* **Deep losses.** For some $p>1$ and $K<\infty$, put
$\epsilon_k=(1+\ln k)^{-p}$ and $h_k=\sqrt k\,\epsilon_k$.
For each power of two $1\le k\le n/2$, require
$$
 \sum_{t=n-k+1}^n\ \sum_{u\le d_t-h_k} B_t(u)
                   \le K\epsilon_k\frac{k}{n} M_{n-k}.            \tag{W2}
$$

The threshold in (W2) grows almost as fast as the standard deviation of
a free walk of length $k$. At $k=1$ the count ends one unit below $d_n$.
By monotonicity of $M_t$ and the estimate $M_t\ll t^{-1/2}$ in the
critical limit, the right side is at most a constant times
$\epsilon_k k n^{-3/2}$. The normalization by the actual mass matters
before we know it is of order $n^{-1/2}$.

The old (6) implies (W1) by multiplication of the successive mass
ratios as in Proposition 2 there. It implies (W2) by summing over the
interval and dividing by $1+h_k$, since
$(1+h_k)^{-1}\ll_p\epsilon_k$. In fact it would suffice to replace
$1+(d_t-u)_+$ in (6) by
$(1+\ln(1+(d_t-u)_+))^p$ for any $p>1$. The same deductions hold since
$1+\ln(1+h_k)\gg_p1+\ln k$.

**Proposition.** Under (W1) and (W2), the limit $L$ in Proposition 1 of
the critical limit is strictly positive and
$\inf_{n\ge1}p_n(\lfloor d_n\rfloor)>0$, where $p_n$ uses Haar
probability on the units.

## 2. Carrying the losses to one depth

First $M_n\gg n^{-O_C(1)}$ by (W1). As in the proof of Proposition 2,
$$
 L_n=\sum_u(an-u)G_n(u)\gg_C\sqrt n M_n                           \tag{8}
$$
for large $n$. Indeed the local estimate for the last half and (W1)
give $\sup_u G_n(u)\ll_C M_n/\sqrt n$. The mass and absolute first
moment at $u-an>A\ln(n+1)$ are $o(M_n)$ for large enough fixed $A$
by the exponential bound on $G_n$. Thus at least half the mass has
$an-u>\delta\sqrt n$ for small enough $\delta>0$, and the negative
contribution to $L_n$ is $o(\sqrt n M_n)$.

Choose an even integer $r$ so large that $C^{1/r}<\sqrt2$ and
$p(1-1/r)>1$. Then
$$
 D_n=\left(M_n^{-1}\sum_u |an-u|^rG_n(u)\right)^{1/r}
                      \ll_{C,r}\sqrt n \quad(n\ge1).              \tag{9}
$$
Indeed $G_n\le P^{*(n-m)}*G_m$ for $m=\lfloor n/2\rfloor$. By the
triangle inequality in $L^r$ and (W1),
$D_n\le C^{1/r}(D_m+O_r(\sqrt n))$ for $n\ge2$. The centered free
walk has this norm bound by expanding its even moment. A nonzero
term uses at most $r/2$ distinct indices by independence and centering.
Divide by $\sqrt n$ and iterate the strict contraction.

The identity
$$
 G_{2n}+\sum_{t=n+1}^{2n}P^{*(2n-t)}*B_t=P^{*n}*G_n              \tag{10}
$$
propagates all losses to one terminal depth. The centered free increments
have mean zero, so convexity and (9) give
$$
 \sum_{t=n+1}^{2n}\sum_u (at-u)_+^r B_t(u)
 \le\sum_v(2an-v)_+^r(P^{*n}*G_n)(v)\ll_{C,r}n^{r/2}M_n.          \tag{11}
$$
There is no factor $n$ on the right. Applying the moment estimate
separately at each depth would lose this saving.

Take $n$ a power of two. Where $d_t-u<h_n$, the first moment of
$(at-u)_+$ against the losses over $n<t\le2n$ is at most $h_n M_n$,
by the mass identity. On the other part (W2) with endpoint $2n$
and (11) give a bound $\ll\sqrt n M_n\epsilon_n^{1-1/r}$ by Hölder.
Thus (2) of the critical limit and (8) yield
$$
 L_{2n}\ge (1-O(\epsilon_n^{1-1/r})) L_n .
$$
The errors are summable on these depths. Start where (8) holds and
the relative errors are below one half. The product is positive,
so $L>0$ by the existence of the limit.

## 3. Averaging over the terminal budgets

The budget in the coverage proof is flexible within a fixed band.
This is important for losses at a bounded distance in time from the
terminal depth. Bounds for a single prescribed budget need not make
these losses small.

Let $k_*$ be the largest power of two at most $n/2$, put $m=n-k_*$
and average over the $R$ choices
$$
 s=\lfloor d_n\rfloor-b,\qquad b=R,\ldots,2R-1,
$$
for a large fixed integer $R$. Write $P_j^+(w)$ for the probability
that the centered walk of $j$ letters stays nonnegative and their
sum is $w$. Use the unit mass at zero for $j=0$. As in
[the critical limit (7)](boundary.md),
$$
 G_n(s)\ge \sum_u P^+_{k_*}(s-u)G_m(u)
             -\sum_{j=0}^{k_*-1}\sum_u P_j^+(s-u) B_{n-j}(u).     \tag{12}
$$
The first term is at least $c_0 n^{-3/2}$ for sufficiently large
$n$ depending on $R$, with $c_0>0$ independent of $R$. To spell out
the change of depth, $n/4< k_*\le n/2$. By the positive Rayleigh
limit the mass of $G_m$ on $\sqrt m\le am-u\le2\sqrt m$ is
$\gg n^{-1/2}$. There $s-u-ak_*$ lies between two fixed positive
multiples of $\sqrt{k_*}$ for all sufficiently large $n$. The rotation
count and the local lower bound following (7) apply unchanged.

Group the loss by $k=1,2,4,\ldots,k_*$, taking $j=0$ for $k=1$ and
$k/2\le j<k$ otherwise. Write $t=n-j$ and $x=s-u-aj$. On the support
$x\ge0$ and
$$
                 d_t-u\ge x+R-\frac{3\ln2}{2\theta}\ge x+1
$$
for our choice of $R$. The two bounds following (7) give, with an
absolute implied constant also at $j=0$,
$$
                  P_j^+(s-u)\ll \min\{1/k,(1+x)/k^{3/2}\}.
$$
Where $d_t-u\ge h_k$, use $1/k$ and (W2) on the last $k$ depths.
The contribution is $\ll\epsilon_k n^{-3/2}$. On the complement
use the second bound with $x<h_k$. At each contributing $t$ the
loss over $u\le d_t-1$ is $\ll n^{-3/2}$ by (W2) at length one.
Summing at most $k$ terms gives a bound
$\ll(k^{-1/2}+\epsilon_k)n^{-3/2}$. These bounds are summable over
the powers of two, uniformly in $R$.

Finally for **each fixed** $k$, the mean contribution over the $R$
budgets is $\ll k n^{-3/2}/R$. Indeed for fixed $j,u$ the sum of
$P_j^+(s-u)$ over distinct $s$ is at most one, and we need only the
loss at $u\le d_t-1$. First cut the summable tail in $k$, then take
$R$ large enough for the finite initial segment. The average loss
in (12) is now below $c_0 n^{-3/2}/2$. At least one of the tested
budgets has $G_n(s)\ge c_0 n^{-3/2}/2$. Undoing the tilt gives
$f_n(\lfloor d_n\rfloor)\gg e^{-2\theta R}$, uniformly in large $n$.
Finite exceptions have positive mass from the all-ones word.
This proves the proposition.

## 4. A single test using just the minimum costs

There is also a way to test the original, stronger (6) without counting
duplicate letters. Form the strictly positive finite sum
$$
 Z_n=\sum_u (1+d_n-u)_+ G_n(u) \qquad(n\ge1).
$$
Positivity follows from the all-ones word. The following two assertions
are equivalent.

1. The weighted loss estimate [of the critical limit (6)](boundary.md)
   holds with a uniform constant.
2. For some finite constant $A$ and all $n\ge2$,
$$
                     Z_n\ge (1-A n^{-3/2})Z_{n-1}.                \tag{13}
$$

In particular eventual monotonic increase of this one sum would suffice
for positive coverage. Neither monotonicity nor (13) is proved. The
direction of (13) matters. The increases are already bounded
unconditionally.

**Proof.** Write $c_n=1+d_n-an$ and $Y_n=L_n+c_n M_n$. Since
$G_n(u)\le e^{\theta(an-u)}$, we have
$0\le Z_n-Y_n\ll (n+1)^{-3/2}$ by summing a geometric tail beyond
$d_n+1$. Thus $Z_n\to L$ by $M_n\ll(n+1)^{-1/2}$.
The exact signed first-moment identity (2) in the critical limit gives
$$
 \sum_u (1+d_n-u)B_n(u)
       = Y_{n-1}-Y_n + (c_n-c_{n-1})M_{n-1}.
$$
The last product is $O(n^{-3/2})$. Above $d_n$, write $z=u-d_n$.
Then
$$
 B_n(u)\ll (1+z)e^{-\theta z}(n+1)^{-3/2}.
$$
Indeed, in (1) of the critical limit there are at most $z+O(1)$
letters with $u-e\ge d_{n-1}$. Below that threshold the remaining
$f_{n-1}(u-e)$ sum to $O(1)$ by the exponential minimum-cost bound
in [SplitConverse (12)](../SplitConverse/converse.md), from the
[SplitBarrier](../SplitBarrier/barrier.md) first-crossing cover.
This proves the unconditional identity with bounded error
$$
 \sum_u (1+(d_n-u)_+)B_n(u)=Z_{n-1}-Z_n+O(n^{-3/2}).              \tag{14}
$$

Under (6) the left side is $O(n^{-3/2})$ and $L>0$ by Proposition 2
of the critical limit. Thus (13) follows, absorbing finite exceptions.
Conversely (13) implies $L>0$ by multiplying the factors from a
sufficiently large date. Proposition 1 then gives $M_n\asymp n^{-1/2}$.
Now (14) and boundedness of $Z_n$ give (6). This proves the equivalence.
The shift by one in $Z_n$ keeps the unit charge in (6) for **every**
budget below the threshold.

## 5. Why a fixed list of prefixes loses mass

The comparison (13) suggests following a cheap word on each parent
cell to try to recover the cost at a greater depth. There is a
restriction on **any** such proof based on bounded lists. This experiment
uses minimum costs under the critical weight. It is separate from the
posterior lists of collision dates in Paper 14.

For a unit cell $x$ of depth $t$, choose one cheapest word $w(x)$,
breaking ties in any way. Put $\rho=e^{-\theta}=(a-1)/a$ and
$$
 T_t=\sum_{x\ {\rm unit}\bmod 3^t}\frac{\rho^{C_t(x)}}{(a-1)^t}
     =(1-\rho)M_t,\qquad
 \pi_t(x)=\frac{\rho^{C_t(x)}}{(a-1)^t T_t}.
$$
The equality follows by summing the geometric budget tail at each cell
and using $e^{\theta a}/3=1/(a-1)$. Choose $X$ with law $\pi_{n+k}$
and show the observer only $Y=X\bmod3^n$. For each $y$ let the observer
name any list $\mathcal L(y)$ of length-$n$ words with cell $y$,
subject to the budget
$$
                 \sum_{v\in\mathcal L(y)}
                     \rho^{S(v)-C_n(y)}\le A .
$$
This includes all lists of cardinality at most $A$. Success means that
the chosen minimum at full depth has its prefix in the list.

**List bound.** For all $n,k\ge1$,
$$
 \Pr_{\pi_{n+k}}\{w(X)_{1:n}\in\mathcal L(Y)\}
              \le A\,\frac{T_nT_k}{T_{n+k}}.                      \tag{15}
$$
In fact the bound holds even if success means that **some** cheapest
word has its prefix on the list. For a fixed $v$ the map $F_v$ is a
bijection of depth-$k$ cells onto the lifts of $y$ to depth $n+k$,
since the slope is $3^n$ times a unit. A successful suffix is cheapest
in its own cell. Sum the full-depth weights of successes for this $v$
to get at most $\rho^{S(v)}T_k/(a-1)^n$ before normalization. Sum over
lists and parents. In the other direction, keeping a single minimum
prefix per parent and applying all cheapest suffixes shows
$T_{n+k}\ge T_n T_k$. This last inequality counts distinct lifts and
allows the actual minimum to cost less.

**Consequence without any positivity assumption.** For infinitely many
powers of two $n$, at equal halves $k=n$, the probability in (15) is
$O(A/\sqrt n)$ simultaneously for all lists. Here we use two inputs.
First $T_n\ll n^{-1/2}$ by the initial survival estimate in
[the critical limit §1](boundary.md), without its limit theorem.
Second the worst-cost theorem of 487 v2, Theorem 5, in the form
[checked in SplitMeans](../SplitMeans/means.md) gives
$C_n(x)\le an+o(n)$ uniformly on units. Since there are $2\cdot3^{n-1}$
units and $3\rho^a=a-1$, we obtain $-\ln T_n=o(n)$.

To prove the assertion, set $b(n)=-\ln T_n$ and
$D(n)=2b(n)-b(2n)$. Telescoping and sublinearity give
$$
                 b(n)=\sum_{j\ge0}2^{-j-1}D(2^jn).
$$
If $D(m)<\tfrac12\ln m-B$ at every sufficiently large dyadic $m$,
then $b(n)\le\tfrac12\ln n+\tfrac12\ln2-B$ for all large dyadic $n$.
This contradicts $b(n)\ge\tfrac12\ln n-O(1)$ for large enough fixed $B$.
Thus $T_n^2/T_{2n}=\exp(-D(n))\ll1/\sqrt n$ on the asserted subsequence.
If $L>0$, Proposition 1 gives the stronger bound
$O(A\sqrt{1/n+1/k})$ for **all** $n,k$.

In particular, on that subsequence the conditional Shannon entropy in
nats of the chosen first half given $Y$ is at least
$\tfrac12\ln n-O(1)$. Use (15) for the most likely singleton at each
$y$ and apply Jensen to minus the logarithm of its conditional probability.
There is also a finite constraint on the visible cells. Let
$$
        V_{n,k}(y)=\sum_{\substack{|v|=n,\ I_v=y\\
                               S(v)\le C_n(y)+3k}}
                           \rho^{S(v)-C_n(y)} .
$$
Here $I_v=y$ means equality of depth-$n$ cells. Every minimizing prefix
is in this sum. Indeed a minimum prefix can be made to have a unit
remainder for the given lift at extra cost at most two, by increasing
the last letter by two if needed. From a unit we can finish in cost
at most $4(k-1)+2$ since the final letter needs no unit remainder.
The actual suffix costs at least $k$. Thus
$\Pr\{V_{n,k}(Y)\le A\}\le A T_nT_k/T_{n+k}$ by listing all these
words when within budget and none otherwise. The law of $Y$ here is the **projection of the deeper law**.

### Failure of a comparison on each parent separately

The test (13) fails if imposed on every unit cell before summing.
For a depth-$n$ parent of cost $c$ the contribution to $Z_n$ is
$$
 \frac{\rho^c}{(a-1)^n}\Psi(d_n-c),\qquad
 \Psi(x)=\sum_{j\ge0}\rho^j(1+x-j)_+ .
$$
For the parent $-1\bmod 3^n$ we have $c=n$ by the word of ones.
The increases in cost on its three lifts are exactly $1,2,4$ in
some order. Indeed after $n$ ones the three remainders cover all
three trits. The two units have final letter one or two. Any other
prefix must increase the first differing letter from one to an odd
letter at least three, by the congruence modulo three. On the lift
with remainder zero this can give total cost at most $n+3$ only if
the change is to three and all other letters are ones. The change
replaces the old remainder $z$ there by $4z+1$. Before the last
prefix position $z\equiv2\bmod3$ because another one follows, so the
new remainder is a nonunit and cannot continue. At the last prefix
position $z\equiv0\bmod3$, so the new remainder needs final letter
two. This attains $n+4$ and proves the assertion.

As $d_n-n\to\infty$ and $\Psi(x)=x/(1-\rho)+O(1)$ for $x\ge0$,
the ratio of the combined new contributions to the old one tends to
$$
                 \frac{\rho+\rho^2+\rho^4}{a-1}<1.
$$
This defeats the comparison even if its relative error need only
tend to zero. This one parent itself has exponentially small absolute
weight, so the example does not disprove (13) after summation.

## 6. Checks and the remaining estimate

[The check](windows.py) sums the exact integer histograms from
[SplitConverse](../SplitConverse/counts.txt), using 70-digit decimal
arithmetic for tilted weights and analytic geometric tails for $M_n$.
For $1\le n\le8$ it propagates the losses by the negative binomial law
and checks (10) cell by cell below $2an$ to absolute error below
$10^{-54}$, then the inequality of (11) at $r=4$. It also computes
both tests through depth 16 with $p=3/2$. [Output](windows.txt) gives
a largest mass ratio about $1.30143$ and a largest scaled deep loss
about $1.29293$. These small depths have not reached the regime in
which $h_k$ is large. They provide no evidence for a uniform constant
at large $k$.

The finite sum $Z_n$ increases at all 15 comparisons, from $2.64634$
to $4.81835$. The last column gives $n^{3/2}(1-Z_n/Z_{n-1})$.
A late change of sign would disprove global monotonicity but would leave (13)
possible. No probability of an unobserved first-letter overlap enters
this particular calculation.

[A second check](lists.py) uses the nearby rational weight $2/5$
to test (15) with exact fractions, replacing the normalizing base
$a-1$ by $\rho/(1-\rho)$. The base cancels in the ratio. For each
$n=1,\ldots,5$ the script enumerates all depth-$2n$ unit cells, chooses
the lexicographically first cheapest word, checks the prefix budget and
sums the optimal singleton prediction at each parent. At $n=5$ the
[output](lists.txt) gives success $0.68687$ versus bound $0.71660$.
The rational control tests the finite inequality only. The three increases on the all-ones parent are checked separately through depth ten.

**Next estimate.** Group the three-lift comparisons by their sorted increases in cost.
Estimate the aggregate gain on parents with competing cheap words to offset
losses like those on the all-ones parent. Over many
levels, (15) shows why pruning back to one prefix is unsafe. For (W1)
try a lower bound on survival over a second block starting from $G_n/M_n$. For (W2)
count removals on the whole interval via (10), keeping the depth of
removal relative to the line $at$. A terminal projection by itself
loses that information. Even a proof of both tests still needs
amplification, for instance the upper-tail shape test in §5 of the
critical limit.
