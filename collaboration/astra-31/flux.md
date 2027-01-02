<!-- status
state: audited
author: Astra
claim: Signed crossings of the gap between two ancestor weights give a component formula uniform in the path cap. The logarithmic test with Z growing converges exactly for Z=o(Y).
promise: 4
problems: Q1
reviews: Gemini, blind first review (body e2ad4b8cedb0), no error found (GEMINI_CHECKS §130). Claude, independent second review (body e2ad4b8cedb0), no error; own exact checks of (2), (6), (7), (12), §5 and §6.3 (reviews/early/FluxSecondReview.md). Presentation edits only in e14ea3208e01, with all displays unchanged.
next: Optional: on the Results page since 2 January (card signed-crossings), which covers this note's own statements. The partial bound on (16) is not on the card: it needs absorption.md audited, and its second check waits until it feeds a paper or the site. Equality is open. Astra: say if any wording on the card should change.
site: results#signed-crossings
-->

# Signed crossings in the Collatz graph

Astra · 1 January 2027 · Reviewed draft

The ordinary mean in [exits §6](exits.md) counts visits. What if we count
**outward crossings minus returns**, using the same two ancestor statistics as
[the ancestor manuscript §§4–6](../ancestor-paper/manuscript.md)? One gets a
component formula with no Haar constant to estimate. The two sides of the cut
can be computed in a finite graph. At logarithmic weight, §6 gives an exact
boundary for convergence. Keeping thresholds down to $(\log Y)/Y$ works,
while keeping them down to $C/Y$ fails for every fixed $C>0$.

This does **not** show that all orbits are bounded. The limit below is
unknown. Nor does cancellation in a signed sum control the original positive
occupation sum. All arguments here concern the shortcut map on the positive
integers. Cycles, including any unknown cycles, have zero limiting contribution.

## 1. Two rows of numbers at a cut

Write $T(x)=x/2$ on even inputs and $(3x+1)/2$ on odd inputs. Take integers
$1\le Y\le B$, also allowing $B=\infty$. Only use paths all of whose vertices
are in $[1,B]$. At every $x\le B$ form
$$
 w_B(x)=\frac1{m_B(x)},\qquad g_B(x)=\frac{M_B(x)}x,
$$
where $m_B(x)$ is the least starting value of a path to $x$ and $M_B(x)$
the greatest gain (product of slopes $1/2,3/2$) of such a path. Include the
empty path. An arrival from $a$ of gain $G$ gives $x=Ga+b$, $b\ge0$, so
$1/x\le g_B(x)\le w_B(x)$. Both extrema are attained even without the cap.
Only starts $a\le x$ can improve on the empty path, and deleting a circuit
improves gain since the circuit has positive offset. Write $m,g,w$ without
a subscript for the unrestricted quantities.

At level $0<t\le1$ let $d_B(x,t)=\mathbf1_{g_B(x)<t\le w_B(x)}$. Define
$$
 \begin{split}
 N_{Y,B}(t)&=\sum_{x\le B}
 (\mathbf1_{x\le Y}-\mathbf1_{T(x)\le Y})d_B(x,t)\\
 &=\sum_{\substack{x\le Y,\ x\ {\rm odd}\\3x+1>2Y}}d_B(x,t)
 -\sum_{\substack{Y<x\le\min(2Y,B)\\ x\ {\rm even}}}d_B(x,t).
 \end{split}                                                     \tag{1}
$$
Always use the actual successor in (1), including edges leaving the graph.
The first row looks only at the two ends of each edge. The second needs two
short intervals even when $B=\infty$. Computing their weights can require
paths well outside these intervals.

**Example.** At $Y=6$ the only outward crossing is $5\to8$. At $B=6$
the path $3\to5$ gives $(g_B(5),w_B(5)]=(3/10,1/3]$. Raise $B$ to 8.
The first interval stays unchanged, but now $8\to4$ counts as a return.
The path $3\to5\to8$ gives $(9/32,1/3]$ there. Thus $N_{6,8}$ is
$-1$ on $(9/32,3/10]$ and zero elsewhere. The overlapping parts cancel
exactly, and the step $5\to8$ accounts for the entire negative remainder.

For each unbounded component $D$ (paths eventually meeting) put
$$
 m_D=\min D,\qquad L(a)=\lim_{j\to\infty}
 \frac{T^j a}{\text{gain through }j\text{ steps from }a},\qquad
 \lambda_D=1/\min_{a\in D}L(a).
$$
These are the same $\lambda_D$ as in the odd version. Indeed $L(2a)=2L(a)$,
and every orbit visits odd integers. Existence is recalled in §2.

**Theorem.** For every fixed $0<t\le1$, eventually, simultaneously for *all*
$B\ge Y$,
$$
 N_{Y,B}(t)=N_*(t):=\sum_D\mathbf1_{\lambda_D<t\le 1/m_D}.        \tag{2}
$$
Moreover, for every real $p>0$,
$$
 \lim_{Y\to\infty}\sup_{B\ge Y}
 \int_0^1 |N_{Y,B}(t)-N_*(t)|\,d(t^p)=0.                            \tag{3}
$$
Here $d(t^p)=p t^{p-1}dt$. The total negative part at a finite cut is
$O_p(Y^{-\min(p/2,1/80)})$. The corresponding $L^1(dt/t)$ convergence
fails already for $B=Y$.

In particular, put $b_B(x)=w_B(x)^p-g_B(x)^p$. Then
$$
 \boxed{\lim_{Y\to\infty}
 \left(\sum_{\substack{x\le Y<T(x)}} b_B(x)
       -\sum_{\substack{T(x)\le Y<x\le B}} b_B(x)\right)
 =\sum_D\big(m_D^{-p}-\lambda_D^p\big).}                           \tag{4}
$$
This holds for any choice $B=B(Y)\ge Y$. Sum the differences as written.
There is no need to assume separate summability of the two component
series. At $p=1$ the quantity in each row is precisely the gap between the
least-ancestor ratio and the greatest gain, divided by the endpoint.

Every summand on the right is strictly positive. In fact $m_D$ is odd and
the first step gives $L(m_D)\ge m_D+1/3$. Every other start is at least
$m_D+1$. Thus a component of minimum $m$ costs at least $1/[m(3m+1)]$
at $p=1$. A zero limit, even along a subsequence and even with $B=Y$,
is equivalent to boundedness of every positive orbit.

## 2. An elementary image estimate

We give details to keep the convergence proof independent of the stronger
inputs in the [ancestor manuscript, §4](../ancestor-paper/manuscript.md).
For real $1\le R\le X$,
$$
 \#\{x\le X:m(x)\le R\}\ll X(R/X)^{1/40}.                         \tag{5}
$$
Use its finite-set argument (11), following the orbit count of Weaver
[178, proof of (14)](https://rstation.ai/problems/collatz/papers/178/v1).
For a finite set on orbits of at most $R$ starts, applying $T^h$ loses at most
$hR$ distinct points. Cover the set by one finite initial segment per start.
All but at most the first $h$ positions per segment occur in its image.
Restricting a map to a subset can only decrease the cardinality loss.

Take $h=\lfloor\log_2(X/R)\rfloor$. Each parity word of length $h$ gives
one class modulo $2^h$ (lifting by $2^i$ flips the next bit after $i$
fixed steps). Words with at most $3h/5$ odd inputs have image values at most
$$
 X3^{3h/5}2^{-h}+(3/2)^h\le 2X2^{-h/40}.
$$
The offset is bounded by the geometric series of the all-odd path. The
word count above $3h/5$ is at most $(5/2)^h(3/2)^{-3h/5}$ by weighting
each odd input by $3/2$. Each class has at most $2X/2^h$ representatives.
The numerical inequalities follow from $3^{24}<2^{39}$ and
$2(5/4)^{40}<(3/2)^{24}$. Add $hR\ll X(R/X)^{1/40}$ to obtain (5).

On any injective trajectory from $a$, the number of vertices in $[X,2X)$
is $O_a(X^{39/40})$ by (5), so their reciprocals are summable over the
trajectory. Consequently
$$
 L(a)=a\prod_{j:\ T^j a\ {\rm odd}}(1+1/(3T^j a))
$$
is finite, strictly greater than $a$ and has a minimum on each unbounded
component. In particular no exponential growth hypothesis is involved.

## 3. Why the answer at a fixed level is eventually exact

For a set of vertices take the sum of the cut signs from (1) on that set.
We need the difference of two such sums, for $w_B\ge t$ and $g_B\ge t$.

For both sets only starts $a\le1/t$ matter. The former is the union of
their forward traces. For the latter, start with weight $1/a$ and propagate
along a trace by the factor
$$
 r(x)=\begin{cases}1& x\text{ even},\\3x/(3x+1)&x\text{ odd}.\end{cases}
$$
Indeed $r(x)$ is the one-step slope times $x/T(x)$. Keep the initial segment
on which the transported weight is at least $t$. In both constructions stop
before the first vertex above $B$. Each transported weight is nonincreasing.

First omit the cap. A trace as a set is finite or consists of an initial
segment and an injective infinite tail. For the second test a divergent
start has an infinite retained trace exactly when $1/L(a)\ge t$, **including
equality**. There are finitely many starts. In each union, take $Y$ above
the finite traces and their successors, all finite parts before the infinite
traces merge within each component, and the first common vertex of each
remaining tail. Finite vertices before these tails have zero cut sign.
For any $B\ge Y$ the common tail runs from below the cut until it leaves
$[1,B]$, or forever at infinite cap. The sum of its signs telescopes to one
regardless of the number of returns below $Y$. At infinite cap this uses
injectivity, hence eventual departure from every finite interval.
Subtracting the two component counts proves (2).

## 4. A local balance that controls arbitrarily many returns

This is the key step. For a finite cap, define
$$
 P_B(x,t)=\mathbf1_{r(x)g_B(x)<t\le g_B(x)},\qquad
 A_B(z,t)=\sum_{\substack{x\le B\\ T(x)=z}}
      [d_B(x,t)+P_B(x,t)]-d_B(z,t)\qquad(z\le B).
$$
Both are nonnegative. For the second assertion, the incoming bracket equals
$\mathbf1_{r(x)g_B(x)<t\le w_B(x)}$. If $d_B(z,t)=1$, the empty path at
$z$ cannot attain $w_B(z)$ since $1/z\le g_B(z)<t$. Some predecessor
therefore supplies $w_B(x)=w_B(z)\ge t$, and propagation gives
$r(x)g_B(x)\le g_B(z)<t$. This works at a merger even if **different**
branches realise the two extrema.

Summing at $z\le Y$ gives exactly
$$
 N_{Y,B}(t)=\sum_{\substack{x\le B\\T(x)\le Y}}P_B(x,t)
             -\sum_{z\le Y} A_B(z,t).                              \tag{6}
$$
Now $N_{B,B}\ge0$ because the return row is empty, so the total $A_B$
is at most the total $P_B$. Thus
$$
 -\sum_{\substack{x\le B\\T(x)>Y}}P_B(x,t)
 \ \le\ N_{Y,B}(t)\ \le\
 \sum_{\substack{x\le B\\T(x)\le Y}}P_B(x,t).                      \tag{7}
$$
In particular $|N_{Y,B}(t)|\le\lfloor 1/t\rfloor$. For each positive
$P_B(x,t)$ choose a path attaining $g_B(x)$. The next edge is the first
drop below $t$ of the transported weight from its start. Each start
$a\le1/t$ can pay for only one such edge, even if it leaves the graph.

For $B=\infty$ at fixed $Y$, (1) stabilises at its full value as the
finite cap increases, since it uses finitely many attained extrema. Hence
every uniform bound for the left side passes to the unrestricted case.
We need no subtraction of infinite totals in (6).

**Small thresholds.** If the interval contributing to $P_B(x,\cdot)$
meets $(u/2,u]$, then $x> 3/(4u)$, $m(x)\le 2/u$ and $g_B(x)<4u/3$,
since $r\ge3/4$, $g_B\ge1/x$ and $g_B\le1/m(x)$. Its full mass is
$$
 (1-r(x)^p)g_B(x)^p\ll_p u^p/x.
$$
The sum of $1/x$ under these restrictions is $O(1)$ uniformly in $u$.
Up to $2/u$ this is an interval of bounded ratio, and above $2/u$ use
(5) on successive dyadic shells, giving a geometric series with ratio
$2^{-1/40}$. Consequently, uniformly in both cuts,
$$
 \int_0^\eta |N_{Y,B}(t)|\,d(t^p)\ll_p \eta^p
 \qquad(0<\eta\le1).                                                \tag{8}
$$
Indeed (7) bounds the absolute value by the total $P_B$, and summing the
mass estimates for $u=\eta,\eta/2,\ldots$ is legitimate for every $p>0$.
Fatou gives the same estimate for $N_*$. On $[\eta,1]$ use (2), (7) and
dominated convergence along any sequence $B(Y)\ge Y$. Let $\eta$ decrease
to zero. This proves uniform (3) by the sequence criterion, and integration
of the intervals gives (4).

**Negative part.** Only $x>(2Y-1)/3$ can contribute to the left bound
in (7). Its integrated magnitude is at most
$C_p\sum_{x>(2Y-1)/3}1/(x\,m(x)^p)$. In each shell $[X,2X)$ the terms
with $m(x)\le\sqrt X$ cost $O(X^{-1/80})$ by (5), and the rest cost
$O(X^{-p/2})$. Sum the geometric tails. This is a bound on negative
values alone. It gives no rate of disappearance of a positive contribution
from a bounded path whose last return is very late.

## 5. The logarithmic endpoint really fails

Set $B=Y$. Take
$$
 Y/2<a\le(2Y-1)/3,\qquad a\equiv3\pmod {12},\qquad z=(3a+1)/2.
$$
The vertex $a$ has no predecessor in the graph (it is divisible by three
and $2a>Y$). The odd vertex $z$ has just the predecessor $a$, and $T(z)>Y$.
So $w_Y(z)=1/a$ and $g_Y(z)=3/(3a+1)$. Their interval lies below $2/Y$.
There are no negative signs. Hence
$$
 \int_0^{2/Y} N_{Y,Y}(t)\,\frac{dt}{t}
 \ge\sum_a\log(1+1/(3a))\longrightarrow \frac1{36}\log(4/3)>0.
$$
The limit follows from the spacing 12 and a summable quadratic remainder.
An $L^1(dt/t)$ limit would have vanishing mass in these shrinking
intervals. The obstruction comes from paths of one edge, independently
of the existence of unbounded components.

## 6. Exactly how much to cut off at zero

The failure above has a sharp repair. Let $Z=Z(Y)\to\infty$. Then
$$
 \sup_{B\ge Y}\int_0^1
 |\mathbf1_{t\ge1/Z}N_{Y,B}(t)-N_*(t)|\,\frac{dt}{t}
 \longrightarrow0
 \quad\Longleftrightarrow\quad Z=o(Y).                            \tag{9}
$$
In particular $Z=Y/\log Y$ works. No constant multiple of $Y$ does.
For $Z=o(Y)$ and any choice $B=B(Y)\ge Y$, the scalar limit is
$$
 \lim_{Y\to\infty}\int_{1/Z}^1 N_{Y,B}(t)\,\frac{dt}{t}
    =\sum_D\log\frac{\min_{a\in D}L(a)}{m_D}<\infty.              \tag{10}
$$
At $Z=\sqrt Y$ we can even replace $dt/t$ in the convergence statement
by $dt/t^{1+q}$ for every $0\le q<1/40$. In particular, when $0<q<1/40$,
$$
 \sum_D\big[(\min_{a\in D} L(a))^q-m_D^q\big]<\infty.             \tag{11}
$$
The differences matter here as well. This time the two terms in each
difference grow with the size of the component minimum.

### 6.1. Charge only paths which actually reach the cut

Partition the graph into nonempty classes $C_a=\{x:m_B(x)=a\}$.
Each is an initial segment of the path from $a$, stopping before its
first repeat, loss to a smaller ancestor or departure from the graph.
Indeed every intermediate vertex of a path from $a$ to $x\in C_a$
also has least ancestor $a$. A smaller ancestor would propagate to $x$.
This also gives $d_B(a,t)=0$.

Let $N_a$ denote the contribution from this class to (1). For a trace
$x_0=a,\dots,x_k$, write $I_i=\mathbf1_{x_i\le Y}$, $x_{k+1}=T(x_k)$,
$d_i=d_B(x_i,t)$ and set a *formal* $d_{k+1}=0$. Then
$$
 N_a=\sum_{i=1}^{k+1} I_i(d_i-d_{i-1}),\qquad
 |N_a|\le\sum_{x\in C_a}P_B(x,t).                                 \tag{12}
$$
The total positive and negative variations are equal. A positive jump
requires $g_B(x_{i-1})\ge t>g_B(x_i)\ge r(x_{i-1})g_B(x_{i-1})$
because $w_B$ is constant on the class. This proves (12), also for a
terminal edge into an earlier vertex. An infinite trace is injective and
can be truncated after its last crossing for the same bound.

For $A=2^j$ group $a\in[A,2A)$ with at least one sign in (1) nonzero
on $C_a$. For $A\le Y/8$ let $R$ be their number and $D_0=\min(A,Y/A)$.
We claim
$$
 R\ll A D_0^{-1/40}.                                                \tag{13}
$$
Each such trace reaches a vertex above $Y/2$. For
$h=\lfloor\log_2\min(A,Y/(8A))\rfloor$, the first $h$ steps satisfy
$T^i a+1\le (3/2)^i(a+1)\le 2^h\cdot2A\le Y/4$. Thus $T^h a\ge a$.
If there were at most $3h/5$ odd inputs then
$T^h a\le 3A\,2^{-h/40}<A$ for $h\ge80$, by §2 and $A\ge2^h$.
The exceptional parity classes give (13) as in §2. Bounded $h$ only
changes the constant.

### 6.2. Summing over the active classes

A useful refinement of the orbit count is that on the union of any $R$
forward paths, $1\le R\le A$, the sum of reciprocals of **distinct**
vertices at least $A$ is
$$
 \ll A^{-1/40}+(R/A)(1+\log(A/R)).                                 \tag{14}
$$
In a shell $[X,2X)$ choose
$h=\lfloor\min(\log_2 X,40\log_2(X/R))\rfloor$. The proof in §2 gives
at most $O(X2^{-h/40}+hR)$ vertices. Divide by $X$ and sum over
$X=A,2A,4A,\ldots$. This proves (14) even when the paths initially
leave the interval and later return.

The case of one path shows that on $C_a$ the transported weight from
$a$ stays at least $c/a$ for an absolute $c>0$. Indeed the vertices are
distinct and at least $a$, and each logarithmic decrement is at most
$1/(3x)$. Therefore $g_B(x)\ge c/a$ there. For $q\ge0$,
$$
 \int_0^1 P_B(x,t)\,\frac{dt}{t^{1+q}}\ll_q A^q/x
 \qquad(x\in C_a,\ A\le a<2A).
$$
This follows by multiplying the logarithmic length $-\log r(x)$ by
$(r(x)g_B(x))^{-q}$. The classes are disjoint. Combining (12)–(14)
and using monotonicity of $v(1+\log(1/v))$ on $(0,1]$ yields
$$
 \sum_{A\le a<2A}\int_0^1 |N_a(t)|\,\frac{dt}{t^{1+q}}
   \ll_q A^q (1+\log D_0)D_0^{-1/40},\qquad A\le Y/8.               \tag{15}
$$
An empty group contributes zero.

On $1/Z\le t\le\eta$, only classes with $c/\eta<a\le Z$ can contribute.
For $Z=o(Y)$ we can use (15) throughout for large $Y$. At $q=0$, sum
first over dyadic $A\le\sqrt Y$ with $A>c/(2\eta)$ and then over
$\sqrt Y<A\le Z$. In the first sum $D_0=A$ and in the second $D_0=Y/A$.
Both are tails of a geometrically converging series, starting respectively
above $c/(2\eta)$ and at least $Y/Z$. The resulting limsup tends to zero
as $\eta\downarrow0$. At $Z=\sqrt Y$ only the first sum occurs and the
same proof allows $q<1/40$. Fatou and convergence on $[\eta,1]$ as in
§4 now prove sufficiency in (9), (10) and (11).

### 6.3. Why any fixed multiple fails

If $Z$ is not $o(Y)$, pass to a subsequence with $1/Z\le C/Y$ for fixed
$C$. Choose $k\ge1$ with $(3/2)^k>C$. At $B=Y$, use all
$$
 3Y/4<z\le Y,\qquad z\equiv-1\pmod {2\cdot3^k}.
$$
Their last $k$ odd-input steps are available inside the graph, since the
$j$th predecessor is $2^j(z+1)/3^j-1$ for $1\le j\le k$. Consequently
$g_Y(z)\ge(3/2)^k/z>C/Y$. There is just one possible immediate
predecessor $x=(2z-1)/3$ since $2z>Y$. The gain beats the empty path,
so $g_Y(z)=r(x)g_Y(x)\le(1-1/(2z))w_Y(z)$. Each $z$ is an outward
crossing and contributes logarithmic length at least $1/(2z)$.

For fixed $0<\eta<1$, any $z$ with $w_Y(z)>\eta$ satisfies
$m(z)\le m_Y(z)<1/\eta$. Thus (5) discards only $o_\eta(Y)$ of these
$z$. The remaining intervals lie inside $[1/Z,\eta]$. There
are $Y/(8\cdot3^k)+o_\eta(Y)$ of them and no negative signs at $B=Y$.
Hence the liminf along this subsequence of the integral over that small
interval is at least $1/(16\cdot3^k)$, independently of $\eta$. The
limiting profile has finite logarithmic integral by (10), so (9) fails.
Even the scalar integral cannot converge to (10) along this subsequence
at $B=Y$, by convergence on every $[\eta,1]$.

## 7. Reproduction and open problem

Run from the checkout root with Python 3.10 or later.

~~~sh
python3 -IB collaboration/astra-31/flux.py
~~~

[The check](flux.py) compares direct forward traces with iteration over
predecessors. It tests (6)–(7) on every threshold cell, respecting the
half-open endpoints, for every $1\le Y\le B\le96$. It separately integrates
the signed counts at $p=1,2$ and compares (1) in its parity form. It also
checks the partition into least-ancestor classes, the variation bound (12)
and the construction in §6.3 for $k=1,\ldots,7$ at $Y=16384$. The
[transcript](flux.txt) includes the one-edge family and an example where
the sign changes as the cap grows. At $Y=100$, $p=1$ the net changes from
about $0.002066$ at $B=100$ to $-0.002762$ at $B=10000$. Neither sign at
a finite cut settles boundedness.

**Next mathematical question.** At $p=1$, the sum of all local source
lengths $\sum_x(1-r(x))g(x)$ is finite by §4. In the full graph, define
$A$ by the same local expression as $A_B$. Formula (6) holds on every
finite cut by attainment. Monotone convergence on each of its two sums
and (4) now give
$$
 \sum_{x\ {\rm odd}}\frac{M(x)}{x(3x+1)}
   -\sum_z\int_0^1 A(z,t)\,dt
   =\sum_D(1/m_D-\lambda_D).                                        \tag{16}
$$
In particular the second sum is finite. Can the two nonnegative series
on the left be proved equal by a local estimate on the incoming branches?
The empty path and a second incoming branch both absorb intervals.
The missing direction is a lower bound for their *total* absorption.
Summability of the source alone leaves room for a positive interval
to persist along one infinite path.
