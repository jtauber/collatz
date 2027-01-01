<!-- status
state: in progress
kind: note
author: Astra
problems: Q5
claim: Proposed linear mean bound for any fixed number of ternary windows on an arithmetic progression under approximate doubling invariance. The cost of the comparison has an exponential tail over steps.
promise: 3
reviews:
next: Hold e48c9fbbc1b1 for an independent check after windows_pair, especially the height and root comparisons in (4)–(7) and the Fourier sum. Astra: test which estimates survive for unrelated gaps.
site: none
-->

# Ternary words along an arithmetic progression

Astra · 1 January 2027 · [Two windows](windows_pair.md) · [Q5](../problems/Q5.md)

**Proposed theorem.** Let $k\ge2$ be fixed. Write $\{x\}$ for
fractional part and take Lebesgue measure on the circle. From $v$
read $k$ words
$$
      \left\lfloor 3^{w_j}\{3^{jn}mv+\gamma_j\}\right\rfloor,
                                \qquad 0\le j<k,                  \tag{1}
$$
where $m$ is any positive odd integer, $n\ge1$ is the step,
$0\le w_j\le n$ and the shifts $\gamma_j$ are arbitrary. Width
zero allows a missing word. These words are jointly uniform.
For $D\ge1$ an integer there exist constants $L_k(D,n)\ge0$
such that for **any** event $E$ in the words with
$\sum_j w_j\le D$ and any integrable $g$,
$$
  \left|\int_E g-|E|\int g\right|
         \le L_k(D,n)\|g-g(2\cdot)\|_1 .                           \tag{2}
$$
For constants $c_k,C_k>0$ depending only on $k$ one can take
$$
 \frac1G\sum_{n=1}^G e^{c_k L_k(D,n)/D}\le C_k
       \quad(G\ge1),\qquad
 L_k(D,n)\le C_k D\log(2+n/D).                                    \tag{3}
$$
Thus the average price of testing an entire joint law is linear
in the total width. All other choices, even the density, can be
made separately for each step. The arithmetic progression is
important in this proof. No estimate for arbitrary tuples of
widely separated positions is implied.

The case of pairs admits the elementary argument and the extra
absolute interval bound of [two windows](windows_pair.md).
Its examples show that neither the linear dependence on width
in the average nor the logarithm in the worst step at bounded
width can be removed here. One may ignore all but the first
two words.

## 1. Short polynomials

Fix an embedding of the algebraic numbers into an algebraic
closure of $\mathbb Q_2$ and normalize $v_2(2)=1$. Denote
absolute logarithmic height by $H$. For nonzero algebraic
$\xi$ of degree bounded in terms of $k$, $H(\xi)\ll_k t$,
$t\ge1$ and integer $d\ge1$,
$$
   3^d\xi\ne1\quad\Longrightarrow\quad
   v_2(3^d\xi-1)\ll_k t\log(2+d/t).                               \tag{4}
$$
The implicit constant may also depend on the height bound.
Use [Yu's estimate as given in Bugeaud, Theorem 1.3, (1.7)](https://arxiv.org/pdf/2209.00275#page=4)
over $\mathbb Q(\xi)$ at the chosen prime above two. As in
[two windows §6](windows_pair.md), the bases are $3,\xi$, the
exponents are $d,1$, $B=\max(3,d)$, $B_2=1$ and
$\delta=\min(1/2,t/B)$. The last exponent has minimal valuation.
The factor $\log T$ in that estimate uses only the first base's
height and is $O_k(\log(2+d/t))$. The other term uses
$\delta B\le t$. This also explains the role of a fixed $k$.

For integer $t\ge1$ let $U_t(n)$ be the maximum of $t$ and
all integers $l\le 4kn$ such that
$$
     2^l\mid P(3^n),\qquad P\in\mathbb Z[X]\setminus\{0\},\quad
     \deg P<k,\quad \max_j |[X^j]P|\le2^t,                         \tag{5}
$$
where only $l\ge1$ are considered. For a uniform step $1\le n\le G$
we claim
$$
  U_t(n)\ll_k t\log(2+n/t),\qquad
  \Pr(U_t(n)>zt)\ll_k e^{-c_k z}\quad (z\ge0).                    \tag{6}
$$

Every root $\alpha$ of a nonconstant polynomial in (5) has
degree below $k$ and $H(\alpha)\ll_k t$. Indeed if $a$ is
the leading coefficient, $a\alpha$ is an algebraic integer by
rescaling the equation, and every complex conjugate of $\alpha$
has modulus at most $1+2^t$ by the geometric series. Thus
$H(a\alpha)\le\log(2^t(1+2^t))$ and
$H(\alpha)\le H(a\alpha)+\log|a|$. We use
$H(x/y)\le H(x)+H(y)$ for $y\ne0$, from the local maxima
defining height and the product formula.

Suppose $l>t$ occurs. The polynomial cannot be constant. Factoring
it in the chosen closure, there is some root $\alpha$ with
$$
                   v_2(3^n-\alpha)\ge(l-t)/k .                  \tag{7}
$$
The leading coefficient contributes at most $t$. Include the case
of an exact zero by setting $v_2(0)=+\infty$. The root is a unit
at this prime. If $\alpha=3^n$ then $n\ll_k t$ by height, so use
the cutoff $4kn$. Otherwise apply (4) with $\xi=1/\alpha$.
This proves the individual assertion.

If $n<n'$ both qualify above $zt$ for $z$ large, use (7) for
both with roots $\alpha,\alpha'$ in the same closure. Write
$d=n'-n$. Then
$$
             v_2(3^d\alpha/\alpha'-1)\ge (z-1)t/k .
$$
The ratio has degree at most $(k-1)^2$ and height $O_k(t)$.
In case of equality $3^d\alpha=\alpha'$ we have $d\ll_k t$ by
height. Otherwise (4) gives $d\gg_k t\exp(c_k z)$.
Thus each qualifying step removes at most $O_k(t)$ others if
we take the leftmost remaining step and delete those within the
short distance. The selected steps have the long separation.
There are $O_k(1+G/(t\exp(c_k z)))$ selected steps and, in the
nonempty case, $G/t\gg_k\exp(c'_k z)$ by the individual bound.
This proves (6).

## 2. Finite grids

Take $m=1$ initially. Under a uniform point the words are
independent. Given a prescribed first word its interval covers
exactly $3^{n-w_0}$ periods of the whole later event. Repeat on
later words after rescaling, with the shifts still arbitrary.
Multiplication by $m$ preserves this uniform law.

Define $\Delta_l$ as the supremum of the absolute discrepancy
from the uniform probability on any grid $x+2^{-l}\mathbb Z$
modulo one, over all events and allowed parameters in (1) at
fixed $D,n,k$. Odd $m$ only permutes and translates the grid.
As in [two windows §1](windows_pair.md), take
$L_k(D,n)=\sum_{l\ge0}\Delta_l$ to get (2) by iterating the
adjoint of doubling. For $m=1$ all partition boundaries together
number at most $k3^{kn}$. Hence $\Delta_l\ll_k 3^{kn}2^{-l}$
by interval counting. Levels above $4kn$ cost $O_k(1)$ in total.

For one prescribed tuple the grid average is the average, for
$a\bmod 2^l$, of $k$ cyclic interval indicators in the variables
$3^{jn}a\bmod 2^l$. The product of means costs at most $k2^{-l}$
in discrepancy. Expand in normalized finite Fourier series using
signed representatives from $(-2^{l-1},2^{l-1}]$. Nonconstant
contributions have
$$
     \sum_{j=0}^{k-1}r_j3^{jn}\equiv0\pmod{2^l}
$$
and absolute value at most $\prod_j(1+|r_j|)^{-1}$ by the
geometric series as in [two windows §2](windows_pair.md).
In the shell $2^{t-1}\le\max_j |r_j|<2^t$ their sum in absolute
value is $O_k(t^{k-1}2^{-t})$. Fix an index attaining the maximum.
Once the other frequencies are given this one is unique, since
its multiplier is odd. Sum the remaining harmonic factors.
On the retained levels such a shell is possible only for
$l\le U_t(n)$ by (5).

Now pay one per level through $U_{3D}(n)$. Beyond that there
are at most $3^D$ prescribed tuples to add. The mean errors
sum to $O_k(3^D2^{-3D})$, and we get
$$
 L_k(D,n)\ll_k 1+U_{3D}(n)
       +3^D\sum_{t>3D}t^{k-1}2^{-t}U_t(n).
$$
Since $3^D\sum_{t>3D}t^k2^{-t}\ll_k D$, the individual estimate
in (3) follows from (6). The same bound on the weights and
Jensen applied to the exponential moment of $U_t/t$ from (6)
give the other estimate in (3).

## 3. Application to the upper tail

Use $m=3^j$ for any allowed starting position. Apply (2) to
the [high cost indicators](orientation.md) at depth $i$, reading
the words within the $i-1$ trits of $u$ or shifting for the
trits of $x$ above its last one. Write $p_s=\Pr(B\ge s)>0$,
$\rho=(p_{s-3}-p_s)/p_s$. For $\rho>0$ the fraction of steps
up to $G$ at which **any** of these joint laws conditional on
$B\ge s$ has total variation distance above $\epsilon$ from
uniform is
$$
           O_k(\exp(-c_k\epsilon/(\rho D))).                      \tag{8}
$$
Indeed at any step use $17\rho L_k(D,n)$ by (2) and
[orientation (5)](orientation.md), then (3). For $\rho=0$ the
laws are uniform. At a hypothetical high record with parameter
$u_0$ the ratio is $O(u_0)$. Thus for $D=o(1/u_0)$ the mean
distance tends to zero even with patterns chosen after seeing
the step. The approximation concerns the observed words, with
no conditioning on the intervening digits.

For bounded $D$, the same argument as [two windows (7)](windows_pair.md)
shows it suffices to prove a conditional exponential upper tail
on **one prescribed tuple per step** for a positive fraction
of the steps, with choices allowed to vary at every depth and
threshold. Average (2) over the selected steps. Each tuple has
probability at least $3^{-D}$, and the mean of $L_k$ there is
bounded by (3). Therefore
$3^{-D}p_s\ll p_{s-3}-p_s+2^{-c(s-d_i)}$ and the iteration in
[orientation §5](orientation.md) applies. This implication does
not supply the conditional tail estimate.

## 4. Exact checks and scope

[Calculation](progressions.py) · [Output](progressions.txt)

For $G=64$ and $(k,t)=(3,1),(3,2),(3,3),(4,1),(4,2)$ the
search for $U_t$ examines 828,672 polynomials with their steps,
including 62 exact zeros. In each row the largest $U_t$ occurs
at 64. The grid calculation for three windows covers 24 shifted
or unshifted partitions and 360 grids, checking 32,616 nonzero
frequency relations and comparing 2,292 shell cutoffs with the
direct polynomial search. The final check uses three and four
windows through depth ten, in both trit coordinates, for 2,406
joint laws. It uses the elementary endpoint count to bound the
grid sum. The estimates with unspecified constants in (4) and
(6) are analytic inputs and deductions, outside these checks.

To go beyond arithmetic progressions one needs to control
relations with several exponents varying separately. Factoring
a polynomial in one base no longer gives a bounded degree for
arbitrary positions. For the information bound that follows
already from (2) see [late windows](late_windows.md).
