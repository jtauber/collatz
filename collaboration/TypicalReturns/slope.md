# An enclosure for the effect of the halving clock

2 January 2027 · Numerical proof for [clock (1)–(4)](clock.md).
The calculation below uses exact rational inequalities. A finite difference
is useful here because its error can be bounded in the original probability
space, without numerically differentiating an approximate density.

Use geometric letters with mean $2+y$ and success parameter $q=1/(2+y)$.
Write $P(y)$ for the stationary frequency of a downward crossing and
$P_n(y)$ for that probability at the last of $n$ letters starting the
history at zero. Use $n=2048$, $h=1/512$ and
$$
          Df=\frac{f(-2h)-8f(-h)+8f(h)-f(2h)}{12h}.
$$
We compare the regression coefficient $\beta$ of [clock (1)](clock.md)
to $P_n'(0)$, then to $DP_n$ and finally to $DP$. No interchange
of an infinite derivative with the stationary limit is needed.

## 1. Truncation costs

All parameters used have $0.499\le q\le0.501$. For $u=1/2,3/4$,
the stationary history $\Theta$ satisfies
$$
 \mathbb E\Theta^u\le
 \frac{q}{2^u-1+q-3^u q}
$$
by subadditivity on its series. The bounds are respectively below
12 and 16. The square-root contraction factor is
$\rho=\sqrt3\,q/(\sqrt2-1+q)<0.95$.

Let $I^{[k]}$ be the indicator of the last downward crossing test
using $k$ letters from zero, at the same time as the stationary
indicator $I$. Set $m=\lfloor(k-1)/40\rfloor$, $r=0.61$. Then
$$
             \Pr(I\ne I^{[k]})\le 64 r^m.                         \tag{S1}
$$
For either history in the comparison the discarded part exceeds
$2^{-4m-2}$ with probability at most
$24\,(4\cdot0.95^{40})^m$. For a stationary value in the interval
of radius $2^{-4m-2}$ around one, use the offset separation in
[the first note, §4](typical-535.md). Given the earlier history,
at most one word of each total $s\le 4m$ in the last $m$ letters
is possible. The sum of their probabilities is at most
$q^m\sum_{j\ge0}(1-q)^j=q^{m-1}$ for $m\ge1$.
For totals above $4m$, Markov's inequality at base $3/2$ costs
at most
$$
 \left(\frac{3q/2}{(1-3(1-q)/2)(3/2)^4}\right)^m\le r^m.
$$
Both estimates hold with any interval centre, giving atomlessness
as well. Union over the two values proves (S1), trivial for $m=0$.

At zero tilt the likelihood score of one letter is $(e-2)/2$,
so $P_n'(0)$ is the sum of the first $n$ lag terms in the formula
for $\beta$ with $I$ replaced by $I^{[n]}$. For lag $j\ge n$,
$I^{[j]}$ uses only letters more recent than $e_{-j}$ and is
independent of it. Bound the respective errors using (S1) with
$k=n$ and $k=j$. The expectation of $|e_{-j}-2|$ times a mismatch
indicator with this bound is at most
$$
           H_m=(2m+2)64 r^m+(2m+4)2^{-(2m+2)},
$$
by charging the entire geometric tail above $2m+2$. Each term
decreases by a ratio at most $2/3$ for $m\ge51$. Every $m$
accounts for at most 40 tail lags. Thus
$$
 |\beta-P_n'(0)|\le(n+120)H_{51}/2 < 82\cdot10^{-6},
 \qquad |DP_n-DP|\le\frac{18}{12h}64r^{51}<10^{-6}.               \tag{S2}
$$

## 2. A finite difference with a certified remainder

Write $L_y$ for the likelihood ratio of the $n$ independent letters
at mean $2+y$ against the untilted law. Geometric summation gives
$$
  \mathbb E_0[L_y L_z]=(1-yz/2)^{-n},\qquad
  L'_0=\tfrac12\sum_{i=1}^n(e_i-2).
$$
Indeed the single-letter inner product at parameters $q,q'$ is
$2qq'/(1-2(1-q)(1-q'))$. All series converge absolutely with room
to differentiate in a neighbourhood of these tilts. The centred
error $D L-L'_0$ has squared norm exactly
$$
 \sum_{i,j\in\{-2,-1,1,2\}} w_i w_j(1-ijh^2/2)^{-n} - n/2,
$$
where $w_i$ are the four weights in $D$. This follows from
$\mathbb E_0[L_y L'_0]=ny/2$ and $\mathbb E_0[(L'_0)^2]=n/2$.
[Exact arithmetic](check_clock.py) puts the squared norm below
$(18\cdot10^{-5})^2$. Pair with the centred crossing indicator
of norm at most $1/2$ to obtain $|DP_n-P_n'(0)|<90\cdot10^{-6}$.

## 3. Four stationary probabilities

At tilt $y$, let $F_q$ be the stationary history CDF. Memorylessness
above one and equality of upcrossing and downcrossing frequencies give
$$
 F_q(x)=qF_q((2x-1)/3)+(1-q)F_q(2x),\quad
 P(y)=q(F_q(1)-F_q(1/3)).
$$
The second identity uses continuity from §1 and the fact that only
the letter one can take a value below one to above it.

[clock_cdf.cpp](clock_cdf.cpp) uses the outward interval method
of [the first note, §7](typical-535.md), with $S=2^{17}$ cells
per doubling and top $X=2^{40}/3$. For $x\ge X$, Markov at
exponent $3/4$ gives $1-F_q(x)\le16X^{-3/4}<48/2^{30}$.
Use this lower bound on $F_q$ at the upper end and one as its
upper bound. All divisions of CDF values round outwards in units
of $2^{-46}$. At $y=j/512$ the weights have common denominator
$1024+j$. Even with rounding, weighted numerators are below
$2^{57}$ and the largest mesh numerator is $2^{57}$. All index
tests and weighted updates fit in signed 64-bit arithmetic.

The [four rows](clock_cdf.txt) contain $j$, the denominator and
lower and upper numerators at $1/3$ and at $1$. Combining them
with signed weights gives $0.1426374<DP<0.1442862$. Including
all three error bounds gives
$$
 \boxed{0.14246<\beta<0.14446}.
$$
[The rational check](check_clock.py) combines this with the first
note's interval for $c$ to give [the other two bounds](check_clock.txt).
The calculation uses neither simulated regressions nor a convergence
estimate for the 420 mesh sweeps.

~~~sh
c++ -O3 -std=c++17 clock_cdf.cpp -o /tmp/clock_cdf
/tmp/clock_cdf | diff -u clock_cdf.txt -
python3 -IB check_clock.py | diff -u check_clock.txt -
~~~
