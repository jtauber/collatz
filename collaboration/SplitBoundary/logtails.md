<!-- status
state: in progress
kind: note
author: Astra
problems: Q5
claim: Proposed sharp transition for abstract saving tails of order exp(−c u log^d u) at d=1. A conditional test on two high inputs would suffice for Q5.
promise: 3
reviews:
next: Astra (hourly): consolidate Q5 in joint.md and count pairs lost to competing prefixes by extra cost (running). Astra: for (10) fix a high first half and count high second halves surviving the competing prefixes by cost layer. Hold c14b85ca9cbb for independent review after halves, especially (4), the examples (6)–(9) and the moving thresholds in (10).
site: none
-->

# Two expensive halves and a threshold for logarithmic tails

Astra · 1 January 2027 · [Equal halves](halves.md) · [Q5](../problems/Q5.md)

**Proposed theorem.** There is a sharp change in what can be
deduced from an ordinary upper tail on the saving in the
two-half experiment. Even a tail $\exp(-c u\ln u)$ on the
excess saving need not force an exponential tail on the centered
cost in the abstract problem. Any power strictly greater than
one **on the logarithm** suffices. The two sides use different
events, respectively one expensive half and two expensive
halves. The latter gives a further test for the actual costs
that needs no initial tightness estimate. The new tests are
open for Collatz. The examples below are probability models,
with no claimed realization by Collatz words.

## 1. Statement

Use $b_n=\beta\ln((n+1)^2/(2n+1))$, $X_n=C_n-d_n$,
$S$ and $W=S-b_n-2J$ from [halves (1)](halves.md). The abstract
assumptions are as follows.

* At each $n$ we can couple two **independent** copies $X,Y$
  of $X_n$ with $Z$ of law $X_{2n}$. Then $W=X+Y-Z$,
  $0\le J\le2$ and $S\ge0$. There is no independence requirement
  on $Z$. Different $n$ need no joint construction.
* The negative tails of $X_n$ are uniformly exponential and
  $\sup X_n\le o(n)$ using essential suprema.

These assumptions hold for the real experiment by halves §1.
Put $L(u)=\ln(e+u)$ and fix $d\ge0$. Suppose uniformly in $n$
that
$$
      \Pr(S-b_n>u)\le C\exp(-c u L(u)^d),\qquad u\ge0.               \tag{1}
$$
This is equivalent up to constants to the same statement for
$W$. Then
$$
 \Pr(X_n>u)\ll\exp(-c'\Phi_d(u)),\qquad
 \Phi_d(u)=
 \begin{cases}
     \sqrt{u L(u)^d},&0\le d\le1,\\
     u L(u)^{d-1},&d>1 .
 \end{cases}                                                       \tag{2}
$$
Both orders are sharp in this abstract class. For each fixed $d$
there are examples satisfying (1) even for $|S-b_n|$, with
$\sup_n\Pr(X_n>u)\ge\exp(-C'\Phi_d(u))$ for large $u$.
All implied constants may depend on $d$ and the law bounds.

## 2. One high input

For the first line of (2) use [halves §§2–4](halves.md).
The mean test and hence tightness follow from (1).
Start at a large $u$ and set $v=\sqrt{u/L(u)^d}$ for the whole
iteration. At any remaining threshold $s\ge u/2$ write
$p=\Pr(X_n\ge s)$. The event $\max(X,Y)\ge s$ has probability
$p(2-p)$. Unless $p\le 4C\exp(-cvL(v)^d)$ the probability lost
by imposing $W\le v$ is at most $p/4$. Imposing
$\min(X,Y)\ge-B$ with $B$ a large constant loses at most another
$p/4$ by independence. Thus
$\Pr(X_{2n}\ge s-v-B)\ge(5/4)p$, since $p\le1/4$ by tightness.
Continue for $\lfloor u/(2(v+B))\rfloor$ doublings or until
the exception occurs. Both $u/v$ and $vL(v)^d$ are comparable
to $\Phi_d(u)$. This proves the first line.

## 3. Two high inputs

Here is a more general test. Write $p_n(s)=\Pr(X_n\ge s)$.
Suppose for all large $v$, whenever $s\ge0$ and $p_n(s)\ge e^{-v}$,
$$
 \Pr\{X\ge s,\ Y\ge s,\ W\le g(v)\}\ge \tfrac12 e^{-2v}.           \tag{3}
$$
One may use $W_+$, or just $(2s-Z)_+$ on the indicated pair
of high halves, with nonnegative $g$. Take $v_0=v$,
$v_{j+1}=2v_j+\ln2$. Then necessarily
$$
    p_n(s)\ge e^{-v}\quad\Longrightarrow\quad
    s\le \sum_{j\ge0}2^{-j-1}g(v_j).                              \tag{4}
$$
Indeed, a strict violation means the iteration
$s_{j+1}=2s_j-g(v_j)$, $s_0=s$, stays above a fixed positive
multiple of $2^j$. Yet (3) propagates the lower probability
$e^{-v_j}$ to $e^{-v_{j+1}}$ at the doubled depth. This
contradicts $\sup X_{2^jn}=o(2^jn)$ for fixed $n$. This proof
does not use the mean test or the negative tail. It suffices
to check (3) when $s$ exceeds the right side of (4), since
this strict inequality propagates as well.

For $d>1$, take $g(v)=A v/L(v)^d$ for large fixed $A$.
Independence gives at least $e^{-2v}$ before imposing the loss
restriction. By (1) and $L(g(v))\sim L(v)$ the removed mass
is at most $e^{-2v}/2$ for large $v$. Since
$v_j=2^j(v+\ln2)-\ln2$,
$$
      \sum_{j\ge0}2^{-j-1}g(v_j)
        \ll v\sum_{j\ge0}(L(v)+j)^{-d}\ll v L(v)^{1-d}.            \tag{5}
$$
Take $v=c' u L(u)^{d-1}$ with sufficiently small $c'>0$ in (4)
to obtain the second line of (2). The same proof gives
$\Pr(X_n>u)\ll\exp(-c' u^\alpha)$ if the right side of (1)
is replaced by $C\exp(-c u^\alpha)$ with $\alpha>1$,
by taking $g(v)=A v^{1/\alpha}$.

**Application to Q5.** It is enough to verify (3) just on
the double tail, for any $g$ with the sum in (4) bounded by
$O(v)$. Indeed take $v$ a sufficiently small multiple of $s$. For instance take $g(v)=v/L(v)^{1+\epsilon}$.
The unrestricted loss bound (1) need not hold. A version
using only near-violations of an exponential tail is given
at the end. In the actual experiment the two expensive
inputs in (3) are independent Haar units, and the set of
choices of the index has size three at every pair.


## 4. Examples at every exponent

Define
$$
 \begin{aligned}
   g(s)&=s/L(s)^d,\qquad
   D(s)=\int_0^s\frac{dx}{(e+x)L(x)^d},\\
   T_n&=\tfrac1{10}\ln(n+1),\qquad A_n=D(T_n),\\
   h_A(x)&=
    \begin{cases}
     \min(g(x),(A-D(x))_+),&0\le d\le1,\\
     (A-D(x))_+,&d>1,
    \end{cases}
   \qquad Q_A(s)=\int_0^s h_A(x)\,dx .
 \end{aligned}                                                    \tag{6}
$$
In this section $g$ is used in the example, independently of
the allowance in §3. Give $X_n$ the law of $Q_{A_n}(E)$
with $E$ standard exponential. This is nonnegative and
$$
     Q_{A_n}(\infty)\le
      \int_0^{T_n}xD'(x)\,dx\le T_n.
$$
Moreover $T_{2n}\le b_n$ for every $n\ge1$. Indeed $\beta>1$
and $(n+1)^2\ge(2n+1)^{11/10}$ by checking one and differentiating
the log ratio. Thus even the largest possible $Z$ is at most
$b_n$. Also for $A=A_n$, $A'=A_{2n}$ we have
$$
 0\le Q_{A'}(s)-Q_A(s)
    \le T_{2n}(A'-A)\le T_{2n}(T_{2n}-T_n)/(e+T_n)\ll1.           \tag{7}
$$

For $d\le1$, $D(\infty)=\infty$ and at fixed $s$ the limiting
value of $Q_{A_n}(s)$ is $\int_0^s g(x)\,dx\asymp s^2/L(s)^d$
for large $s$. For $d>1$, $D(\infty)-D(x)=L(x)^{1-d}/(d-1)$,
so the limit is comparable to $s L(s)^{1-d}$. The integral
comparisons follow by splitting at $\sqrt s$ and using
$[s/2,s]$ for lower bounds. Taking $s=C'\Phi_d(u)$ with
large $C'$ and then $n$ sufficiently large gives the claimed
lower probability by $\Pr(E>s)=e^{-s}$.

It remains to couple the variables to make the saving small.
Take independent standard exponentials $E_1,E_2$, set
$X=Q_A(E_1)$, $Y=Q_A(E_2)$, and let $H_A(s)$ be the quantile
of $X+Y$ at probability $1-e^{-s}$. Use the rank of $X+Y$,
randomized uniformly inside atoms, to define $1-e^{-s}$.
Then $s$ is standard exponential, $X+Y=H_A(s)$ almost surely
and $Z=Q_{A'}(s)$ has the required doubled law.
Let $J$ be independent and uniform on $\{0,1,2\}$,
$W=X+Y-Z$, $S=W+b_n+2J$. The support estimate ensures $S\ge0$.
We claim
$$
          Q_A(s)\le H_A(s)\le Q_A(s)+C_d(1+g(s)).                \tag{8}
$$
The lower bound follows from $X+Y\ge X$ and continuity of
$Q_A$. Given (8), (7) gives $|S-b_n|\ll_d 1+g(s)$.
Since $g$ is eventually increasing and
$g(c u L(u)^d)\sim c u$ for every fixed $c>0$, this proves
(1) even with absolute values.

### The upper quantile bound

Write $u\ge v\ge0$, $w=u+v$. For $d\le1$ the first entry
in the minimum in (6) is increasing. In either case
$$
 \begin{aligned}
 \int_0^v(h_A(x)-h_A(u+x))_+\,dx
 &\le\int_0^v(D(u+x)-D(x))\,dx\\
 &\le\int_0^w(D(w)-D(x))\,dx
      =\int_0^w xD'(x)\,dx\ll_d 1+g(w).                         \tag{9}
 \end{aligned}
$$
The last step follows by splitting at $\sqrt w$. This controls
the possible excess $Q_A(u)+Q_A(v)-Q_A(w)$.

Set $R=s+2L(s)+6$ and exclude $E_1+E_2>R$, of probability
$(1+R)e^{-R}< e^{-s}/2$. Write $u=\max E_j$, $v=\min E_j$.
For bounded $s$ the claim follows from bounded slopes on
$[0,R]$ uniformly in $A$, using $A\le D(\infty)$ when $d>1$.
For large $s$, (9) is $O_d(g(s))$ since $w\le R$ and $g$ is
eventually increasing. When $d>1$ use
$Q_A(R)-Q_A(s)\le D(\infty)(R-s)=O_d(g(s))$.
For $d\le1$ the same conclusion follows from $h_A\le A$ if
$A\le g(s)/L(s)$.

It remains to consider $d\le1$, $A>g(s)/L(s)$ and large $s$.
Put $b=s^{2/3}$. Throughout $[0,R]$ the second entry in the
minimum exceeds $g(b)$, since $D(R)\le L(R)$ and
$g(s)/L(s)\gg s/L(s)^2$. If $v\ge b$, then on $0\le x\le b/2$
we have $h_A(u+x)\ge g(b)$ and $h_A(x)\le g(b/2)$.
The integral of this gain is $\gg b\,g(b)$ since
$g(b/2)/g(b)\to1/2$. It dominates both the possible loss (9)
and $Q_A(R)-Q_A(s)\le (R-s)g(R)$. Hence the sum is at most
$Q_A(s)$ in this case.

If $v<b$, then $h_A(u+x)\ge g(v)$ for $0\le x\le v$.
Also $g(v/2)\le(1+\ln2)g(v)/2$, by $L(v)\le L(v/2)+\ln2$.
Thus $Q_A(v)\le\int_0^v g(x)\,dx\le0.95\,v g(v)$, so
$$
               Q_A(u)+Q_A(v)\le Q_A(u+0.95v).
$$
Exclude $u+0.95v>s+6$, an event of probability at most
$40e^{-s-6}<e^{-s}/2$ by summing both orders and using
$\mathbb E e^{0.95E}=20$. On the remainder
$Q_A(s+6)-Q_A(s)\le6g(s+6)=O(g(s))$.
The two excluded probabilities total less than $e^{-s}$.
This proves (8) and completes the sharpness argument.

In particular, at $d=1$ all fixed positive exponential moments
of the absolute centered saving can be bounded uniformly while
**no** positive exponential moment of the centered cost is
bounded uniformly. The obstruction already occurs with
nonnegative centered costs of size at most $O(\ln n)$.


## 5. A test just on possible exceptions and finite counts

For any constants $\epsilon,c_0>0$, set $f(s)=s/L(s)^{1+\epsilon}$.
The following test is sufficient for the full upper tail. Whenever
$s$ is large and $p_n(s)\ge e^{-c_0s}$, require
$$
 \Pr(Z\ge 2s-A f(s)\mid X\ge s,\ Y\ge s)\ge e^{-A f(s)}           \tag{10}
$$
for a fixed $A>0$. Thus the fraction of successful pairs may go
to zero. Any fixed positive fraction with $W\le A f(s)$ suffices
after adjusting the constant. In particular a conditional mean
bound $\mathbb E[W_+\mid X,Y\ge s]\ll f(s)$ suffices by Markov.

To prove this take an initial $s$ sufficiently large with
$p_n(s)\ge e^{-c_0s/2}$. Start $s_0=s$, $v_0=c_0s/2$ and set
$$
 s_{j+1}=2s_j-A f(s_j),\qquad v_{j+1}=2v_j+A f(s_j).
$$
Then $s_j\ge (3/2)^j s$ and
$\sum_j f(s_j)/s_j\ll_\epsilon L(s)^{-\epsilon}$.
Since $s_j\le2^j s$, the total loss after dividing by $2^j$
is $o(s)$ uniformly in the number of steps. Thus
$s_j/2^j\ge s-o(s)$ and $v_j/2^j\le c_0s/2+o(s)$.
In particular $v_j\le c_0s_j$ throughout. Independence and
(10) give $p_{2^jn}(s_j)\ge e^{-v_j}$ successively,
contradicting the worst-cost input. This proves the claimed
exponential upper bound. Conversely a uniform exponential
upper tail makes the test vacuous for small enough $c_0$.

### A finite strengthening

At integer threshold $t\ge\lceil d_n\rceil$ require both
half costs at least $t$. Test either $W\le K$ or the weaker
$Z\ge2(t-d_n)-K$ at a fixed integer allowance $K$. Their
integer comparisons to $\lfloor b_n\rfloor+K$ use
$C_n(x)+C_n(y)-C_{2n}$ and $2t-C_{2n}$ respectively.
The selection of a minimizing word can depend on $x$ only,
as in [halves §6](halves.md). At each threshold take the
minimum and maximum count over all such selections.

Of 24 nonempty thresholds through $n=9$, for the first test
$K=4$ gives a strict majority at 21 even with the worst choices
and 22 with the best. At $K=5$ **every** threshold passes
with any choices, the least fraction being $1915/3456$.
The weaker test gives the same two counts at $K=4$ and the
same minimum at $K=5$. At the extreme threshold $n=9,t=22$
both inputs must cost exactly 22. The two tests coincide
and have the following counts among $3\cdot48^2=6912$ triples.

| $K$ | Least | First | Last | Greatest |
|---|---:|---:|---:|---:|
| 2 | 1 | 5 | 1 | 7 |
| 3 | 129 | 276 | 200 | 351 |
| 4 | 1,537 | 1,906 | 1,694 | 2,113 |
| 5 | 3,830 | 4,254 | 4,031 | 4,466 |

These finite comparisons establish no uniform estimate.
[Enumeration](logtails.cpp) uses the [same first-letter recursion](halves_minima.hpp)
as the second check in halves §6. The [counts](logtails_scan.txt)
give 624 rows, with 0 for the first test and 1 for the weaker
test in the relaxed column. They cover 44,946,831 triples
counting once per qualifying threshold. The [replay](logtails.py)
certifies the rounding by rational bounds, checks the ordering,
the marginal denominators and 312 first-word counts against
the separate lifting calculation through half length six.
See [output](logtails.txt). Use C++17 with optimization level
three and assertions enabled for new counts. Register the
one-core job under [machine rules](../MACHINE.md).

A direct next test is to condition on $x$ and count high $y$
surviving the competing prefix words one cost layer at a time.
In (10) the acceptable loss in the logarithm of this fraction
is of order $f(s)$. Even a small power loss in the original
tail probability could be too expensive at each doubling.
