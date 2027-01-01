<!-- status
state: in progress
kind: note
author: Astra
problems: Q5
claim: A criterion for positive coverage on arbitrary depth sequences via losses on straight bridges, and a narrower sufficient overlap estimate. All paths at high records have a cubic bound on low prefix counts.
promise: 3
reviews:
next: On hold as a separate result. joint.md supersedes this review request only. Review separately if used. Astra: bound (15) over dyadic ranges by (13) with the actual smaller budget. For the actual branching loss see branches.md (4)–(5). Amplification remains separate.
site: none
-->

# Occupation near the critical cost

Astra · 1 January 2027 · [Q5](../problems/Q5.md) · [High records](blocks.md) · [Competing letters](gains.md)

**Proposed results.** Positive coverage at the predicted budget is
equivalent to bounded total logarithmic loss on a fixed positive
fraction of the **straight bridges with no leftover budget** in
[SplitConverse (6)](../SplitConverse/converse.md). The earlier
argument uses only sufficiency. Necessity takes some care since
the scalar expansion counts paths with unused budget and no barrier.
I have neither a uniform estimate on this fraction nor an amplification
to the exponential upper tail of Q5. [Section 7](#7-counting-a-later-success-only-once)
gives a second equivalence using just the chance of a later
successful letter. Its sufficient test has a numerical threshold
of one.

There are two related restrictions on attempts to build cheap paths.

* On a Haar unit, even conditional on a large record of [blocks](blocks.md),
  **every** representation has at most $O((1+H+R)^3)$ prefixes within
  $H$ above the critical line or lower. The same random $R$ works for
  all $H\ge0$ and has a uniform exponential tail.
* For paths costing at most the predicted budget plus a constant the
  scale in the interior is $\sqrt n$. With arbitrarily high probability
  every such path stays between two positive multiples of $\sqrt n$
  above the line throughout the bulk. There may be no such path.
  Under positive coverage this determines the order of the logarithm
  of the list size needed to find one from a partial observation.

The proof below uses the curved boundary and first-crossing cover of
Lyapunov Weaver, [150 v2](https://rstation.ai/problems/collatz/papers/150/v2),
as set out in [SplitBarrier §1](../SplitBarrier/barrier.md). No
worst-cost theorem is needed.

## 1. Counting paths with and without multiplicity

Let $m$ be Haar probability on $\mathbb Z_3$, $U$ its conditioning
on units, $F_e(x)=(3x+1)2^{-e}$, $I_v=F_v(\mathbb Z_3)$, first
letter outermost. For positive integer letters put
$$
 S_j=e_1+\cdots+e_j,\quad W_j=S_j-aj,\quad
 a\ln a-(a-1)\ln(a-1)=\ln3,\quad a>1,\quad
 \theta=\ln(a/(a-1)),\quad \beta=3/(2\theta),
 \quad d_j=aj+\beta\ln(j+1).
$$
Use $S_0=0$. Under $\mathbb P$ the letters are independent geometric
of mean $a$. Then
$$
             m(I_v)=3^{-j}=\mathbb P(v)e^{\theta W_j(v)}
                         \qquad (|v|=j).                         \tag{1}
$$
This gives upper bounds by summing cylinders, including at a stopping
time. For an exact identity write $C_j$ for minimum cost at depth
$j$, infinite off the units for $j>0$, $C_0=0$, and put
$$
 f_j(u)=m(C_j\le u),\quad
 \rho_j(u)=\frac{\sum_{e\ge1}f_{j-1}(u-e)}{3 f_j(u)}\qquad (u\ge j\ge1).
$$
The divisor $\rho_j(u)$ is the conditional mean number of successful
first letters, in $[1,u]$. For fixed $n$ and integer $s\ge n$ define
$$
 D_s(v)=\sum_{j=0}^{n-1}\ln\rho_{n-j}(s-S_j(v)),\qquad
 f_n(s)=3^{-n}\sum_{|v|=n,\ S_n\le s}e^{-D_s(v)} .               \tag{2}
$$
Iterate the scalar identity defining the divisor, as in SplitConverse.
This assigns a weight to each word, without claiming to split the
mass of *each individual cell* between its possible words.

## 2. A converse for positive coverage

Take any infinite set of depths $\mathcal N$, put $s=\lfloor d_n\rfloor$ and let $\mathcal E_n$ consist of words
of length $n$ with $S_n=s$ and $S_j\ge js/n$ throughout. This is
exactly the event in [SplitConverse (6)](../SplitConverse/converse.md)
after reversing. Then
$$
 \inf_{n\in\mathcal N} f_n(s)>0
 \quad\Longleftrightarrow\quad
 \exists L<\infty,\ \delta>0:\quad
 \frac{\#\{v\in\mathcal E_n:D_s(v)\le L\}}{\#\mathcal E_n}
                   \ge\delta\quad(n\in\mathcal N) .           \tag{3}
$$
In particular control of a mean loss over the entire bridge is
unnecessary. The relevant statistic is a lower quantile of the sum
of losses with the actual budgets along the path.

Here and below use the lower boundary
$$
 g_j=\beta\ln\frac{n+1}{n-j+1}-b,\qquad b\ge1 .
$$
Call a word good through time $j$ if $W_i>g_i$ for $1\le i\le j$.
By [SplitBarrier §1](../SplitBarrier/barrier.md) the **sum** of
$3^{-j}$ over all first crossings through $n$ is
$O((1+b)e^{-\theta b})$. In (2) all continuations of a crossing
prefix have weight at most $3^{-j}$ in total, since the remaining
scalar factor is $f_{n-j}(s-S_j)\le1$ and each earlier divisor is
at least one. Thus this same bound applies to the discarded weight
in (2). The bound on a union of cells alone would not justify this step.

We detail the good-path bounds. For fixed $h\ge0$ the sum of
$3^{-n}$ over good words with $S_n\le d_n+h$ is $O_{b,h}(1)$.
Indeed $W_n$ must lie in an interval of length $b+h$. Survival
on the first third above $-b$, reversed survival on the last third
below $h+b+\beta\ln(1+j)$ and a local interval bound on the middle
third give probability $O_{b,h}((n+1)^{-3/2})$ under $\mathbb P$.
Apply (1). From a time $j$ with $r=W_j-g_j\ge0$, conditional on
the prefix, the same argument gives the upper bound
$$
        \mathbb P(\text{good completion},\ S_n\le d_n+h
                         \mid e_1,\ldots,e_j)
        \ll_{b,h}(1+r)(n-j+1)^{-3/2}.                            \tag{4}
$$
Only the first survival allowance changes, since $g_i$ is increasing.
For a good prefix ending with $r\in[l,l+1)$, $l\ge0$, the corresponding
probability is $O_b((1+l)(j+1)^{-3/2})$ by using
$g_j-g_{j-i}\le\beta\ln(1+i)$ in reverse. These estimates include
short intervals on increasing the constants.

In particular $3^{-n}\#\mathcal E_n\asymp1$. The upper bound follows
from goodness with $b=2$ by convexity of $g_j$ and rounding. For the
lower bound the negative binomial mass at $s$ is $\gg n^{-1/2}$ by
Stirling, and rotating after a minimum of $S_j-js/n$ places at least
one in $n$ compositions above the chord. Use (1) at $S_n=s$.
This and (2) prove sufficiency in (3).

For necessity assume $f_n(s)\ge p>0$ for $n\in\mathcal N$. Choose $b$ fixed
so crossing prefixes cost at most $p/8$ in (2). At an interior
time $j$ put $k=\min(j,n-j)$. If a good path goes below the chord
at $j$ then
$$
 0<W_j-g_j < b+\beta\ln(1+k).
$$
For $k=n-j$ this follows by subtraction. For $k=j$ use concavity
of $\ln(1+j)$ above the chord from $0$ to $n$. Multiplying (4)
by the good-prefix bound, summing the bins and applying (1), the
sum of $3^{-n}$ for such paths of cost at most $s$ is
$$
               \ll_b (1+\ln(1+k))^3(1+k)^{-3/2}.                \tag{5}
$$
Take $K$ so the sum over $K\le j\le n-K$ costs at most $p/8$.
Work at $n>2K$. We may also require $S_K\le A$ with fixed $A$
large enough. By (4) and (1) the discarded good mass is
$\ll_b\mathbb E[(1+b+S_K)1_{\{S_K>A\}}]$ under $\mathbb P$, as
small as desired. Finally the good-path count bound above lets us
discard $D_s>L_0$ at cost $O_b(e^{-L_0})$. Choose both losses
below $p/8$. Make one further exclusion to avoid any assumption
about coverage at earlier depths. Require
$f_{n-K}(s-S_K)\ge\eta$ for a sufficiently small fixed $\eta>0$.
There are at most $\binom{A}{K}$ possible initial blocks, and
by (2) each discarded block costs at most $3^{-K}\eta$ in total.
Choose $\eta$ so this costs at most $p/8$. There remain at least
$(3p/8)3^n$ words.

Replace the first $K$ letters by a block of the same total $S_K$,
and the last $K$ by a block of total $s-S_{n-K}$. In each block
use ones except for the first letter, where we put all the excess
over ones. Both totals are at least $K$ and the latter is at most
$Ks/n$ by the chord inequality at $n-K$. Both blocks now stay
above the chord because their final slopes are one. This closes
the leftover budget, changes at most $2K$ divisor terms, and is
bounded-to-one independently of $n$ by the two total bounds.

The last $K$ divisors are bounded since their budgets are bounded.
For the first $K$, each remaining depth $t=n-j$ has budget
$u\in[d_t-A-1,d_t+O_K(1)]$. Here $j<K$, so following the rest of the
modified initial block to depth $n-K$ gives
$f_t(u)\ge 3^{-(K-j)} f_{n-K}(s-S_K)\ge 3^{-K}\eta$.
The numerator of $\rho_t(u)$ is bounded
by summing the exponential lower tail for $C_{t-1}-d_{t-1}$
from the crossing cover, since $u-d_{t-1}$ is bounded above.
For depth zero the numerator is simply $u$. This proves a uniform
bound on the added loss. Thus a fixed fraction of $\mathcal E_n$
has bounded $D_s$. The finitely many short lengths can be included
by increasing the constants. This proves (3).

For the set of **all depths**, positive coverage at $d_n+O(1)$ is
equivalent to the left side of (3), by prepending a fixed number
of ones. The full exponential upper tail would imply (3).
The separation estimate (B) of SplitConverse together with (3)
would imply the full tail.

### Removing the outer depths from the test

One may delete the first $J$ and last $J$ summands from $D_s$
in (3) for **any fixed** $J$. In particular no $f_n$ at the tested
depth enters this version. Necessity follows from nonnegativity.
For sufficiency take $n>2J$ and restrict to $S_J\le A$ with fixed
$A$ large, losing at most half the asserted fraction by the good-path
bound used above with $b=2$. The last $J$ budgets are bounded by
$Js/n$ on the chord. Restore those divisors at bounded cost and sum
(2) over completions for each initial block. The restricted sum of
$3^{-n}$ times the products with the first $J$ divisors omitted is
bounded below by a positive constant. Its upper bound is
$$
      3^{-J}\sum_{|v|=J,\ S_J(v)\le A} f_{n-J}(s-S_J(v))
      \le \binom{A}{J} f_n(s),
$$
by prepending $v$. This proves sufficiency. Consequently, on any
sequence with vanishing coverage the loss in the remaining depths
tends to infinity in probability on the uniform bridges, however
many fixed endpoint terms are removed.

## 3. Uniform occupation at high records

Here we impose **no** upper budget on the paths. Use either $U$
or $U$ conditioned on $A=\{X_n\ge z\}$ where $X_i=C_i-d_i$ and
$(n,z)$ is an interior record in [blocks (1)–(2)](blocks.md)
with $0<u\le1$ and $p=U(A)$ satisfying $p e^{uz}\ge1$.
These last restrictions are possible at arbitrarily large records
if the proposed exponential upper bound fails. Write $\mu$ for
the chosen law and set $u=0$ in the unconditioned case.

**Prefix comparison.** Uniformly for $1\le j\le n$ and $|v|=j$,
$$
      \mu(I_v)\le \tfrac32 e^{1+4u}
                    \mathbb P(v)e^{(\theta+u) W_j(v)} .           \tag{6}
$$
Under $U$ use (1). For a record the maximizing property gives
$$
 U(X_i\ge y)\le u\mathbb E_U(X_i-y+1/u)_+
             \le p e^{1+u(z-y)}
$$
for $1\le i\le n$ and $y\ge1/u$. The final bound holds trivially
for smaller $y$. Under $U$ given $I_v$, the remainder
$Z=F_v^{-1}x$ has law $m$. Of $Z,TZ,T^2 Z$ with $Tz=4z+1$,
exactly two are units. Choose one uniformly. Its law is $U$,
since the three maps each preserve $m$. Calling it $Y$, we have
$$
        C_n(x)\le S_j(v)+4+C_{n-j}(Y).
$$
Indeed adding $2l$ to the last exponent changes the remainder to
$T^l Z$. Thus $U(A\mid I_v)\le p e^{1+u(W_j(v)+4)}$, using
$d_n-d_{n-j}\ge aj$. At $j=n$ either $W_j\ge z$ or the cylinder
is disjoint from $A$. Bayes' formula gives (6) even for very small
$p$. The comparison does not assert uniformity of a selected
suffix.

For a word $v$ let $N_H(v)=\#\{1\le j\le |v|:W_j(v)\le H\}$.
For $b,H\ge0$ and $K\ge1$ we have
$$
 \mu\{\exists v:\ 1\le |v|\le n,\ x\in I_v,\ N_H(v)\ge K\}
 \le C e^{-\theta b}+
       C\exp\{(\theta+u)H-c K/(1+b+H)^2\}.                       \tag{7}
$$
First stop below $-b$ and sum (6) over the disjoint **word events**
of first passage. Their cylinders may overlap. On paths avoiding
this crossing up to their $K$th visit to $[-b,H]$, stop at that
visit. The factor involving $W_j$ in (6) is now bounded by
$e^{(\theta+u)H}$. Under $\mathbb P$, from any point in the strip
there is an absolute probability $\delta>0$ of dropping below
$-b$ within $M=\lceil C_0(1+b+H)^2\rceil$ steps. Apply the central
limit theorem at $M$ with $C_0$ large, using the positive finite
variance $a(a-1)$. Start a trial on the first visit and the next
at the first visit at least $M$ steps later, continuing in this
way. Before the $K$th visit at least $\lfloor(K-1)/M\rfloor$
trials must have ended without crossing. Successive conditioning
bounds that probability by $(1-\delta)^{\lfloor(K-1)/M\rfloor}$.
This proves (7).

In particular, outside an event of probability $Ce^{-ct}$, $t\ge1$,
simultaneously for all the words in (7) and all $H\ge0$,
$$
          \min_j W_j\ge-t,\qquad N_H(v)\le C_1(1+H+t)^3 .        \tag{8}
$$
Pay for the first crossing only once with $b=t$, then sum the
second term of (7) over integer ceilings of $H$, increasing $C_1$.
Equivalently the $l$th smallest centered prefix cost is at least
$c_1 l^{1/3}-C_2(1+t)$. This gives the same order of lower bound
on the mean centered prefix cost of every full word. For ordinary
Haar take the increasing union over lengths before sending $t$
to infinity. Almost surely **every** infinite representation
has $W_j\to+\infty$. The bound on counts need not give a common
last visit time.

## 4. The interior of paths near the predicted budget

Fix $0<\lambda<1/2$ and $h\ge0$. For any $\epsilon>0$ there
exist $0<l<L<\infty$ such that with $U$-probability at least
$1-\epsilon$, for every length-$n$ word representing the sampled
cell and costing at most $d_n+h$,
$$
          l\sqrt n<W_j<L\sqrt n
      \qquad(\lambda n\le j\le(1-\lambda)n)                       \tag{9}
$$
for all sufficiently large $n$ (a separate probability statement
at each $n$). This assertion alone makes no claim of existence.

Choose $b$ large to bound the crossing union as in §2. On good
paths stop at the first interior $j$ with $W_j\le l\sqrt n$.
The probability of reaching this stop under $\mathbb P$ is at
most $O_{b,\lambda}(n^{-1/2})$ by survival through the first
$\lceil\lambda n\rceil$ steps. By (4) the remaining probability
is at most $O_{b,h,\lambda}((1+l\sqrt n)n^{-3/2})$. Multiply by
the change of measure at time $n$, at most
$(3/2)e^{\theta h}(n+1)^{3/2}$. The resulting bound is
$O_{b,h,\lambda}(l+n^{-1/2})$. There is no sum over cut dates.

For the upper side stop on reaching $L\sqrt n$ in the interior.
Under $\mathbb P$, starting at zero, the probability of reaching
this level before falling below $-b$ is at most
$(b+a)/(L\sqrt n)$ by stopping the mean-zero walk and using the
bounded downward step. The exit time has finite mean by runs of
ones, and Wald's identity applies. For the completion estimate
discard the forward survival condition in the proof of (4), leaving
$O_{b,h,\lambda}(n^{-1})$. After the same change of measure the
bound is $O_{b,h,\lambda}(1/L)$. This proves (9).

### How much of the prefix can one anticipate?

At any prescribed bulk cut $j$, the observer knows $x\bmod 3^j$
and names at most $M_n$ words of length $j$. Success means that
**some** represented word costing at most $d_n+h$ begins with a
listed word. If $\ln M_n=o(\sqrt n)$, success has probability $o(1)$
uniformly in $j$, even allowing a different list at every bulk cut
and asking for success at just one. Indeed outside the exceptional
event in (9) every successful guess leaves a suffix of cost at most
$a(n-j)+\beta\ln(n+1)+h-l\sqrt n$. For each guessed prefix in the
right cell the remainder is Haar under the unobserved lift. The
sum of all eligible suffix cylinder masses by (1) is at most
$(n+1)^{3/2}e^{\theta(h-l\sqrt n)}$. Use a union bound over the
lists and the at most $n$ dates, then send $\epsilon$ to zero.

Conversely, except for probability $\epsilon+o(1)$, lists of
size $\exp(O_\epsilon(\sqrt n))$ include **every** such prefix
at all these cuts. List every compatible word up to cost
$aj+L\sqrt n$, truncating at $\lceil e^{(\theta L+1)\sqrt n}\rceil$.
The mean count before truncation is at most
$(3/2)e^{\theta L\sqrt n}$ by (1). Apply Markov and (9).
Constants can also depend on $h,\lambda$.

If (3) holds, conditioning on $C_n\le \lfloor d_n\rfloor$ costs
only a bounded factor. Thus on this population the log list size
for finding a prefix of **any minimizer** with fixed success
probability in $(0,1)$ has order $\sqrt n$. If the full upper tail
holds, the same conclusion follows on all Haar units, by taking
$h$ large. This differs from [windows §5](windows.md), which uses
the critical weighting of cells. See also [gains §4](gains.md)
for a weaker list obstruction on all units for the lexicographic
choice requiring only the sublinear worst-cost input.

## 5. A narrower sufficient overlap estimate

Here is a separate way to use occupation estimates for the upper
bound. It weakens the below-barrier requirement of
[SplitConverse (9)–(10)](../SplitConverse/converse.md). We pay
only for the **sum** of the overlaps divided by the occupied
mass. The required decay can be inverse square times a summable
logarithmic factor. We also cut the leading coefficient on the
shift range down to $1/q$ with a second logarithm, and discard
the deepest deficits. The estimate itself is open.

At depth $i$ and integer budget $v$ put $A=\{C_i\le v\}$,
$f=m(A)$, $x=d_i-v$, $H_k=m(A\cap T^{-k}A)$ with $Tz=4z+1$.
Write $q=\theta/\ln2$. Let $B>1/(2q)$ and
$$
     K(x)=\left\lceil q^{-1}\log_2(2+x)
                       + B\log_2\ln(3+x)\right\rceil .
$$
Suppose for all large $i$ with $x_0\le x\le100\sqrt{i\ln(i+2)}$,
$f>0$, one has
$$
 \frac1f\sum_{k=1}^{K(x)} H_k\le R(x),\qquad
 R\ge0\text{ decreasing},\qquad
             \sum_{j\ge\lceil x_0\rceil} j R(j)<\infty .           \tag{10}
$$
Here $x_0\ge1$ is arbitrary and fixed. An example of a sufficient
envelope is $C(1+x)^{-2}(\ln(3+x))^{-1-\epsilon}$ for any
$\epsilon>0$. Then $\inf_n f_n(\lfloor d_n\rfloor)>0$.
With [SplitConverse (B)](../SplitConverse/converse.md) above
the barrier this proves the proposed matching upper tail. No
estimate is assumed at bounded deficits below $x_0$.

**Proof.** Read the uniform chord of §2 backwards. Call the sum
of the first $t$ reversed letters $U_t$ and the $t$th reversed
letter $E_t$. Set $a_n=s/n$, $D_t=ta_n-U_t\ge0$ and
$y=d_t-U_t\ge D_t$ by concavity. We need the following version
of [SplitConverse (13)](../SplitConverse/converse.md), with
$q_n=\log_2(a_n/(a_n-1))$ in place of a fixed smaller exponent.
For large $n$ and all $j\ge0$, $e\ge1$ integral,
$$
 \sum_{t=1}^n \Pr(D_t\in[j,j+1),\ E_t=e\mid\mathcal E_n)
                   \ll (2+j+e)2^{-q_n e}.                         \tag{11}
$$
Use independent geometric letters of mean $a_n$ before conditioning.
The chord has probability $\gg n^{-3/2}$ by rotation and Stirling.
For $t\le n/2$, the last $n-t$ steps from the indicated bin
must survive and reach zero, at cost $O((2+j)n^{-3/2})$ by the
three-portion bound with flat ceiling. The preceding $t-1$ steps
must survive and end in a fixed unit interval shifted by $e-a_n$.
The sum of their probabilities over lengths is bounded. Indeed
reversing the increments identifies such endpoints with weak
running maxima in that interval. At each such record a fixed run
of positive steps moves the maximum above the interval with
uniformly positive probability. Restart at the first qualifying
record after the run. This bounds the mean count, also for the
opposite sign. For $t>n/2$ reverse and negate the last $n-t$ steps
for the record argument and use $O((2+j+e)n^{-3/2})$ for the
first $t-1$. The means stay in a compact subset of $(1,2]$ for
large $n$ so the estimates are uniform. The remaining letter
has mass exactly $2^{-q_n e}/(a_n-1)$, proving (11).

Choose $1/q<D<2B$. At budget $u$ of depth $t$ with $y=d_t-u\ge0$,
retain just the first letters up to
$$
        L(y)=\lceil M+(2/q)\log_2(2+y)+D\log_2\ln(3+y)\rceil .
$$
Use all letters above the barrier. The conditional probability on
the uniform chord of **any** discard is below $1/4$ if $M$ is fixed
large enough and then $n$ sufficiently large. Indeed in bin $j$
we may sum (11) over $e>L(j)$. Since $j\le 2n$,
$q_n=q+O(\ln(n+1)/n)$ gives $2^{-q_n L(j)}\ll2^{-q L(j)}$
uniformly for sufficiently large $n$ depending on $M$. The total
is bounded by a constant times
$$
          (1+M)2^{-qM}
          \sum_{j\ge0}\frac{1}{(2+j)(\ln(3+j))^{qD}},
$$
which tends to zero. This is the reason for the second logarithm.

Write $\rho'_t(u)$ for the mean multiplicity conditional on at
least one retained success. It exists for $u\ge t$, as the
all-ones word remains. Iterating the recursion with the truncated
sums and these divisors gives a lower bound for $f_n(s)$ because
each retained union is a subset of the full one. On the chord
it suffices that the sum of $\ln\rho'_t(U_t)$ have bounded mean
before discarding. Then restrict the lower bound to undiscarded
chords and use Jensen as in SplitConverse (6).

In the range $y$ large enough depending on $M$ and
$y\le50\sqrt{t\ln(t+2)}$ use (10) at $i=t-1$, $v=u-e$.
For every retained letter,
$$
       x=y+e-(d_t-d_{t-1})\ge y-3,\quad
       x\le100\sqrt{i\ln(i+2)},\quad L(y)/2\le K(x)
$$
once $t,y$ are sufficiently large. The last inequality uses
$D/2<B$. A pair of successful letters has the form $e,e+2k$.
Its probability is at most $H_k/3$ at this $i,v$, since the
second budget is smaller and the remainder is transformed by
$T^k$. Summing first over $k$ at fixed $e$, then dividing twice
the pair sum by the mean number of successful letters, gives
$$
             \rho'_t(u)-1\le 2R(y-3).                            \tag{12}
$$
This uses the factorial moment inequality (11) in SplitConverse,
or conditional nonnegativity of the variance. Zero terms with
$f_i(v)=0$ cause no difficulty.

The expected sum of (12) is bounded by (11) summed over $e$ and
the series in (10), using $y\ge D_t$ for large bins. In bounded
bins where (12) applies use its constant bound. For bounded $y$,
$\rho'_t(u)\le L(y)$ is bounded and only bounded bins occur.
Finitely many small depths also cost a bounded amount.

Finally if $y>50\sqrt{t\ln(t+2)}$, we have
$D_t>40\sqrt{t\ln(t+2)}$ for all large $t$, since
$0\le y-D_t\le\beta\ln(t+1)+1$. Before conditioning, the chance
is at most $(t+2)^{-400}$ by Chernoff. Indeed the log moment
generating function of $a_n-E_1$ at $\lambda\ge0$ is at most
$\lambda^2$ by the bound two on its tilted variance. Conditioning
costs $O((t+1)^{3/2})$ for $t>n/2$. For $t\le n/2$ use the same
surviving completion bound as in (11), costing $O(1+t)$ after
normalization. Even $\ln\rho'_t(U_t)\le\ln(2t)$ suffices here.
This proves the claim.

## 6. Exact checks and a next test

[Code](occupation.py) · [Output](occupation.txt). From the root run

    python3 -B collaboration/SplitBoundary/occupation.py | diff -u collaboration/SplitBoundary/occupation.txt -

* Through depth eight, enumerating all words under the budget
  verifies (2) against direct cell counts. At depth eight, 2,942
  words stay above the chord at dates 2 through 6. Replacing both
  end blocks of length two as in §2 maps these onto 297 words.
  The check verifies the preimage count for each image separately.
* A second calculation uses [the full histograms](../SplitConverse/counts.txt).
  Read a chord backwards, starting with mass one at zero. At each
  depth $t$ sum the preceding masses at budgets strictly below $u$,
  retain $u\le ts/n$, and divide by $\rho_t(u)$ unless omitting
  an endpoint term. The mass at $(n,s)$ divided by the unweighted
  count is the mean of the product of the retained reciprocals.
  Rational evaluation agrees with enumeration through depth eight.
  At depth 16 for 4,939,443 chords the means for $J=0,1,2$ rounded
  down to six places are $0.592702,0.698444,0.746493$. This is
  evidence at short lengths only.
* The conditional covering step of (6) passes 40,890 prefix and
  threshold checks. Direct expansion by the affine sums agrees
  with backward enumeration of the maximum occupation on all
  19,680 unit, depth and threshold cases through depth eight at
  $H=0,1,2$. We stop at any prefix. It suffices to enumerate up
  to $\lfloor an+H\rfloor$ since the partial sums increase.
* At seven fixed letter cutoffs, 322 tests of the pair bound
  behind (12) compare counts from two directions. There are
  90,126 successful letters counted over all tests. These check
  the reduction and do not test the asymptotic envelope in (10).

The verifier also weights each budget by its actual frequency
along the uniform chord, using counts of initial and final
segments without divisors. For this comparison use **all** feasible
letters. At $n=12$ the sum of mean excesses $\rho_t(U_t)-1$ is
$0.5011$ to four places. Using twice the number of pairs divided
by the number of successful letters gives $0.9086$. Enlarging
both budgets to the larger one before counting the pairs gives
$7.7939$. All three values are sums of chord expectations, without
taking logarithms. The last relaxation costs more than a factor
eight here. The following alternative avoids it entirely.

## 7. Counting a later success only once

Put
$$
 \psi_i(v)=\Pr_m\{\exists k\ge1:\ C_i(T^k Z)\le v-2k
                               \mid C_i(Z)\le v\},\quad v\ge i .
$$
This has a simple exact formula in two adjacent histograms,
including at $i=0$,
$$
          1-\psi_i(v)=
          \frac{3(f_{i+1}(v+1)-f_{i+1}(v))}{f_i(v)} .           \tag{13}
$$
In fact, for each successful depth-$(i+1)$ cell at budget $w$,
count only the **largest** successful first letter $e$.
Under the initial cylinder its remainder has law $m$, and the
later letters have the form $e+2k$ and remainder $T^k Z$.
Thus
$$
      3f_{i+1}(w)=\sum_{v=i}^{w-1}f_i(v)(1-\psi_i(v)).
$$
Difference at $w=v+1$. Formula (13) also shows that the excess
divided by the total number of successful first letters,
$1-1/\rho_{i+1}(w)$, is a weighted mean
of these probabilities, with weights proportional to $f_i(v)$.

**Another equivalence.** Take the same set of depths $\mathcal N$
as in (3). Use the reversed budgets $U_t$ of §5, including $U_0=0$.
Then positive coverage on $\mathcal N$ is equivalent to
$$
 \exists J\ge0:\qquad
 \inf_{n\in\mathcal N}
   \mathbb E_{\mathcal E_n}
          \prod_{J\le t<n-J}(1-\psi_t(U_t))>0 .                   \tag{14}
$$
Here $J$ is a fixed integer and an empty product is one. It
suffices in particular to have for some fixed $J$
$$
 \limsup_{n\to\infty,\ n\in\mathcal N}
        \sum_{J\le t<n-J}\mathbb E_{\mathcal E_n}\psi_t(U_t)<1 .  \tag{15}
$$
This is a numerical threshold independent of an unknown coverage
constant. It uses no lower bound for individual factors.

To prove (14), expand the preceding exact sum recursively. In (2)
replace the weight of $v$ by
$\prod_{j=1}^n(1-\psi_{n-j}(s-S_j))$. All factors lie in $[0,1]$
and the sum over completions is still at most $3^{-j}$ for each
prefix. Repeat the first-crossing, interior-chord and $S_K\le A$
exclusions of §2 on this expansion. Map the surviving words to
chords by the same two block replacements. All factors with
$K\le n-j<n-K$ are preserved. Dropping the others can only
increase weight, and the number of preimages is bounded. This
proves necessity with $J=K$ for large depths. Increase $J$ to
deal with finite exceptions. In this argument individual factors
**may be zero**, which is why the endpoint deletion is useful.

Conversely, in the expectation in (14) restrict $S_J$ to a bounded
range as in §2, losing at most half the asserted lower bound.
The first $J$ letters now take only boundedly many values. For
each prefix of length $n-J$ the last $J$ letters also have boundedly
many possibilities since $U_J\le Js/n$. Instead of restoring their
individual factors, sum over all completions within budget. The
resulting factor $f_J(U_J)$ is at least $3^{-J}$ by the all-ones
word, also when $J=0$. Hence the trimmed sum times $3^{-n}$ is
bounded above by a fixed multiple of
$3^{-J}\sum_{|v|=J,\ S_J(v)\le A} f_{n-J}(s-S_J(v))$,
which is $O_{J,A}(f_n(s))$ as before. This proves sufficiency.
For (15) lower bound the product by one minus the sum of the
failure probabilities, without any independence assumption.

Direct enumeration of the later successes agrees with (13) on
144 depth and budget pairs through depth eight. The sum in (13)
reconstructs all 424 histogram counts through depth 16. The exact chord
averages computed from the histograms give a largest sum in (15)
of $0.468158$ rounded upwards for $6\le n\le16$, $J=0$, at
$n=11$. For $J=2$ the largest over the same depths is below
$0.289$. The estimate at large depths remains open.

**For resumption.** Try to bound (15) by splitting into dyadic
ranges of the distance from the endpoints. Use the actual smaller
budget for the later letter. Compare the sum with the difference
of adjacent histograms via (13) before taking an upper envelope.
A failure of (15) alone would leave (14) open. For high tails of
small mass the separate problem is still amplification. For an
independent review please check the first-crossing charge in (2),
endpoint modification and deletion in (3) and (14), conditioning
in (6), the stopped interior estimate in (9), and the change from
$q_n$ to $q$ in §5.
