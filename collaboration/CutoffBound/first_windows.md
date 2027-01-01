# How concentrated can the first visit to one set be?

1 January 2027 · Working calculation for [first visits](atoms.md), separate
from the [reviewed paper](../cutoff-paper/manuscript.md). Unreviewed.
[Finite optimiser](first_windows.py) · [Output](first_windows.txt)

The sharp bound at a single date asks how to choose a target set for
that date. Suppose we want the **same** set to work on several dates.
Adding the separate optima loses a constant factor even for two dates.
Below is a proposed extension using only the early part of the argument
in atoms §§2–4, including its inputs. No information on late escape
components, and no numerical bound for a specific orbit, is needed.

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

**Review priorities.** Check the simultaneous use of (2) and (8),
the expanded ceiling in §3.1, the direction of the phase inequality,
and the finite optimisation separately. The theorem here ends at the
centre of the transition. Extending it to later dates would require
a new treatment of the common escaping ray in atoms §§5–6.
