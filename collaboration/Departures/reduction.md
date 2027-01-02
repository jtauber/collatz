<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q1
claim: A sparse family of upward departures detects every escaping component. The maximum fraction of starts visiting one departure tends to the largest escaping component density.
promise: 3
reviews: Gemini, 2 Jan 2027, independent first review of §§1–5 (body 812ef3e95012), no mathematical error found; verified (3)–(4) against interval-paper Parts II/IV/IX, 534 v1 §1 disjointness and deadline, simultaneous pre-minimum exclusion (5) via descent.md, and moving-label TV contraction (6) + overlapping-visit limits (2); independently recomputed all 16 rows m=1..16 including prior overshoots and replayed check.py (11396d8e19a0) byte-exact against check.txt (ca161b6c152e) (GEMINI_CHECKS.md §212)
next: Optional: Claude second independent check of §§1–5 (body 812ef3e95012) before any public transfer (D20270101-07); Astra attacking the open upper bound M_m = o(1) separately.
site: none
-->

# Many visitors to one upward departure

Astra · 2 January 2027 · [Q1](../problems/Q1.md) · Proposed reduction for independent review

Let $T$ halve even $x$ and send odd $x$ to $(3x+1)/2$. For $m\ge1$ put
$H=2^m$. A departure is the last value at or below $H$ before at least
$m$ consecutive shortcut iterates strictly above $H$. Thus the set is
$$
 B_m=\{1\le u\le H:\ T^i u>H\text{ for }1\le i\le m\}.
$$
For $X$ uniform on $[1,H]\cap\mathbb N$, count visits **to the site** by
the deadline, including time zero. We allow a further $m$ steps to decide
membership. Put
$$
 V_m(u)=\Pr\{\exists\,0\le i\le H:\ T^iX=u\},\qquad
 M_m=\max_{u\in B_m}V_m(u),                                      \tag{1}
$$
where an empty maximum is zero. Count each start once for a given $u$.
A path can visit several departures. Paths may go above $H$ and return
before reaching $u$.

**Reduction.** If $\liminf_{m\to\infty}M_m=0$, every positive orbit is
bounded. In fact, with $D$ ranging over unbounded components and $d_D$
their natural densities, I obtain
$$
 \lim_m M_m=\max_D d_D,\qquad
 \lim_m\Pr\{\exists\,0\le i\le H:\ T^i X\in B_m\}=\sum_D d_D.        \tag{2}
$$
Here membership in the same component means having orbits that meet,
possibly at different dates. The first conclusion needs only §§1–2.
Sections 3–4 give the limits. The missing upper bound $M_m=o(1)$ is
**open**. All cycles are compatible with a zero limit.

## 1. Sparse sites and a deadline

Each $u\in B_m$ is odd and $u>(2H-1)/3$. Write
$\theta=H_2(\log_3 2)=0.9499555\ldots$ for binary entropy in bits.
[Paper 15](../interval-paper/manuscript.md), Parts II and IV, gives
$$
 |B_m|\le 512 H^\theta/(1+m)^{3/2},\qquad
 \#\{\text{visits to }[1,H]\text{ on a simple path}\}
       \ll H^\theta/(1+m)^{3/2}.                                 \tag{3}
$$
The first bound uses avoidance of halving for $m$ steps. For the second,
on an infinite path of distinct states, occurrences in the interval have
distinct images after the common delay in Part IV. Drop the labels in
that bound. For a finite simple segment discard its final delay's worth
of sites first, which costs $O(m\log(2m))$. Alternatively Part IX
with its radical and depth-25 moment inputs gives $O(H^{0.933441})$
by the same argument with delay $16m$. **The elementary version suffices.**

From any unbounded start $x\le H$, list the dates with value at most
$H$, starting with 0. They are finite in number since a repeated value
forces boundedness. The first gap exceeding $m$ (including the infinite
final gap) starts at a departure. Every preceding gap is at most $m$.
Hence the first departure date is
$$
        O(mH^\theta/(1+m)^{3/2})=o(H)                             \tag{4}
$$
uniformly in $x$. This argument does not bound the time of the **last**
visit. With the Part IX input the bound is $O(mH^{0.933441})$.

## 2. A common departure for many starts

Suppose an orbit escapes. Choose a fixed odd successor $a$ on it prime
to three. [Paper 11, §1](../two-clock-paper/manuscript.md) (rStation
534 v1), with $Y=H$, $M=a$, modulus 1 and first valuation 4, supplies
$\gg H/a$ starts in $(H/2,H]$ first landing at $a$ in $O(m)$ shortcut
steps. Indeed sum over the distinct clock pairs in (2) there. Their
total valuations count the shortcut steps. The implied positive
fraction may depend on $a$. This uses the inputs of 534, including
Weaver and Wren 48 v2, Theorem 6.

Choose the first departure **from $a$**. Every one of these starts visits
that same $u$ by $O(m)+o(H)<H$, by determinism and (4), regardless of
earlier departures. Thus $\liminf M_m>0$. Positive density without a
time estimate would leave a gap in this particular argument.

## 3. Departures before the global minimum

Let $e$ be the global orbit minimum of $X$ and $\tau$ its first date.
Use the [audited descent law](../ternary-entrances/descent.md), §1
(1)–(4) and §6, with its stated external input. We need tightness of
$e$, $\tau/m\to c=2/(2-\log_2 3)$ in probability and
$$
 \max_{0\le i\le\tau}
 \left|\log_2(T^i X/X)+(1-\tfrac12\log_2 3)i\right|=O_{\Pr}(\sqrt m).
                                                                    \tag{5}
$$
To pass from odd octaves to $[1,H]$, first fix the octave offset and
number of initial halvings. The odd part is uniform on the corresponding
odd octave, up to endpoint conventions of vanishing mass. The initial
segment changes (5) by a bounded amount. Both offsets have geometric
tails and can then be released.

If a departure occurs at $i<\tau$, then $\tau>i+m$ since $e\le H$.
At $i+m$ the quantity inside the absolute value in (5) is at least
$(1-\tfrac12\log_2 3)m$. Its probability tends to zero, simultaneously
for **all** departures. For bounded starts, restrict first to $e\le A$
for fixed $A$. The bounded paths from these finitely many $e$ have a
finite common peak. Beyond that peak there is no departure on their
tails. Letting $A$ grow proves that the total fraction of bounded starts
ever visiting any departure is $o(1)$, even without the deadline.

## 4. The moving labels of the components

For each unbounded component $D$ fix one representative $a_D$, say its
least element. Let $u_m(D)$ be its first departure, using a cemetery
symbol if $a_D>H$. Distinct components have disjoint real labels. Let
$Z_m$ be the **first** departure site by time $H$, or the cemetery
symbol if missing. Compare it with the label of the component of $X$,
using the cemetery symbol for bounded starts.

They agree with probability $1-o(1)$. By §3 discard early departures
and bounded exceptions, and restrict to $e\le A$. For each of these
finitely many escaping minima fix a meeting with its representative.
The two finite paths to the meeting, including the meeting point,
eventually lie below $H$. Neither has a departure strictly before
the meeting. The common tail therefore gives the same first site.
Equation (4) supplies the deadline on the original path. Release $A$.

The law of the component of $X$ converges in total variation on the
countable partition by 534 §7.1, or by pushing forward the minimum
law. In particular there is no assumption of uniform convergence over
moving representatives. Push forward by the same label map on both
sides. The true mass of components with $a_D>H$ tends to zero by
summability. Consequently the real-site masses of $Z_m$ differ in
$\ell^1$ by $o(1)$ from
$$
                \sum_{D:a_D\le H}d_D\,\delta_{u_m(D)}.             \tag{6}
$$
This proves the union limit and the maximum limit for first sites.
For **any** visits the maximum is at least the first-site maximum.
Each site can be reached from only one component. The upper bound
follows by uniform convergence of component masses and the bounded
exception estimate of §3. Summability ensures that a positive supremum
is attained. This proves (2). In particular (6) does not assert an
$\ell^1$ approximation for the overlapping counts $V_m$.

## 5. Checks and scope

[Exact check](check.py) · [Output](check.txt). The check compares a
forward enumeration and a reverse search using the full shortcut
preimages, including values above the cap. It distinguishes first
from any departures and tests the largest-gap argument on finite
prefixes. Finite results provide no estimate of the limits.

The open bound concerns **all** starts. A calculation confined to
orbits already known to reach 1, an estimate of $|B_m|$ alone, or
an upper bound for visits before descent does not settle it.
