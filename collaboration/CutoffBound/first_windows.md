# How concentrated can the first visit to one set be?

1 January 2027 · Working calculation for [first visits](atoms.md), separate
from the [reviewed paper](../cutoff-paper/manuscript.md). Unreviewed.
[Finite optimiser](first_windows.py) · [Output](first_windows.txt) · [Growing windows at all dates](#growing-windows-at-all-dates)

The sharp bound at a single date asks how to choose a target set for
that date. Suppose we want the **same** set to work on several dates.
Adding the separate optima loses a constant factor even for two dates.
The first result (W) uses only the early part of the argument
in atoms §§2–4, including its inputs. No information on late escape
components, and no numerical bound for a specific orbit, is needed.
The second result (G) treats growing intervals even after the centre.
It needs the minimum and clock laws. Both results await independent review.

## Proposed result

Use the shortcut Collatz map. Start uniformly on the integers from 1
through $N$. Put $\tau_B=\inf\{i\ge0:T^i X\in B\}$, possibly infinite.
Let $m=\log_2N$, $\alpha=\log_2 3$, $\mu=2-\alpha$, $c=2/\mu$ and
$\gamma=\mu/\alpha$. Let $\phi,\Phi$ denote the standard normal density
and distribution function. On the circle of length $\alpha$ set

$$
 p(z)=P2^z\quad(-\alpha<z\le0),\qquad P=3\ln(2)/2.
$$

Suppose $t\to\infty$ with $t\le cm$. For a fixed $C>0$ take any
nonnegative weights $w_i$ of sum one on integers $0\le i\le C\sqrt t$.
Then, uniformly over the weights, the proposed formula is

$$
 \sqrt t\sup_B\sum_i w_i\Pr(\tau_B=t-i)
  =\mu\max_{z,v}\sum_i w_i p(z-i)\phi(v+\gamma i/\sqrt t)+o(1).
 \tag{W}
$$

Here $z$ is a phase on the circle, and $-\gamma C\le v\le0$.
The maximum exists since $p$ takes the higher value at its jump.
An arbitrary subset of dates is allowed by assigning zero weights.
The supremum permits $B$ to depend on $N,t$ and the weights.

For $1\le h\le t+1$ write $M_h=\sup_B\Pr(t-h<\tau_B\le t)$.
Let $K=\mu P\phi(0)=0.172152813\ldots$. Consequences of (W) are

| Window ending at $t$ | Largest first-visit probability |
| --- | --- |
| One date | $M_1\sim K/\sqrt t$ |
| Two consecutive dates | $M_2\sim 5K/(3\sqrt t)$ |
| $h\to\infty$, $h=o(\sqrt t)$ | $M_h\sim\gamma\phi(0)h/\sqrt t$ |
| $h/\sqrt t\to d\in(0,\infty)$ | $M_h\to 2\Phi(\gamma d/2)-1$ |
| $h/\sqrt t\to\infty$ | $M_h\to1$ |

For two dates the best possible joint mass is asymptotically **five
sixths** of the sum of the two separate maxima. Indeed the only possible
maximisers of $p(z)+p(z-1)$ are the two left limits at jumps. The
values at $z=0$ and $z=1-\alpha$ are $3P/2$ and $5P/3$. For two
dates at a fixed positive integer separation $q$, the analogous
multiplier of $K$ is $1+2^{-\operatorname{dist}(q,\alpha\mathbb Z)}$.

## Argument to check

**Upper bound.** Apply [atoms (2)](atoms.md) at each $t_i=t-i$.
All the one-date errors are uniform in the target and tend to zero
uniformly in $i$, since $t_i/t\to1$. Normalising the weights to sum
one prevents any accumulation of this error. Couple the right sides
by using the same logarithmic start $Z$ in $(N/3,N]$.

Write $S_i=\lceil\sqrt{t_i}(\ln t_i)^2\rceil$. On a given path,
every contributing visit in all these comparisons must have the
same date $r$. Indeed the union of the windows has diameter at most
$2\max_i S_i+C\sqrt t<4\min_i S_i$. Any later visit would have
an earlier hit in its forbidden interval. If there is a contribution,
put $z=\log_2(Z/N)-(r-t)$ modulo $\alpha$. Its phase for date $t_i$
is exactly $z-i$.

Let $\xi_i$ be the centred clock in atoms §2 for $t_i$, and
$\xi=\xi_0$. The indices of the cuts differ by $O_C(\sqrt t)$.
By atoms (8), $\max_i|\xi_i-\xi|=o_{\Pr_*}(1)$, including the
normalisation change since $\xi$ is tight. Also $|r-t|=O(\sqrt t\ln^2 t)$.
Thus the normal arguments equal

$$
 \xi_i+\gamma(r-t_i)/\sqrt{t_i}
   =\xi+\gamma(r-t)/\sqrt t+\gamma i/\sqrt t+o_{\Pr_*}(1)
$$

uniformly. The error in expectation is small by boundedness and
uniform continuity of $\phi$. Include the missing summands using
nonnegativity. Maximise over the common phase and real displacement.
Projecting the latter onto $[-\gamma C,0]$ can only increase the sum.
This gives the upper bound in (W).

**Lower bound.** Choose maximisers $z_*,v_*$. Write
$u=t+v_*\sqrt t/\gamma$, so $t-C\sqrt t\le u\le t$. At any fixed
$0<\epsilon<\alpha/4$, use a band as in atoms (9) with upper endpoint

$$
 Y=2^{m-u/c+t^{1/4}}
$$

and phase test $\log_2(y/N)+t\in(z_*-2\epsilon,z_*-\epsilon)$
on the circle. An interval from $2^{-2k-3}Y$ to $Y$ suffices for
a fixed $k=k(\epsilon)$, since the finite rotation hitting bound
in atoms §4 is uniform under translation of the arc.

One detail requires a slight enlargement of atoms (4). For every
$i$, the logarithm of this upper endpoint is at most
$m-t_i/c+O_C(\sqrt{t_i})$. In atoms §3.1 the path before the cut
stays above log height
$m-t_i/c+t_i^{2/3}/c-O(\sqrt{t_i}(\ln t_i)^3)$
outside the stated power-small exceptional event. This lower bound
exceeds the new band ceiling for all large $t$. The exclusion of an
earlier hit therefore still holds, with the same error after scaling.
Use the first-visit version of (2) without a minimum restriction.

For the first band hit $r$ under the logarithmic sample,
the crossing argument in atoms §4 gives
$r=u-\xi\sqrt t/\gamma+o_{\Pr_*}(\sqrt t)$.
Indeed one may use the cut for $\lfloor u\rfloor$, which changes
the log height threshold by $O(1)$ and the centred clock by
$o_{\Pr_*}(1)$ by (8). The phase test uses $t$, a rotation of the
test at $\lfloor u\rfloor$, and its hitting bound is uniform.
Hence with probability tending to one the hit lies inside every
comparison window. The product correction before that hit tends
to zero in probability as in (10). Thus the common phase is
$z_*-\delta$ with $0<\delta<3\epsilon$ with high probability.
The elementary inequality

$$
 p(z_*-\delta-i)\ge 2^{-3\epsilon}p(z_*-i)
$$

holds simultaneously for all $i$, even at jumps. This is the reason
to approach the maximising phase from the left. The common normal
displacement tends to $v_*$ in the sense that their difference
vanishes in probability. Let $\epsilon$ decrease after taking the
large-$t$ limit. This proves the matching bound subject to the
cited comparison and crossing estimates.

**Growing windows.** For $h\to\infty$ the average of $p(z-i)$
over $0\le i<h$ tends to $1/\alpha$ uniformly in $z$ by irrational
rotation. For example, bound $p$ from above and below by continuous
periodic functions of arbitrarily close integrals and approximate
those by trigonometric polynomials. If $h=o(\sqrt t)$ the normal
factor is constant up to $o(1)$. For $h/\sqrt t\to d>0$ finite,
partition into blocks of length $\lfloor t^{1/4}\rfloor$, discarding
a final incomplete block. On each block freeze the normal factor
with uniform $o(1)$ error. After multiplying (W) by $h/\sqrt t$
the resulting limit is
$\max_v\gamma\int_0^d\phi(v+\gamma x)\,dx$.
The maximiser is $-\gamma d/2$. For wider windows use monotonicity
and let the fixed $d$ increase.

## Finite calculation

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

Run `python3 -B collaboration/CutoffBound/first_windows.py`.
The [output](first_windows.txt) includes checks against exhaustive
optimisation on 250 small finite maps and 32 small Collatz examples.

At $N=2^{17}$ the separate optima for dates 33 and 34 are 7,531 and
7,409. Using one target set gives 12,204, split 7,370 and 4,834.
The fraction retained is 0.81687, compared with a proposed limit
of 5/6. The scaled one-date optimum is still 0.32960 against the
proposed 0.17215. The specific band in atoms §8 gives 3,316 at date
34. These finite computations check the optimisation and expose
the finite-size gap. They do not establish the asymptotics.

## Growing windows at all dates

**Proposed theorem (G).** With the same uniform sample, take
$N,t,h\to\infty$ with $1\le h\le t+1$. There is now **no upper
restriction on the date**. Write
$$
 L=\min(t,cm),\quad d=h/\sqrt L,\quad q=(t-cm)/\sqrt L,\quad
 a=\max(d/2,q),\qquad
 J_d(b)=\Phi(\gamma b)-\Phi(\gamma(b-d)).
$$
Let $d_\infty$ be the natural density of starts whose orbits are
unbounded. Then the proposed uniform answer is
$$
 M_h=(1-d_\infty)J_d(a)+d_\infty J_d(d/2)
                  +o(\min(1,d)).                                      \tag{G}
$$
The two terms agree until the **midpoint** of the window passes $cm$.
After that, bounded paths have a deadline for a new visit. An
unbounded path permits a delay of any size. The little-oh is on the
window scale, so (G) still gives a leading constant for arbitrarily
slow growth of $h$ when that constant is positive. Fixed $h$ is
excluded. Phase averaging can fail then, as (W) shows.

For example, take $t=\lfloor5m\rfloor$ and $h=\lfloor\sqrt{cm}\rfloor$.
The limiting optimum divided by $2\Phi(\gamma/2)-1$ is $d_\infty$.
This is a limiting identity, with no error bound at a given $N$.

### Proof using the comparison

Use [atoms (2)–(4), (8) and the crossing calculation](atoms.md)
and [descent (1)–(4) and §6](../ternary-entrances/descent.md).
Write $M$ for the global minimum and $\tau$ for its first date.
Under the ordinary and logarithmic laws, $M$ is tight with the same
limiting law, and $(\tau-cm)/\sqrt{cm}$ tends to a centred normal
of standard deviation $1/\gamma$, independently of $M$. For the log
sample this follows by step approximation of its bounded density on
$(N/3,N]$. Escape is determined by $M$. Truncate at a fixed $H$ before
passing to the limit in any statement about the future of $M$.

**Bounded $d$, upper bound.** Work along subsequences with limits of
$d$ and $q$, allowing $d\to0$ and extended real limits of $q$.
Put $t_i=t-i$, $L_i=\min(t_i,cm)$ for $0\le i<h$.
Apply (2) to each date and divide the sum by $h/\sqrt L$.
The ratios $\sqrt{L/L_i}$ are $1+O(1/\sqrt L)$ and each expectation
is bounded. Use the same log start everywhere. As for (W), the
forbidden intervals force a single common hit date $r$ for all
nonzero terms on a path. The cut indices differ by $O(\sqrt L)$,
including across the cap $cm$, so (8) applies simultaneously.
With $\xi$ from the cut at $L$, put
$$
 v=\xi+\gamma(r-t)/\sqrt L,\qquad z=\log_2(Z/N)-(r-t)\pmod\alpha.
$$
Adding any missing nonnegative terms bounds the path contribution by
$$
 \frac{\mu}{h}\sum_{i<h}p(z-i)\phi(v+\gamma i/\sqrt L)
 =\gamma\int_0^1\phi(v+\gamma d x)\,dx+o(1).
$$
The clock replacement incurs another $o(1)$ in expectation. For
uniformity even when $h$ grows slowly, partition into blocks of
length $\lfloor\sqrt h\rfloor$. Freeze $\phi$ on each block with
error $O(d/\sqrt h)$ and use uniform rotation averaging. The last
incomplete block costs $O(h^{-1/2})$. This is uniform in $z,v$.
The integral with its prefactor is $J_d(-v/\gamma)/d$.

Its unrestricted maximum is at $v=-\gamma d/2$. For bounded paths
with $M\le H$ a contributing $r$ is at most $\tau+O_H(1)$.
Indeed, after the finite transient and one turn on the cycle a hit
would have a predecessor in its forbidden interval. If $q$ has a
finite limit, the stopped clock law gives
$$
 \xi+\gamma(\tau-cm)/\sqrt L=o_{\Pr_*}(1).
$$
Here the cut has index $m/\mu+o(m)$ and is before the minimum
with high probability by its $L^{2/3}$ margin. Continuity in
[descent (2)](../ternary-entrances/descent.md) gives the cancellation
also when $L=t<cm$ and $cm-t=O(\sqrt L)$.
Thus $v\le-\gamma q+o_{\Pr_*}(1)$ on these paths. The constrained
maximum is $J_d(a)/d$ up to vanishing error by the bounded derivative
of the integral. If $q\to+\infty$, tightness gives $v\to-\infty$
on contributing bounded paths in the sense of an upper bound, so
their normal factors vanish. For $q\to-\infty$ use the unrestricted
bound. Paths with $M>H$ cost at most $\mu P\phi(0)\Pr_*(M>H)+o(1)$
in the normalised comparison. Send $H$ to infinity.

**Lower bound when $u=t-h/2\le cm$.** Use all integers through
$Y=2^{m-u/c+u^{1/4}}$. For each $i$ the log ceiling is
$m-L_i/c+O(\sqrt{L_i})$. As in (W), the $L_i^{2/3}/c$ margin in
atoms §3.1 dominates this enlargement and the discarded errors.
Thus (2) applies with first visits and no minimum restriction.
The first crossing on the log sample has
$r=u-\xi\sqrt L/\gamma+o_{\Pr_*}(\sqrt L)$ by atoms §4 applied
at $\lfloor u\rfloor$ and (8). It lies in every comparison window
with high probability. Now all terms are present, $v=-\gamma d/2+
o_{\Pr_*}(1)$, and the same averaging gives equality in the bound.

**Lower bound when $u>cm$.** For fixed positive integer $H$ put
$$
 k=\lfloor u-cm\rfloor+\lceil L^{1/4}\rceil,\qquad
 B_{H,k}=\{T^k e:1\le e\le H\}.
$$
This finite construction uses no test of eventual behaviour.
For large $k$, the bounded seeds give cycle points in a fixed finite
set. The other seeds give points whose entire future stays above
$H$, since an unbounded positive path has no repetitions. Therefore
atoms (4) holds for each date and we may use the restricted
first-visit comparison (3). On $M\le H$ the first visit satisfies
$$
 r=\begin{cases}
 \tau+O_H(1)&\text{on bounded paths},\\
 \tau+k+O_H(1)&\text{on escaping paths}.
 \end{cases}                                                       \tag{R}
$$
In the first case, the cycle contains $T^k M$. A cycle hit before
the minimum can precede it by at most one period. In the second
case, no target on the path can occur before the minimum, and
$T^k M$ is reached by $\tau+k$. If the earlier hit is $T^k e$,
then $T^j M=T^k e$ for $j=r-\tau$. For each pair $M,e$ the
difference $j-k$ is unique whenever there is a meeting, because
neither orbit repeats. Only finitely many pairs occur. This proves
(R), even if different seeds merge at very different times.

On the escaping part of $M\le H$, (R) gives $v=-\gamma d/2+
o_{\Pr_*}(1)$ and the hit lies in every comparison window with high
probability. On the bounded part the corresponding value is
$-\gamma q+o_{\Pr_*}(1)$ for bounded $q$. If $q\to+\infty$, omit
the bounded part, whose proposed normalised contribution tends to
zero. Average as above and let $H\to\infty$ **after** the large
sample limit. This proves the matching bound for bounded $d$.

**When $d\to\infty$.** If $u\le cm$, then $u\asymp t$, and the
first crossing of the same $Y$ occurs at $u+O_{\Pr}(\sqrt u)$
under ordinary sampling. For the full interval one may truncate
the start to $(3^{-J}N,N]$ and apply the log-sample argument on
each of the $J$ proportional intervals, changing log heights by
$O_J(1)$, then let $J$ grow. The window captures probability
tending to one. If $u>cm$, every bounded path with $M\le H$ has
its last new visit by $\tau+O_H(1)$. The upper bound from these
paths is their limiting mass times $1-\Phi(\gamma(q-d))+o(1)$.
This follows from the joint clock law, also at moving endpoints by
continuity. The target $B_{H,k}$ attains that bound by (R) since
$q>d/2\to\infty$. It also captures the retained escaping mass
since their visits are centred at $u$ with fluctuations
$O_{\Pr}(\sqrt{cm})$. Let $H$ increase. These are precisely the
two terms in (G) up to $o(1)$, completing the subsequence argument.

### Two consequences of the construction

**A small list of targets.** In the case $u>cm$, compute the best
of $B_{H,k}$ for $1\le H\le\lfloor m\rfloor$. This attains (G) up
to the stated error. For each fixed $H$ it eventually does at least
as well as that choice, and the upper bound applies to any choice.
This avoids assuming (R) is uniform for a growing seed set. In
particular, taking just $H=\lfloor m\rfloor$ would need another
argument, since enlarging a target may bring its first hit too early.

**A test for an individual seed.** In the $5m$ example above choose
any fixed $e$ and the single target $y_N=T^k e$. Then
$
 \lim_{N\to\infty}
 \frac{\Pr(t-h<\tau_{\{y_N\}}\le t)}{2\Phi(\gamma/2)-1}
 =\begin{cases}
 0 & \text{if the orbit of }e\text{ is bounded},\\
 d_{[e]} & \text{otherwise},
 \end{cases}
$
where $d_{[e]}$ is the natural density of starts whose paths
eventually meet the path of $e$. Indeed no other component can hit
this target. On truncating to any fixed finite range of minima, a
bounded path in the component hits this cycle point at
$\tau+O_{e,H}(1)$ for large $k$. On an escaping path in the component
the first hit is at $\tau+k+O_{e,H}(1)$ by the fixed meeting
offset in (R). Apply the ordinary joint clock law, then remove the
truncation. This argument needs neither the atom comparison nor the
optimiser. Positivity of $d_{[e]}$ uses the predecessor estimate
in [the main draft §2](../cutoff-paper/manuscript.md).

### A single moving value suffices to test boundedness

For $(t-cm)/\sqrt m\to+\infty$ let
$A_1=\sup_y\Pr(\tau_{\{y\}}=t)$. If every orbit is bounded then
$\sqrt m\,A_1\to0$. Use the bounded-path argument above for just
one date in atoms (2), bounding $p$ by $P$ without any averaging.
It gives the same conclusion for the supremum over all sets.

Conversely, an escaping component has positive density by the
predecessor input in [the main draft §2](../cutoff-paper/manuscript.md).
By tightness some fixed escaping minimum $e$ has positive limiting
mass. For a sufficiently large fixed $C$, a positive mass has
$M=e$ and $|\tau-cm|\le C\sqrt m$. Some date $j$ in this interval
therefore has mass $\gg1/\sqrt m$ with this minimum. Take
$y=T^{t-j}e$. All these starts first hit $y$ at $t$, since a
repetition would preclude escape. Thus $\liminf\sqrt m\,A_1>0$.
This uses no estimate for the distribution of accumulated corrections.
Neither test distinguishes the usual cycle from other bounded cycles.

### Checks and limits

The final part of the [transcript](first_windows.txt) checks 1,001
delays on a toy map with cycles of lengths two and three and three
seeds entering the same infinite ray at different offsets. This
tests the deterministic step in (R) on constructed examples only.
For eight Collatz windows the script compares the threshold ($k=0$)
or best image among $H\le m$ ($k>0$), a direct count of the best
single value, and the unrestricted optimum. At $N=4096$, $t=64$,
$h=7$, they capture 227, 322 and 425 starts respectively. The
construction can be far from optimal in finite samples.

**Checks still needed.** Test the simultaneous cuts, enlarged
ceiling, phase jumps, (R), order of limits and the finite optimiser
independently. The full fixed-date envelope after the centre in
atoms §§5–6 is a separate question. No novelty claim is made here.
