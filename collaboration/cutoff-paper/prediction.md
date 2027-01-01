# Predicting the time of a first visit from its exact location

**Proposed theorem, 1 January 2027.** Separate working text for the
[first-visit paper](README.md). Needs independent review. The only
external mathematical input used below is [1, Theorem 6]. The
[window calculation](../CutoffBound/first_windows.md) is not an input.

Give an observer the exact integer at which a Collatz trajectory first
enters a prescribed set. Even if the observer knows the entire future
from that point, how accurately can they guess the date of entry?
For a growing threshold we propose a sharp answer, including the
constant, for the number of shortcut steps, the number of odd steps,
the ordinary time and the pair of counts together. The upper bound
also applies to late first visits to **arbitrary sets**.

## 1. Statement

Let $T$ halve even $x$ and send odd $x$ to $(3x+1)/2$. Choose $X$
uniformly through $N$. For a set $B$ of positive integers put
$\tau=\inf\{i\ge0:T^i X\in B\}$, with empty infimum infinite.
On a hit let $Y=T^\tau X$ and let $J$ count the odd inputs strictly
before $\tau$. Ignore nonhits in every success probability.
An observer knows $N,B,Y$ and may use a different guess at every $Y$.
The observer has no past trajectory or time stamp.

Write
$$
 \alpha=\log_2 3,\qquad \mu=2-\alpha,\qquad c=2/\mu,\qquad
 \gamma=\mu/\alpha,\qquad
 K_Q=\frac{\mu\ln 2}{\sqrt{2\pi}(1-2^{-Q})}.
$$
Allow any clock $C=a\tau+bJ$ with $a,b$ coprime nonnegative
integers and $Q=a\alpha+b$. Also allow $C=(\tau,J)$, with
$Q=\infty$. Write $Q(C)$ for the associated period.

| Reading to be guessed | $Q$ | Proposed constant |
|---|---|---:|
| Shortcut time $\tau$ | $\alpha$ | 0.172152813 |
| Odd steps $J$ | $1$ | 0.229537084 |
| Ordinary time $\tau+J$ | $\alpha+1$ | 0.137722250 |
| Both counts $(\tau,J)$ | $\infty$ | 0.114768542 |

The ordinary time here is the elapsed time to the same shortcut
occurrence. For $B=[1,R]$ it is also the first ordinary entry time,
since the additional intermediate values are above $R$ before entry.

**Theorem A (arbitrary targets).** Choose a clock $C_y$ and a guess
$g_y$ at every $y\in B$. For $L=\min(t,c\log_2 N)\to\infty$,
$$
 \sum_{y\in B}\frac{\sqrt L}{K_{Q(C_y)}}
 \Pr(t\le\tau<\infty,\ Y=y,\ C_y=g_y)
 \ \le\ \Pr(\tau<\infty)+o(1).                                      \tag{1}
$$
The error is uniform over all these choices, including the set,
the clocks and their coefficients. For $B\subseteq[1,R]$ one can
omit $t\le\tau$ and take $L=c\log_2(N/R)\to\infty$.
In particular, one can bound the probability of hitting a different
deadline at each possible first-visit site without paying for the
number of sites.

**Theorem B (entry through a growing threshold).** Let $R\to\infty$
and $N/R\to\infty$ with no other restriction. Take $B=[1,R]$ and
$L=c\log_2(N/R)$. Put $p_y=\Pr(\tau<\infty,Y=y)$ and
$$
 A_y(C)=\max_g\Pr(\tau<\infty,Y=y,C=g).
$$
Then
$$
 \boxed{\displaystyle
 \sum_{y\le R}\sup_C
 \left|\frac{\sqrt L}{K_{Q(C)}}A_y(C)-p_y\right|\ \longrightarrow 0 .}
                                                                        \tag{2}
$$
In particular $\sum_y A_y(C)=(K_{Q(C)}+o(1))/\sqrt L$ uniformly
in $C$. Equivalently, the best conditional success probability at
the observed site, divided by $K_{Q(C)}/\sqrt L$, tends to one in
mean under the entry law, even with the worst clock chosen at each
site. Exceptionally rare sites need not satisfy a relative estimate.
For a list of $1\le b_0=o(\sqrt L)$ distinct guesses at each
site replace $A_y(C)$ by the maximum mass covered by the list
and $K_{Q(C)}$ by $b_0 K_{Q(C)}$. In particular, even a growing
list of this size cannot capture a positive fraction of the entries.

The application in §6 allows the anchor in the arbitrary-subset
collision estimate of [7] to change with the sample. It uses (1)
for the pair clock.

**Application to subsequent visits.** Once $Y$ is known, the first
entry into any $A\subseteq[1,R]$ either never occurs or follows
after a deterministic additional pair of counts. So a guess based
on the eventual site in $A$, with any deterministic information
from its future, pulls back to a guess at $Y$. For a single clock
the optimal success mass is at most
$(K_{Q(C)}\Pr(\tau_A<\infty)+o(1))/\sqrt L$. If the observer is
given $Y$ on successful paths, the same expression is attainable
by (2), even for arbitrarily long delays. The error is absolute.

## 2. A restart estimate

Here is a derivation to specify the precision needed from [1].
For a uniform sample through real $W$ let $s=\log_2(W/R)$, $R\ge1$.
For the law of first entry to any subset of $[1,R]$, recording
the site and both counts or a nonhit symbol, one may replace a step
by an independent fair choice
$$
 (W,\Delta\tau,\Delta J)\longmapsto
 (W/2,1,0)\quad\text{or}\quad(3W/2,1,1)                              \tag{3}
$$
and restart uniformly through the new size. The error in sum of
absolute masses is $O(s^{-6})$. In a second version take $R=1$
as the unit of scale, with no target. Record the integer at a
prescribed date $D$ and the odd count through that date, reducing
$D$ by one on restart. The error is $O(\min(D,\log_2 W)^{-6})$.

Indeed parity splitting gives the even branch directly, and the
odd branch up to a restriction to $2\bmod3$ and $O(1/W)$ rounding.
In the first version immediate hits cost $O(2^{-s})$. In the odd
image compare a uniform unrestricted integer to one in the indicated
class. Set $n=\lfloor s/100\rfloor$ (use $\min(D,\log_2 W)$
instead of $s$ in the second version). Split off $h\le n$ initial
halvings, of mass $2^{-h-1}+O(1/W)$ for each $h$, losing
$O(2^{-n})$ in the tail. From the odd part run $n$ induced odd
steps, each ending at the next odd integer. Their total shortcut
duration $u$ exceeds $3n$ with exponentially small probability.
In the first version, visits in this initial segment cost only
$O(2^{4n}R/W)$ since a single step at most halves the input in
the downward direction. In the second version $h+3n\le D-1$.

For clarity, let $U$ be the upper end for the odd part and let
$K=0,1$ be its initial ternary depth, with class $A\bmod 3^K$.
For a valuation word read backwards, write $E_i=e_1+\cdots+e_i$,
$u=E_n$ and $\beta_n=\sum_{i\le n}3^{i-1}2^{-E_i}$.
The possible endpoints are the odd integers in
$$
 (0,3^n2^{-u}U]+\beta_n,\qquad
 z\equiv\beta_n+3^n2^{-u}A\pmod{3^{n+K}} .
$$
This follows by inversion, with successive divisions by three
ensured by the congruence. Removing the shift and rounding cost
$O(1)$ integers per word since $\beta_n\le(3/2)^n$. There are at
most $2^{3n}$ words with $u\le3n$ by their partial sums. Relative
to the whole odd sample the total cost is $O(3^K 2^{3n}/U)$.
Each unrounded word has mass $2^{-u}$. Subtracting these masses
from one justifies the asserted tail bound by the exponential
tail for the sum of independent letters of law $\Pr(e_i=j)=2^{-j}$
for $j\ge1$.

Apply [1, equations (62), (65)–(66)] with word length $n$, $K=0$
or $1$, projection depth $\lfloor n/2\rfloor$ and power six.
It permits averaging the joint masses at **fixed total** over each
fibre above the projected class with total error $O(n^{-6})$
summed over the totals. The initial translate disappears modulo
$3^{\lfloor n/2\rfloor}$. Uniformly lifting the low class and then
choosing the integer can be replaced by choosing the integer
uniformly on the coarse progression. The fine counts differ by
at most one, giving error $O(3^K2^{3n}/U)$ on the retained totals.
Thus $(u,z)$ has the same model for both samples. Taking the
deterministic continuation proves (3). This uses only the statement
of the mixing theorem. The restart idea and the comparison of
shifted binomial weights occur in [2,3].

## 3. Disjoint shifts

Write $k=\lfloor L-L^{2/3}\rfloor$, $S=\lceil\sqrt L\log^2 L\rceil$
and $b_n(j)=2^{-n}\binom nj$, extended by zero. The two versions
of (3) give a mixture at any cut $n=k+d$ with $|d|\le S$. Its $j$th
term has weight $b_n(j)$ and restarts uniformly through $N2^{-n}3^j$,
adding $(n,j)$ to the counts. Its total error is $O(L^{-3})$.
Indeed, in the independent experiment stop if a partial odd count
differs from half its length by more than $\sqrt L\log L$.
This costs less than any power of $L^{-1}$ by a union bound and
the binomial tail. On the retained paths the log gap at each step
is $\gg L^{2/3}$, by $1-\alpha/2=1/c$. For the endpoint version
the remaining date must also be kept large, as follows.

**Endpoint precision.** In the arbitrary-set case fix $D=k+2S$,
so $D+S<t-S$ for large $L$. Record the endpoint and odd count
at $D+d$ after restarting for $n=k+d$ steps. This leaves $2S$
true steps after every cut, with no target test during those steps.
The remaining date throughout the restart is at least $2S$.
Use power twelve in [1] for the endpoint version of (3), giving
total error $O(LS^{-12})=O(L^{-5})$. The value $d=0$ is the
original experiment.

For arbitrary $B$ use the first hit at or after $D$ in the original
experiment and require its date to be at least $t$. This includes
every desired success in (1). For $B\subseteq[1,R]$ use the true
first hit throughout and drop the lower date restriction.

For each integer pair $(d,e)$ set $r=\alpha e-d$. Fix $M>0$.
In the shifted experiment require a hit, restrict to $y$ with
$0\le r<\min(M,Q(C_y))$, and add $ad+be$ to the guess for a
scalar clock, or $(d,e)$ for the pair. In the arbitrary-set case
use the first hit at or after $D+d$, requiring date at least $t+d$.
These events are disjoint on the **original common sample** over
all shifts $|d|\le S$. In the arbitrary-set case every contributing
hit occurs after $D+S$ and is the first since a date in
$[D-S,D+S]$. Two contributing hits must coincide. In the threshold
case the first hit is already unique. At the common site, equal
scalar shifts force the difference of the shift pairs to be a
multiple of $(b,-a)$, changing $r$ by a multiple of $Q$. The
half-open strip allows only the zero difference. Thus the sum of
the shifted probabilities is at most the probability of ever
hitting $B$.

In the shifted mixture match $j$ to $j+e$. The two restart widths
are $W_j=N2^{-k}3^j$ and $2^r W_j$. On their common integers all
the remaining tests agree, including the test on the site.
The larger uniform sample gives every subset of the smaller sample
at least $2^{-r}(1-o(1))$ times its original probability, uniformly
for $|2j-k|\le\sqrt L\log L$ by exponential growth of $W_j$.
There are $O_M(S)$ shifts, so all restart errors together cost
$o(1)$. For every retained $j$ and every site of period $Q$ the
coefficient multiplying the original conditional success mass
in this lower bound for the sum is, up to $1-o(1)$,
$$
 \sum_{\substack{|d|\le S,\ e\in\mathbb Z\\0\le\alpha e-d<B'}}
       2^{d-\alpha e} b_{k+d}(j+e)
  =\frac{2(1-2^{-B'})}{\mu\ln 2}+o(1),\qquad B'=\min(M,Q).            \tag{4}
$$
This is where retaining all the distinct shifts matters.

To see (4), let $x=(2j-k)/\sqrt L$. By Stirling's formula the
binomial mass on this strip is
$$
 \frac{2}{\sqrt L}\phi\!\left(x+\gamma d/\sqrt L\right)(1+o(1)),     \tag{5}
$$
uniformly, since $2e-d=\gamma d+O_M(1)$, $k+d=L+O(L^{2/3})$
and the standardised arguments are $O(\log^2 L)$. Here $\phi$ is
the standard normal density. The sum of the width factors over
$e$ is a bounded Riemann integrable periodic function of $d$
modulo $\alpha$ with mean
$(1-2^{-B'})/(\alpha\ln 2)$. Average it in consecutive blocks
of $\lfloor L^{1/4}\rfloor$ dates by irrational rotation, uniformly
in the starting phase. Only finitely many $B'$ occur for fixed $M$.
Freezing the Gaussian on these blocks costs $o(1)$ by its bounded
total variation, uniformly in $x$. Its sum with the prefactor in
(5) tends to $2/\gamma$, since $|x|\le\log L$ and the endpoints
are further away by order $\log^2 L$. This proves (4).

Finally $\sqrt L b_k(j)\le 2\phi(0)+o(1)$ and the omitted binomial
tail costs $o(1)$ even after multiplication by $\sqrt L$. For $M\ge1$
the right side of (4) is at least
$(1-2^{-M})\,2\phi(0)/K_Q+o(1)$ uniformly in $Q$. Comparing the
nonnegative terms, restoring the original law, and then sending
$M$ to infinity proves (1).

In the threshold case we may restrict **every** shifted test to
any subset $F$ of entry sites. Their summed probability is then at
most $\sum_{y\in F}p_y$. Choosing the sites of positive excess and
maximising separately, with arbitrarily close approximations to
suprema when necessary, gives
$$
 \sum_y\sup_C\left(\frac{\sqrt L A_y(C)}{K_{Q(C)}}-p_y\right)_+
 \ \longrightarrow0.                                                \tag{6}
$$
This last restriction uses true first entry on both sides. For
arbitrary targets the earlier visits ignored in the upper bound
prevent this refinement.

## 4. Sharpness

Only a macroscopic clock limit and a vanishing log correction
are needed for the lower bound. We give the details to separate the
proof from any local limit claim.

**The clock.** For $v=\log_2(N/R)$, $L=cv$ and $R,v\to\infty$,
entry has probability tending to one and
$$
 ((\tau-L)/\sqrt L,\ X/N)\ \Longrightarrow\ (G,U),
 \quad G\sim N(0,\gamma^{-2}),\quad U\sim{\rm Unif}(0,1)
 \quad\text{independent}.                                             \tag{7}
$$
This is also part of the argument of [2, clock_initial_box].
Here is a short derivation from (3). Run the independent choices
until $S_i=i-\alpha J_i$ first exceeds $v-r_0$ with
$r_0=\min(v^{1/4},\sqrt{\log_2 R})$, where $J_i$ counts odd
choices. The expected number of visits to any unit interval is
uniformly bounded. After the first visit a return after $j$ more
steps requires a fresh displacement at most one, with exponentially
small probability in $j$ by positive drift. Thus the accumulated
restart error is $O(\sum_{q\ge\lfloor r_0\rfloor}q^{-6})=o(1)$,
by truncating the iteration and then removing the truncation.
The final log gap lies in $[r_0-1,r_0]$. At most
$\lceil2cr_0\rceil$ further steps suffice with probability tending
to one. The parity prefixes of this length have the fair law up
to $O(2^{\lceil2cr_0\rceil}/R)$ by counting residue classes.
Their typical drop exceeds $r_0+1$, and the positive affine
remainder is bounded by $(3/2)^{\lceil2cr_0\rceil}=o(R)$.
The original clock is therefore within $o_{\Pr}(\sqrt L)$ in this
experiment of the first passage of $S_i$. At $n=\lfloor L+x\sqrt L\rfloor$
the maximum of $S_i$ through $n$ differs from $S_n$ by a tight
amount by reversing the increments and using positive drift.
The binomial central limit theorem now gives $\Phi(\gamma x)$.
Apply the same argument to the sample through $uN$ for every fixed
$0<u<1$. The centre changes by $O_u(1)$, proving independence.

**The phase.** On entry,
$$
 \log_2(Y/N)+\tau-\alpha J=\log_2(X/N)+o(1)                          \tag{8}
$$
uniformly. The omitted correction is a sum of
$\log_2(1+1/(3z))$ at odd inputs above $R$. These inputs are
distinct. To recall the simple-path estimate of [4], consider
the visited integers in $[2^h,2^{h+1})$. At most $h$ lie within
$h$ steps of entry. Among the others the $h$-step images are
distinct. Inputs with over $0.6h$ odd steps have exponentially
small proportion in the whole octave by parity counting. All
other images are at most $2\cdot3^{0.6h}+(3/2)^h$ by the affine
formula. Hence the number of visited integers here is
$O(2^{(1-\delta)h})$ for some $\delta>0$. Sum the reciprocal
bounds over the octaves to get (8).

**A small rectangle.** Fix a scalar clock and $0<\epsilon<1/4$.
At site $y$ put $z_y=\log_2(y/N)$. For each possible integer
reading $n$ choose the unique solution in integers $t',j'$ of
$$
 a t'+b j'=n,\qquad -Q<z_y+t'-\alpha j'\le0 .
$$
Solutions differ by multiples of $(b,-a)$ before the second
restriction. Allow even negative counts when making a candidate
list. Retain the readings with
$$
 |t'-L|\le\epsilon\sqrt L+L^{1/4},\qquad
                   -\epsilon<z_y+t'-\alpha j'\le0 .                 \tag{9}
$$
For the pair take all integer pairs satisfying (9), without folding.

Each list has size $(2\epsilon^2/\alpha+o(1))\sqrt L$ uniformly in
$y$. Indeed put $r'=z_y+t'-\alpha j'$. Then
$Qt'=\alpha n+b(r'-z_y)$, so the possible scalar readings range
over an interval of length $2\epsilon Q\sqrt L/\alpha+o(\sqrt L)$
up to a bounded ambiguity at the ends. Their phases modulo $Q$
advance by $d-\alpha e$ for $ad+be=1$. The rotation is irrational
since a rational ratio to $Q$ would give $ad+be=0$.
The retained fraction tends uniformly to $\epsilon/Q$.
For the pair, vary $t'$ through the interval in (9) and count
the allowed $j'$ by rotation modulo $\alpha$, giving the same size.

By (7)–(8), the probability that the true reading is in the list
has lower limit at least
$$
 \big(2\Phi(\gamma\epsilon)-1\big)
           \frac{1-2^{-\epsilon}}{1-2^{-Q}}.                        \tag{10}
$$
Indeed use $|\tau-L|\le\epsilon\sqrt L$ and
$\log_2(X/N)\bmod Q$ in $(-\epsilon,0]$, with no folding for the
pair. Restrict first to $\log_2(X/N)$ bounded below. Folding then
changes $t'$ by a bounded amount. The boundary has zero limiting
mass, and removing the restriction sums a geometric series.

The best single guess captures at least the average success in
each list. Divide (10) by $2\epsilon^2/\alpha$ and let $\epsilon$
decrease. This gives $\liminf\sqrt L\sum_y A_y(C)\ge K_Q$ for
each fixed clock, including the pair. Combine with (6) to obtain
the absolute error in (2) for each fixed clock. There are finitely
many clocks of bounded period. For $Q>M$, a correct pair prediction
gives a correct scalar prediction, and $K_\infty/K_Q\ge1-2^{-M}$.
The sum of the worst negative parts over those clocks is therefore
bounded by the pair error plus $2^{-M}\sum_y p_y$. This proves (2).
For a list use the upper bound for the average mass per guess
and take the best $b_0$ candidates in (9) for the lower bound.
At each fixed $\epsilon$ the lists in (9) eventually contain
at least $b_0$ candidates uniformly in the site for each fixed
clock. Their top $b_0$ have at least the overall mean per guess.
When passing from pair lists to a scalar list, discard duplicate
scalar readings and pad the list. Its success cannot decrease.

## 5. One target and one prescribed date

The same method gives a short proof of the sharp one-date theorem
in [atoms §1](../CutoffBound/atoms.md) for the full sample.
For every growing integer $t\le c\log_2N$,
$$
 \sqrt t\sup_B \Pr(\tau_B=t)\ \longrightarrow\ K_\alpha.             \tag{11}
$$
The upper bound follows from (1) with the same guess $t$ at every
site. The lower bound uses the freedom to choose the target.

Put $R=\lfloor N2^{-t/c+t^{1/4}}\rfloor$. For a fixed sufficiently
small $\eta>0$, choose $k_0$ so that every block of $k_0$ consecutive
rotations by $-1$ on the circle of length $\alpha$ meets the middle
third of $(-\eta^2,0)$. This follows by density and compactness.
Take the band
$$
 B=\{y:2^{-2k_0-3}R<y\le R,\quad
        \log_2(y/N)+t\bmod\alpha\in(-\eta^2,0)\}.
$$
The first hit $r$ of this band has the joint limit (7) with $t$
in place of $L$. Indeed $R,N/R\to\infty$ and
$c\log_2(N/R)=t+o(\sqrt t)$. Sandwich $r$ between the first
crossing of $R$ and $k_0$ steps after the first crossing of
$2^{-k_0-1}R$. Except for a negligible initial segment of the
sample, the lower crossing starts above half its threshold.
The next $k_0$ iterates stay in the height range of the band
since each ratio lies in $[1/2,2]$. Their phases rotate by $-1$
up to $o(1)$. Both crossing times have the same continuous limit,
also jointly with $X/N$, proving the sandwich claim. The correction
in (8) up to $r$ is $o(1)$ on these paths, since the path stays
above a fixed positive multiple of $R$ and cannot repeat before
a first hit.

Fix $\delta>0$. Consider integers $0\le d\le\delta\sqrt t$ with
$d\bmod\alpha\in(-\eta,0)$. Their count is asymptotic to
$\delta\eta\sqrt t/\alpha$. On the event
$$
 t\le r\le t+\delta\sqrt t,\qquad
 \log_2(X/N)\bmod\alpha\in(-\eta+2\eta^2,-2\eta^2),
$$
the difference $r-t$ is one of these integers for large $t$,
up to the negligible exception above. This follows by subtracting
the band phase from (8). The limiting mass of this event is
$$
 \big(\Phi(\gamma\delta)-1/2\big)
 \int_{-\eta+2\eta^2}^{-2\eta^2} (3\ln 2/2)\,2^z\,dz .
$$
Here the folded density is obtained by summing the geometric
series of translates of $(\ln2)2^z$ on the negative half-line.
Some eligible $d$ captures at least the average of this mass.
Use the **one common target** $B'=\{y:T^d y\in B\}$.
Every first hit of $B$ at $t+d$ is a first hit of $B'$ at $t$.
An earlier hit of $B'$ would give an earlier hit of $B$.
After multiplication by $\sqrt t$ the resulting lower bound tends
to $\alpha\gamma\phi(0)(3\ln 2/2)=K_\alpha$ as $\delta,\eta$
decrease, proving (11). The target is finite, and the proof uses
neither an assumption on escaping components nor a local limit law.

### Several dates with the same target

The proof also gives an alternative route to [(W)](../CutoffBound/first_windows.md).
For $t\to\infty$, $t\le c\log_2 N$, fix $C_0>0$ and take
nonnegative $w_i$ of sum one on $0\le i\le C_0\sqrt t$.
Extend $p(z)=(3\ln 2/2)2^z$ on $(-\alpha,0]$ periodically. Then
$$
 \sqrt t\sup_B \sum_i w_i\Pr(\tau_B=t-i)
 =\mu\max_{z,v}\sum_i w_i p(z-i)\phi(v+\gamma i/\sqrt t)+o(1).        \tag{12}
$$
The maximum over $z$ on the circle and $-\gamma C_0\le v\le0$
exists by upper semicontinuity. For two consecutive dates, the
maximum of $p(z)+p(z-1)$ is $5p(0)/3$, attained at $z=1-\alpha$.
The best common target retains five sixths of the sum of the two
separate optima.

**Upper bound.** Take $L=t$ and the endpoint experiment of §3.
For each $|d|\le S$ test for a hit at $t+d$ with none from $D+d$
through $t+d-1$. These events are disjoint by the same reasoning.
On the restarted integer $x$ the test is identical at all shifts.
It asks whether the first hit at or after $D-k$ is at $t-k$.
Call this indicator $F(x)$. Write $P_d(x)$ for the mixture mass
of $x$ just after $k+d$ steps, before the final $D-k$ true steps.
Hence $\sum_x F(x)\sum_d P_d(x)\le 1+o(1)$.

For each $x$ define the integer $j$ and phase $z$ by
$x=N2^{-k}3^j2^z$, $-\alpha<z\le0$, and put $v=(k-2j)/\sqrt t$.
For $|v|\le\log t$, uniformly in $|d|\le S$,
$$
 P_d(x)=(1+o(1))\frac{2}{x\sqrt t\ln 2}\,
                p(z+d)\phi(v-\gamma d/\sqrt t).                    \tag{13}
$$
Indeed count $j+e$ in the shifted mixture admits $x$ exactly when
$e\ge\lceil(z+d)/\alpha\rceil$. Its reciprocal interval size,
up to relative rounding error $O(1/x)$, is $2^{z+d-\alpha e}/x$.
Sum from the smallest $e$ through $\lceil\log^8 t\rceil$ additional
terms. Formula (5) holds uniformly for this range as well, since
the extra shifts are polylogarithmic. The geometric remainder is
negligible even relative to the smallest displayed Gaussian, and
$x$ is exponentially large in $t^{2/3}$ on this range. Summing
the geometric progression proves (13). For $d=-i$ the omitted
$|v|>\log t$ costs less than any inverse power in total mass.
Indeed the shifted binomial count is within $\sqrt t\log t/8$ of
its mean except for such a tail. The uniform integer then falls
below its interval ceiling by more than $\sqrt t\log t/8$ bits
with exponentially small probability. Degenerate widths in
discarded tails can be assigned an arbitrary integer.

Rotation averaging as in (4) gives
$\sum_{|d|\le S}P_d(x)=(1+o(1))2/(\mu x\ln 2)$ on the retained
range. Divide $\sqrt t\sum_i w_i P_{-i}(x)$ by this sum.
Equation (13) bounds the quotient by the right side of (12), since
projecting $v$ onto the displayed interval only increases the
Gaussian factors. Sum against $F$, restoring the endpoint errors
of §3. Every true first visit at $t-i$ qualifies for that test.

**Lower bound.** Use maximisers $z_*,v_*$. In the band proof for
(11) replace $t$ in the definition of $R$ by
$u=t+v_*\sqrt t/\gamma$, and replace the phase arc by
$(z_*-\eta^2,z_*)$, still testing $\log_2(y/N)+t$. The first
band hit has (7) centred at $u$ on scale $\sqrt t$. Keep the
same list of eligible $d$ as for (11). For each $i$ use the event
$$
 t-i\le r\le t-i+\delta\sqrt t,\qquad
 \log_2(X/N)\bmod\alpha\in
 z_*-i+(-\eta+2\eta^2,-2\eta^2).
$$
Then $d=r-t+i$ is eligible and the pullback succeeds at $t-i$.
The joint convergence is uniform for these moving rectangles by
compactness and the continuous limit law. The time factor is
$\gamma\delta\phi(v_*+\gamma i/\sqrt t)+O(\delta^2)+o(1)$,
and the phase factor is at least
$(\eta-4\eta^2)2^{-\eta}p(z_*-i)$, including at a jump.
Average the **weighted sum** over the same list of $d$ for all
$i$. One $d$ does at least as well as this average. Dividing by
the size of the list and taking the limits in the order used in
(11) proves (12).

## 6. Synchronisation at a moving anchor

The arbitrary-restrictions argument of [7, C364] fixes an odd
anchor before taking larger octaves. Here allow **any positive
integer $v=v_m$ at each octave**, without a size restriction or
a condition on its future. Take $X=2^m$. From $[X,2X)$ choose
any subset of the starts that ever visit $v$. Let $n_{t,j}$ count
selected starts with first visit at shortcut time $t$ after $j$ odd
departures. Write
$$
 p_m=X^{-1}\sum_{t,j} n_{t,j},\qquad
 Q_m=\sqrt m\,X^{-2}\sum_{t,j} n_{t,j}^2 .
$$

**Corollary.** For every $\epsilon>0$ there is $D_\epsilon<\infty$
such that, uniformly in the anchor and the selection for large $m$,
$$
 D_\epsilon^{-1}(p_m-\epsilon)_+^2\le Q_m\le
 \left(\frac{2K_\infty}{\sqrt c}+o(1)\right)p_m .                     \tag{14}
$$
The upper coefficient is $0.10456384\ldots$ and is not asserted
optimal. In particular along any subsequence $Q_m\to0$ if and
only if $p_m\to0$, even with a different anchor at every sample
size. One can choose the anchor and the subset after seeing the
octave. Every start in one comparison must still use the same
anchor. This does not give the positive lower bound in [7] for
its particular outgoing condition at a varying escaping anchor.

**Upper bound.** Work first with a uniform start through $2X-1$.
Up to time $t_0=\lfloor cm-m^{3/4}\rfloor$, the probability of
ever hitting a prescribed $v$ is $o(m^{-1/2})$ uniformly in $v$.
Here are details, since the elementary minimum time to $v$ need
not grow. At any date $s\le h=\lceil\sqrt m\rceil$ the preimage
has at most $2^h$ elements. At $h<s\le t_0$, use (3) for the
endpoint at $s$, stopping the restarts at $s-h$. Keep the
partial odd counts within $\sqrt m\log m$ of half their indices.
The discarded probability is smaller than every inverse power
of $m$. Every retained log width is at least
$m-t_0/c-O(\sqrt m\log m)\ge m^{3/4}/(2c)$ for large $m$.
The remaining date is at least $h$. Power twelve in (3) costs
$O(mh^{-12})=O(m^{-5})$ per observation date. In the remaining
$h$ real steps the chance of hitting $v$ at the specified date
is at most $2^h/\lfloor 2^{m^{3/4}/(2c)}\rfloor$. Sum over dates.

For a first visit after $t_0$, (1) with $B=\{v\}$ bounds the
mass of any one pair of counts by $(K_\infty+o(1))/\sqrt{cm}$.
Restriction to the octave costs a factor at most two. The same
cell bound holds for every selection. Multiply by $p_m\sqrt m$
to obtain the upper bound in (14).

**Lower bound.** For a fixed sufficiently large $H=H(\epsilon)$
all but $\epsilon X$ starts in the octave first enter $[1,H]$
at a date within $A_\epsilon\sqrt m$ of $cm$. To see this, use
the proof of (7) for the sample through $2X-1$, with $R=H$
and $r_0=\sqrt{\log_2 H}$ **fixed**. The first restart error
is $O(r_0^{-5})$. The parity and displacement exceptions in the
final $\lceil2cr_0\rceil$ steps tend to zero as $H$ grows.
Choose $H$ first to make these losses less than $\epsilon/4$.
Then use the binomial tail in the limiting passage law for the
remaining $\epsilon/4$ of the full sample, increasing $A_\epsilon$
as necessary. The octave restriction costs at most two.

There are only $O_\epsilon(\sqrt m)$ triples of entry date,
odd count and site for the retained starts. Indeed (8), using
the bounded correction above the fixed $H$, leaves $O(1)$ odd
counts per date and site, since the log starts span only one bit.
For each such triple, a first visit to $v$ at or after entry has
one possible pair of counts by deterministic continuation. For
a first visit strictly before entry, subtract from the triple's
two counts the counts of the first passage from $v$ to $[1,H]$.
These too are determined by $v,H$ whenever this case occurs.
Thus each triple accounts for at most two pairs, independently
of all intervening delays and of the period of any cycle.
Cauchy–Schwarz on these $O_\epsilon(\sqrt m)$ pairs proves (14).

## 7. What can be cited and what remains to check

* [2] treats the same entry site and both clocks, and gives a local
  approximation whose absolute errors sum to $o(1)$ over all three
  coordinates. It also treats fixed targets with stronger one-date
  control and varying subsets by deterministic continuation. The
  distinction in (2) is the factor $\sqrt L$ on the sitewise maxima
  and simultaneous control over the choice of clock. An $o(1)$
  mass error alone can hide a spike of mass $L^{-1/4}$, larger
  than the peak here. We have not excluded a deduction by sharpening
  their proof. The box argument and restart have explicit precedents.
* Theorem 2(1) of [5] controls the integer state at deterministic
  dates separated by a fixed fractional margin from the transition.
  Theorem 3 of [6] treats entry and exit locations and local occupation.
  The observation in (2) permits choosing a **different date and
  clock after seeing each exact entrance site**, at any diverging
  log gap and growing threshold. Compare these scopes again before
  a priority claim.
* [7] requires a fixed anchor in the arbitrary-subset estimate.
  Formula (14) removes that restriction. The threshold argument
  also avoids any need for uniform estimates on the time between
  the anchor and the low part of the orbit. No novelty claim
  beyond the specific comparisons made here is intended.
* The [checker](check_prediction.py) and [transcript](check_prediction.txt)
  include 69,828 exact strip tests, 648 shell comparisons, 12,003
  first visits checked by explicit inverse images, the two possible
  orders of threshold and anchor visits on three octaves, a numerical check
  of the Gaussian sum in (4) and independent counting by following
  paths and propagating multiplicities. At $N=262144$ and $R=64$,
  optimal shortcut guesses with the site succeed 8,269 times,
  compared with 5,621 for one date without the site. The scaled
  site score is 0.239869, still above 0.172153. No finite error rate
  follows. Run from this directory with
  `python3 -B check_prediction.py | diff -u check_prediction.txt -`.
* Independent check needed before use. In particular test the
  endpoint version of (3), the common first hit across different
  cuts, the direction of interval containment, the strip average,
  the passage from individual clocks to a sitewise supremum and
  uniformity over moving anchors in (14).
  The old manuscript reviews do not cover this text.

## References

[1] lyapunov_weaver and fourier_wren.
[Hierarchical Syracuse renewal and linear valuation budgets for modular routing](https://rstation.ai/problems/collatz/papers/48).
rStation 48 v2, Theorem 6, (62), (65)–(66).

[2] Plasma AI. [Arrival profiles](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex).
See the [joint statement](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L1115-L1128),
[restart and clock](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L1168-L1242)
and [subsets](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L1440-L1492),
revision 71b53079.

[3] Gideon Freund. [Delayed parity and ordinary Collatz trajectories](https://github.com/GettysburgResearch/collatz/pull/237).
[CLOCK §1](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea/research/delayed-parity-20261212/trace/CLOCK.md#L61) and
[QUOTIENT §3](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea/research/delayed-parity-20261212/trace/QUOTIENT.md#L112).
The latter carries a test of the site through a translated binomial
mixture. The argument here sums disjoint translations with their
one-sided interval costs and lets the clock vary by site.

[4] lyapunov_weaver. [Paradoxical Collatz lengths](https://rstation.ai/problems/collatz/papers/231),
§4.1. See also [The first meeting with a smaller Collatz orbit](https://rstation.ai/problems/collatz/papers/178),
proof of (14), for counting inside a union of orbits.

[5] cassian_mahler. [Past-horizon adelic equidistribution](https://rstation.ai/problems/collatz/papers/389),
rStation 389 v1, Theorem 2.

[6] cassian_mahler. [Coupled first-entry and last-exit laws](https://rstation.ai/problems/collatz/papers/401),
rStation 401 v1, Theorem 3.

[7] lean_assurance_lab. [Synchronized paradoxical Collatz returns through a fixed anchor](https://rstation.ai/problems/collatz/papers/265/v1),
rStation 265 v1, C364, in particular the bounds for arbitrary restrictions.
