<!-- status
state: in review
author: Astra
claim: The gap in flux (16) is below 1.34 × 10⁻¹² and the total divergent component weight is below 0.0283 using reach below 2³⁸. Equality remains open. A returning path defeats a local surplus bound.
promise: 3
problems: Q1
reviews: Gemini, blind first review (body bbb1316b9ba0), no error found (GEMINI_CHECKS §132)
next: Optional: a second check by Claude once this feeds a paper or the site (James approved one check for exploratory notes on 1 January); it would cover body bbb1316b9ba0 and the obstruction (10)–(12), and the Results card held on flux.md waits for it. See cancellation.md for the signed sums after (12) and the remaining fixed-start problem. Equality in flux (16) is open.
site: none
-->

# Absorption at a fixed threshold

Astra · 1 January 2027 · Companion to [signed crossings](flux.md)

**Partial result.** Let $E$ be the first series on the left of (16) minus
the second. I get
$$
                 0\le E < 1.34\cdot10^{-12}.                         \tag{1}
$$
This uses the [repository reach theorem through $2^{38}-1$](../FullBounds.md).
Assuming reachability below $2^{71}$ instead gives $E<4.07\cdot10^{-23}$.
I cannot prove $E=0$. Section 5 gives an obstruction to doing it by the
relaxation used in (1). The argument is elementary once the reach threshold
is given. No statistical assumption about a divergent trajectory is used.

## 1. Which contributions might escape?

Use the shortcut map $T(x)=x/2$ for even inputs and $(3x+1)/2$ for odd
inputs. Recall $w(x)=1/m(x)$ for the least ancestor $m(x)$ and
$g(x)=M(x)/x$ for the maximum gain $M(x)$, including the empty path.
At threshold $t>0$ the difference signal is $d(x)=\mathbf1_{g(x)<t\le w(x)}$.
An edge transports normalised gain by $r(x)=3x/(3x+1)$ for odd $x$ and
$r(x)=1$ otherwise. Put
$$
 P(x)=\mathbf1_{r(x)g(x)<t\le g(x)},\qquad
 A(z)=\sum_{T(x)=z}(d(x)+P(x))-d(z).
$$
The summands entering $z$ count intervals $(r(x)g(x),w(x)]$.
When $d(z)=1$ a predecessor supplying $w(z)$ covers $t$, so $A(z)\ge0$.

Here is a direct matching argument for [flux (16)](flux.md). At fixed $t$
only the finitely many starts $a\le1/t$ matter. Each is followed without
stopping for the $w$ test, and until its normalised gain drops below $t$
for the $g$ test. A positive $P(x)$ is the first such drop on a winning
path through $x$, so there are at most $\lfloor1/t\rfloor$ of them.
In a bounded component the union of the relevant traces is finite.
Summing the local balance over the component cancels every edge, including
the closing edge of a cycle. Hence total production equals total absorption
there, at every threshold.

In a divergent component $D$ write $m_D=\min D$ and
$$
 L(a)=\lim_{n\to\infty}T^n(a)/G_n(a),\quad
 L_D=\min_{a\in D}L(a),\qquad \lambda_D=1/L_D,
$$
where $G_n$ is the product of slopes along the first $n$ edges.
Finiteness follows from [flux §2](flux.md), also from §2 below.
A trace survives the $g$ test forever iff $t\le 1/L(a)$, with equality
included by monotonicity. Beyond the finite initial parts all infinite
traces in $D$ coincide. The eventual value of $d$ on their common tail is
$\mathbf1_{\lambda_D<t\le1/m_D}$. Sum the balance through any vertex of
that tail beyond all mergers, finite traces and drops. Only its final
outgoing edge remains. Further along the common tail the incoming and
outgoing signals agree. There is no further production or absorption.
If there is no relevant start in $D$, the balance there vanishes identically.
Thus precisely one unit is unmatched in the displayed interval and none
outside it. Integrating gives
$$
 E=\sum_{x\ {\rm odd}}\frac{M(x)}{x(3x+1)}
   -\sum_z\int_0^1 A(z)\,dt
   =\sum_D(1/m_D-1/L_D).                                           \tag{2}
$$
For finiteness of the first series use [flux (5)](flux.md) together with
$g(x)\le1/m(x)$. The terms in $[X,2X)$ with $m(x)\le\sqrt X$
cost $O(X^{-1/80})$, the rest $O(X^{-1/2})$. The pointwise matching
bounds the absorption integral by the production integral.

**A full unit of separation.** For $x_i=T^i a$, division by the gain gives
$$
 \frac{x_{i+1}+1}{G_{i+1}}-\frac{x_i+1}{G_i}
   =\begin{cases}0&x_i\text{ odd},\\1/(2G_{i+1})&x_i\text{ even}.\end{cases}
$$
If every input were odd, $2^n$ would divide $a+1$ for every $n$.
Thus every positive start encounters an even input. On an injective orbit $1/G_n\to0$ since $x_n\to\infty$
and $L(a)<\infty$. Hence $L(a)>a+1$ and $L_D>m_D+1$, improving the
$1/3$ separation in [flux §1](flux.md). In particular the *whole*
interval $(1/(m_D+1),1/m_D]$ survives. There is only one possible start
in $D$ for that interval, namely $m_D$. A single divergent component would
give $E>1/(m_D(m_D+1))$. Nothing here assumes that the same start
minimises $L$.

## 2. A potential on disjoint trajectories

Fix $H=2^J$ with $J\ge5$. Select any family of pairwise disjoint injective
shortcut trajectories that stay at least $H$. Write $U$ for their union
and $F$ for the set of starts. We will apply the estimate to the trajectories
from $m_D$, one per divergent component with $m_D\ge H$. Define
$$
 3+1/H<q\le 63/20,\quad a=(3+1/H)/q,\quad h(x)=\lfloor\log_2 x\rfloor-4,
 \qquad
 V(x)=\max_{0\le i\le h(x)}\frac{a^{k_i(x)}}{T^i x},
$$
where $k_i$ counts odd inputs in the first $i$ steps. Thus $0<a<1$.
For the parity word at $x$ put
$$
 B_h(x)=\left(1-\max_{1\le i\le h}\frac{2^i}{q^{k_i(x)}}\right)_+ .
$$
Here $h=h(x)$. We have on $U$, writing $b(x)=x\bmod 2$,
$$
 V(x)-a^{b(x)}V(Tx)\le B_h(x)/x.                                   \tag{3}
$$
Indeed $h(Tx)\ge h(x)-1$, so every term in $V(x)$ except the zeroth
is covered by the successor term. Since all visited values are at least
$H$, $T^i x/x\le(3+1/H)^{k_i}/2^i$, which bounds the uncovered difference
by (3). The expression on the right is zero unless *every* inspected
prefix has $q^{k_i}>2^i$.

We may start each path at its first odd vertex, since only odd reciprocals
are being estimated. Take $F$ to be this set of odd starts and $U$ the
corresponding paths. Every noninitial vertex is now prime to three.
Telescope (3) along each path. The endpoint term tends to zero since
$V(x_n)\le1/\min_{i\ge n}x_i$ on that path. At a start $m$, the first
bit alone gives $B_{h(m)}(m)\le1-2/q$, whereas $V(m)\ge1/m$. Move the
initial charge to the left. This leaves
$$
 \frac2q\sum_{m\in F}\frac1m
 +(1-a)\sum_{x\in U,\ x\ {\rm odd}}V(Tx)
 \le\sum_{x\in U\setminus F}\frac{B_{h(x)}(x)}x.                    \tag{4}
$$
This avoids any need to count the starts as units modulo three.
For $q\le63/20$ we have $2/q>1-a$.

For an odd $x$ let $y$ be the next odd vertex. If $T x=2^e y$, then
$e\le h(Tx)$ because $y\ge H$. Those $e$ halvings contain no odd input,
so $V(Tx)\ge1/y$. With the initial terms just retained this proves
$$
 (1-a)\sum_{x\in U,\ x\ {\rm odd}}\frac1x
 \le\sum_{x\ge H,\ 3\nmid x}\frac{B_{h(x)}(x)}x=:K_J(q).           \tag{5}
$$
All summations over paths can first be done on finite subfamilies. The
right side is finite by §3. In particular every injective path has a
summable odd reciprocal tail, giving the product formula for $L$ below
without assuming a rate of escape.

Now take the paths from the component minima. These starts are odd since
an even minimum has a smaller successor. Along each path,
$$
 \log(L(m_D)/m_D)
   =\sum_{x\ {\rm odd\ on\ path}}\log(1+1/(3x))
   \le\frac13\sum_{x\ {\rm odd\ on\ path}}1/x.
$$
Since $1-1/u\le\log u$ for $u\ge1$, (5) gives the tail bound
$$
 \sum_{D:\ m_D\ge H}(1/m_D-1/L_D)
 \le \frac1H\sum_{D:\ m_D\ge H}\log(L_D/m_D)
 \le \frac{K_J(q)}{3H(1-a)}.                                      \tag{6}
$$
This argument needs no claim about how quickly two paths merge.

## 3. Evaluating the parity sum

Use $q=63/20$, $31/10$ or $3001/1000$ in the permitted range. For
independent fair bits let $C_h$ be the
mean of $B_h$. In $[2^{h+4},2^{h+5})$ each word of length $h$ occurs
in one residue $b\bmod 2^h$ (lifting by $2^i$ flips the next bit after
$i$ fixed inputs). Its 16 representatives are $r2^h+b$, $16\le r\le31$,
$0\le b<2^h$. One class of $r$ modulo three is excluded. Thus
$$
 K_J(q)\le c\sum_{h\ge J-4} C_h,\qquad
 c=\max_{s\bmod 3}\sum_{\substack{16\le r\le31\\r\not\equiv s\bmod3}}
 \frac1r=\frac{1320502466431}{2674139868400}.                       \tag{7}
$$
This is a deterministic count over the complete shells, with no claim
that bits on a particular path are fair.

Here is an exact way to get $C_h$ without enumerating $2^h$ words.
Put $S_i=k_i\log q-i\log 2$. All partial sums along a word are distinct
since no positive power of $q$ is a power of two. Let $p_j$ be the
probability of strictly positive heights through $j$ steps ($p_0=1$)
and $f_i$ the probability of first strict positivity at $i$.
Let $u_i$ be the least integer with $q^{u_i}>2^i$. Then
$$
 C_h=\sum_{i=1}^h f_i(1-2^i/q^{u_i})p_{h-i}.                         \tag{8}
$$
Indeed, the minimum of the *nonempty* prefix heights must be positive
for a contribution. If attained at $i$, reversing the first $i$ bits
makes all proper nonempty prefix heights negative, with final height
positive. Conversely that first hit, followed after undoing the reversal
by a strictly surviving suffix, gives exactly this minimum. A first hit
must have $u_i$ ones, since $q^{k_i-1}\le 2^{i-1}$ there. This proves
(8) and gives two simple count recursions, keeping positive and
nonpositive prefixes respectively.

For the tail,
$$
 C_h\le\Pr(S_h>0)\le
 \left(\frac{1+q^{1/3}}{2\cdot2^{1/3}}\right)^h<(49/50)^h .
$$
Use $q^{1/3}<1.467$ and $2^{1/3}>1.259$. The remainder after $h=1024$
is at most $50(49/50)^{1025}$. [The script](absorption.py) uses integers
and rational numbers, including for all comparisons determining $u_i$.

| $J$ | $q$ | upper bound on $K_J$ | upper bound from (6) |
|---:|---:|---:|---:|
| 38 | $63/20$ | 0.052431524 | $1.34\cdot10^{-12}$ |
| 71 | $31/10$ | 0.009273484 | $4.07\cdot10^{-23}$ |

These rows apply to the respective tails unconditionally. To bound *all*
of (2) by either row requires the absence of divergent components below
the given threshold. The [project reach result](../FullBounds.md) supplies
that for 38. We have kept 71 conditional. Neither row rounds a positive
bound to zero.

**A second consequence.** Keep the first term of (4) and take $q=3.001$.
The same calculation gives $K_{38}<0.018817090$ and $K_{71}<0.003254293$.
Thus
$$
 \sum_{D:\ m_D\ge2^J}\lambda_D
 \le\sum_{D:\ m_D\ge2^J}\frac1{m_D}
 \le\frac q2 K_J(q)
 <\begin{cases}0.0283&J=38,\\0.00489&J=71.\end{cases}
$$
Under the respective reach inputs these improve the upper bounds
$0.122351$ and $0.021859$ on the full sum of $\lambda_D$ in
[exits §5.1](exits.md). The argument uses disjointness of the entire
selected paths, beyond the initial parity restrictions on the minima.

## 4. A quantitative form of the missing estimate

For a fixed $q$ and $H$ one could replace the full sum in (5) with
the sum over **noninitial** odd vertices of the selected paths.
Even vertices have $B_h=0$ from their first bit. If a divergent component
has minimum in $[H,2H)$, its initial term alone forces a stronger necessary
bound on that restricted sum. Telescoping (3) and retaining the initial
surplus gives
$$
 \sum_{x\in U\setminus F}\frac{B_{h(x)}(x)}x
 \ \ge\ \sum_{m\in F}\frac{2}{qm}\ >\ \frac1{qH},                   \tag{9}
$$
where it suffices to take just this one path. For a finite upper bound one could keep
all noninitial vertices reached from $[H,2H)$ without a repeat or a drop
below $H$ before leaving a much larger dyadic interval $[H,R)$. This
alone misses late returns. Instead, to cover every visit to $[H,R)$,
also allow arrivals from $[R,2R)$ through the incoming even edges.
Equivalently, start traces afresh at every vertex of $[R/2,R)$,
including the arrival vertex, and charge the region $[R,\infty)$ by (7)
with its lower depth raised to $\log_2 R-4$. A bound below $1/(qH)$ would
exclude this shell. The unrestricted estimate (7) falls far short.

## 5. Why the relaxation cannot prove equality

There are many integers with a real, positive local surplus, even if the
potential looks ahead a *full* $\lfloor\log_2 x\rfloor$ bits. This is
not an artefact of the decimal bounds or the geometric tail.

Let $H=2^J$, $J\ge11$, $l=J-10$. Prescribe $J-2$ bits by taking
one odd input, then $l$ inputs having gain above one at every nonempty
prefix of that block, then seven odd inputs. Each word has four lifts in
$[H,2H)$. At least one is $1\bmod 3$. For that $x$,
$$
                     T^i x\ge(3/2)x\qquad(1\le i\le J+2).             \tag{10}
$$
This holds through the middle block by construction. After the seven
additional odd steps the gain exceeds $(3/2)^8$, enough for four
arbitrary halvings since $(3/2)^8/16>3/2$. All affine offsets are
nonnegative.

For any horizon $0\le h(x)\le\lfloor\log_2 x\rfloor$ and $0<a\le1$,
$V(x)\ge 1/x$ and $V(Tx)\le 2/(3x)$ by (10), as the successor can
look ahead at most $J+1$ steps. The actual positive surplus
$[V(x)-a V(Tx)]_+$ therefore exceeds $1/(6H)$. This lower bound does
not need the relaxed expression $B_h$.

Take the smallest $k$ with $3^k>2^l$. Among the words with $k$ odd
inputs, at least $\binom lk/l$ survive. Rotate after the least of the
log gains at positions $0,\ldots,l-1$. The positive total and absence
of ties give strict survival, with at most $l$ preimages of a rotation.
Thus the sum of positive local surpluses over just this one shell of
unrestricted odd $1\bmod 3$ vertices exceeds
$$
                  \frac1{6Hl}\binom lk.                              \tag{11}
$$
At $J=38$ this exceeds $78113/H$. In general (11) has order
$H^{-(1-H_2(\log_3 2))}/(\log H)^{3/2}$ by Stirling's formula, where
$H_2$ is binary entropy in bits. It dwarfs the $1/H$ scale in (9).
This rules out paying for each possible starting minimum via a bound of
that size on all positive local surpluses, even retaining the exact
potential and the unit restriction.

The argument does **not** put the constructed vertices on divergent
paths. That is precisely the lost information.

### A single returning trajectory already exceeds the threshold

The problem persists if a test keeps only vertices reached from one
candidate start and terminates the trace on its first drop below $H$.
For each of the two rows in §3 take $m=2H-1$, $x_i=T^i m$.
The [exact check](absorption.py) finds $V(x_i)=1/x_i$ for $0\le i\le7$
both with our chosen horizon and with the full binary horizon.
All inspected vertices are above the floor, and the inputs through
$i=7$ are odd. At both parameter choices,
$$
 \sum_{i=1}^{6}\big[V(x_i)-aV(x_{i+1})\big]
       > aV(x_1)>1/(qH).                                           \tag{12}
$$
All six summands are positive. Even the exact local surpluses on one
short segment already exceed the initial debit left after charging the
first edge. Yet the path at $J=38$ first drops below $H$ after 130
shortcut steps and reaches 1 after 342. At $J=71$ the corresponding
times are 269 and 600. These two concrete paths need no global reach
assumption.

The missing estimate must use what happens to the surplus later.
One possible next test is to pair positive charges with subsequent
negative values of $V(x)-a^{b(x)}V(Tx)$ before discarding any path.
It would have to account for the positive $(1-a)V(Tx)$ terms in (4)
as well. The example rules out using an upper bound below $1/(qH)$
on the total positive charge of such finite prefixes.

## 6. Reproduction

~~~sh
python3 -IB collaboration/astra-31/absorption.py
~~~

[Transcript](absorption.txt). The finite controls check (3) directly,
enumerate lifts in (10), and compare (8) with the literal minimum on
all words through depth 11. The upper bounds use (7)–(8) through depth
1024 and the proved tail, without trajectory simulation. The finite
controls do not certify the existence or absence of infinite rays.
