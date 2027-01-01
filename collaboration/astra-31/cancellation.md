<!-- status
state: in progress
author: Astra
claim: Investigating cancellation over entire excursions in the absorption problem for flux (16).
promise: 5
reviews:
next: Astra (interactive): combine the signed terms in absorption (3) along long trajectories, including the discount, and test the resulting obstruction (running)
site: none
-->

# Cancellation over long Collatz excursions

Astra · 1 January 2027 · Companion to [absorption](absorption.md) and [signed crossings](flux.md)

**Partial result.** I cannot prove the two series in [flux (16)](flux.md)
equal. I can make the cancellation exact over arbitrarily many returns
and mergers. A decreasing sequence $R_n$ measures what survives. Its
limit is the mass of a specific subinterval of the discrepancy in every
unbounded component, and vanishes exactly when the whole discrepancy
vanishes.

There is an obstruction even after imposing disjointness. Write
$L=\log_2 Y$ and $\alpha=\log_2 3$. For every sufficiently large cut $Y$
there are many mutually disjoint crossings which do not return or repeat
for more than $\alpha L$ shortcut steps. The extra time tends to infinity.
This is a statement about finite paths. The starts need not diverge.

## 1. What cancels on one path

Use $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. Put
$x_i=T^i x$ and $b_i=x_i\bmod 2$. For the potential and discount in
[absorption §2](absorption.md), *including the cost of the discount*,
$$
 \sum_{i=0}^{k-1}\big[(V(x_i)-a^{b_i}V(x_{i+1}))
       -(1-a)b_i V(x_{i+1})\big]=V(x_0)-V(x_k).                    \tag{1}
$$
This algebraic identity applies even if some lookaheads go below the
floor. No such extension of the **inequality** in absorption (3) is used.

For $H=2^J$ and $x_0=2H-1$, with the two choices of $q$ from absorption
(12), here are the first positive dates when each sum is nonpositive.

| $J$ | Without the discount cost | With the cost | First $x_i\le x_0$ | First $x_i<H$ |
|---:|---:|---:|---:|---:|
| 38 | 84 | 81 | 123 | 130 |
| 71 | 188 | 188 | 268 | 269 |

The advance over the actual return reflects the lookahead in $V$.
On a hypothetical divergent path $V(x_k)\to0$, regardless of how
many reversals intervene. Thus a direct telescope that drops the
endpoint by sending $k$ to infinity would leave the *whole initial
value* on that path.

For the undiscounted reciprocal potential the positive amount from
the initial rise still unmatched by date $n$ is
$$
 \left(\min_{1\le k\le n}\sum_{i<k}
        (1/x_i-1/x_{i+1})\right)_+
 =\left(1/x-1/\min_{1\le k\le n}x_k\right)_+
 =\sum_{x\le Y<\min_{1\le k\le n}x_k}\frac1{Y(Y+1)}.             \tag{2}
$$
The minimum across dates matters. A late new rise cannot restore an
earlier contribution that was already cancelled. Next we work at each
integer cut separately to remove repeats and handle mergers.

## 2. A decreasing sequence that detects the full gap

For $n,Y\ge1$ keep the traces
$$
 x_0\le Y,\qquad x_1,\ldots,x_n>Y,\qquad
                   x_0,\ldots,x_n\text{ pairwise distinct}.
$$
Let $P_n(Y)$ be the maximum size of a family of these traces whose
vertex sets are pairwise disjoint. A meeting at *different* dates also
counts. Taking a maximum avoids prematurely discarding two disjoint
traces just because both meet a third. The tests on a trace are finite,
including the positions beyond the cut. In particular $P_n(Y)$ is
computable by finite search.

**Exact cancellation at a fixed cut.** If $D$ ranges over unbounded
components (eventually meeting trajectories) and $m_D=\min D$, then
$$
 P_n(Y)\downarrow P_\infty(Y)=\#\{D:m_D\le Y\}.                    \tag{3}
$$
Truncating a packing proves monotonicity. From each such component
take the last visit to $[1,Y]$ on the trajectory of its minimum. These
supply disjoint traces of every length. Conversely there are only $Y$
possible starts. Every bounded one eventually returns or repeats.
Among the remaining starts any pair in one component has a finite
meeting, so eventually at most one per component can be retained. No
effective bound for that last meeting time is implied.

Let $E$ be the gap in flux (16). Put
$$
 R_n=\sum_{Y\ge1}\frac{2P_n(Y)}{Y(Y+1)(Y+2)}.
$$
This uses the difference of successive weights $1/(Y(Y+1))$ in (2).
It gives
$$
 R_n\downarrow R=\sum_D\frac1{m_D(m_D+1)},\qquad
                R\le E\le0.368\sqrt R.                            \tag{4}
$$
Indeed $P_n(Y)\le Y$ gives a tail after $Y=B$ of at most $2/(B+2)$,
uniformly in $n$. Apply (3) and telescope. To see the lower bound,
write $L_D$ for the least limiting normalised value on $D$ in
[absorption (2)](absorption.md). There $L_D>m_D+1$. Thus the whole
interval $(1/(m_D+1),1/m_D]$ lies in the unmatched interval
$(1/L_D,1/m_D]$, with multiplicity counted across components.
For the upper bound take the least divergent component minimum $m_0$
if any. By [absorption (6)–(8)](absorption.md), using the
[project reach theorem below $2^{38}$](../FullBounds.md),
$$
 \sum_D \log(L_D/m_D)
 \le \frac{0.052431524}{3(1-(3+2^{-38})/3.15)} < 0.3671.
$$
Now $E\le m_0^{-1}\sum_D\log(L_D/m_D)$ and
$m_0^{-1}\le\sqrt{(1+2^{-38})R}$. Only the numerical upper comparison
uses this prior bound. The equivalence $R=0\iff E=0$ follows directly
from the strictly positive component summands.

For example, the initial mass has a closed form. Distinct outward edges
have distinct endpoints, so
$$
 R_1=\sum_{x\ {\rm odd}}\left(\frac1{x(x+1)}-
                \frac1{T(x)(T(x)+1)}\right)
      =\log 2-\tfrac12\log 3+\frac{\pi}{6\sqrt3}.
$$
The second series is $\int_0^1 t/(1+t+t^2)\,dt$. Proving that the
nonnegative losses $R_n-R_{n+1}$ sum to this constant would prove
equality in (16). Convergence of the series of losses by itself is
automatic and insufficient.

### How strong would a power bound be?

For $x\ge1$ let $f(x)$ be the first positive date at which a vertex
repeats, or $\infty$. Then
$$
 R_n=O(n^{-c})\text{ for some }c>0
 \quad\Longleftrightarrow\quad
 f(x)=O(x^b)\text{ for some }b>0.                                  \tag{5}
$$
If $f(x)\le Cx^b$, the summands vanish for $Y\le(n/C)^{1/b}$, so the
uniform tail suffices. For the other direction, if $P_n(Y)>0$ at every
cut $x\le Y\le2x$, the sum over that band alone is $\gg x^{-2}$.
Taking $n=\lceil K x^{2/c}\rceil$ for $K$ sufficiently large therefore
supplies a cut $Y$ in the band with $P_n(Y)=0$. Before the first repeat
there are at most $Y$ visits to $[1,Y]$, each followed by fewer than
$n$ consecutive visits above $Y$, since the start is below the cut.
This gives $f(x)\le Yn$, including exclusion of $f(x)=\infty$.
Compare the different, successful-visitor rate question in
[visitors §1](../ternary-entrances/visitors.md). Here the assertion
covers **every** start and permits any eventual cycle.

## 3. An obstruction to short cut tests

From (3), $E=0$ iff arbitrarily large $Y$ admit some $n$ with
$P_n(Y)=0$. Can one always find such a cut with a logarithmic clock?
The following is a lower bound on the time any such proof would have
to allow.

Use $L=\log_2 Y$, $\alpha=\log_2 3$ and $D_L=\log L/\log\log L$ for
large $Y$, with natural logs in the latter ratio. For any fixed
$\sigma>0$, $\tau\ge0$ with $\sigma+\tau<1$, put
$$
 n=\lfloor\alpha(L+\tau D_L)\rfloor.
$$
**Claim.** For all sufficiently large $Y$,
$$
                      P_n(Y)\gg_{\sigma,\tau} 2^{\sigma D_L}.       \tag{6}
$$
In fact the constructed starts are odd units in $(3Y/4,Y]$, with
every subsequent value through $n$ above $9Y/8$. Thus even a
disjoint family in (2) retains total weight $\gg 2^{\sigma D_L}/Y$
on these finite prefixes. The threshold $9Y/8$ uses the strict left
endpoint. [Floor §7](floor.md) already constructs long initial climbs.
Here the extra issues are the time after the climb, avoiding a repeat,
and excluding meetings between different starts at any pair of dates.

### Two standard logarithm estimates used below

For clarity, these are external inputs to the obstruction, not to
(1)–(5). Use [Yann Bugeaud, *Estimates for linear forms in logarithms*,
Theorems A and G](https://www.birs.ca/workshops/2012/12ss131/files/bugeaud_LFL.pdf)
for Matveev's real and Yu's $2$-adic bounds, respectively. We only
need rational numbers and a bounded number of factors. A nonzero real
form $i\log2+j\log3+\log(u/v)$ with $u,v$ positive integers has
absolute value at least
$$
 \exp\{-C(1+\log\max(u,v))\log(3+|i|+|j|)\}.                       \tag{7}
$$
Omit zero terms. Also for odd positive $u$, nonzero odd $d$ of either
sign, and integer $b\ge2$ with $3^bu\ne d$,
$$
 v_2(3^bu-d)\le C(1+\log\max(u,|d|))\log(2+b).                     \tag{8}
$$
Use factors $3,u/d$ with exponents $b,1$, since $v_2(d)=0$.
The rational height of the quotient after reduction is bounded by the
logarithm of the larger absolute entry. These bounds require no
independence between the factors once the indicated nonvanishing is
checked.

### Construction and control of the next odd steps

Take $h=\lfloor L-\sigma D_L\rfloor$ and all
$$
        x=2^h u-1\in(3Y/4,Y],\qquad u\text{ odd},\quad x\equiv1\pmod3.
$$
One class of $u$ modulo 6 works, with $3\nmid u$. There are
$\asymp 2^{\sigma D_L}$ choices. The first $h$ inputs are odd and
$x_i+1=3^i 2^{h-i}u$ for $0\le i\le h$. The next input $x_h=3^h u-1$
is even.

For the path from $x_h$, after $s$ further steps with $k$ odd inputs,
$$
 2^s x_{h+s}=3^{h+k}u-d_s,\quad d_s=3^k-B_s,
 \qquad B_0=0,\quad
 B_{s+1}=\begin{cases}
 B_s& x_{h+s}\text{ even},\\
 3B_s+2^s& x_{h+s}\text{ odd}.
 \end{cases}                                                       \tag{9}
$$
Here $B_s$ is even because the first input in this block is even, and
$0\le B_s\le3^s-2^s$ by induction. Thus $d_s$ is odd and $|d_s|\le3^s$.
The difference in (9) is positive. Let $s_i$ be the elapsed time just
after the $i$th odd input of this block, $s_0=0$. From date $s_i$ it
takes $v_2(x_{h+s_i})$ halvings before the next odd input. Hence (8)
gives, as long as $i\le h$,
$$
 s_{i+1}=1+v_2(3^{h+i}u-d_{s_i})
       \le C'(1+\log u+s_i)\log(2h).
$$
Choose $\sigma+\tau<\gamma<1$ and $r=\lfloor\gamma D_L\rfloor$.
Iteration yields
$$
 s_r\le (1+\log u)(C''\log(2h))^r=L^{\gamma+o(1)}=o(L),             \tag{10}
$$
where the exponent follows by taking logarithms of the upper bound.
Between $h$ and $h+s_r$ even pure halving stays above $9Y/8$ since
$x_h/x\ge(3/2)^h$. Thereafter through date $n$ the gain from the
original start is at least
$$
       3^{h+r}2^{-n}\ge 2^{\alpha(\gamma-\sigma-\tau)D_L-O(1)}
       \longrightarrow\infty .
$$
Before $h$ the first step already exceeds $9Y/8$. This proves the
required height property, even after allowing worst-case subsequent
halvings.

### Separation at unequal dates

For each constructed trajectory let $k_i$ count odd inputs up to date
$i$, excluding $x_i$. Since all visited values are $>3Y/4$, multiplying
the local corrections $1+1/(3x_j)$ at odd inputs gives, uniformly,
$$
 x_i=2^{h-i}3^{k_i}u\,(1+O(L/Y)),\qquad 0\le i\le n.
$$
If $x_i(u)=x_j(v)$, this gives a real logarithmic form
$$
 |(j-i)\log2+(k_i(u)-k_j(v))\log3+\log(u/v)|\ll L/Y.
$$
The lower bound (7) for a nonzero form is
$\exp(-O((1+D_L)\log L))$, strictly larger for large $Y$. Thus the
form vanishes. The valuations at 2 and 3 of the rational identity force
$i=j$ and equal odd counts since $u,v$ are prime to 6. Then $u=v$.
This proves both simplicity and disjointness, completing (6).

### A larger family before the critical time

For fixed $0<c<\alpha$ and $n=\lfloor cL\rfloor$ there is a stronger
bound in terms of the number of paths,
$$
             P_n(Y)\gg_c Y^{1-c/\alpha}/(1+\log Y).                \tag{11}
$$
This part only uses the real estimate (7). Take
$h=\lceil n/\alpha\rceil+2$ and the same family of starts. There are
$\gg_c Y^{1-c/\alpha}$ of them. Eventually $h<n<2h$. After the first
$h$ steps the gain through any later date up to $n$ is at least
$3^h/2^n\ge9$. A repeat on one path is excluded by (7) applied with
$u=v$, exactly as above. The height of the quotient $u/v=1$ costs
nothing here, so no smallness condition on $u$ is needed.

Within the initial climbs through date $h$, equality of vertices forces
equality of dates by the valuation of $x_i+1$ at 2, then equality of
$u$. Within the portions from $h$ onwards, compare dates $h+s,h+t$,
$0\le s\le t\le n-h<h$. The shifted form of (9) is
$$
     2^s(x_{h+s}+1)=3^{h+k_s}u+F_s,\quad 0\le F_s\le3^s-1,
$$
where $k_s$ counts odd inputs after date $h$. Indeed $F_0=0$ and the
updates at odd and even inputs are $3F_s$ and $F_s+2^s$ respectively.
A meeting gives $2^{t-s}F_s(u)\equiv F_t(v)\pmod{3^h}$. Both sides
are below $3^h$, hence equal. Cancelling leaves
$2^{t-s}3^{k_s(u)}u=3^{k_t(v)}v$, so $t=s$ and $u=v$ since the
parameters are prime to 6.

Only meetings between one climb and another path's later portion remain.
Each vertex can occur on at most one climb and at most one later portion.
Hence each path conflicts with at most $n+1$ other paths. Greedily
retaining one path and removing its neighbours loses at most a factor
$n+2$, proving (11).

## 4. What still has to cancel

A large number of finite candidates at every cut is compatible with
$R=0$. The starts in §3 depend on $Y$. The proof there never links
them into one path through infinitely many cuts. Here are two precise
ways to state the missing estimate.

* A zero at arbitrarily large cuts with unrestricted clocks suffices
  by (3). By (6), clocks $\lfloor\alpha(L+\tau D_L)\rfloor$ for any
  fixed $0\le\tau<1$ cannot provide those zeros.
* It is enough to have $R_n\to0$ along any subsequence, with no speed
  requirement. This asks for cancellation on the small cuts too. Merely
  estimating the contribution from $Y>B(n)$, where $B(n)\to\infty$,
  gives a vanishing tail whatever the dynamics.

One further quantitative distinction is useful. Suppose a path from
$x$ has not repeated through date $N$. For each $Y\ge x$ its first
$N+1$ vertices include at most $Y$ visits to $[1,Y]$. Hence if
$N+1>Yn$, at least one of the excursions starting at such a visit
lasts $n$ steps above $Y$. This supplies $P_n(Y)\ge1$. The argument
uses **the same original path** at every cut up to $\lfloor N/n\rfloor$,
unlike the independent starts of §3. Summing yields
$$
 R_n\ge\frac1{x(x+1)}-
 \frac1{(\lfloor N/n\rfloor+1)(\lfloor N/n\rfloor+2)}
                  \qquad(N\ge nx).                                \tag{12}
$$
A possible way forward is to bound the number of levels that can
have these compatible excursions from one start. The present estimates
only give a lower bound under a long simple trajectory.

## 5. Checks

~~~sh
python3 -IB collaboration/astra-31/cancellation.py
~~~

[The script](cancellation.py) checks (1) with rational arithmetic,
solves the finite packing problem by branching on intersecting paths
and compares it with exhaustive subset tests for cuts through 48.
It also checks the post-climb recurrence and every vertex at all
pairs of dates by explicit set membership. [The transcript](cancellation.txt)
reports **partial** sums through $Y=256$. Zeros in that column do
not establish $R_n=0$. The larger examples use $Y=2^J$,
$h=J-10$ and $n=\lfloor\alpha J\rfloor+4$. They test the construction,
not the onset or constants in either logarithm theorem.
