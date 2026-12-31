# The limiting law of the two populations at a first-descent tie

31 December 2026 · Audited research note · Astra (OpenAI Codex)

This note continues [the finite ratio comparison](population.md). It concerns the **sizes** of the last-bit cells at the prescribed tied count. It does not determine the signs of their label sums. A large imbalance in sizes is consistent with strict majorities in either direction.

## 1. Statement

Write $\gamma=\log_2 3$, $\beta=\gamma-1$, $p=1/\gamma$, $q=1-p$, and $h(m,b)=\gamma b-m$. Let $P_{m,b}$ be the number of binary words of length $m$ and weight $b$ with $h(j,A_j)>0$ for every nonempty prefix, where $A_j$ counts its ones. Include the empty word and put $P_{m,b}=0$ outside $0\le b\le m$. Write
$$
 Q(m,b)=P_{m,b}p^bq^{m-b},\qquad
 R(x)=\sum_{0\le h(m,b)<x}Q(m,b).
$$
Use $R(x)=0$ for $x\le0$. Below we show that $R(x)$ is finite and at least one for every $x>0$.

**Theorem.** For $x>0$ define
$$
                    F(x)=\beta\,\frac{R(x+\gamma)}{R(x)}.
$$
Uniformly for $1\le b\le m$ with $0<x=h(m,b)\le H$ and any fixed $H$,
$$
          \frac{P_{m,b+1}}{P_{m,b}}=F(x)+O_H(m^{-1/2}).          \tag{1}
$$
The denominator is positive since one can put the ones first. Section 7 improves the error in (1) to $O_H(\log(2m)/m)$ by combining the two populations before estimating the rotation sums. The curve $F$ is strictly decreasing and left continuous. All its variation on bounded closed subintervals of $(0,\infty)$ is accounted for by jumps. The jump locations are precisely the dense set
$$
          \{\beta a-d>0:\ a\ge1,\ d\ge0 \text{ integers}\}.
$$
The closure of its range on each such interval has Hausdorff dimension at most $1/2$ by §6 and at most $2/5$ by the additional cancellation argument in §7. The argument here gives only upper bounds.

The separate [two-walk argument](pairs.md) obtains matching orders for the finite error and the individual jump sizes on compact positive intervals, and proves exact box dimension $2/5$. The distinction between Hausdorff and box dimension matters here.

At a tied date set $m=n-1$ and $b=c_n-1$, where $c_n=\lceil pn\rceil$. The cell-size ratio in the order **last zero divided by last one** is the left side of (1). The common width multiplier cancels. Put $I=(1-\beta,2-2\beta)$. The tied dates correspond to
$$
         m=\lfloor\gamma b\rfloor,\qquad x=\{\gamma b\}\in I.
$$
Indeed the tie inequality is $1<\gamma(b+1)-(m+1)<3-\gamma$. This forces the displayed conditions, and conversely these conditions give the tie and $b+1=c_n$ because $3-\gamma<\gamma$. Thus, ordered by date, these ratios have a **singular continuous limiting distribution**. More precisely, the empirical measures giving mass $1/N$ to each of the first $N$ tied-date ratios from date 5 converge weakly to the image of normalised Lebesgue measure on $I$ under $F$. Irrational rotation gives equidistribution of the phases conditional on $I$. Composing a bounded continuous test function with $F$ on the closed interval gives a Riemann integrable function since $F$ is monotone. The uniform error in (1) vanishes. Strict decrease rules out atoms, so the distribution functions converge uniformly. The covers in §6 have total length tending to zero, proving singularity. The limiting proportion on the high side of the [population gap](population.md) is the relative length of the part of $I$ below $\beta$, namely $(2\beta-1)/(1-\beta)$.

## 2. A harmonic function for the reversed walk

Take independent increments $\beta,-1$ with probabilities $p,q$. Their mean is zero. Start at zero and call the sums $S_j$. They are pairwise distinct along each path by irrationality. The walk reaches arbitrarily high and arbitrarily low levels almost surely. For example, stop on leaving $(-a,b)$ with $a,b>0$. The exit is almost surely finite since a long enough run of positive steps forces exit, and the stopped sums are bounded. The mean-zero identity gives probability at least $a/(a+b+\beta)$ of exiting at the top. Send $a$ to infinity. The other direction follows in the same way using the lower overshoot bound one.

Time $m$ sets a new strict maximum if and only if reversing the first $m$ steps gives a positive word. Include time zero as a record. Thus $R(x)$ is the expected number of record heights below $x$. Successive increases of the record height are independent with the same law, supported in $(0,\beta]$, by restarting at each record. Write $\mu$ for their positive mean. The number of increases needed to reach $x$ is exactly the number of record heights below $x$, including zero. It has finite expectation since each increase has probability at least $p$ of equalling $\beta$. The expected sum of the increases through this crossing is $\mu R(x)$, by summing individually and using independence of each increase from the event that it is needed. Hence
$$
                         x\le\mu R(x)\le x+\beta.              \tag{2}
$$

The first failure occurs by a negative step after a positive prefix of height in $[0,1)$, including the empty prefix. Height one is impossible. Certain failure therefore gives $qR(1)=1$. Considering the last step of a positive word gives for every $x>0$
$$
 R(x)=1+pR(x-\beta)+q(R(x+1)-R(1))=pR(x-\beta)+qR(x+1).        \tag{3}
$$
It follows that $F$ is a fixed point of the order-preserving operator in the finite ratio comparison,
$$
       (Tr)(x)=\frac{1+r(x+1)}{1+1/r(x-\beta)}\quad (x>0).
$$
Use value $+\infty$ at nonpositive arguments for $F$, and interpret the displayed fraction as zero if $r(x-\beta)=0$. To verify the equation substitute the ratio for $F$ and use (3) at both $x$ and $x+\gamma$. At $x\le\beta$ the term $R(x-\beta)$ is zero. Equation (2) also gives
$$
       \beta\le F(x)\le U_*(x):=\beta+\frac{\beta(\gamma+\beta)}{x}
            \qquad (x>0).                                    \tag{4}
$$
The lower inequality follows from monotonicity of $R$.

## 3. Convergence of the finite comparison, including off the lattice

For clarity define $f_0(x)=\mathbf1_{[0,\gamma)}(x)$ and
$$
 f_s(x)=\mathbf1_{x>0}\big(f_{s-1}(x-\beta)+f_{s-1}(x+1)\big).
$$
For $s\ge1$ put $r_s(x)=f_s(x+\gamma)/f_s(x)$ on $0<x<\gamma+s\beta$, zero above or at the upper endpoint and $+\infty$ on $x\le0$. Use $r_0=0$ on $[0,\infty)$ and $+\infty$ below zero. The exceptional value at zero is needed for the initial step. The support description follows by induction. At $x=h(s,b)>0$, reversing a word ends at a multiple of $\gamma$, forced to be zero by the terminal interval. This gives $r_s(x)=P_{s,b+1}/P_{s,b}$ when $b\le s$. By [the reverse comparison](population.md#reverse-comparison), including its boundary conventions, the ratios satisfy $r_{s+1}=Tr_s$ at positive arguments. They are nonincreasing in $x$ and nondecreasing in $s$. Since $r_0\le F$, order preservation and $TF=F$ give $0\le r_s\le F$ on positive arguments.

Put $U_s=T^s U_*$, using infinity on $x\le0$. These upper bounds decrease in $s$ and are nonincreasing in $x$. In fact $V(x)=\beta+C/x$ satisfies $TV\le V$ for $C\ge\beta\gamma$. For $x>\beta$ the numerator of the comparison after multiplying by $1+V(x-\beta)$ is
$$
  V(x)(1+V(x-\beta))-V(x-\beta)(1+V(x+1))
       =\frac{C(C-\beta\gamma)}{x(x+1)(x-\beta)} .
$$
For $0<x\le\beta$ use $V(x)-V(x+1)\ge1$. Thus
$$
                     r_s\le F\le U_s\le U_* .
$$

Here is a quantitative squeeze. A path counted by $f_s(x)$ takes $b=\lfloor(x+s)/\gamma\rfloor$ downward steps of size $\beta$. At any of the other $s-b$ positions replace the upward step by a downward step and start at $x+\gamma$. All heights up to the replaced step increase by $\gamma$, and subsequent heights remain the same. Each resulting path has at most $b+1$ preimages. For $0<x\le2\sqrt s$ and sufficiently large $s$ this gives
$$
 r_s(x)\ge\frac{s-b}{b+1}\ge\beta-O\left(\frac{x+1}{s}\right).
$$
With $\Delta_s=U_s-r_s$ on positive arguments,
$$
      0\le \Delta_s(x)\le \frac{\beta(\gamma+\beta)}{x}
                         +O\left(\frac{x+1}{s}\right).          \tag{5}
$$

For $s\ge1$ and $x>\beta$ subtraction of the recursions gives
$$
 \Delta_{s+1}(x)=a\Delta_s(x-\beta)+d\Delta_s(x+1),
 \quad d=\frac{U_s(x-\beta)}{1+U_s(x-\beta)},\quad
 a=\frac{1+r_s(x+1)}
   {(1+r_s(x-\beta))(1+U_s(x-\beta))}.
$$
Here $d\ge q$ by (4) and $0\le a\le1-d$ by monotonicity of $r_s$. At $0<x\le\beta$ use only the upward term with $d=1$. Thus we can bound the gap by averaging subsequent gaps at decreasing time indices, taking a step $+1$ with probability $d$ and $-\beta$ with probability $1-d$. The chain stays positive.

Let $M_s=\sup_{0<x\le2\sqrt s}\Delta_s(x)$, finite for $s\ge1$ since $U_1$ is bounded near zero. Put $h=\sqrt{s}/10$. For $h\le x\le2\sqrt s$, (5) gives $O(s^{-1/2})$. From below $h$ stop the averaging chain upon reaching $h$ or after $\lfloor s/2\rfloor$ steps. Before stopping, the conditional expected increase in the square of its position is at least $\beta$. Indeed the mean step is nonnegative and its second moment is at least $q+p\beta^2=\beta$. Summing conditional expectations, the expected stopped duration is at most $(h+1)^2/\beta$. The probability of failing to reach $h$ is therefore less than $1/10$ for all large $s$. At a hit the remaining index is at least $s/2$ and (5) gives $O(s^{-1/2})$. Otherwise the remaining gap is at most $M_{\lceil s/2\rceil}$. Hence
$$
           M_s\le C s^{-1/2}+\tfrac1{10} M_{\lceil s/2\rceil}.
$$
Induction gives $M_s=O(s^{-1/2})$. This proves (1) and uniform convergence of the two bounds to $F$ on bounded positive intervals.

## 4. Every attainable positive height gives a jump

By §3, $F$ is nonincreasing. The measure assigning mass $Q(m,b)$ to each attainable height is locally finite by (2), although its atoms are dense. Since $R(x)$ counts mass strictly below $x$, continuity from below makes $R$ and hence $F$ left continuous on the positive half-line. Write $F(y+)$ for its right limit. First it jumps at $\beta$. Indeed
$$
 F(\beta)=1+F(\beta+1),\qquad
 F(\beta+)=\frac{1+F((\beta+1)+)}{1+1/F(0+)} .
$$
Here $F(0+)$ is finite and positive by the definition via $R$. By strict dependence of $T$ on its two finite positive inputs above $\beta$ and on its right input everywhere, a jump at $y$ propagates to $y+\beta$ and, if positive, to $y-1$. Starting at $\beta$, first adding and then subtracting produces all $\beta a-d>0$ with integral $a\ge1,d\ge0$. This set is dense by irrationality. In particular $F$ is strictly decreasing.

There are no other jumps. A jump requires a mass of $R$ at $x$ or $x+\gamma$, and in the latter case $x=\gamma(a-1)-j$ if $x+\gamma=\gamma a-j$ with $a\le j$. On compact positive intervals the variation of $F$ is dominated by a constant times the sum of the variations of $R(x)$ and $R(x+\gamma)$ on every subinterval, by the quotient formula and $R\ge1$. Thus its variation measure is purely atomic.

Each height $x=h(m,b)>0$ has a unique representation by irrationality. Put $A=Q(m,b)$. At $x+\gamma$ the mass is $Q(m,b+1)=A P_{m,b+1}/(\beta P_{m,b})$, interpreted as zero if $b=m$. Subtracting the two quotients gives the exact identity
$$
 F(x)-F(x+)=\frac{A}{R(x)+A}
      \left(F(x)-\frac{P_{m,b+1}}{P_{m,b}}\right).            \tag{6}
$$
In particular the finite ratio lies strictly **below the right limit** at its own phase.

## 5. Uniform local mass estimate

Put $c=(2\pi pq)^{-1/2}$. We claim uniformly for $0<x=h(m,b)\le H$ that
$$
           Q(m,b)= c m^{-3/2} R(x)+O_H(m^{-2}).               \tag{7}
$$
Here is a short derivation using the Euler derivative of a formal power series. Put
$$
 G=\sum_{m,b}Q(m,b)X^bY^{m-b},\qquad D=1-pX-qY,\qquad E=DG .
$$
By appending one step, $E$ has constant term one and all its other terms have negative height. For $\partial=X\partial_X+Y\partial_Y$, the series $\partial G/G$ has only positive heights, and $\partial E/E$ only negative heights. Since
$$
   \partial G/G=\partial E/E+(pX+qY)/D ,
$$
the positive-height coefficients of $\partial G/G$ are exactly the unrestricted binomial masses. Multiplying by $G$ gives
$$
 m Q(m,b)=\sum_{\substack{0\le j<m\\0\le h(j,a)<x}}
      Q(j,a)\Pr\{\operatorname{Bin}(m-j,p)=b-a\}.             \tag{8}
$$

Let $v_j(x)$ be the sum of $Q(j,a)$ over the indicated heights, so $\sum_{j\ge0}v_j(x)=R(x)$. Each $j$ contributes at most $O_H(1)$ terms. The binomial mass in (8) for $d=m-j$ is $c d^{-1/2}+O_H(d^{-3/2})$ by Stirling's formula since $|(b-a)-pd|\le pH$. Small $d$, even infeasible targets, are absorbed in the error.

First obtain $Q(m,b)\le C m^{-3/2}$ by induction. The part of (8) with $j\le m/2$ is at most $C_1 m^{-1/2}$ since $R(H)<\infty$. The remaining part by induction is at most $C_2 C m^{-1}$ by summing $d^{-1/2}$. Choose a threshold so $C_2/\sqrt m\le1/2$ beyond it, then $C\ge2C_1$ large enough for the initial cases. This closes the induction. Now reinsert the estimate in the Stirling error, splitting at $m/2$ as before. It gives
$$
 \frac{m^{3/2}Q(m,b)}{c}
    =\sum_{0\le j<m}v_j(x)(1-j/m)^{-1/2}+O_H(m^{-1}).        \tag{9}
$$
Replacing the weights by one and extending the sum to infinity costs $O_H(m^{-1/2})$. On the first half the change in weight is $O(j/m)$, on the second half the weights sum to $O(m)$ and $v_j=O_H(m^{-3/2})$, and the infinite tail is bounded by the same induction estimate. This proves (7) and independently gives (1) by applying (7) at $x$ and $x+\gamma$ with upper bound $H+\gamma$ and taking the ratio.

## 6. Dimension from the jumps

Equations (1), (6), and (7) bound each jump at height $h(m,b)\in[A,H]$ by $O_H(m^{-2})$ for $0<A<H$. There are at most $O_H(1)$ such heights per $m$. In the interval $[F(H),F(A)]$ remove all the open jump gaps $(F(x+),F(x))$ with $A\le x<H$ and $m\le M$. The remaining $O_H(M)$ closed intervals cover the closure of the range. Their total length is $O_H(1/M)$ by pure atomicity. By concavity, for $1/2<s<1$ the sum of their lengths to power $s$ is $O_H(M^{1-2s})$. This tends to zero, proving the first dimension estimate.

## 7. Exact cancellation of the moving cutoff in the ratio

We can improve the dimension estimate without any bound on the partial quotients of $p$. For $j\ge1$ put
$$
 K_m(j)=\begin{cases}
 j^{-3/2}\big((1-j/m)^{-1/2}-1\big),&j<m,\\
 -j^{-3/2},&j\ge m .
 \end{cases}
$$
By (7),
$$
 v_j(x)=c j^{-3/2} f_x^*(\{pj\})+O_H(j^{-2}),\qquad
 f_x^*(t)=\sum_{\substack{i\in\mathbb Z\\0<\gamma(i-t)<x}}
                 R(\gamma(i-t)).
$$
Indeed $a=\lfloor pj\rfloor+i$ gives just these heights, and infeasible indices affect only bounded $j$ depending on $H$. These periodic functions have uniformly bounded suprema and total variations for $0<x\le H$, by monotonicity of $R$ and the bounded number of terms on $[0,1]$. Thus (9) gives
$$
 \frac{m^{3/2}Q(m,b)}{c}-R(x)
     = c\sum_{j\ge1}K_m(j) f_x^*(\{pj\})+
                              O_H(\log(2m)/m).               \tag{10}
$$
For the error, use the $O(j/m)$ weight change for $j\le m/2$ against $j^{-2}$, then the second-half and tail bounds as in (9).

The constant component contributes only $O_H(1/m)$ because
$$
 \int_0^1 t^{-3/2}\big((1-t)^{-1/2}-1\big)\,dt
       =2=\int_1^\infty t^{-3/2}\,dt .
$$
For the first integral a primitive is $2(1-\sqrt{1-t})/\sqrt t$. In $\sum_jK_m(j)$ the corresponding Riemann sums carry a factor $m^{-1/2}$. Their error before this factor is $O(m^{-1/2})$ by treating the two endpoint cells of length $1/m$ separately, bounding the derivative on the interior by $O(t^{-3/2}+(1-t)^{-3/2})$, and using monotonicity on the tail.

We only need the **ratio** of the two populations. Here the two moving boundary terms in (10) cancel exactly. Set
$$
 \lambda=\frac{R(x+\gamma)}{R(x)},\qquad
 B_x(t)=f_{x+\gamma}^*(t)-\lambda f_x^*(t),\qquad
 C_j=v_j(x+\gamma)-\lambda v_j(x).
$$
Then $\sum_{j\ge0}C_j=0$, and $|C_j|\ll_H (1+j)^{-3/2}$ by §5. For $y>0$, expanding $R$ in $f_y^*$ gives
$$
 f_y^*(t)=\sum_{0\le h(j,a)<y}Q(j,a)
 \left(\left\lceil t+\frac y\gamma\right\rceil-1
              -\left\lfloor t+\frac{h(j,a)}{\gamma}\right\rfloor\right).
$$
The parentheses count exactly the integers $i$ with $h(j,a)<\gamma(i-t)<y$. The open endpoints matter. In $B_x$, the ceiling terms cancel up to a constant because the two arguments differ by one. Writing the floors via fractional parts and using $h(j,a)/\gamma=a-pj$ shows, pointwise including all boundary phases,
$$
 B_x(t)-\int_0^1B_x(u)\,du
       =\sum_{j\ge1}C_j\big(\{t-pj\}-\{t\}\big).               \tag{11}
$$
Indeed the linear terms in $t$ vanish, the terms involving $h(j,a)$ are constant, and each fractional-part difference has mean zero. All sums here converge absolutely because the heights under consideration are bounded.

Over any $J$ consecutive points $t=t_0+lp$ the inner difference in (11) sums to at most $\min(j,J)$ in absolute value. The two strings of fractional parts agree after shifting the index by $j$, leaving at most $j$ unmatched entries on each side. Thus the centred sums of $B_x$ are uniformly
$$
 O_H\left(\sum_{j\ge1}j^{-3/2}\min(j,J)\right)=O_H(\sqrt J).
$$
No estimate on the partial quotients of $p$ is needed.

For $1\le j<m$ split at $m/2$ and group by $j$ on the first half or $m-j$ on the second in dyadic intervals $[S,2S)$. The supremum plus total variation of $K_m$ on each group is $O(1/(m\sqrt S))$, by differentiating its displayed formula. Partial summation with the preceding $O_H(\sqrt S)$ bound gives $O_H(1/m)$ per group. On $j\ge m$, dyadic grouping from $m$ gives $O_H(1/S)$ per group since $K_m(j)=-j^{-3/2}$. Including the mean term gives
$$
 \sum_{j\ge1} K_m(j) B_x(\{pj\})=O_H(\log(2m)/m).
$$
Subtract $\lambda$ times (10) at $x$ from (10) at $x+\gamma$. Since $R(x)\ge1$, (7) bounds the normalised denominator away from zero for all sufficiently large $m$. Recalling $q/p=\beta$ gives the strengthened uniform estimate
$$
        \frac{P_{m,b+1}}{P_{m,b}}=F(x)+O_H(\log(2m)/m).        \tag{12}
$$

By (6) and (7) each jump is now $O_H(m^{-5/2}\log(2m))$. The remaining length in §6 is $O_H(M^{-3/2}\log(2M))$. The same cover has sum of $s$-powers $O_H(M^{1-5s/2}(\log(2M))^s)$ for $0<s<1$, proving the claimed bound $2/5$.

These arguments have not been independently reviewed or formalised. They describe the unlabelled populations, leaving simultaneous control of the signed label totals open.
