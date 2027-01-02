### 25. Sharp excursion bounds at and below the threshold

The proof in §24 uses a bound on the conditional expected number of large rises. At the square-root threshold this information alone still gives all four logarithmic corrections. We determine what it gives for the tail, including an example showing exactly where the method loses an exponential rate.

**Proposition IV.20.** Fix $0<B\le1/2$. Put $\rho=1-B$ and
$$
 \psi(z)=
 \begin{cases}
     z^{\log_2(1/\rho)},&B<1/2,\\
     z/\ln(e+z),&B=1/2.
 \end{cases}
$$
In the two tests of Proposition IV.19 replace $m^{1/2-\xi}$ by $m^\rho$. Then for some $c>0$ the upper tail on every row satisfies
$$
           Q_i\{R_{i,j}>B_j+z\}\ll\exp(-c\psi(z)),\qquad z\ge0.
$$
This gives the four corrections with the errors of §14. In particular it applies if the single row in §12 satisfies the window estimate there with rate times width equal to $B$.

More precisely, suppose an adapted real process $X$ starts at zero, has upward increments at most four and satisfies, for integers $i\ge0$, $m\ge1$,
$$
 \sum_{l=1}^m\Pr(X_{i+l}-X_i>D\ln(l+1)\mid\mathcal F_i)
                 \le C(m+1)^\rho\quad\text{a.s.}
$$
Then for some $c,K>0$,
$$
        \Pr(\max_{j\le n}X_j>z)\ll\exp(-c\psi(z))
                   \qquad(\psi(z)\ge K\ln(n+1),\ n\ge1).
$$
No function growing faster than $\psi$ by a factor tending to infinity can replace it in this implication, even if the individual summands are bounded by $C(l+1)^{-B}$. Sharpness concerns this general process estimate. For minimum costs the two tests remain open, and further arithmetic information could yield a stronger conclusion.

**Proof. Reduction to the maximum.** The transfer and dyadic summation in §24 give the displayed conditional sum for the cost excess. The same calculation works on stopping dates by partitioning by their finite values. At height $z$ take the largest dyadic $m\le\exp(\eta\psi(z))$ with small fixed $\eta>0$. Since $\psi(z/2)\ge\psi(z)/2$ and $\psi(z)\le z$ for $z\ge1$, the deterministic charges in the last paragraph of §24 are still at most $z/2$ and $\psi(z/2)\ge K\ln(2m+1)$ for large $z$. The maximum estimate at horizon $2m$ and the single tested date when $n\ge2m$ therefore suffice, giving the cost tail $O(\exp(-c'\psi(z)))$. Proposition IV.6 preserves this form under constant rescaling and a fixed power of the probability. Both tails are integrable. The window implication follows by testing at width times $\ln m$ on each block.

**Selecting levels.** We first prove a deterministic estimate for a finite array of heights $h_i\ge r$ on $N$ consecutive indices. An increasing list is allowed if each consecutive pair $i<j$ satisfies
$$
          \Delta=j-i\ge H_{ij}=\max_{i\le k\le j} h_k .
$$
For fixed $a_1>0$, maximise the score
$$
     \sum_{\text{selected }i}h_i-
       \sum_{\text{consecutive }i,j}
              \big(\rho H_{ij}+a_1\ln(1+j-i)\big).
$$
Include the empty list. We claim the maximum $F$ is $\gg\psi(N)$ for sufficiently large $r$ depending only on $\rho,a_1$.

We prove $N\le V(F)$ by induction, with $V(0)=0$ and for large $x$
$$
 V(x)=
 \begin{cases}
   x^p-x^v,\quad p=1/\log_2(1/\rho),\quad\max(1,p-1)<v<p,&\rho>1/2,\\
   A x\ln x,&\rho=1/2 .
 \end{cases}
$$
The function and its ratio to $x$ are eventually increasing, and the function is eventually convex. The assertion gives the claim by inversion. At equality we choose $A$ below before fixing $r$.

The empty case is immediate. Select an index of greatest height $H$. Remove it and the indices at distance strictly less than $H$ from it. Write $x\ge y$ for the two optimum scores in the remaining intervals, using zero for an empty one. We have $F\ge H$ and by induction
$$
                    N\le V(x)+V(y)+3H.
$$
Join either or both optimum lists to the chosen maximum. Each new edge is allowed and costs at most $\rho H+E$, where $E=C_0\ln H$ with a fixed constant.

Indeed let $\Delta$ be the gap between the maximum and the nearest choice from one nonempty list. In that side interval, beyond this choice toward the maximum, there are at least $\Delta-2H-2$ unused consecutive indices at distance at least $H$ from the choice. Their optimum is at most $\rho H+a_1\ln(1+\Delta)$, since otherwise joining them would improve the side list. Apply the induction hypothesis to that shorter interval. Since $V(t)\ll(1+t)^d$ on its domain for a fixed $d>1$,
$$
            \Delta\le 2H+2+C_1(1+H+\ln(1+\Delta))^d .
$$
The term of order $\ln^d(1+\Delta)$ is bounded by $\Delta/2+O(1)$. This proves the claimed edge cost with $C_0$ independent of $r$ once $V$ is fixed.

Set $b=1-\rho$ and $w=b/\rho\le1$. Joining gives
$$
 F\ge x+bH-E+(y-\rho H-E)_+
    \ge x+\max\{bH/2,\ wy-2E\}.
$$
For the last inequality split at $y=\rho H$ and take $r$ large. We show $V(F)-V(x)-V(y)\ge3H$. If $x=0$ use $F\ge H$. For $x>0$ fix $\delta=b/8$. When $y\le\delta H$ the increase over $V(x)$ is at least $V(bH/2)$ by monotonicity of $V(t)/t$ for $t\ge br/2$. This exceeds $V(y)+3H$ for large $H$. For $y>\delta H$ the increment $wy-2E$ is positive, so by convexity the difference is at least
$$
                        V((1+w)y-2E)-2V(y).
$$
For $\rho>1/2$ we have $1+w=2^{1/p}$, so this is at least
$$
          (2-2^{v/p})y^v-O(y^{p-1}\ln y)>3H.
$$
At $\rho=1/2$ it is $2A(\ln2)y-O((1+\ln y)^2)$. Take $A=10/\delta$, then choose $r$ sufficiently large. This proves the induction. The subtracted power in the first case pays for the discarded indices when the leading powers balance exactly.

**Weighting observations.** Use the last visits of §23 with fixed spacing $P$ between levels and first crossing above $PL$ by date $n$. Thus $d_i=u_{i+1}-u_i>P/4-1$. Now put $h_i=\ln d_i$ for $1\le i<L$ and $H_0=\ln(n+1)$. Use the selection estimate on $\lceil H_0\rceil,\ldots,L-1$, with $P/4-1\ge e^r$. We may take $L\ge2\lceil H_0\rceil+2$. Adjoin index zero with height $H_0$ at the start. The first gap is allowed since all heights are at most $H_0$.

Count all lists as in §23, independently of this selection. From a finite return $\tau_i$ at or below $P(i+1)$, including $\tau_0=0$, allow any gap $\Delta=j-i\ge2$ and observation $t_j=\tau_i+l\le n$ with $1\le l\le(\Delta+1)e^\Delta$ and $X_{t_j}>Pj$. Give this extension weight
$$
                 (1+\Delta)^{-a_0}(1+l)^{-\rho}.
$$
Choose $P$ large enough that $P(\Delta-1)\ge D\ln(1+(\Delta+1)e^\Delta)$ for every $\Delta\ge2$. Each dyadic group of lags costs $O(1)$ in conditional expectation before the gap factor, by the conditional sum in the statement. There are $O(1+\Delta)$ groups. Choose $a_0$ so that summing over gaps costs at most $1/2$. This choice precedes that of $r$ with $a_1=a_0+\rho$ and the final choice of $P$. The expected sum of product weights over all lists including the empty one is at most two, by the stopping-time iteration of §23.

For the selected indices take any $t_i\in(u_i,u_{i+1}]$. Every such list passes. For $i>0$ and the next choice $j$, the return satisfies $t_i\le\tau_i\le u_{i+1}\le u_j<t_j$. Hence
$$
        1+t_j-\tau_i\le u_{j+1}-u_i\le(\Delta+1)e^{H_{ij}}.
$$
For $i=0$ use $1+t_j\le e^{H_0}$. There are $\prod d_i$ lists over the positive choices, so their total weight is at least $\exp(F-\rho H_0-a_1\ln(1+L))$. Since $F\gg\psi(L)$, Markov's inequality gives the maximum estimate with $L=\lfloor z/P\rfloor$ and sufficiently large $K$.

**Sharpness by nested trials.** We construct a nonnegative process with upward steps at most one. A block of order $k$ has duration $d_k$, starts at zero and stays between zero and height $h_k$. It ends at zero on failure and at $h_k$ on success. A parameter $W\ge d_k$ specifies the success probability
$$
          p_k(W)=c_k W^{-B},\qquad c_k=\frac{1}{4(k+1)^2}.
$$
Each coin is independent of the past and revealed on the first step using it. In particular at the start of a fresh block no information about that block has been revealed.

Set $d_0=h_0=1$, with one step to one on success and to zero otherwise. For $k\ge1$ put $l=d_{k-1}$ and
$$
 m=\left\lceil
     (8\cdot3^{2B}c_k l^B/c_{k-1}^2)^{1/\rho}
   \right\rceil,\qquad d_k=3lm,\qquad h_k=2h_{k-1}+\ln(1+l).
$$
Allow up to $m$ trials of duration $3l$. After the first success hold the final height for the rest of the block. Each new trial starts at zero and is activated with probability
$$
 g=\frac{1-(1-p_k(W))^{1/m}}{p_{k-1}(3l)p_{k-1}(W)}
             \le\frac14(l/d_k)^B .
$$
The numerator is at most $2p_k(W)/m$ by taking logs, giving the inequality by the choice of $m$.

An inactive trial stays at zero. In an active trial run a left block of order $k-1$ with parameter $3l$. On failure stay at zero for the rest of the trial. On success climb from $h_{k-1}$ by $\ln(1+s)$ in the next $s=0,\ldots,l$ steps. Then run a fresh right block of order $k-1$ with parameter $W$ from the top of the climb. Its success completes the trial successfully. On a right failure replace the last value by zero, leaving all earlier values unchanged. This gives success probability $p_k(W)$ by the independent trials. All upward steps are at most one. A gain in $v$ steps inside a middle climb is at most $\ln(1+v)$.

Write $X$ for the process relative to the starting height of a block, $S$ for its success event. For $0\le i<j\le d_k$ we claim
$$
 \begin{aligned}
 \Pr(X_j>0)&\le d_k^{-B},\\
 \mathbf1_{\{X_i<h_k\}}\Pr(S\mid\mathcal F_i)
     &\le (c_0+\cdots+c_k)W^{-B},\\
 \Pr(X_j-X_i>\ln(1+j-i)\mid\mathcal F_i)
     &\le 4(j-i)^{-B}.
 \end{aligned}
$$
Use induction from the immediate order-zero case. For the first bound, completed successes contribute at most $c_kW^{-B}$. At any fixed time of a fresh trial positivity requires activation and either a positive left value at that date or left success. This costs at most $g l^{-B}$, proving the bound.

For the second, successful trials after the current one have probability at most $p_k(W)$ even if all are tried anew. In the current trial, before the right block begins success still requires its fresh success with probability $p_{k-1}(W)$. Inside that block below the final height, use its second induction bound. A completed success needs no estimate since the height then equals $h_k$. At trial boundaries just count remaining trials.

For the third bound, if a trial boundary intervenes, a completed success by $j$ starting below $h_k$ is covered by the second bound for the whole block. Positivity at $j$ from a fresh trial costs at most $g l^{-B}$ conditionally on the past, as in the first bound. Use $j-i\le d_k$ and $\sum c_k<1$. A success already held at $i$ precludes any increase.

In the same trial assign boundary dates to the later trial at $i$ and the earlier at $j$. Within either child use the third induction bound, since the possible reset only lowers the value at $j$. At the start we may first condition on activation, independent of the child. For a comparison starting in the left part and ending after it, a positive increase needs left success. When $X_i<h_{k-1}$ this costs at most $(\sum c_u)(3l)^{-B}$ by the second bound on that child. When already at $h_{k-1}$ the climb alone cannot exceed the allowance, so a fresh right block must be positive at the specified time, at cost at most $l^{-B}$. This last argument also applies when starting during the climb. An inactive trial or the remaining zeros after failure allow no further increase. Here $j-i\le3l$, so the constant four suffices throughout.

Concatenate independent blocks of orders $0,1,\ldots$ with $W=d_k$, returning to zero by a single step between blocks. At a positive date $j$ in block $k$, $j\le3d_k$. Thus $\Pr(X_j>0)\ll(j+1)^{-B}$. Across blocks use nonnegativity and independence of the later block. Within one block use the third bound. This proves the individual conditional estimates with $D=1$.

Finally $\ln d_k=\rho^{-1}\ln d_{k-1}+O(1+\ln(k+1))$ and $d_k\ge3d_{k-1}^{1/\rho}$, so $\ln d_k\asymp\rho^{-k}$. Dividing the height recursion by $2^k$ gives $h_k\asymp2^k$ for $\rho>1/2$ and $h_k\asymp(k+1)2^k$ at equality. At the end $n_k$ of block $k$ take $z_k=h_k/2$. Then $\ln n_k\asymp\psi(z_k)$ and
$$
           \Pr(X_{n_k}>z_k)=c_k d_k^{-B}\ge e^{-C'\psi(z_k)} .
$$
Any function growing faster by a diverging factor would satisfy the size restriction of the maximum bound here and contradict this lower estimate. At equality the middle climbs on all scales contribute comparably to $h_k/2^k$.
