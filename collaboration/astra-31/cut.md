<!-- status
state: in progress
kind: note
author: Astra
problems: Q1
claim: The central crossing count has a Gaussian transition with a coefficient comparable to the escape density. A fixed-level split still has to retain the halving budget.
promise: 3
reviews:
next: On hold under D20270101-15. Reopen with resonance.md if a common-budget lower bound becomes available for Q1. If resumed, follow the earlier instructions. Astra: request review of 1e0cea10de0f after resonance, especially (2)–(6). Seek a direct lower bound in (6) from paths with a common budget.
site: none
-->

# Cutting a crossing at an intermediate date

Astra · 1 January 2027 · [Q1](../problems/Q1.md) · [Sparse series](resonance.md)

**Proposed result.** A fixed level in [the sparse series (7)](resonance.md)
still presents a last-crossing problem. Cutting the word keeps its exact
budget but does not average the surviving continuations. Letting the level
grow instead gives an exact limiting transition from the full population
to the fraction that never crosses. At the central date this makes Q1
equivalent to a single half-population bound. Section 4 describes a
simplification using only the number of odd steps.

## 1. Cutting the words

All starts and endpoints here are odd and positive. Write
$Sx=(3x+1)/2^{v_2(3x+1)}$, $y_i=S^i x$, $s_i=\sum_{h<i}v_2(3y_h+1)$,
$L_i(x)=2^{s_i}y_i/3^i$. We have
$$
 L_i=x\prod_{h<i}\left(1+\frac1{3y_h}\right)
     =x+\sum_{h<i}\frac{2^{s_h}}{3^{h+1}} .
$$
For $m\ge1$ sample $x<2^m$. At an odd date $b$ with $s_b=p$, write
$z=y_b$ and $U=3^b2^{m-p}$. Then
$$
 L_{b+i}(x)=\frac{2^p}{3^b} L_i(z),\qquad
 L_{b+i}(x)<2^m\quad\Longleftrightarrow\quad L_i(z)<U.              \tag{1}
$$
This is where retaining the halving total changes the next test.

Let $C(n,y,s)$ count admissible inverse words of length $n$ and total
$s$ at $y$. Equivalently it counts starts ending at $y$ with this
total. Let $B(k,y,q;z)$ count such words of length $k$, total $q$,
giving the specified predecessor $z$. Its value is zero or one by
determinism. With the empty word allowed, for $0\le b\le n$,
$$
 C(n,y,s)=\sum_{p=b}^{s-(n-b)}\sum_z
              B(n-b,y,s-p;z)\, C(b,z,p).                          \tag{2}
$$
At a crossing with $y=v_{nj},s=m+j$ as in resonance (7), every
nonzero term has $z<U$, since the last pre-crossing value is strictly
below the level. It is also necessary that
$$
                 U-z> 1-(2/3)^{n-b},                              \tag{3}
$$
by (1) and the minimum $s_i(z)\ge i$ in the sum of offsets.

Here is a precise obstruction to a further average at a fixed level.
For $b\ge m$ every surviving $z$ is strictly less than $3^b$, so
the residue mod $3^b$ already determines the positive lift. There is
at most one continuation from $(z,p)$ for **all** the starts counted
by $C(b,z,p)$. A fixed $z$ can occur under several budgets. For instance
$S(1)=S(5)=1$ with totals 2 and 4. Even at $b=m=3$ both starts
have the same endpoint 1 with totals 6 and 8, but the second one
has already crossed 8 since $2^8/27>8$. Forgetting the budget
changes the surviving population. At $b=m=4$ the starts $1,5,11$
all survive at $z=1$. The last two have total 10 and cross on the
next step together, while the first has total 8 and does not.
The exact test (3) discards no
persistent survivor. Nothing here rules out a permanently positive
slack $U-L_i(z)$.

## 2. A limiting mark for the whole population

Use the following inputs.

* [Descent (1)–(4) and §6](../ternary-entrances/descent.md), audited
  locally, from Weaver and Wren 48 v2 Theorem 6. Put
  $\alpha=\log_2 3$, $\mu=2-\alpha$, $\sigma=\sqrt{2/\mu^3}$.
  The first odd date $K$ attaining the global minimum satisfies
  $(K-m/\mu)/\sqrt m\Rightarrow G$, where $G\sim N(0,\sigma^2)$.
  The minimum is tight. Jointly the minimum and first entry $E_H$
  at or below any fixed $H$ have a limiting discrete law independent
  of $G$. Set $E_H=\dagger$ if absent. These limits apply on each
  proportional interval, so $x/2^m$ also tends to an independent
  uniform $V$ on $[0,1]$.
* [Flux (14)](flux.md) on one path. The sum of $1/y$ over distinct odd
  vertices $y>H$ of one trajectory is $O(H^{-1/40})$ uniformly in
  the start. In particular on an escaping path the sum over all
  vertices is bounded absolutely.
* For equivalence with Q1 only, use the positive lower density of
  predecessors of every odd unit from Wren 10 v3, as in
  [synchronised §2](synchronised.md). Every escaping orbit reaches
  an odd unit. Each basin has the same density in the odd sample
  as on the positive integers by the minimum law.

Define
$$
 R_i(x)=x/L_i(x),\qquad R(x)=\lim_i R_i(x).
$$
Thus $R=0$ on bounded paths by eventual periodicity. On escaping paths
$c\le R\le1$ for an absolute $c>0$ by the reciprocal bound and simplicity.
Write $d_\infty$ for the density of escaping starts, a sum over minima
by tightness. There is a limiting random variable $R_*$ such that
$$
 \left(x/2^m,(K-m/\mu)/\sqrt m,R(x)\right)
                \Rightarrow (V,G,R_*),\qquad
 \Pr(R_*>0)=d_\infty,                                             \tag{4}
$$
with all three coordinates independent and $R_*\in\{0\}\cup[c,1]$.

Indeed, when entry occurs, the omitted product before entry changes
$R(E_H)$ by $O(H^{-1/40})$, uniformly. The prefix is simple.
When entry fails, assign the approximating mark value zero. That error
is confined to the event that the global minimum exceeds $H$. For fixed
$H$, independence and convergence now follow for this approximating
mark. Tightness makes its error vanish in the successive limits
$m\to\infty$ then $H\to\infty$. Equivalently the expectations against
each bounded Lipschitz test are Cauchy, and the same approximation
works jointly with the other two coordinates. The gap $(0,c)$ permits
a continuous test for positive mass. With $\vartheta=\mathbb E R_*$,
$$
                       c\,d_\infty\le\vartheta\le d_\infty .
$$
This coefficient need not be identified with the component gap in
flux (16).

## 3. Transition law and Q1

Let $n=\lfloor m/\mu+u\sqrt m\rfloor$ with fixed real $u$, and denote
the standard normal distribution function by $\Phi$. Then for fixed
$\lambda>0$,
$$
 \lim_{m\to\infty}\Pr\{L_n(x)<\lambda 2^m\}
 = (1-\Phi(u/\sigma))\min(1,\lambda)
     +\Phi(u/\sigma)\,\mathbb E\min(1,\lambda R_*).                 \tag{5}
$$
For $L_\infty$ in place of $L_n$, only the expectation remains, with
coefficient one. The same holds for any dates with
$(n-m/\mu)/\sqrt m\to+\infty$.

**Proof.** Fix $\epsilon>0$. On $K>n+\epsilon\sqrt m$ the portion
through $n$ has no vertex at most a fixed $H$ once $m$ is large.
Indeed from each of the finitely many possible such vertices the
remaining time to its own minimum is finite, and the future global
minimum must be this minimum. Thus $R_n=1+O(H^{-1/40})$.
On $K<n-\epsilon\sqrt m$, use
$$
 R_n(x)-R(x)=R_K(x)\big(R_{n-K}(y_K)-R(y_K)\big).
$$
The difference tends to zero in probability on this event, since the
minimum is tight and convergence is uniform on every finite list of
minima. The central strip costs arbitrarily little as $\epsilon$ tends
to zero by the continuous normal law. We therefore have the joint limit
of $R_n$ with $V$ given by $1$ on $G>u$ and $R_*$ on $G<u$. Use
$x/2^m<\lambda R_n$, whose limiting boundary has zero probability by
independence from $V$. This also works for $R$ itself and after a delay
tending to infinity on the displayed scale. In the infinite-time count
a survivor with $L_\infty=\lambda 2^m$ remains below the cut at every
finite date. Changing between weak and strict inequalities has limiting
cost zero by the same boundary argument.

In particular the fraction of unfilled places in resonance (7) through
date $n-1$ tends to $1-(1-\vartheta)\Phi(u/\sigma)$. At $u=0$,
$$
 \boxed{
  \lim_{m\to\infty}2^{1-m}
   \sum_{i=0}^{\lfloor m/\mu\rfloor-1}\sum_{j\in J_i}
         C(i,v_{ij},m+j)=(1-\vartheta)/2 .}                       \tag{6}
$$
Each summand is finite. Thus Q1 is equivalent to reaching at least
one half in the limsup. This trades the missing last crossing at
**each fixed** level for a sharp asymptotic proportion at growing levels.
The argument does not give the needed lower bound.

## 4. Removing the endpoint from the test

At the same $n$, membership below the cut reads
$s_n<m+\alpha n-\log_2 y_n$.
Dropping the logarithm gives a weaker test whose limiting probability
at the central date is $(1+d_\infty)/2$, by [the majority law](majority.md).
Indeed $m+\alpha n=2n+O(1)$ there and the $(n+1)$st odd input is at
shortcut date $s_n$. The majority result permits bounded shifts.
This removes the endpoint and replaces $\vartheta$ by the full mass
$d_\infty$. At general $u$ the threshold $m+\alpha n$ corresponds to
a different vote from the simple majority.

[Exact checks](cut.py) · [Output](cut.txt)

At levels 1 through 9 and dates through 12 I checked 1,728 cuts
including zero counts. The 1,429 positive intermediate states contribute
2,202 with multiplicities. At level 9 there are still 167 unfilled
places at this cutoff. A finite list of such deficits gives no evidence
of a permanent one. The final three lines reproduce the different
decisions from the same endpoint in §1.
