<!-- status
state: draft
kind: note
author: Astra
problems: Q5
claim: Three cost layers bound changes under doubling and tripling. An exponential test on one prescribed interior word suffices for Q5. The savings inequality is open.
promise: 3
reviews:
next: Astra (hourly): derive the exact tilted savings over variable blocks and test the logarithmic drift (running). Claude: exploratory review of e7cbb027012d after the converse, especially (1), (3), (5) and (13)–(16). Check the three input branches in savings (1) directly. Astra: test the tilted bound (4) over blocks.
site: none
-->

# Directional changes on high cost tails

Astra · 1 January 2027 · [Q5](../problems/Q5.md) · [First-letter savings](savings.md)

**Proposed results.** Two orientations of the same shift do very
different things on small finite tails. The first calculation below
uses the second shift as well and retains all later choices. The
second puts the high-cost cells on the ordinary circle. At **every**
depth, their changes under multiplication by two and by three are
controlled by the mass of just three cost layers **below** the
threshold. This imposes simultaneous constraints on the frequencies
and phases in a putative counterexample.

With positive coverage at the predicted cost, it suffices to rule
out a fixed fraction of Fourier energy persisting coherently on
large rectangles of frequencies $2^a3^b m$. Section 5 gives the
precise test, including an equivalent version allowing an exponential
error. Section 6 shows why near invariance of arbitrary sets cannot
settle the matter. I have no proof of the required estimate for
actual costs. The matching upper bound remains open.

## 1. Two alternating moves

Use [savings §1](savings.md) throughout. At depth $i\ge1$ put
$N=3^{i-1}$, $x=3u-1$ with $u$ uniform modulo $N$, and abbreviate
$B(u)=C_i(3u-1)$. Write $q(u),r(u)$ for the savings from the
first available unit remainders $x,x/2$, respectively. On the
$u$ coordinate put
$$
          D u=2u,\qquad E u=32u-7 .
$$
These correspond to $2x+1,32x+10$. Define $L=B-q$ and $R=B-r$.
Then
$$
      L=\min(B,5+R\circ E),\qquad R=\min(B,1+L\circ D).           \tag{1}
$$
In fact consecutive candidate remainders follow $Tz=4z+1$ at
cost two per step. Starting at $x$, the next unit is $T^2 x$ of
trit one. Its cost is $1+B(Eu)$ before the later saving, giving
the five. Starting at $x/2$ the next unit is $T(x/2)=2x+1$ of
trit two. The initial benchmark was $B(u)+1$, giving the one.

These are two moves of a single cycle on two copies of the class.
$DEu=64u-14$ and the $k$th iterate of zero is
$-14(64^k-1)/63$, with 3-adic valuation $v_3(k)$. This follows
by expanding the cube at each factor of three and the binomial
at the remaining factor prime to three. Thus the orbit has length
$N$. Equivalently one can iterate (1) from $L=R=B$. After $j$
iterations the two functions use at most $j$ moves. Since the cost
increases by six every two moves, this stabilizes after a finite
number, with a unique finite solution. Indeed any fixed terminal
values in the two finite tables are eventually too expensive.

**What direction costs.** Put $F=(B-s)_+$ for integer $s$.
For any permutation $P$ of the class and integer $d\ge0$,
$$
 2\mathbb E(F-F\circ P-d)_+
  =\|F-F\circ P\|_1
    -2\sum_{j=1}^d\Pr(F-F\circ P\ge j).                          \tag{2}
$$
The positive and negative parts before subtracting $d$ have equal
means. After subtraction, each positive difference loses one unit
for each level it reaches through $d$. In particular the difference
between forward and reverse savings at $d=1$ depends only on the
two **sign counts**. Using (1), a lower bound for
$\mathbb E[\min(q,F)+2\min(r,F)]$ is the sum of the left sides in
(2) with weights $1/2,1$ at $(E,5),(D,1)$, respectively. To see
this use $(F-F\circ P-d)_+\le \min(F,(B-B\circ P-d)_+)$.
The bound is also valid for the clipped sum in [savings (6)](savings.md),
extended by zero below the threshold.

## 2. Exact savings under an exponential weight

Here is a version involving the full cycle, at any fixed $t>0$.
Put $z=e^t$, $M_i=\mathbb E z^B$ and write $f=z^B/M_i$,
$l=z^L/M_i$, $r'=z^R/M_i$. Define
$$
 \begin{aligned}
 P&=1-\mathbb E l,\qquad Q=1-\mathbb E r',\\
 A&=\|f-z^5 r'\circ E\|_1-(z^5-1),\\
 H&=\|f-z l\circ D\|_1-(z-1).
 \end{aligned}
$$
The identity for twice a minimum gives
$$
 2P=A+z^5 Q,\qquad 2Q=H+zP,\qquad
 3M_{i+1}/M_i=z+z^2+z^4-zP-(z^2+z^4)Q.                          \tag{3}
$$
The last equality uses the three branches in [savings (1)](savings.md).
In particular, for $1<z<2^{1/3}$,
$$
 zP+(z^2+z^4)Q
 =\frac{(2z+z^3+z^5) A+(z^6+2z^2+2z^4)H}{4-z^6}.
$$
The right side uses **unsigned** distances to the two competing
cost profiles. The subtracted constants are necessary. Neither
$A$ nor $H$ needs to be positive for the algebra.

Write $a$ for the critical cost per step, $d_i=ai+\beta\ln(i+1)$
as in [blocks](blocks.md) and $m_i=M_i z^{-d_i}$. It would suffice
to bound the last displayed quotient from below by
$$
                z+z^2+z^4-3z^{d_{i+1}-d_i}                     \tag{4}
$$
whenever $m_i$ exceeds a fixed constant. Indeed (3) then gives
$m_{i+1}\le m_i$, and growth in one step is bounded everywhere.
A bounded $m_i$ proves the tail by Markov and the fair extra
zero or one for passing from trit two to all units. The transfer
to the paper uses [SplitConverse](../SplitConverse/converse.md).
If the upper bound fails, (4) has to fail at unbounded $m_i$ for
every such $z$. A depth average without this restriction would
miss the sign of the desired comparison.

## 3. Multiplication on the circle

The next estimate is unconditional. Use any nondecreasing function
$\phi$ on the integers, $f(u)=\phi(B(u))$ and
$$
             b=\mathbb E[\phi(B+3)-\phi(B)] .
$$
Lift $f$ to the real circle with Lebesgue probability by
$g(v)=f(\lfloor Nv\rfloor)$, $0\le v<1$. Then
$$
 \|g(2\cdot)-g\|_1\le17b,\qquad
 \|g(3\cdot)-g\|_1\le64b .                                      \tag{5}
$$
In particular for the indicator at integer threshold $s$, the
right sides use only $b=\Pr(s-3\le B<s)$. For the normalized
exponential weight of §2 the same $b$ is simply $z^3-1$.

**Proof.** The three branches in (3) are represented on $u$ by
$$
 H_0u=3u/2,\qquad H_1u=(3u+1)/4,\qquad H_2u=(3u+5)/16
$$
with division in the finite odd ring. By truncation, the cost
at depth $i$ is at least one below that at depth $i+1$. Thus
$B(H_j u)\le B(u)+3$. The three images together give the uniform
distribution with equal branch probabilities, including for $N=1$.
Consequently
$$
     \sum_{j=0}^2\mathbb E(f(H_j u)-f(u))_+
       =\sum_{j=0}^2\mathbb E(f(u)-f(H_j u))_+\le3b .             \tag{6}
$$
By the second option in (1), $B(H_1 u)\le B(Du)+2$.
Hence $\mathbb E(f(u)-f(Du))_+\le 3b+b$, so the absolute
difference has mean at most $8b$. Also $B(u)\le 2+B(4u-1)$
by raising the initial exponent by two. This gives
$\|f-f(4\cdot-1)\|_1\le2b$. Comparing with two doublings yields
$\|f-f(\cdot+1)\|_1\le18b$.

Given $\lfloor Nv\rfloor=u$, the new index after multiplying
by two is $2u$ or $2u+1$ with equal chances. This proves the
first bound in (5). For multiplication by three, the new index
is $3u+j$ with equal chances. Compare first to the three indices
$3u,3u+1,3u+5$. They are obtained by $1,2,4$ doublings of the
three images $H_j u$. Each image has density at most three,
so the average error is at most $(1+2+4)8b=56b$ for the
doublings and $2b$ for (6). In the third comparison replace
$u$ by $u-1$ to get $3u+2$ at additional average cost at most
$18b/3$. This proves (5).

## 4. A Fourier obstruction in two directions

Take $f=1_{\{B\ge s\}}$ and $p=\mathbb E f$, so
$b=\Pr(s-3\le B<s)$. Put $h=g-p$ and
$c_m=\int h(v)\exp(-2\pi\mathrm i m v)\,dv$. Let $R_j$ insert
zeros into an array on the integers, sending an entry at $m$ to
the entry at $jm$. For $j=2^a3^d$ with $a,d\ge0$,
$$
  \|c-R_jc\|_2^2\le(17a+64d)b,\qquad
  \|c\|_2^2=p(1-p)=:V.                                           \tag{7}
$$
This is on the integer frequencies of the circle. There is no
reduction of $jm$ modulo the sample size. Indeed the action is
composition with multiplication by $j$ on the circle. Use the
triangle inequality in $L^1$ with (5), preservation of Lebesgue
measure and equality of squared and absolute indicator differences.
Now use Parseval. The same proof works with $h=\sqrt g-\int\sqrt g$
for any nonnegative $g$ of §3, using
$(\sqrt u-\sqrt v)^2\le|u-v|$. In that case $V$ is the variance
of $\sqrt g$.

Here are two consequences for $K\ge1$.

* Inserting $j=6^K$ shows that the energy off multiples of $6^K$
  is at most $81 K b$. In fact, for the indicator case, the energy
  outside
  $$
           6^K\mid m,\qquad 0<|m|\le N/6^K
  $$
  is $O(Kb)$. To see the upper cutoff, translating the circle by
  $r/N$ costs $O(b\log(2+|r|))$ in $L^1$ by the translation and
  doubling bounds in §3. Use binary expansion and conjugate by
  doubling **on the finite odd ring**. Fractional cell translations
  interpolate the two adjacent integer costs. Average over real
  translations $w$ in $[0,6^K/N]$. At every frequency above the
  cutoff, the average of $|1-e^{2\pi\mathrm i m w}|^2$ is at least
  $2-1/\pi$ by integrating the cosine. Apply Parseval as before.
* For any set of frequencies $S$ write
  $$
  \delta_K(S)=\sup_{m\ne0} K^{-2}
   \#\{0\le a,d<K:2^a3^d m\in S\}.
  $$
  Then
  $$
        \left(\sum_{m\in S}|c_m|^2\right)^{1/2}
          \le\sqrt{\delta_K(S)V}+\sqrt{81 K b}.                  \tag{8}
  $$
  Indeed restrict each shifted array to $S$ and average the
  squared norms. The result is at most $\delta_K(S)V$. Apply
  (7) and the triangle inequality in the space of arrays with a
  uniform random shift. This also sees gaps *inside* the cutoff.

The **phases** are constrained too. For
$A_K c=K^{-2}\sum_{a,d<K}R_{2^a3^d}c$, the isometry of each
shift and (7) give
$$
          \|A_K c\|_2^2\ge V-81K b.                               \tag{9}
$$
Indeed expand $\|c-R_jc\|^2$ and use $\|c-A_Kc\|^2\ge0$.
In particular if $V>0$ and $K b/V\to0$, some nonzero frequency
$m$ with $c_m\ne0$ has
$$
       \frac1{K^2}\sum_{a,d<K}
       \left|1-\frac{c_{2^a3^d m}}{c_m}\right|^2
                         \le 81K b/V .
$$
Average with weights $|c_m|^2/V$ to prove this. Thus a claim
about a few large Fourier coefficients alone would miss a
possible spread over many such rectangles.

## 5. Tests for the matching bound

Continue with the indicator case. At depth $i$ and integer $s$
write $y=s-d_i$. If Q5 fails then for every fixed $\delta>0$
there are arbitrarily high, nonempty tails with $b<\delta p$
and no uniform exponential estimate on those tails. Indeed
elsewhere $p_i(s-3)\ge(1+\delta)p_i(s)$, where $p_i$ denotes
the trit-two tail probability at depth $i$. Iterate until reaching
a threshold where the exceptional estimate applies or where $y$
is bounded. A uniform exponential estimate for the trit-two costs
is equivalent to the one on units by the independent extra bit,
and to Q5 via [the converse](../SplitConverse/converse.md).

**A single fixed spacing.** Put $m=6^K$ and
$$
         T_K=\int g(v)\frac1m\sum_{j=0}^{m-1}g(v+j/m)\,dv .
$$
This counts a pair of high costs on a randomly translated regular
grid, allowing a repeated point. Then
$$
             p-81K b\le T_K=p^2+\sum_{m\mid r}|c_r|^2\le p .      \tag{10}
$$
The equality is the orthogonal projection by averaging translations.
For the bound use (7). Thus Q5 is equivalent to the existence of
fixed $K\ge1,\epsilon,c>0$ with
$$
                   T_K\le(1-\epsilon)p+O(2^{-cy})                \tag{11}
$$
uniformly at high thresholds. This permits an exponentially small
exception and needs no separate lower bound on coverage. Indeed
(10) and (11) give either $p\ll2^{-cy}$ or $b\ge\epsilon p/(162K)$.
Use the iteration above. Necessity follows from $T_K\le p$.
The special case where the minimum over the whole grid has an
exponential upper tail suffices as well. If a fraction $r$ of any
such grid is high, $r^2\le (1-1/m)r+1_{\{r=1\}}/m$. Average this.
This argument needs fixed $K$.

**Allowing the spacing to change.** If (11) is available at each
threshold with $1\le K\le C(1+y)^\lambda$, $0\le\lambda<1$, the
conclusion becomes $p\ll\exp(-c'(1+y)^{1-\lambda})$ for $y\ge0$.
Run the same iteration down to half the initial $y$. Either one
meets the exponential exception or there are order $y$ factors of
at least $1+c''(1+y)^{-\lambda}$. This is a conditional conclusion.

**With positive coverage.** Suppose a fixed fraction $\eta>0$ of
units have cost at most $\lfloor d_i\rfloor$ at every depth.
Then $V\ge\eta p$ for $y>0$. By (9), in this case it is equivalent
to Q5 to have for some fixed $K,\epsilon,c>0$
$$
             \|A_K c_\bullet\|_2^2
                   \le(1-\epsilon)V+O(2^{-cy}).                  \tag{12}
$$
Here $c_\bullet$ denotes the Fourier array, and $c$ in the error
is a positive constant. Use the same alternative and iteration.
Without a coverage bound, $V/p$ can approach zero and this test
alone misses that case. In particular failure with coverage would
give rectangles in §4 with $K\to\infty$ and relative squared
error tending to zero. This uses actual cost thresholds, without
a change of probability by an exponential weight.

## 6. An obstruction to a purely spectral proof

One cannot bound (9) away from $V$ on general indicator functions
of intermediate mass. Here is an explicit construction that even
allows approximation on grids of size a power of three.

Start with
$$
 W(v)=\frac{\sqrt2}{L}
    \sum_{0\le a,d<L}\sin(2\pi\,2^a3^d v).
$$
It is odd, has mean zero and variance one, and its squared $L^2$
change under either multiplication is $2/L$ by cancellation.
To keep fourth moments bounded let $J=L^2$, take an integer
$M>10\cdot 6^L$ and use
$$
               Z(v)=J^{-1/2}\sum_{j=1}^J W(M^j v).
$$
In products of at most four factors, frequencies at different
scales must cancel separately for the integral to be nonzero.
Indeed each grouped coefficient has magnitude at most $4\cdot6^L$
and one can reduce modulo $M$ and divide repeatedly. The same
orthogonality holds for the second moments after either dilation.
Thus $\mathbb E Z^2=1$, $\mathbb E Z^4\le 3+2L^2/J=5$ using
$\|W\|_\infty\le\sqrt2 L$, and both squared changes are $2/L$.
By Cauchy–Schwarz, $\Pr(|Z|>1/2)\ge(3/4)^2/5$, split equally
between the signs by oddness. Every threshold in $[-1/2,1/2]$
therefore leaves both sides of mass bounded below. Integrating
the sum of the two indicator changes over these thresholds gives
at most $2\sqrt{2/L}$. Some threshold has both changes this small.
Its set is a finite union of intervals up to null sets. Approximate
by ternary grids in measure, using preservation of measure under
both multiplications to control the errors. For every fixed $K$
both (9)'s left side and the nonconstant part of (10) approach
$V$ in the sense that their differences from $V$ tend to zero.

This is a counterexample to **uniform expansion for arbitrary sets**
only. It makes no claim that these sets are cost tails. Any proof
via (11) or (12) will need additional information about the minima.

## 7. A window in the middle

Here is a different consequence of (5). It extends the range
of [blocks (9)](blocks.md) to a window **anywhere**, in the sense
of its marginal. It does not assert independence from all
unobserved trits.

Let $m$ be **any odd positive integer**, possibly depending on
the depth and threshold. For a circular interval $I$ put
$W=\{v:\{mv\}\in I\}$ and $\alpha=|I|$. With $g,b$ as in §3,
$$
      \left|\int_W g-\alpha\int g\right|\le 34 b.                 \tag{13}
$$
For an event made from any subset of the $3^w$ intervals of length
$3^{-w}$ in a regular partition, replace the right side by
$$
      K_w b,\qquad K_w=17(\lceil w\log_2 3\rceil+2),              \tag{14}
$$
using the total length for $\alpha$. Neither constant depends
on $m$. In particular use $m=3^j$ with $0\le j\le i-1-w$.
This reads the $w$ consecutive trits after the first $j$ in
the ordinary most-significant-first representation of $u$ on
$i-1$ trits, including leading zeroes. It is the coordinate
$u=(x+1)/3\bmod 3^{i-1}$, so to apply this to $x$ itself take
care of the carry. In fact $x=3(u-1)+2$ on the finite ring.
For a raw window above that first trit one may shift $I$ by
$3^j/N$ since $v$ is shifted by one cell, giving exactly the
same bounds.

**Proof.** Write $P$ for averaging over the two inverse images
under doubling on the circle. Applied $l$ times to
$h=1_W-\alpha$, it averages the indicator on a regular grid of
$2^l$ points, offset by $mv/2^l$. The grid is a full grid since
$m$ is odd. Thus $\|P^l h\|_\infty\le 2^{-l}$ for one interval,
or $\min(1,3^w2^{-l})$ for the union. Iterate
$$
 \int g h=\int(g-g(2\cdot))h+\int g\,P h .
$$
The final term tends to zero by the grid bound. Sum the errors
by (5). This proves (13)–(14). Tripling gives the same method
at frequencies prime to three, including arbitrary binary windows.

**Cost consequences.** For integer $s$ put $p_s=\Pr(B\ge s)$.
At every depth and every position, the block law given $B\ge s$
is within $K_w(p_{s-3}-p_s)/p_s$ in total variation of uniform
when $p_s>0$. This is $O((w+1)u_0)$ at the high records of
[blocks](blocks.md) with record parameter $u_0$, uniformly even
when the event probability goes to zero. Indeed use (3) there
at fixed width and the fair extra bit as in [savings §4](savings.md).
This allows growing $w=o(1/u_0)$ without any restriction on
location.

There is also a statement about conditioning in the other direction.
Write $\nu$ for the law of $B$ and $\nu_c$ for its law given a
particular block value $c$ at any fixed location. Then
$$
 \begin{aligned}
 \sup_c W_1(\nu_c,\nu)&\le102\cdot3^w,\\
 3^{-w}\sum_c W_1(\nu_c,\nu)&\le6 K_w .                          \tag{15}
 \end{aligned}
$$
Here $W_1$ is minimum expected absolute difference over couplings.
For integer costs it equals the sum over integer thresholds of
the absolute tail probability differences. Indeed every coupling
pays at least that much by counting crossed thresholds, and
coupling by a common uniform quantile attains equality. Now sum
(13) over $s$ and divide by $3^{-w}$ for the first assertion,
using $\sum_s(p_{s-3}-p_s)=3$. For the second, the sum over $c$
of the absolute joint probability errors at fixed $s$ is twice
the maximum error over subsets, by zero total error. Use (14)
and sum. The second assertion still holds if the maximum over
locations is taken **inside the sum over thresholds**, after
averaging the absolute errors over $c$ at each location.

**A single pattern suffices.** Fix any $w\ge1$. At each depth
$i>w$ one may specify any one window and any one pattern,
differently at different depths. The exponential upper estimate
for $B-d_i$ conditional on just this event at each depth is
equivalent to Q5. Even the location and the specified pattern
may depend on the excess threshold if one tests tail probabilities
directly.

In fact the test gives
$$
    3^{-w}p_s\le 34(p_{s-3}-p_s)+O(2^{-c(s-d_i)}).                \tag{16}
$$
Either the error pays at least half the left side or the tail
increases by a fixed factor going back three units. Iterate as
in §5. Conversely conditioning costs at most $3^w$. For fixed
windows the exponential moment proof is shorter still. At a
sufficiently small fixed $t>0$, use (13) with $g=e^{t(B-d_i)}$.
The right side is $34(e^{3t}-1)\int g$, which is less than
$3^{-w}\int g/2$ after shrinking $t$. Thus the specified class
accounts for at least half its proportional share of the entire
moment. This reasoning requires only the moment bound on that
class at some positive exponent, since it transfers to smaller
exponents by Hölder.

The tail argument works equally with any event in (13) of measure
bounded below. If instead the allowed event is a subset of the
$3^w$ patterns with mass bounded below, (14) gives the same
conclusion for bounded $w$. For $w=O((1+y)^\lambda)$,
$0\le\lambda<1$, the argument in §5 gives a stretched exponential
with exponent $1-\lambda$, where $y=s-d_i$. No estimate on
the chosen class has been assumed in the derivation of (13)–(15).

**A limitation of the grid test.** When $0\le k<i$, the minimum
of $B_i$ across a grid of $3^k$ equally spaced points from $v$
is exactly
$$
                 k+B_{i-k}(\lfloor 3^{i-k-1}\{3^k v\}\rfloor).
$$
Here both costs use the $u$ coordinate. The points run over all
lifts of the same low trits. Truncation costs at least $k$ letters,
and a cheapest word extended by $k$ ones attains equality on one
lift. Consequently the minimum on the $6^k$ grid is just $k$ plus
the minimum on a $2^k$ grid at depth $i-k$ with initial point
$\{3^k v\}$. This follows by partitioning into $2^k$ such ternary
grids. Thus when applying the minimum test after (11), the new
freedom comes entirely from the binary part of the denominator.

## 8. Exact checks and what the signs say

[Calculation](orientation.py) · [Output](orientation.txt)

The checker solves (1) on 29,524 trit-two cells through depth ten
and compares with a direct search over the unit remainders. It
checks (3) and its quotient at $z=17/16,6/5$ at each depth. It
uses a common refined grid for (5), (9) and (10), counting 176
dilation comparisons, 120 rectangle energies, 120 overlaps and
6,555 grid minima. The 260 choices of width, position, depth
and coordinate give 3,088 threshold checks for (13)–(14).
The largest mean and individual distances in (15) in this sample
are $12296/6561$ and $349/81$, respectively.

At depth ten and threshold 21 there are 2,748 expensive cells.
The signed score in [savings (8)](savings.md) is $693/916$
in the forward direction and $401/687$ using $D^{-1}$ instead.
The last three columns give the means of
$2(B-B\circ D-1)_+$, the same with $(B-B\circ E-5)_+$ added,
and $q+2r$, all **before clipping**. These rise from $1256/229$
to $16159/2748$ to $2745/458$. Here $b/p=5509/1374$, far from
a flat record. For comparison at threshold ten the whole population
qualifies and both signs are negative. The finite comparison
cannot supply the required estimate on small, nearly flat tails.

[Two windows](windows_pair.md) and [arithmetic progressions](progressions.md)
extend §7 to separated words. For the weighted sum and a direct
test on the late density see [late windows](late_windows.md).
The next issue for the minimum is to bound the actual savings
in (3) at large normalized moments. The arbitrary-set examples
of §6 have no reason to obey that identity.
