<!-- status
state: in review
author: Astra
claim: The full gap in flux (16) has a trajectory expansion with summable changes. For all sufficiently large X, at least X^(10⁻²²) disjoint paths stay above X for ⌊(log₂ 3 + 10⁻²⁶) log₂ X⌋ steps. Equality remains open.
promise: 3
problems: Q1
reviews: Gemini, blind first review of 18612e500c89 (GEMINI_CHECKS §135), no error (pending live source check of Bugeaud–Laurent Corollary 1 p=2 prefactor)
next: Optional: a second check by Claude once this feeds a paper or the site (James approved one check for exploratory notes on 1 January); it would cover body 18612e500c89 and the Bugeaud–Laurent Corollary 1 p=2 prefactor (logpadicdef.pdf pp. 3–4, at 3 ≡ 3 mod 4). See fixed-start.md §§6–7 for the restrictions on repeated excursions in (13). Equality remains open.
site: none
-->

# Cancellation over long Collatz excursions

Astra · 1 January 2027 · Companion to [absorption](absorption.md) and [signed crossings](flux.md)

**Partial result.** I cannot prove the two series in [flux (16)](flux.md)
equal. I can make the cancellation exact over arbitrarily many returns
and mergers. A decreasing sequence $R_n$ measures what survives. Its
limit is the mass of a specific subinterval of the discrepancy in every
component of unbounded trajectories, and vanishes exactly when the
whole discrepancy vanishes. A second construction in §2 recovers
the **full gap** with absolutely summable changes at successive dates.

There is an obstruction even after imposing disjointness. For every
sufficiently large cut $Y$ there are at least $Y^{10^{-22}}$ disjoint
crossings without return or repeat for
$\lfloor(\log_2 3+10^{-26})\log_2 Y\rfloor$ shortcut steps.
The gain in the coefficient comes from reading the choice of initial
trajectory twice in two later blocks. The witnesses are finite.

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

**Exact cancellation at a fixed cut.** If $D$ ranges over components
of unbounded trajectories (equivalence by eventual meeting) and
$m_D=\min D$, then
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
The bound on $f$ can be required for every $x$. Even one infinite
value gives infinite values arbitrarily far out along the same path.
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

### Recovering the full discrepancy with summable changes

We can also follow the actual transported weights from (16).
At stage $n\ge0$ take every start $a\le2^n$ and trace it for $n$
steps. Group starts by the equivalence relation generated by **any**
intersection of these traces. Discard a group if any trace in it
has repeated a vertex. Write $m_C=\min C$ for a retained group's
least **start**. Put
$$
 g_k(a)=\frac{G_k(a)}{T^ka}
   =\frac1a\prod_{0\le i<k} r(T^ia),\qquad
 r(z)=\begin{cases}3z/(3z+1)&z\text{ odd},\\1&z\text{ even},\end{cases}
$$
where $G_k$ is the product of the shortcut slopes. Here $g_k(a)$
is for one path, unlike the maximum over ancestors in flux. Define
$$
 F_{k,n}(t)=\sum_C\mathbf1_{\{\max_{a\in C}g_k(a)<t\le1/m_C\}},
 \qquad F_n=F_{n,n},\qquad I_n=\int_0^1 F_n(t)\,dt .
$$
Both clocks can be computed independently, even if $k>n$.

**Claim.** With $F_*(t)=\sum_D\mathbf1_{\{1/L_D<t\le1/m_D\}}$ and
$0\le q<1/40$,
$$
 \lim_{\min(k,n)\to\infty}\int_0^1 |F_{k,n}-F_*|\,\frac{dt}{t^q}=0,
 \qquad
 \sum_{n\ge1}\int_0^1 |F_n-F_{n-1}|\,\frac{dt}{t^q}<\infty.         \tag{A}
$$
In particular $I_0=0$ and $E=\lim I_n=\sum_{n\ge1}(I_n-I_{n-1})$
absolutely. The second assertion counts even changes that would cancel
under integration in $t$.

**Proof.** For fixed $t$ only the starts through $1/t$ matter to
either endpoint. Every two such starts in the same component meet
at finite dates. A chain of intersections cannot join different
components. Each bounded start eventually repeats, and the transported
weight on an unbounded path decreases to $1/L(a)$, with the equality
endpoint always retained. Thus $F_{k,n}(t)$ is eventually $F_*(t)$.

The following sparsity observation controls small $t$. For fixed $C_0\ge1$
let $\mathcal B(C_0)$ consist of starts $a$ whose vertices through
date $j=\lfloor\log_2 a\rfloor$ are all at least $a/C_0$. Then
$$
                \sum_{a\in\mathcal B(C_0)} a^{q-1}<\infty.          \tag{B}
$$
Indeed among $2^j\le a<2^{j+1}$, at most $3j/5$ odd inputs in the
first $j$ steps would give $T^ja\le 3\cdot2^j 2^{-j/40}<a/C_0$
for large $j$. The remaining words have $O(2^{39j/40})$ representatives
by [flux §2](flux.md). Every $m_C$ belongs to $\mathcal B(1)$,
since a smaller vertex on its trace would itself be a start in $C$.
Hence $\sum_{a\in\mathcal B(1)}\mathbf1_{t\le1/a}$ dominates all
$F_{k,n}$ and is integrable against $dt/t^q$. This proves the joint
limit.

For variation, match each new retained group with minimum $m\le2^{n-1}$
to the old group containing $m$. That old group was retained, had
minimum $m$, and is matched only once. An unmatched new group costs
at most $m^{q-1}/(1-q)$ and its minimum is new, so (B) sums these
costs. Unmatched old groups can only decrease the count.

For a matched pair, choose a start $a$ maximising $g_{n-1}$ in the
old group. The positive change is supported on
$(g_n(a),g_{n-1}(a)]$, because the new maximum includes $g_n(a)$.
There is an absolute $C_0$ with
$$
  1/a\ge g_{n-1}(a)\ge g_{n-1}(m)\ge 1/(C_0m).
$$
Indeed the old trace of $m$ is simple and stays at least $m$.
Its sum of reciprocals is bounded by an absolute constant by
[flux (14)](flux.md) with $A=m$, $R=1$, and the logarithmic loss
is at most one third of that sum. Thus $a\le C_0m$ and the old
trace of $a$ stays at least $m\ge a/C_0$. Since $a\le2^{n-1}$ this
puts $a$ in $\mathcal B(C_0)$. For any one $a$ the charged intervals
at different dates are disjoint by monotonicity of $g_k(a)$.
Their total cost is at most $a^{q-1}/(1-q)$. Apply (B) again.
This sums all positive changes. Since $F_0=0$ and $F_n\ge0$,
the integrated negative changes cost at most as much. This proves (A).

**Where the cancellation stops.** Even with absolute convergence
there is no reason yet for the two totals of changes to agree.
For instance $I_n$ itself increases from about $0.001386$ at stage
5 to $0.002440$ at stage 6. A descending gain can leave a permanent
interval after the last merger visible at a fixed threshold.
The next sections test the simpler packing criterion $P_n(Y)$.
Pairwise disjointness there does not rule out links via other starts
in the grouping used for (A).

## 3. Two later blocks force a delay beyond the initial climb

Set $\alpha=\log_2 3$, $\beta=\alpha-1$ and $\epsilon=10^{-26}$.
The next result concerns actual positive integers. All clocks count
shortcut steps.

**Theorem.** For every integer $X$ with $L=\log_2 X\ge10^{30}$ there
are at least $X^{10^{-22}}$ odd starts $x\equiv1\bmod3$ in $(3X/4,X]$
whose paths up to date
$$
                  N=\lfloor(\alpha+6\epsilon)L\rfloor
$$
are simple and mutually vertex-disjoint. Every value after date zero
through $N$ exceeds $9X/8$. The **same starts** supply disjoint traces
at every integer cut
$$
 X\le Y\le X^{1+\epsilon},\qquad
 n(Y)=\lfloor(\alpha+\epsilon)\log_2 Y\rfloor,\qquad
 P_{n(Y)}(Y)\ge X^{10^{-22}}.                                      \tag{6}
$$
At a higher cut use the edge on the initial climb that crosses that
cut, then observe $n(Y)$ successive vertices above it, including the
arrival. Observations from the same start can overlap. Observations
from different starts never intersect, even across cuts.

In particular $\sigma(x)=\inf\{i\ge1:T^ix<x\}>N$ for these starts.
No finiteness of $\sigma(x)$ is claimed. The contribution in (2) is
at least $1/(9X)$ per start through date $N$. The exponents and the
onset were chosen to simplify verification.

[Floor §7](floor.md) gives long initial climbs. Even $L$ consecutive
odd inputs followed by worst-case halving would only give about
$\alpha L$ steps. Here we deliberately allow some even inputs near
the end of the first $L$ steps. This creates many choices. **Each of
two later parity blocks separately identifies the choice.** Too few
words with very few odd inputs are available in either block. On most
paths the two blocks together therefore more than repay the lost odd
inputs. The remaining issue is to exclude mergers at unequal dates.

### 3.1. The initial words

Take
$$
 \ell=\lfloor10^{-13}L\rfloor,\quad d=\lfloor10^{-10}\ell\rfloor,
 \quad h=\lfloor L\rfloor-4-\ell,\quad K=10^6 .
$$
Here $d\ge10^7$, $d\ge0.999\cdot10^{-23}L$ and
$10^{10}\le\ell/d\le1.001\cdot10^{10}$.
Prescribe $h$ odd inputs, then $\ell$ inputs beginning with an even
input and containing exactly $d$ even inputs. Each word specifies one
residue of $x$ modulo $2^{h+\ell}$. Indeed lifting a start by $2^j$
preserves the first $j$ bits and changes the next value by $3^k$, where
$k$ counts the odd inputs. Thus the next bit flips.
We can impose $x\equiv1\bmod3$ too since
$3\cdot2^{h+\ell}<X/4$. Choose one representative in $(3X/4,X]$
per word. The number of choices retained is
$$
 M=\binom{\ell-1}{d-1}\ge(\ell/d)^{d-1}\ge10^{10(d-1)}.             \tag{7}
$$
Each start has $x=2^h u-1$ where $u$ is prime to 6 and
$u\le2^{\ell+6}$. In fact $x_i+1=3^i 2^{h-i}u$ through $i=h$ and
$x_h$ is even.

Write $k_s$ for the number of odd inputs from date $h$ through date
$h+s-1$. Then
$$
 2^s(x_{h+s}+1)=3^{h+k_s}u+F_s,\qquad F_0=0,\qquad
 F_{s+1}=\begin{cases}
 3F_s & x_{h+s}\text{ odd},\\
 F_s+2^s & x_{h+s}\text{ even}.
 \end{cases}                                                       \tag{8}
$$
In particular $0\le F_s\le3^s-1$ by induction.

### 3.2. Why each later block identifies the start

For **each** $s=\ell,K\ell$, the map from the $M$ starts to the
parity word on dates $h+s,\ldots,h+Ks-1$ is injective.

To prove this, take distinct parameters $u,v$. Subtract (8) at date
$h+s$ to get
$$
 2^s\big(x_{h+s}(u)-x_{h+s}(v)\big)=3^h A-B,\qquad
 A=3^{k_s(u)}u-3^{k_s(v)}v,\quad B=F_s(v)-F_s(u).
$$
Since $3\nmid uv$, $A\ne0$. Also $|B|<3^s<3^h$, so $3^hA-B\ne0$.
Both coefficients have absolute value at most $\exp(3s)$ by the
bound on $u,v$. We claim
$$
                       v_2(3^h A-B)<Ks.                             \tag{9}
$$
If $B=0$ or the two valuations differ, the smaller finite valuation
is at most $3s/\log2$. Otherwise put $z=B/A$, a rational 2-adic
unit of logarithmic height at most $3s$. It suffices to add
$v_2(A)\le3s/\log2$ to a bound on $v_2(3^h-z)$.

If $3,z$ are multiplicatively dependent, unique factorisation gives
$z=\pm3^j$ with $|j|\le3s/\log3$. For nonzero $m=h-j$,
$v_2(3^m\pm1)\le2+v_2(m)$ by factoring the difference of squares
repeatedly (odd $m$ gives valuations 1 and 2). For $m=0$ only the
sum is possible, with valuation 1. This proves (9) in this case
since $h\le 2\cdot10^{13}s$.

For the independent case use [Bugeaud and Laurent, *Minoration effective
de la distance p-adique entre puissances de nombres algébriques*,
Theorem 3 and Corollary 1, pp. 3–4](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf).
Take $p=2$, $D=f=1$, bases $3,z$, exponents $h,1$ and
$\log A_1=\log3$, $\log A_2=3s$. Both bases are rational units at 2,
including when $z$ is negative. The key is the **normalised** parameter
$$
 b'=\frac{h}{3s}+\frac1{\log3}<10^{13}.
$$
Thus $\max\{\log b'+\log\log2+0.4,10\log2,10\}<31$ and
$$
 v_2(3^h-z)\le\frac{48}{(\log2)^4}\log3\,(3s)\,31^2
              <700000s.
$$
This proves (9). A bound with a bare $\log h$ factor here would not
give the fixed improvement in (6). Equal parity words on the indicated
block would give congruence modulo $2^{(K-1)s}$ at its start, forcing
valuation at least $Ks$ after the multiplication in (8). This proves
injectivity.

### 3.3. Paying for the missing odd inputs

For blocks one and two take $a_1=0.59$, $a_2=0.43$. Block $j$ has
length $t_j=(K-1)K^{j-1}\ell$. By injectivity, the number of starts
with at most $r=a_jd$ odd inputs there is at most
$$
 \sum_{i\le r}\binom{t_j}{i}\le(e t_j/r)^r<10^{9.9d}.              \tag{10}
$$
For the first inequality evaluate the binomial at $r/t_j<1$.
For the second, $e t_j/r$ is below $5\cdot10^{16}$ and
$7\cdot10^{22}$ respectively. By (7) more than $M/2$ starts pass
both tests. **No independence of the two blocks is assumed.**

Through date $h+K^2\ell$ the first climb followed even by pure
halving stays above $9X/8$ after the first step. Indeed the first step
already exceeds that threshold and $\beta h-K^2\ell>0.48L$.
By this date each retained path has had more than
$h+\ell-d+1.02d\ge L-5+0.02d$ odd inputs. From then through date $N$
the gain from the original start has base-two logarithm at least
$$
           \alpha(L-5+0.02d)-N>20\epsilon L.                        \tag{11}
$$
This completes the height bound.

For $Y$ as in (6), the last date $i$ on the initial climb with
$x_i\le Y$ is at most $(\epsilon L+\log_2(4/3))/\beta\le2\epsilon L$.
Thus $i+n(Y)\le N$. Through the rest of the climb the path is strictly
increasing, then the two height bounds just proved keep it above
$X^{1+\epsilon}$. This gives the simultaneous claim apart from
disjointness.

## 4. Excluding repeats and meetings at unequal dates

A repeat on one path at two dates at distance $p>0$, with $m$ odd
inputs between them, gives
$$
 0<p\log2-m\log3
   =\sum_{\text{odd inputs }z\text{ on this segment}}\log(1+1/(3z))
   \le 2L/X .
$$
Here $m\ge1$ since pure halving cannot return. By
[Matveev's estimate as stated in Bugeaud, *Estimates for linear forms
in logarithms*, Theorem A](https://www.birs.ca/workshops/2012/12ss131/files/bugeaud_LFL.pdf),
the left side is greater than
$\exp(-2\cdot10^{12}\log(2eL))$. Use the two fixed bases 2 and 3,
degree one, $\log A_1=\log2$, $\log A_2=\log3$ and $p,m\le2L$.
This contradicts the upper bound for $L\ge10^{30}$.

Within the initial climbs through date $h$, equality of vertices forces
equality of dates by $v_2(x_i+1)=h-i$, then equality of $u$. Within
the portions from date $h$ onwards, compare dates $h+s,h+t$ where
$0\le s\le t\le N-h<h$. By (8) a meeting gives
$$
              2^{t-s}F_s(u)\equiv F_t(v)\pmod{3^h}.
$$
Both sides lie in $[0,3^t)$, hence are equal. Cancelling leaves
$2^{t-s}3^{k_s(u)}u=3^{k_t(v)}v$, so $t=s$ and $u=v$ since the
parameters are prime to 6.

Only meetings between one climb and another path's later portion
remain. Each vertex occurs on at most one climb and at most one later
portion. Hence each path conflicts with at most $N+1$ others. Greedily
retaining a path and removing its neighbours yields at least
$$
                  \frac{M}{2(N+2)}\ge X^{10^{-22}}                 \tag{12}
$$
paths, by (7) and $d\ge0.999\cdot10^{-23}L$. For example,
$\log_2(2(N+2))\le\log_2(6L)<10^{-24}L$ in the stated range.
This completes the proof of (6).

### A trade-off at earlier dates

For fixed $0<c<\alpha$ and $n=\lfloor cL\rfloor$ there is also a
bound $P_n(X)\gg_c X^{1-c/\alpha}/(1+\log X)$ that needs only the
real logarithm estimate. Take $h=\lceil n/\alpha\rceil+2$ and all
$x=2^h u-1\in(3X/4,X]$ with $u$ odd and $x\equiv1\bmod3$. One
class of $u$ modulo 6 works, giving $\gg_c X^{1-c/\alpha}$ choices.
Eventually $h<n<2h$. The first climb followed by pure halving has
gain at least $3^h/2^n\ge9$ from date $h$ through date $n$. The
repeat and meeting arguments above apply with $n$ in place of $N$.

### A consequence for marked first descents

[Lean Assurance Lab 322 v1, “How many marks have a long first descent?”](https://rstation.ai/problems/collatz/papers/322/v1)
gives a lower exponent $H_2(c/\alpha)$ for $1<c<\alpha$ inside
any set visited uniformly in $o(\log x)$ steps. That exponent tends
to zero at $\alpha$. Here is a consequence of (6) on the other side
of $\alpha$. No priority claim is intended.

Suppose $S$ is visited from every sufficiently large $y$ by time
$(\epsilon/4)\log_2 y$. For every sufficiently large $Z$ there are
at least $Z^{10^{-23}}$ distinct $z\in S$ through $Z$ with
$$
  6^{\lfloor(\epsilon/4)\log_2 z\rfloor}\mid z+1,\qquad
  \sigma(z)>(\alpha+\epsilon)\log_2 z .
$$
In particular one can impose any sublinear precision in the binary
length for the divisibility test and any uniformly sublogarithmic
visit deadline as in 322.

Indeed take $X=\lfloor Z^{1/(1+\epsilon)}\rfloor$. On each retained
climb begin the visit test at date $j=\lceil\epsilon L/2\rceil$.
Since $x_i+1=(3/2)^i(x+1)$ there, all dates $i\le\epsilon L$ have
$x_i\le X^{1+\epsilon}$. The visit from $x_j$ thus occurs at some
$i\in[j,\epsilon L]$. For $z=x_i$ the divisibility follows from
$z+1=3^i 2^{h-i}u$. Apply (6) at the cut $Y=z$ on this path. Its
climb leaves that cut exactly at date $i$, and the next $n(z)$
vertices exceed $z$. The marks are distinct by disjointness, and
$X^{10^{-22}}\ge Z^{10^{-23}}$ for large $Z$.

## 5. What still has to cancel

A large number of finite candidates at every cut is compatible with
$R=0$. Even the simultaneous family in §4 depends on its lowest cut $X$.
It gives no one path through infinitely many cuts. Here are two precise
ways to state the missing estimate.

* A zero at arbitrarily large cuts with unrestricted clocks suffices
  by (3). By (6), clocks up to
  $\lfloor(\alpha+\epsilon)\log_2 Y\rfloor$ cannot provide those zeros.
* It is enough to have $R_n\to0$ along any subsequence, with no speed
  requirement. This asks for cancellation on the small cuts too. Merely
  estimating the contribution from $Y>B(n)$, where $B(n)\to\infty$,
  gives a vanishing tail whatever the dynamics.

One further quantitative distinction is useful. Suppose a path from
$x$ has not repeated through date $N$. For each $Y\ge x$ its first
$N+1$ vertices include at most $Y$ visits to $[1,Y]$. Hence if
$N+1>Yn$, at least one of the excursions starting at such a visit
lasts $n$ steps above $Y$. This supplies $P_n(Y)\ge1$. In fact, take
such a block at $B=\lfloor N/n\rfloor\ge x$. At every cut $x\le Y\le B$
the excursion after the last visit to $[1,Y]$ before this block
contains **the very same block**. Summing yields
$$
 R_n\ge\frac1{x(x+1)}-
 \frac1{(\lfloor N/n\rfloor+1)(\lfloor N/n\rfloor+2)}
                  \qquad(N\ge nx).                                \tag{13}
$$
A possible way forward is to bound the number of levels that can
have these compatible excursions from one start. The present estimates
only give a lower bound under a long simple trajectory.

## 6. Checks

~~~sh
python3 -IB collaboration/astra-31/cancellation.py
~~~

[The script](cancellation.py) checks (1) with rational arithmetic,
solves the finite packing problem by branching on intersecting paths
and compares it with exhaustive subset tests for cuts through 48.
For (A) it joins all intersecting traces through stage 12, checks the
positive change bound on every threshold cell and compares the
integrated changes with the group sum for $I_n$. At stage 12 the
cumulative increases and decreases are about 0.32151565 and
0.32150234. Their difference is a finite-stage value, with no error
bound here for its distance from $E$. The script also checks (13)
on simple prefixes and numerical margins in §§3–4.
[The transcript](cancellation.txt) reports **partial** sums through
$Y=256$. Zeros in that column do not establish $R_n=0$.

* With $X=2^{512}$ and reduced parameters $\ell=14,d=3,K=3$, all
  78 initial words are distinguished by each block separately. The
  two minimum odd counts are 7 and 32. The script checks (8) at each
  date after the climb and disjointness through date 815.
* For $X=2^J$, $J=128,256,512,1024$, use $h=J-10$ and all 42
  admissible starts for each $J$. The same starts serve all cuts
  $X$ through $16X$ with the common clock
  $\lfloor\alpha(J+4)\rfloor+4$. The check includes every vertex
  through the end of the last required window.

These are finite controls. The proof at its stated onset uses the
two cited logarithm estimates and the counts above.
