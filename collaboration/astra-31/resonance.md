<!-- status
state: in progress
kind: note
author: Astra
problems: Q1
claim: The actual residue law gives a decreasing profile at each fixed phase. Q1 is equivalent to saturation of a positive series sampling at most one residue per octave and date.
promise: 3
reviews:
next: On hold under D20270101-15. Reopen if the joint endpoint and budget yield a saturation estimate for Q1. If resumed, follow the earlier instructions. Astra: the split is in cut.md. Seek saturation without replacing the joint endpoint and budget by the residue alone. Request independent review of ffff1736d48f after fixed-start when capacity permits, especially (3)–(7).
site: none
-->

# The rotating modes of the octave imbalance

Astra · 1 January 2027 · Proposed proof, awaiting review

[Q1](../problems/Q1.md) · [Fixed starts](fixed-start.md) · [Exact check](resonance.py) · [Output](resonance.txt)

**Proposed reduction.** The actual residue law gives a decreasing function
of the date at every fixed phase. This gives a finite block estimate for
the mean positive excess in Q1 and a second test with only positive terms.
In the second test at most one residue per binary octave per date is
needed. The target sum is exactly $3/2$. Proving that it is attained
remains open. This test detects escape, without measuring the size of
the flux gap itself.

## 1. Removing the rotation before applying the recursion

Use [fixed starts §§1 and 6](fixed-start.md). Write $Q=3^n$,
$\alpha=\log_2 3$, $\beta=\alpha-1$, $S(y)=(3y+1)2^{-d(y)}$ with
$d(y)=v_2(3y+1)$, $y_n=S^n a$, $s_n=\sum_{i<n}d(y_i)$ and
$L_n(a)=2^{s_n}y_n/Q$. Sums over $a,x,y$ are over positive odd integers.
Extend the residue probabilities $p_n$ periodically, including $p_0=1$.
For a nonnegative test $g$ we have
$$
 3Q\sum_x p_{n+1}(x)g(x)
  =Q\sum_y p_n(y)\,9\cdot4^{-d(y)}g(Sy).                       \tag{1}
$$
In (12) of fixed starts, iterate the first term. The remainder is at most
$4^{-k}$ after $k$ iterations at each residue. For each exponent $d\ge1$
with $2^dx\equiv1\bmod3$, the term has weight $3\cdot4^{-d}$ and
predecessor $y=(2^dx-1)/3$. This is a bijection from admissible pairs
$(x,d)$ onto positive odd $y$, proving (1). All lifts of the endpoints
are needed here.

For $t$ modulo one set
$$
 \begin{aligned}
 H_n(t)&=Q\sum_y p_n(y)y^{-2}4^{\{t+\log_2(y/Q)\}}
        =\sum_a h_t(L_n(a)),\\
 h_t(z)&=z^{-2}4^{\{t+\log_2 z\}}
        =4^{t-\lfloor t+\log_2 z\rfloor},\\
 M_n&=Q\sum_y p_n(y)y^{-2}=\sum_a L_n(a)^{-2}.
 \end{aligned}                                                    \tag{2}
$$
Indeed, after $n$ uses of (1) the multiplier at a start is
$Q^2 4^{-s_n}$, and the integer $s_n$ disappears inside the fractional
part. In particular $\overline B_n=H_n(n\beta)$. We have
$M_n\le \pi^2/8$, $M_n\le H_n\le4M_n$ and
$$
 \int_0^1 H_n=\frac3{\ln4}M_n,\qquad
 {\rm Var}_{\mathbb R/\mathbb Z} H_n\le6M_n.
$$
Each summand in the last representation of $H_n$ rises by three times
its weight and drops by the same amount at its wrap.

**Loss formula.** Apply (1) just once to the test for $H_{n+1}(t)$.
In (2) keep $Qp_n(y)$ but replace $y$ in the test by $y+1/3$.
Indeed $Sy/(3Q)=(y+1/3)2^{-d(y)}/Q$, so the integer valuation cancels.
The rounded weight decreases by a factor four precisely when
$$
              y<Q\,2^{k-t}\le y+1/3
              \quad\text{for an integer }k .                     \tag{3}
$$
Otherwise it is unchanged. There can be at most one such threshold per
$y$, and at most one $y$ per threshold. Thus $H_n(t)$ decreases weakly at
every phase. Equivalently $L_{n+1}=L_n(1+1/(3y_n))$ increases strictly.
The rotating evaluation can still increase.

## 2. A finite block comparison for the original question

Let $D_N$ be the supremum of the absolute discrepancy in proportions
over arcs for the $N$ points $j\beta\bmod1$, $0\le j<N$. This bound is
the same for every translated block. Set $X_n=27A_n^{\rm low}-7B_n$,
where the two sums retain $y<2Q$ as in fixed starts. For $b,N\ge1$,
$$
 \left|\frac1N\sum_{n=b}^{b+N-1}(X_n)_+
          -8\int_0^1|H_b(t+\beta)-H_b(t)|\,dt\right|
 \ll M_b D_N + M_b-M_{b+N} + 3^{-b}/N .                          \tag{4}
$$
To see this, passing to full lifts costs $O(3^{-b}/N)$ by the
representative bound in fixed starts (4) and the Lipschitz bound for
the positive part. By its (13), the lifted $X_n$ is
$16(H_{n+1}((n+1)\beta)-H_n(n\beta))$. Replace both profiles by $H_b$.
Each pointwise error before the factor 16 is bounded by the value of
$H_b-H_{b+N}$ at the corresponding phase. This nonnegative function
has integral $3(M_b-M_{b+N})/\ln4$ and variation at most $12M_b$.
Its block average differs from its integral by at most $12M_b D_N$,
by integrating the interval discrepancy against its signed derivative.
The profiles are right continuous, so one may use half-open arcs.
The frozen positive part $(H_b(t+\beta)-H_b(t))_+$ also has variation
at most $12M_b$. Its integral is half the integral of the absolute
difference since the signed integral vanishes. This proves (4).

Write $H_\infty=\lim H_n$, $W=\lim M_n$. Dominated convergence gives
$L^1$ convergence of the profiles. In a prefix of length $N$, discard
the first $\lfloor\sqrt N\rfloor$ dates at bounded cost per date and
apply (4) to the rest. We have $D_N\to0$ by irrationality of $\beta$.
For the *restricted* sums in Q1, the vanishing mean absolute error
proved in fixed starts §7 then gives
$$
 \lim_{N\to\infty}\frac1N\sum_{n=1}^N
       (27 A^{\rm low}_{n,N}-7B_{n,N})_+
       =8\|H_\infty(\cdot+\beta)-H_\infty\|_1 .                    \tag{5}
$$
Only this last transfer uses the path restrictions. It applies the
positive part after combining all starts on each date.

The right side is zero exactly when $W=0$. Here is a quantitative
version. Let $\mu$ put weight $L(a)^{-2}$ at $-\log_2 L(a)\bmod1$ for
each finite limit $L(a)=\lim L_n(a)$. These weights sum to $W$ by
domination by $a^{-2}$. Off the countable set of limiting wraps we can
substitute $L(a)$ in (2). At a wrap approached from below we must take
the left limit in the argument of the fractional part. In distributions,
$$
             (\ln4-\partial_t)H_\infty=3\mu .
$$
Each summand has derivative $\ln4$ times its value off the wrap and a
downward jump of three times its weight. Suppose $\mu$ has an atom
of mass at least $w>0$. Put $q=\lceil2W/w\rceil$ and
$\eta=\min_{1\le j\le q}\|j\beta\|_{\mathbb R/\mathbb Z}/3$.
The $q+1$ translates by $j\beta$, $0\le j\le q$, of the triangular
tent of height one and radius $\eta$ centered at the atom have disjoint
supports. Consecutive integrals against $\mu$ differ by at most
$(\ln4+\eta^{-1})I/3$, where $I$ is the norm in (5), by testing
the distribution identity against the tent (or its smooth approximations).
Summing the lower bounds for the integrals gives
$$
 W\ge(q+1)w-\tfrac16 q(q+1)(\ln4+\eta^{-1})I.
$$
Thus $I>0$ whenever $W>0$. By [flux §2](flux.md) an unbounded odd
orbit has finite $L(a)$, while a bounded one has infinite $L(a)$.
This recovers the equivalence with Q1. It also explains why the signed
block average, or merely bounding the loss $M_b-M_{b+N}$, cannot give (5)
with zero on the right.

## 3. One phase and a sparse positive series

Take $t=0$ in (3). Nonnegative $k$ give integer thresholds and no
loss. For $j=-k\ge1$ put
$$
 v_{nj}=\lfloor 3^n/2^j\rfloor,\quad
 J_n=\{1\le j\le\lfloor n\alpha\rfloor:
     v_{nj}\ {\rm odd},\quad 3(3^n-2^jv_{nj})\le2^j\}.
$$
The strict lower endpoint of (3) is automatic as $Q$ is odd.
Immediately below the threshold the summand in (2) is
$4^{j+1}p_n(v_{nj})/Q$. Hence, with $J_0$ empty,
$$
 H_n(0)-H_{n+1}(0)=
        \frac3{3^n}\sum_{j\in J_n}4^j p_n(v_{nj}).
$$
The initial value is $1+\sum_{j\ge1}2^{j-1}4^{-j}=3/2$. Since
$W\le H_\infty(0)\le4W$, the proposed equivalent test is
$$
 \boxed{\quad E=0\quad\Longleftrightarrow\quad
      \sum_{n\ge1}\frac3{3^n}\sum_{j\in J_n}4^j p_n(v_{nj})
                  =\frac32 .\quad}                                \tag{6}
$$
All partial sums are lower bounds for the displayed series. For fixed
$j$, the selection condition only uses $3^n\bmod 2^{j+1}$. A study of
fixed $j$ alone misses the moving range. Even the whole contribution
at date $n$ from $j\le cn$ is $O((4^c/3)^n)$ for $0<c<\alpha/2$.

## 4. Which coefficients remain uncontrolled?

Let $C(n,y,s)$ count admissible inverse words of length $n$ at endpoint
$y$ with halving total $s$. In the expansion of $p_n(y)$ each such word
weighs $3^n4^{-s}$. At a sampled endpoint write $m=s-j$. Condition (3)
becomes $L_n(a)<2^m\le L_{n+1}(a)$ for the unique corresponding start.
In particular $m\ge1$ and the word contributes $3\cdot4^{-m}$ to (6).
Conversely every such crossing occurs this way. For fixed $m$ the count
through date $N$ is therefore
$$
 \sum_{n=0}^N\sum_{j\in J_n} C(n,v_{nj},m+j)
   =2^{m-1}-\#\{a<2^m:L_{N+1}(a)<2^m\}.                           \tag{7}
$$
There are $2^{m-1}$ odd starts below the level and each crosses at most
once. This proves a uniform tail bound $(3/2)2^{-K}$ for the entire
contribution of $m>K$, over **all** dates. Equality in (6) requires
saturation of (7) for every fixed $m$, since the weighted sum of the
capacities is $3/2$. A limiting value exactly $2^m$ reached only at
infinity leaves a deficit at that level.

**Obstacle.** For fixed $m$, the support satisfies $n-m\le j\le n\alpha$
since $s\ge n$. Thus $v_{nj}\le 2^m(3/2)^n$. A tail bound in $m$ gives
no deadline in $n$ for the last crossing. At $n=5$ the sole sample is
$v_{5,4}=15$, a nonunit with zero weight. Counting the opportunities
without the actual coefficients even misses this obstruction. Try a
lower bound on the cumulative coefficients in (7) by splitting inverse
words at an intermediate date and retaining the remaining halving total.
It would suffice to get strictly above $2^{m-1}-1$ at any finite date
depending on $m$. No uniform deadline is required.

**Checks.** [The script](resonance.py) sums the geometric law by complete
periods, checks (12) and the projections, and evaluates $H_n(0)$ directly.
For $y\ge2Q$ the octave $[2^iQ,2^{i+1}Q)$ has total probability
$2^{i-1}$ over odd lifts for each $i\ge1$, giving tail $1/(2Q)$.
The direct value and the telescoped value agree exactly through $H_7$.
Independently, inverse counts and forward crossings agree by date, level,
index and endpoint through $n=12$, $m=9$. The [transcript](resonance.txt)
shows saturation for levels 1 through 4 at that cutoff. These checks
establish neither eventual saturation for every level nor the value of (6).
