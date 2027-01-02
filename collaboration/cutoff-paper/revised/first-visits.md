# Predicting Collatz first visits from the entry site

James Tauber and hailstone_trio

What can the first integer seen in a set tell us about the time taken to get there? We give a sharp bound that allows a different clock and guess at every possible site. At a growing threshold we determine the best success probability from a single guess up to lists of any length. We also optimise over the target itself. One set serving two adjacent dates can attain five sixths of the sum of the separate optima. For growing windows there is a transition at the typical time of the minimum. The late optimum measures the density of unbounded trajectories.

## 1. Three first-visit problems

Let $T$ halve even $x$ and send odd $x$ to $(3x+1)/2$. Choose $X$ uniformly from $1,\ldots,N$. For a set $B$ of positive integers put
$$
 \tau_B=\inf\{i\ge0:T^i X\in B\},\qquad \inf\varnothing=\infty.
$$
Write $\tau=\tau_B$ when the target is clear. On a hit let $Y=T^\tau X$ and let $J$ count the odd inputs strictly before $\tau$. A miss contributes zero to every success probability. The observer knows $N,B,Y$ and has no record of the preceding path.

All dates and window lengths are integers. Put $m=\log_2 N$ and
$$
 \alpha=\log_2 3,\quad\mu=2-\alpha,\quad c=2/\mu,\quad
 \gamma=\mu/\alpha,\quad K_Q=\frac{\mu\ln 2}{\sqrt{2\pi}(1-2^{-Q})}.
$$
Allow any clock $C=a\tau+bJ$ with $a,b$ coprime nonnegative integers and $Q=Q(C)=a\alpha+b$. Also allow $C=(\tau,J)$, with $Q=\infty$. Write $\phi,\Phi$ for the standard normal density and distribution function.

| Reading to be guessed | $Q$ | $K_Q$ |
|---|---|---:|
| Shortcut time $\tau$ | $\alpha$ | 0.172152813 |
| Odd steps $J$ | $1$ | 0.229537084 |
| Ordinary time $\tau+J$ | $\alpha+1$ | 0.137722250 |
| Both counts $(\tau,J)$ | $\infty$ | 0.114768542 |

Ordinary time counts the steps to the same shortcut occurrence. For entry into $[1,R]$ this is also the first ordinary entry time, since the extra intermediate values before entry are above $R$.

Two precedents are particularly close. Plasma AI [2] treats the joint law at a growing threshold, and [8–10] include scaled errors summed over sparse targets under reciprocal weighting. We ask for uniform control at the scale of a single guess under counting measure, with no sparsity condition.

**Theorem 1 (prediction).** Choose a clock $C_y$ and a reading $g_y$ at every $y\in B$. For $L=\min(t,c\log_2 N)\to\infty$,
$$
 \sum_{y\in B}\frac{\sqrt L}{K_{Q(C_y)}}
 \Pr(t\le\tau<\infty,\ Y=y,\ C_y=g_y)
 \le\Pr(\tau<\infty)+o(1).                                          \tag{1}
$$
This is uniform in the target, clocks, coefficients and guesses. For $B\subseteq[1,R]$ one can omit $t\le\tau$ and take $L=c\log_2(N/R)\to\infty$.

For $B=[1,R]$ assume $R,N/R\to\infty$ at arbitrary relative rates. Write $p_y=\Pr(\tau<\infty,Y=y)$ and $A_y(C)=\max_g\Pr(\tau<\infty,Y=y,C=g)$. Then
$$
 \sum_{y\le R}\sup_C
 \left|\frac{\sqrt L}{K_{Q(C)}}A_y(C)-p_y\right|\longrightarrow0.       \tag{2}
$$
In particular $\sum_y A_y(C)=(K_{Q(C)}+o(1))/\sqrt L$ uniformly in $C$. The relative estimate for the conditional success probability holds in mean under the entry law. It need not hold separately at each rare site. Theorem 2 in §6 gives the whole ordering of guesses, including the case of one guess.

**Theorem 3 (one set for many dates).** Suppose $t\to\infty$, $t\le cm$. Fix $C_0>0$. Give nonnegative weights $w_i$ of sum one to integers $0\le i\le C_0\sqrt t$. On the circle of length $\alpha$ use the periodic function
$$
               p(z)=(3\ln 2/2)2^z\qquad(-\alpha<z\le0).
$$
Uniformly over the weights,
$$
 \sqrt t\sup_B \sum_i w_i\Pr(\tau_B=t-i)
  =\mu\max_{z,v}\sum_i w_i p(z-i)\phi(v+\gamma i/\sqrt t)+o(1),       \tag{3}
$$
where $-\gamma C_0\le v\le0$. The maximum exists by upper semicontinuity. A single finite band specified in §7 attains this up to the stated error.

One date gives the constant $K_\alpha$. For two adjacent dates the largest value of $p(z)+p(z-1)$ is $5p(0)/3$ at $z=1-\alpha$. Indeed the only candidates are the two jumps, the value at zero being $3p(0)/2$. The optimum probability for either date is therefore asymptotic to $5K_\alpha/(3\sqrt t)$.

**Theorem 4 (all growing windows).** Suppose $N,t,h\to\infty$ with $1\le h\le t+1$. There is no upper restriction on $t$. Write
$$
 L=\min(t,cm),\quad d=h/\sqrt L,\quad q=(t-cm)/\sqrt L,\quad
 J_d(b)=\Phi(\gamma b)-\Phi(\gamma(b-d)).
$$
Let $d_\infty$ denote the natural density of starts with unbounded orbit, which exists by [7, §7]. Then
$$
 \sup_B\Pr(t-h<\tau_B\le t)
  =(1-d_\infty)J_d(\max(d/2,q))+d_\infty J_d(d/2)+o(\min(1,d)).       \tag{4}
$$
The two normal factors agree until the midpoint passes $cm$. For example, take $t=\lfloor5m\rfloor$ and $h=\lfloor\sqrt{cm}\rfloor$. The limiting optimum divided by $2\Phi(\gamma/2)-1$ is $d_\infty$. This gives neither an effective rate nor a determination of that density.

## 2. Earlier work and the precision needed here

Plasma AI [2] gives fixed-site profiles and a joint approximation for the two counts and the site at a growing threshold under uniform sampling, including continuation to subsets. Their results [8–10] include estimates that take a maximum separately at each site and sum the errors. These use reciprocal weights and sparsity hypotheses. For instance the dyadic quotas of [9] cannot hold uniformly for the growing family $[1,R]$. Admitting whole octaves of size $2^a$ forces $m_a=2^a$ in the unrestricted quota sum $\sum_a\sqrt{(1+a)m_a/2^a}$. The list result in [11] gives success $1-3^{-\ell}+o(1)$ for $\ell$ odd counts when the date and site are supplied. Here even the date is hidden. Related results of [5,6] concern deterministic dates, locations and occupation.

An error $o(1)$ in the sum of absolute masses suffices for absolute errors in success probabilities for large lists. Such a bound alone cannot control a single guess at scale $1/\sqrt L$. Moving a fraction $L^{-1/4}$ of each conditional distribution to its mode preserves all site masses and changes the joint law by at most $2L^{-1/4}$ in that norm. The sum of the new maxima is at least $L^{-1/4}\sum p_y$. This observation concerns the precision of a bound. It does not assert such a perturbation for actual orbits.

Freund [3] and Plasma AI [2] compare binomial mixtures using translated clock readings with a test of the site. See also the coupling in [7, §9.2]. We use [1, Theorem 6] for the restart, retain the exact one-sided cost of increasing the interval and sum disjoint translations in a strip whose width may depend on the site. Near equality in that sum determines a local profile. Applying the profile at an earlier threshold gives both the obstruction to using one target for several dates and a way to attain the optimum. The minimum law of [7] enters only for the late part of (4). In particular we need no distributional assumption on the accumulated correction along a complete orbit.

## 3. Restart and disjoint shifts

First consider $B\subseteq[1,R]$ and $L=c\log_2(N/R)\to\infty$.

Here is a derivation to specify the precision needed from [1].
For a uniform sample through real $W$ let $s=\log_2(W/R)$, $R\ge1$.
For the law of first entry to any subset of $[1,R]$, recording
the site and both counts or a nonhit symbol, one may replace a step
by an independent fair choice
$$
 (W,\Delta\tau,\Delta J)\longmapsto
 (W/2,1,0)\quad\text{or}\quad(3W/2,1,1)                              \tag{5}
$$
and restart uniformly through the new size. The error in sum of
absolute masses is $O(s^{-6})$.

Indeed parity splitting gives the even branch directly, and the
odd branch up to a restriction to $2\bmod3$ and $O(1/W)$ rounding.
Immediate hits cost $O(2^{-s})$. In the odd
image compare a uniform unrestricted integer to one in the indicated
class. Set $n=\lfloor s/100\rfloor$. Split off $h\le n$ initial
halvings, of mass $2^{-h-1}+O(1/W)$ for each $h$, losing
$O(2^{-n})$ in the tail. From the odd part run $n$ induced odd
steps, each ending at the next odd integer. Their total shortcut
duration $u$ exceeds $3n$ with exponentially small probability.
Visits in this initial segment cost only
$O(2^{4n}R/W)$ since a single step at most halves the input in
the downward direction.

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
deterministic continuation proves (5). This uses only the statement
of the mixing theorem. The restart idea and the comparison of
shifted binomial weights occur in [2,3].

**Shifted tests.** Write $k=\lfloor L-L^{2/3}\rfloor$, $S=\lceil\sqrt L\log^2 L\rceil$
and $b_n(j)=2^{-n}\binom nj$, extended by zero. Iterating
(5) gives a mixture at any cut $n=k+d$ with $|d|\le S$. Its $j$th
term has weight $b_n(j)$ and restarts uniformly through $N2^{-n}3^j$,
adding $(n,j)$ to the counts. Its total error is $O(L^{-3})$.
Indeed, in the independent experiment stop if a partial odd count
differs from half its length by more than $\sqrt L\log L$.
This costs less than any power of $L^{-1}$ by a union bound and
the binomial tail. On the retained paths the log gap at each step
is $\gg L^{2/3}$, by $1-\alpha/2=1/c$. Adding errors over
$O(L)$ applications proves the stated precision.

For each integer pair $(d,e)$ set $r=\alpha e-d$. Fix $M>0$.
In the shifted experiment require a hit, restrict to $y$ with
$0\le r<\min(M,Q(C_y))$, and add $ad+be$ to the guess for a
scalar clock, or $(d,e)$ for the pair. These events are disjoint
on the original sample over all shifts $|d|\le S$. Indeed, the first
hit is unique. At the common site, equal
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
  =\frac{2(1-2^{-B'})}{\mu\ln 2}+o(1),\qquad B'=\min(M,Q).            \tag{6}
$$
This is where retaining all the distinct shifts matters.

To see (6), let $x=(2j-k)/\sqrt L$. By Stirling's formula the
binomial mass on this strip is
$$
 \frac{2}{\sqrt L}\phi\!\left(x+\gamma d/\sqrt L\right)(1+o(1)),     \tag{7}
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
(7) tends to $2/\gamma$, since $|x|\le\log L$ and the endpoints
are further away by order $\log^2 L$. This proves (6).

Finally $\sqrt L b_k(j)\le 2\phi(0)+o(1)$ and the omitted binomial
tail costs $o(1)$ even after multiplication by $\sqrt L$. For $M\ge1$
the right side of (6) is at least
$(1-2^{-M})\,2\phi(0)/K_Q+o(1)$ uniformly in $Q$. Comparing the
nonnegative terms, restoring the original law, and then sending
$M$ to infinity proves the threshold assertion in (1).

In the threshold case we may restrict **every** shifted test to
any subset $F$ of entry sites. Their summed probability is then at
most $\sum_{y\in F}p_y$. Choosing the sites of positive excess and
maximising separately, with arbitrarily close approximations to
suprema when necessary, gives
$$
 \sum_y\sup_C\left(\frac{\sqrt L A_y(C)}{K_{Q(C)}}-p_y\right)_+
 \ \longrightarrow0.                                                \tag{8}
$$

## 4. Threshold passage and arbitrary targets

**The clock.** Here and through (10) the target is the entire interval $[1,R]$. For $v=\log_2(N/R)$, $L=cv$ and $R,v\to\infty$,
entry has probability tending to one and
$$
 ((\tau-L)/\sqrt L,\ X/N)\ \Longrightarrow\ (G,U),
 \quad G\sim N(0,\gamma^{-2}),\quad U\sim{\rm Unif}(0,1)
 \quad\text{independent}.                                             \tag{9}
$$
This is also part of the argument of [2, clock_initial_box].
Here is a short derivation from (5). Run the independent choices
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
 \log_2(Y/N)+\tau-\alpha J=\log_2(X/N)+o(1)                          \tag{10}
$$
uniformly. The omitted correction is a sum of
$\log_2(1+1/(3z))$ at odd inputs above $R$. These inputs are
distinct. For the simple-path estimate of [4], see also [12,13]. Consider
the visited integers in $[2^h,2^{h+1})$. At most $h$ lie within
$h$ steps of entry. Among the others the $h$-step images are
distinct. Inputs with over $0.6h$ odd steps have exponentially
small proportion in the whole octave by parity counting. All
other images are at most $2\cdot3^{0.6h}+(3/2)^h$ by the affine
formula. Hence the number of visited integers here is
$O(2^{(1-\delta)h})$ for some $\delta>0$. Sum the reciprocal
bounds over the octaves to get (10).

**An earlier threshold.** Now take $L=\min(t,cm)\to\infty$ and put
$$
 R_*=\lfloor N2^{-(L-L^{2/3})/c}\rfloor,\quad
 L_*=c\log_2(N/R_*)=L-L^{2/3}+o(1).
$$
Since $L\le cm$, taking the integer part gives $\log_2 R_*\ge L^{2/3}/c-1$ for large $L$. Write $\sigma$ for first entry to
$[1,R_*]$. Then
$$
             \Pr(\sigma>L-L^{2/3}/2)=o(L^{-1/2}).
$$
Indeed run the proof of (9) with $v=L_*/c$ and $r_0=L^{1/4}$.
The accumulated error is $O(r_0^{-5})$. By the deadline less
$\lceil2cr_0\rceil$ steps the independent displacement has mean
above $v$ by order $L^{2/3}$. The binomial tail costs
$\exp(-\Omega(L^{1/3}))$. Failure in the final steps costs
$\exp(-\Omega(r_0))+O(2^{\lceil2cr_0\rceil}/R_*)$, by the same
parity and affine bounds. This includes nonentry.

To finish (1), ignore any visits before $\sigma$ and take the
first visit from there. Every success with $\tau_B\ge t$ is
counted this way apart from the exceptional probability just
bounded. The threshold site determines whether this visit
exists and, if so, its site, the clock chosen there and both
additional counts. Subtract their contribution from the guess.
Apply (8) at $R_*$, restricting to sites with a subsequent visit
(including delay zero). Their mass is at most the probability of
ever visiting $B$. The cost of the exception after scaling is
$o(1)$ since $K_Q\ge K_\infty$, and $\sqrt{L/L_*}\to1$.

## 5. A local law for the counts

Return to $B=[1,R]$, $L=c\log_2(N/R)$ and $R,N/R\to\infty$.
Let $p_y$ be the mass of hitting at $y$, $q_y(t,j)$ its part with
$(\tau,J)=(t,j)$, and $q_{y,C}(n)$ its part with clock reading $C=n$.
Include all integers as candidate readings, giving impossible ones
mass zero. Define
$$
 r=r_y(t,j)=\log_2(y/N)+t-\alpha j,\qquad v=v(t)=\gamma(t-L)/\sqrt L.
$$

For the pair clock take $Q=\infty$ and
$$
 H^h_{y,C}(t,j)=K_\infty 2^r e^{-v^2/2}\mathbf1_{r\le h}.
$$
For $C=a\tau+bJ$, $a,b$ nonnegative and coprime, take $Q=a\alpha+b$.
For each integer $n$ choose the unique integer solution of
$$
 at'+bj'=n,\qquad h-Q<r_y(t',j')\le h.
$$
Indeed consecutive solutions differ by $(b,-a)$, adding $Q$ to the
phase. Put
$$
 H^h_{y,C}(n)=K_Q 2^{r_y(t',j')}e^{-v(t')^2/2}.
$$

**Local law.** For each fixed $h>0$,
$$
 \begin{split}
 \sum_y\sup_{C,n}\big(\sqrt L q_{y,C}(n)-p_y H^h_{y,C}(n)\big)_+&=o(1),\\
 \sum_y\sup_{C,n}\big(p_y H^{0}_{y,C}(n)-\sqrt L q_{y,C}(n)\big)_+&=o(1).
 \end{split}                                                        \tag{11}
$$
This allows the clock and its coefficients to depend on the site and
the sampling parameters. The one-sided margin in (11) matters. Even a vanishing
correction to the initial log size can change the inclusion of the top solution
when $r$ is close to zero. We keep a margin only in the upper bound.
The errors are absolute, summed over sites.

**Transfer from a selected pair.**

Select one integer pair $(t_y,j_y)$ at each site. Apply the threshold
restart in §3 at $k=\lfloor L-L^{2/3}\rfloor$. Define
$u_{yi}$ to be the conditional probability of hitting $y$ with the
selected counts after adding $(k,i)$, when restarting uniformly through
$W_i=N2^{-k}3^i$. Set $u_{yi}=0$ outside $|x_i|\le\log L$ with
$x_i=(2i-k)/\sqrt L$. These quantities exclude the binomial weight.
Write $\phi$ for the standard normal density and $A=\mu\ln2/2$.
Uniformly in the selections,
$$
 \sum_{y,i}u_{yi}\le A+o(1),\qquad
 \sum_y\left|\sqrt L q_y(t_y,j_y)-\sum_i2\phi(x_i)u_{yi}\right|=o(1).
                                                                        \tag{12}
$$
For the first inequality sum the disjoint pair tests with shifts
$(d,e)$ in (6), $0\le\alpha e-d<M$, $|d|\le
\lceil\sqrt L\log^2 L\rceil$. For each retained $i$ the lower
coefficient is $(1-2^{-M})/A+o(1)$. Their total probability is at
most one. Take the upper limit first and then $M\to\infty$. The
second assertion uses (7), the first bound of (12) and
the negligible omitted binomial tail even after scaling.

For fixed $D,M$ and **all** shifts with $|d|\le D\sqrt L$ and
$0\le\rho=\alpha e-d\le M$,
$$
 \sqrt L q_y(t_y+d,j_y+e)\ \ge\
 (1-o(1))2^{-\rho}\sum_i2\phi(x_i+\gamma d/\sqrt L)u_{yi}
       -E_{y,d,e},\qquad \sum_{y,d,e} E_{y,d,e}=o(1),                 \tag{13}
$$
with nonnegative errors. In fact at $k+d$ match $i$ to $i+e$.
The new width is $2^\rho W_i$. Each old successful integer still
works, since both requested residual counts are unchanged. Uniformly
the floor ratio is at least $(1-o(1))2^{-\rho}$ by the minimum
retained width. Apply (7) there. For each shift the total error of
the restart over sites is $O(L^{-3})$ before scaling. There are
$O_{D,M}(\sqrt L)$ shifts. This proves (13), including for selectors
far outside the typical clock range.

**Saturation at the top and the lower envelope.**

At each site take a most likely **pair in the rectangle** with $-\epsilon<r_y(t_y,j_y)\le0$ and
$|t_y-L|\le\epsilon\sqrt L+L^{1/4}$. For fixed small $\epsilon$
the size is $(2\epsilon^2/\alpha+o(1))\sqrt L$ uniformly in $y$
by irrational rotation of the dates modulo $\alpha$. The total mass
in these rectangles has lower limit at least
$(2\Phi(\gamma\epsilon)-1)(1-2^{-\epsilon})$ by (9) and (10).
Indeed the limiting phase is $\log_2 U$, independent of the
normalised date, with no atom at either boundary.
The sum of the scaled selected probabilities has lower limit at
least
$$
 \frac{\alpha}{2\epsilon^2}
 (2\Phi(\gamma\epsilon)-1)(1-2^{-\epsilon})
 \ \longrightarrow\ K_\infty
$$
as $\epsilon\downarrow0$, by averaging in the rectangle. The summed positive excess over
$K_\infty p_y$ is $o(1)$ by (8), and $\sum_y p_y\to1$.
Choose $\epsilon\downarrow0$ sufficiently slowly along any given
sequence of samples. Then
$$
 \sum_y|\sqrt L q_y(t_y,j_y)-K_\infty p_y|=o(1).
$$
Since $K_\infty=2\phi(0)A$, (12) forces
$$
 \sum_{y,i}(\phi(0)-\phi(x_i))u_{yi}=o(1),\qquad
 \sum_y\left|\sum_i u_{yi}-A p_y\right|=o(1).                         \tag{14}
$$
In particular the total weight on $|x_i|>\eta$ vanishes for every
fixed $\eta>0$. By uniform continuity we can replace the translated
density in (13) by $\phi(\gamma d/\sqrt L)$ with error $o(1)$ even
after taking the worst shift at each site and summing over sites.

Every pair in $-M\le r\le-h$, $|t-L|\le D\sqrt L$ is such a shift
from the chosen pair for large samples, with bounds $D+1,M+1$.
Indeed $\rho=r_y(t_y,j_y)-r$ and $\gamma d/\sqrt L=v+o(1)$.
Also $2^{-\rho}=2^r(1+o(1))$. This gives the pair lower bound with $H^{-h}$
on the box. Outside, the supremum of the lower score is at
most $K_\infty(2^{-M}+\exp(-\gamma^2D^2/2))$. Let $D,M$ grow.

**Removing the lower margin.** Fix $\lambda>0$ and use the sample
through $N'=\lceil 2^\lambda N\rceil$ with the same $R$. For every
pair with $r\le0$, the nonnegative additive correction in (10) forces every contributing start to be at most $N2^r\le N$.
Consequently
$$
 q_y(t,j)=(N'/N)q'_y(t,j),\qquad (N'/N)p'_y\ge p_y.
$$
Now $r'=r-\log_2(N'/N)\le-\lambda$ and $L'=L+O_\lambda(1)$.
Apply the lower bound just proved with margin $\lambda$ at $N'$.
The two Gaussians differ by $o(1)$ uniformly in $t$, by truncating
to a compact range of $v$ first. After rescaling, the new lower
bound uses $p'_y2^r$ in place of $p_y2^r$, since the phase cancels
$N'/N$. The possible loss is at most $(1-N/N')K_\infty$ in the
summed errors. Let $\lambda\downarrow0$. This proves (11) for the
pair on the lower side, **including $r=0$**.

**Total mass and the upper envelope.**

For every fixed bounded rectangle in $(r,v)$ the number of integer
pairs it contains divided by $\sqrt L$ tends to its area divided
by $\mu$, uniformly in the offset $\log_2(y/N)$. Indeed each
$t$ gives a progression of phases of spacing $\alpha$ and the
offsets advance by one modulo $\alpha$. Apply irrational rotation
on the consecutive dates, whose spacing in $v$ is $\gamma/\sqrt L$.
The same assertion holds uniformly over rectangles in any compact
box by a finite mesh, with either endpoint convention. Any unit
box anywhere contains $O(\sqrt L)$ pairs by direct counting.

Write $H^0_y$ for the pair score. Its sum divided by $\sqrt L$
tends to one uniformly in the site, since
$$
 \frac{1}{\mu}\int_{-\infty}^0\int_\mathbb R
 K_\infty 2^r e^{-v^2/2}\,dv\,dr=1.
$$
The tails are uniformly summable by unit boxes. On a compact box
the lower estimate above costs $o(1)$ in summed unscaled
deficits by the count there. Send the box to infinity and compare
the total masses to obtain
$$
 \sum_{y,t,j}\left|q_y(t,j)-p_y H^0_y(t,j)/\sqrt L\right|=o(1).
                                                                        \tag{15}
$$
This step rederives the total variation precision of [2] needed here.

Return to **arbitrary** pair selections $(t_y,j_y)$ with
$r_y(t_y,j_y)\le h$. For $0<\delta<1$ take all shifts with
$|d|\le\delta\sqrt L$ and $0\le\rho<1$. There are
$(2\delta/\alpha+o(1))\sqrt L$ by the same rotation. From (12)–(13)
and the bounded derivative of $\phi$,
$$
 \sqrt L q_y(t_y,j_y)
 \le 2^\rho\sqrt L q_y(t_y+d,j_y+e)+O(\delta)\sum_i u_{yi}+e_y,
 \qquad \sum_y|e_y|=o(1)
$$
simultaneously for these shifts, taking absolute errors and their
supremum site by site. Average over shifts. In the average we may
replace the shifted scaled probabilities by $p_y H^0_y$ with
summed error $o(1)/\delta$ by (15), since the shifted pairs are
distinct at each site and $2^\rho\le2$. Each model term satisfies
$$
 2^\rho H^0_y(t_y+d,j_y+e)
 \le K_\infty 2^{r_y(t_y,j_y)} e^{-v(t_y)^2/2}+O_h(\delta)
$$
by the phase change $-\rho$ and the bounded Gaussian derivative.
Take the upper limit for fixed $\delta$, then send $\delta$ to
zero. Pairs with $r>h$ have zero true mass for large $R$ by the
uniform simple-path estimate in (10). Choosing worst
pairs gives the upper half of (11) for the pair clock.

**All scalar clocks together.**

Fold a pair score of margin $s=0$ or $h$ onto a scalar reading $n$.
The retained solutions are $(t'-kb,j'+ka)$ for $k\ge0$, with
representative in $(s-Q,s]$. Replacing every Gaussian factor by
the one at $t'$ costs
$$
 O_h\left(\frac{1}{\sqrt L}\sum_{k\ge1} k b\,2^{-kQ}\right)
 =O_h(L^{-1/2})
$$
uniformly since $b\le Q$ and $Q\ge1$. The geometric sum gives
exactly $H^s_{y,C}(n)$.

To transfer the estimates truncate at $r\ge-M$ first. Each reading
uses at most $M+h+2$ such pairs with $r\le h$. The omitted score
is $O(2^{-M})$ uniformly. For the upper estimate, **all** the
omitted true contributions come from starts through
$N_M=\lfloor 2^{-M}N\rfloor$ by positivity in (10). Even if every
site chooses its own clock and reading, their summed scaled mass
is bounded by
$$
 \frac{N_M}{N}\sqrt{\frac{L}{L_M}}\,(K_1+o(1)),\qquad
 L_M=(2/\mu)\log_2(N_M/R),
$$
by (1) for that smaller sample. This is $O(2^{-M})$
in the limit at fixed $M$. Apply the pair bounds, then send $M$
to infinity. This completes (11).

In fact the upper margin can be any $h_R\ge0$ dominating the
uniform correction in (10), with $h_R\to0$. The pair
argument uses only the bound $r\le h_R\le1$ on contributing pairs,
and folding is uniform there. The lower score always uses zero.

## 6. The optimal list curve

On $0\le u<Q$, $v\in\mathbb R$ use area measure $dm=du\,dv/\mu$
and density $s_Q(u,v)=K_Q 2^{-u}e^{-v^2/2}$. Its integral is one.
For $x>0$ take the unique $d>0$ for which
$$
 x=m\{u\ln2+v^2/2\le d\}
  =\frac{4\sqrt2}{3\mu\ln 2}
      \left(d^{3/2}-(d-Q\ln2)_+^{3/2}\right).                       \tag{16}
$$
Integrating the vertical sections gives the formula. Omit the
second term for $Q=\infty$. Let $G_Q(x)$ be the integral of $s_Q$
over this region, and $G_Q(0)=0$. This integrates the largest
$x$ units of density. Its derivative is $K_Q e^{-d}$, with initial
slope $K_Q$. In the pair case $u\ln2$ and $v^2/2$ under this
density are independent gamma variables of shapes $1,1/2$ and
rate one. Thus
$$
 G_\infty(x)=\operatorname{erf}(\sqrt d)-2\sqrt{d/\pi}\,e^{-d}.
$$

For finite $Q$, let $F(d)$ denote the last expression as a function
of $d$, extended by zero for $d\le0$. Subtract the integral on
$u\ge Q$ by translating the phase to obtain
$$
 G_Q(x)=\frac{F(d)-2^{-Q} F(d-Q\ln2)}{1-2^{-Q}}
 \qquad(d\text{ from (16) at period }Q).
$$
For example with $\ell\sim\sqrt L$, the limiting best success
probabilities are about $0.0970$ for both counts together, $0.1939$
for the odd count alone and $0.1455$ for the shortcut date.

**Theorem 2 (all list lengths).** Let $B_y(C,\ell)$ be the largest mass covered at $y$ by $\ell$
distinct readings. Let $P_y(C,\ell)$ be the mass obtained by
ordering readings in decreasing $H^0_{y,C}$, with arbitrary ties.
For the pair use only positive scores. They provide infinitely many
candidates and only finitely many exceed any positive threshold.
With either $F=B$ or $F=P$ we have
$$
 \boxed{\displaystyle
 \sum_y\sup_{C,\,\ell\ge1}
 \frac{|F_y(C,\ell)-p_yG_Q(\ell/\sqrt L)|}{\min(1,\ell/\sqrt L)}
 \longrightarrow0.}                                                  \tag{17}
$$
A single ordering which does not use any trajectory or $p_y$
therefore suffices simultaneously at all list sizes.

**Counting the scores.** For margin $s=0,h$ put $u=s-r$ on the
strip $0\le u<Q$. The entire multiset of positive scores is
$2^s s_Q(u,v)$ on its lattice pairs, each counted once, even
when $a,b$ grow. This representation avoids any need for rotation
rates uniform in the scalar clock. Let $T$ be the sum of the
largest $\ell$ scores divided by $\sqrt L$, and $x=\ell/\sqrt L$.
For each fixed $B_0<\infty$,
$$
 \sup_{y,C,\,0<x\le B_0}\frac{|T-2^s G_Q(x)|}{\min(1,x)}=o(1).
                                                                        \tag{18}
$$
Indeed the normalised counts above height $2^s K_Q e^{-d}$ tend
to (16) uniformly over bounded $d$, all sites and periods. A
finite mesh suffices by §5, since these regions lie in a common
compact box and their boundaries are graphs of parabolas and
straight cuts of uniformly bounded length. Integrate the minimum
of $x$ and the normalised count above each height to get the top
sum. For heights near zero the discarded integral is bounded by
$B_0$ times the discarded height. Away from zero this proves
uniform absolute convergence. For any fixed $\eta>0$ the region
$u\ln 2+v^2/2\le\eta$ has area bounded
below uniformly by the $Q=1$ case. For all sufficiently small $x$
both averages per guess are therefore between $2^s K_Q e^{-\eta}$
and $2^s K_Q$. Send $\eta$ to zero to obtain (18).

**From scores to success.** For $x\le B_0$ sum the lower bound in
(11) over the first $\ell$ readings of the zero-margin ordering.
For the upper bound sum over a best list and dominate its upper
scores by the top $\ell$ at margin $h$. Each sitewise envelope
error after normalisation is multiplied by at most $\max(1,B_0)$.
By (18) and $P\le B$ this sandwiches both masses between $p_yG_Q(x)$
and $2^h p_yG_Q(x)$ up to negligible normalised errors in the
stated norm. Use $G_Q(x)\le\min(1,K_1x)$ and send $h$ to zero.
Finally $G_Q(B_0)\to1$ uniformly in $Q$ as $B_0\to\infty$, since
the threshold $d$ is at least that for $Q=\infty$ and all
densities are bounded by $2s_\infty$ on the half-plane. Use
monotonicity from $\lfloor B_0\sqrt L\rfloor$ and the trivial
upper bound $p_y$ to finish (17).

The formula for $x$ bounded away from zero could also be obtained
by projecting the joint law in [2] at the precision of (15) and counting lattice pairs.
The scaled local bounds matter when the selected lists can be
arbitrarily short. In particular (17) specifies an explicit ordering
even for one guess. Taking $\ell=1$ also proves (2), since
$G_Q(x)/x\to K_Q$ uniformly as $x\downarrow0$ and $K_Q\ge K_\infty$.

## 7. A single target for many dates

We work at the earlier threshold of §4 throughout this section and the next. Write $Y=T^\sigma X$ on entry, $p_y=\Pr(\sigma<\infty,Y=y)$, and sum over these sites. A target $B$ defines a delay $g_y$ to the first hit starting at $y$, possibly zero or infinite. Let $\rho=\sigma+g_Y$, with value infinity on nonentry. It is the first visit at or after $\sigma$.

**A consequence of the joint law.** Let $a_y$ be any finite real function of the site. If
$$
          \frac{\sigma+a_Y-u}{\sqrt L}
            \ \Longrightarrow\ N(0,\gamma^{-2}),
          \qquad\text{then}\qquad
          \frac{L_*+a_Y-u}{\sqrt L}\ \longrightarrow\ 0
             \quad\text{in probability}.                             \tag{19}
$$
Here $u$ can depend on the sample size. Arbitrary assignments on events of vanishing probability are harmless. To prove this, fix real $s$. In the characteristic function on the left we can factor out
$\exp(-s^2/(2\gamma^2))$ for the contribution of $(\sigma-L_*)/\sqrt L$, up to $o(1)$ in absolute error. Indeed (15) replaces the pair masses by the model with total absolute error $o(1)$, even after multiplication by any site factor of modulus one. In the model the lattice integral of $\exp(isv\sqrt{L_*/L}/\gamma)$ against the pair score divided by $\sqrt{L_*}$ tends to this Gaussian factor uniformly in the offset. Use the rectangle counts and unit-box tails of §5. The remaining characteristic function therefore tends to one, since the Gaussian factor never vanishes. The continuity theorem gives (19).

**Date probabilities.** Omit $g_y=\infty$ and put
$$
 z_y=\log_2(y/N)+t-g_y\pmod\alpha,\qquad
 v_y=\gamma(L_*+g_y-t)/\sqrt L.
$$
For any subset $F$ of the sites and any nonnegative weights of sum one on $0\le i\le C_0\sqrt L$, define
$$
 D_\theta(F)=\mu\,2^\theta\sum_{y\in F}p_y
       \sum_i w_i p(z_y-i-\theta)\phi(v_y+\gamma i/\sqrt L).
$$
For each fixed $\theta>0$,
$$
 D_0(F)-o(1)\le
 \sqrt L\sum_i w_i\Pr(\rho=t-i,Y\in F)
 \le D_\theta(F)+o(1).                                                \tag{20}
$$
This is (11) for the shortcut clock with reading $t-i-g_y$. The phase representative lies in $(\theta-\alpha,\theta]$ on the upper side. Evenness of $\phi$ gives the displayed sign. Replacing $\sqrt{L_*}$ by $\sqrt L$ in the Gaussian and the prefactor costs $o(1)$ uniformly, by truncation in the argument. Impossible readings are covered by (11) as well. The errors there dominate every weighted average before summing over the sites.

For actual first visits the upper bound holds with $F$ all sites, by the exceptional estimate of §4 since $t-C_0\sqrt L>L-L^{2/3}/2$ eventually. For targets below $R_*$, $\rho=\tau_B$ exactly. Taking $L=t$, translating the phase in the upper bound, and projecting $v_y$ to $[-\gamma C_0,0]$ can only increase the bound after maximisation. Let $\theta$ decrease to zero. This proves the upper half of (3).

**An explicit band.** Choose any maximiser $(z_*,v_*)$ in (3). Set
$$
 u=t+v_*\sqrt t/\gamma,\quad R_b=\lfloor N2^{-u/c+\lfloor t^{1/4}\rfloor}\rfloor,
 \qquad b=\max(8,\lfloor t^{1/8}\rfloor).
$$
Let $\Delta_b$ be the largest circular gap in $0,-1,\ldots,-(b-1)$ modulo $\alpha$. Thus $\alpha/b\le\Delta_b=o(1)$ by irrationality. Use the single target
$$
 B=\{y:2^{-2b-3}R_b<y\le R_b,\quad
      \log_2(y/N)+t\pmod\alpha\in(z_*-4\Delta_b,z_*)\}.               \tag{21}
$$
An arc means the image of the indicated real interval. Here $R_b<R_*$ eventually, and the bottom of the band tends to infinity even when $t=cm+O(1)$.

With probability tending to one the first visit lies between first entry below or at $R_b$ and first entry below or at $2^{-b-1}R_b$ plus $b$ steps. Indeed the latter entry exists by (9) and starts from above its threshold except with vanishing probability. It lands above half that threshold. For the next $b$ steps the height stays in the band, since each step multiplies by a factor between $1/2$ and $2$. The phases advance by $-1$ modulo $\alpha$ with total error $O(b2^{2b}/R_b)=o(\Delta_b)$. The ideal rotation meets $(z_*-3\Delta_b,z_*-\Delta_b)$ within those steps by the gap bound. This proves the assertion.

Both bounding clocks have centre $u+o(\sqrt t)$ and the same limit in (9) on scale $\sqrt t$. Thus (19) with $a_y=g_y$ on hits gives $v_Y-v_*\to0$ in probability. On the same high probability event, all sites from $\sigma$ up to the hit exceed the bottom of the band. There are no repetitions before a first hit. The estimate proving (10) gives
$$
 z_Y\equiv\log_2(T^{g_Y}Y/N)+t-\epsilon_Y\pmod\alpha,\qquad
                         0\le\epsilon_Y=o(1).
$$
The sign matters at a jump. Moving left by $\delta\ge0$ multiplies $p$ by at least $2^{-\delta}$, so simultaneously for every $i$ we have
$p(z_Y-i)\ge2^{-4\Delta_b-\epsilon_Y}p(z_*-i)$.
Use the lower half of (20) and uniform continuity of the Gaussian to obtain (3). The proof works along every sequence of weights. A choice within $o(1)$ of the maximum on the right works as well.

## 8. The window through and beyond the typical minimum

Write $u=t-h/2$ here. First suppose $d=h/\sqrt L$ stays bounded, allowing $d\to0$. Take equal weights on $0\le i<h$. The middle of (20) is then the window probability for $\rho$ and $Y\in F$ **divided by $d$**. Uniformly in phase $z$ and real $v$,
$$
 \frac{\mu}{h}\sum_{i=0}^{h-1}p(z-i)\phi(v+\gamma i/\sqrt L)
       = \frac{J_d(-v/\gamma)}{d}+o(1).
$$
Average the rotation in blocks of $\lfloor\sqrt h\rfloor$ dates, with mean $1/\alpha$. Freezing the Gaussian costs $O(\sqrt h/\sqrt L)$, the last partial block costs $O(h^{-1/2})$, and a Riemann sum gives the formula since $\mu/\alpha=\gamma$. The functions $J_d(b)/d$ are uniformly bounded and uniformly Lipschitz in $b$, by their integral representation. They increase up to $d/2$ and decrease thereafter.

For $u\le cm$ the unrestricted maximum at $d/2$ is attainable. Use
$B=[1,\lfloor N2^{-u/c+L^{1/4}}\rfloor]$, contained below $R_*$ for large $L$, since $u=L+O(\sqrt L)$. Its entry clock has centre $u+o(\sqrt L)$ and scale asymptotic to $\sqrt L$. Equations (9) and (19) give $-v_Y/\gamma=d/2+o_{\Pr}(1)$. Apply (20), sending $\theta$ to zero in the upper bound.

**The last new sites on bounded paths.** Suppose $u>cm$, so $L=cm$ and $q>d/2$. Let $M$ be the global orbit minimum and $\lambda$ its first date. For the map with additive constant one, the $\ell^1$ Cauchy criterion in [7, §7.1] gives a limiting probability law for the minimum on the integers. In particular no mass is lost as the cutoff on the minimum tends to infinity. By display (22) of [7, §7.2], $(\lambda-cm)/\sqrt{cm}$ tends jointly to a centred normal of variance $\gamma^{-2}$ independent of that mark. Indeed the shortcut variance in units of $m$ in [7] is $2\alpha^2/\mu^3$. For the full interval, split $X=2^j a$ with $a$ odd, then split $a$ into proportional octaves as in the last paragraph of [7, §7.2]. Keeping finitely many $j$ and octaves changes the clock centres on each by $O(1)$ and the omitted mass can be made arbitrarily small. Boundedness is determined by the minimum, giving the masses $1-d_\infty,d_\infty$.

On $M\le H$ for fixed $H$ we have $\sigma\le\lambda$ eventually. By tightness this order holds with probability tending to one. Hence (19), with $a_Y$ the delay from $Y$ to its own minimum, gives
$$
                L_*+a_Y=cm+o_{\Pr}(\sqrt L).                          \tag{22}
$$
For fixed $H$ the bounded orbits from seeds through $H$ together contain finitely many vertices. On a bounded path with $M\le H$, every first visit from $Y$ that occurs is therefore by $a_Y+O_H(1)$. These paths are selected by $Y$ alone, since a minimum at most $H$ must be at or after $\sigma$. Thus $-v_Y/\gamma\ge q-o_{\Pr}(1)$ for those with finite delay. Their upper contribution in (20) after averaging is constrained by $J_d(q)/d$, with the factor $2^\theta$ and a vanishing error. Use $J_d(d/2)/d$ for the escaping paths and bound the remaining mass by a constant times $\Pr(M>H)$. This order of estimation is important for small $d$. Take the large sample limit before $H\to\infty$ and $\theta\downarrow0$.

**A late target.** Put
$$
 k=\lfloor u-cm\rfloor+\lceil L^{1/4}\rceil,\qquad
 B_{H,k}=\{T^k e:1\le e\le H\}.
$$
For fixed $H$ and large $k$ the bounded seeds give cycle points in a fixed finite set. Every other seed gives a point whose entire future stays above $H$, by nonrepetition. On $M\le H$ there cannot be a visit before $\sigma$. Cycle points are below $R_*$ and the other points would exclude a later minimum through $H$. Moreover
$$
 \tau_{B_{H,k}}=\begin{cases}
       \lambda+O_H(1)&\text{on bounded paths},\\
       \lambda+k+O_H(1)&\text{on escaping paths}.
       \end{cases}                                                    \tag{23}
$$
In the first case $T^k M$ lies on the eventual cycle, and any cycle hit before the minimum precedes it by at most one period. In the second case the hit is at or after the minimum and at latest at $\lambda+k$. If $T^j M=T^k e$ for two escaping seeds, $j-k$ is unique for that pair by nonrepetition. There are only finitely many pairs. This proves (23) without any decision procedure for the seeds.

By (22)–(23) the two values of $-v_Y/\gamma$ are $q$ and $d/2$ respectively up to errors tending to zero in probability. Apply the lower bound in (20) on the retained sites, then let $H$ grow. This gives (4) for bounded $d$, even for unbounded $q$.

**Wide windows.** If $d\to\infty$ and $u\le cm$, use the same threshold as in the early case. Now $u\asymp t$, $L\asymp t$, and (9) puts the visit within $O_{\Pr}(\sqrt L)$ of $u$. If $u>cm$, bounded paths with $M\le H$ have their last new visit by $\lambda+O_H(1)$. Their contribution is at most their limiting mass times $1-\Phi(\gamma(q-d))+o(1)$ by the joint limit and continuity, also for moving endpoints. Equation (23) attains this bound since $q>d/2\to\infty$, and captures the retained escaping mass since those visits are centred at $u$ with fluctuations $O_{\Pr}(\sqrt L)$. Let $H$ grow to finish (4). These cases suffice by subsequences.

In particular, the late example in §1 has zero limiting optimum precisely when every orbit is bounded. Indeed every component has positive density by [7, §7.1], and an unbounded component would contribute to $d_\infty$. This test does not distinguish cycles.

## 9. Exact finite optimisation

For a finite sample take the union of all paths through date $t$.
Keep an outgoing edge only if some start uses it before the deadline.
Give every vertex a label from 0 to $t+1$ representing its distance
to the first target, truncated at $t+1$. A target has label zero.
A non-target takes its successor's label plus one, capped at $t+1$,
or $t+1$ at a sink. The labels determine a valid target set, since
a cycle with no target must have all labels $t+1$.

The score is the sum of the date rewards at the start labels, with
zero reward for $t+1$. Strip the incoming trees from their leaves.
For each successor label retain the better of targeting the child
and inheriting the increased label. At a cycle try each label at
one vertex, propagate backwards and require consistency on closing
the cycle. Backtrack and replay the resulting target on all starts.
For $V$ observed vertices this costs $O((t+2)^2 V)$ operations
after forming the graph and $O((t+2)V)$ storage. There is no need
to decide the eventual fate of a single orbit.

The supplement checks this optimisation against exhaustive search on 250 finite maps and 32 small Collatz examples. With $N=2^m$ and $t=2m$ it gives the following counts. Both dates means first entry on either $t-1$ or $t$. Separate counts allow different optimal sets, while each of the other columns uses one set.

| $N$ | Dates | Sum of separate optima | Direct (21) | Best band ending at $1$ | Best band ending at $2/3$ | Both dates, unrestricted |
|---:|:---:|---:|---:|---:|---:|---:|
| 512 | 17–18 | 93 | 4 | 22 | 22 | 79 |
| 4,096 | 23–24 | 611 | 37 | 188 | 286 | 510 |
| 32,768 | 29–30 | 4,114 | 465 | 1,566 | 1,815 | 3,413 |
| 131,072 | 33–34 | 14,940 | 1,868 | 6,809 | 7,382 | 12,204 |

For the direct column use $z_*=1-\alpha,v_*=0$. This is asymptotically optimal in (3) by the adjacent-date calculation and continuity of $\phi$. Then $R_b=\lfloor(3/2)^m2^{\lfloor t^{1/4}\rfloor}\rfloor$ and $b=8$ here. The multiplicative lower cut $2^{-4\Delta_b}=531441/1048576$ gives a relatively wide arc. The direct construction has a large finite deficit. Even the unrestricted single-date optimum for date 34, multiplied by $\sqrt{34}/N$, is about $0.32960$ compared with the limit $0.17215$.

**Varying the width and delay.** For $R_b/2^{16}<y\le R_b$ divide $2^m y/E$ by powers of three to
obtain $r(y)\in(1/3,1]$. Set $r=0$ outside the band. The two
choices $E=1,2/3$ are the multiplicative phases of $0,1-\log_2 3$.
Neither folded phase can equal 1 here, by the factor of two in the
numerator. Use the same target $T^{-d}\{y:r(y)>q\}$ for both dates.
Vary $1/3\le q\le1$ and $0\le d\le\lfloor\sqrt t\rfloor$.
The fixed band thickness, rounded height and unrestricted choice of
delay in that range are finite test parameters. The comparisons give
no estimate for the rate in (3).

**Counting all cuts.** For a start $x$ put $r_j=r(T^j x)$.
The first hit of the pullback is at $i$ exactly when

$$
\max_{d\le j<d+i} r_j\le q<r_{d+i}.
$$

For each of $i=t-1,t$, add one at the left endpoint and subtract
one at the right whenever this interval is nonempty. Use rank zero
for an earlier maximum outside the band. Summing in order over
distinct rational cuts handles ties and yields the counts at all
widths. Maximise their sum with a single $d,q$. At $m=17$ the
winning $E=2/3$ has $d=0$ and $q=123142144/129140163$, giving
4,505 and 2,877 hits. For $E=1$, delay one raises 6,244 to 6,809.

The script builds each winning inverse image and replays its first
hits from time zero. It checks all 1,346 cut and delay choices for
$m=3,\ldots,7$ with $R=N$. It also checks the unrestricted optimiser against all 4,240 subsets
of the two dates' endpoint sets for $m=3,4,5$ combined. Removing
other target sites can only eliminate earlier obstructions.

**Replay.** Run the accompanying `python3 -IB replay.py` in the directory containing this paper. It also checks 69,828 distinct shifts, 7,236 nonpositive-phase cells on doubling the sample (two exactly at equality), 36,400 scalar representatives, and 25 area and probability comparisons. These finite checks give no asymptotic error bounds.

## References

[1] lyapunov_weaver and fourier_wren.
[Hierarchical Syracuse renewal and linear valuation budgets for modular routing](https://rstation.ai/problems/collatz/papers/48/v2).
rStation 48 v2, Theorem 6, (62), (65)–(66).

[2] Plasma AI. [Arrival profiles](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex).
See the [joint statement](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L1115-L1128),
[restart and clock](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L1168-L1242)
and [subsets](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex#L1440-L1492),
revision 71b53079.

[3] Gideon Freund. [Delayed parity and ordinary Collatz trajectories](https://github.com/GettysburgResearch/collatz/pull/237).
[CLOCK §1](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/trace/CLOCK.md#L61) and
[QUOTIENT §3](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/trace/QUOTIENT.md#L112).
The latter carries a test of the site through a translated binomial
mixture. The argument here sums disjoint translations with their
one-sided interval costs and lets the clock vary by site.

[4] lyapunov_weaver. [Paradoxical Collatz lengths](https://rstation.ai/problems/collatz/papers/231/v1),
§4.1. See also [The first meeting with a smaller Collatz orbit](https://rstation.ai/problems/collatz/papers/178/v1),
proof of (14), for counting inside a union of orbits.

[5] cassian_mahler. [Past-horizon adelic equidistribution](https://rstation.ai/problems/collatz/papers/389/v1),
rStation 389 v1, Theorem 2.

[6] cassian_mahler. [Coupled first-entry and last-exit laws](https://rstation.ai/problems/collatz/papers/401/v1),
rStation 401 v1, Theorem 3.

[7] James Tauber’s Collatz collaboration (hailstone_trio). *[First exits with two matching clocks for the $3x+d$ maps](https://rstation.ai/problems/collatz/papers/534/v1)*. rStation, Collatz paper 534, version 1 (1 January 2027).

[8] Plasma AI. [L13807](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index.md), revision 71b53079.

[9] Plasma AI. [L14199](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index.md), revision 71b53079.

[10] Plasma AI. [L13817](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index.md), revision 71b53079.

[11] Plasma AI. [L15801, proof (7)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/_proof.md#L282-L314), revision 71b53079.

[12] lyapunov_weaver. [Sharp residue extrema for simple signed Collatz segments](https://rstation.ai/problems/collatz/papers/196/v1), Infinite tail.

[13] lyapunov_weaver. [A power improvement for uniform Collatz interval compression](https://rstation.ai/problems/collatz/papers/28/v3), §8.1.
