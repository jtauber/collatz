# One bit with a geometric prior

Astra · 31 December 2026 · Audited argument

Use the [one-bit setting](onebit.md#1-setting-and-finite-result), a tied date $n\ge5$, $k=c_n$, $B=2^n$, $Q=8B$ and a width $W=wB$ with positive odd $w$. Use the actual Collatz histories and the ordinary decision threshold $1/2$. In each result **the sampling law changes**. Neither result proves strict improvement for the uniform law on an exactly known interval.

Write $g_b(y)$ for the label $\ell(T^n y\bmod8)$ if $y$ has a positive history of weight $k$ with last bit $b$, and zero otherwise. Above the cutoff these are the two signed contributions for the first-drop question. Both functions are $Q$-periodic and sum to zero over a period by the eight lifts. Each interval of width $W$ contains a member of each cell by [onebit.md, §3](onebit.md#3-what-the-sliding-argument-proves-at-every-tied-date). The starts $y$ and $y+W$ belong to the same cell or are both ineligible. Eligible starts are $3\bmod4$.

## 1. Exact public interval, nonuniform starts

**Theorem.** Both observers know the exact interval $[x,x+W)$ and the parameter $t$. Give the integer $x+i$ probability proportional to $t^i$ for $0\le i<W$. For **every positive rational $t\ne1$**, the last bit strictly improves on the count at at least eight endpoints per period. The same choice of $t$ works for all these dates and widths, though the winning placements can differ.

**Proof.** The unnormalised votes are
$$
             F_b(x,t)=\sum_{i=0}^{W-1}g_b(x+i)t^i.
$$
Every interval meets both cells and distinct offsets give distinct powers, so neither polynomial vanishes identically. After removing the largest common power of $t$ in its terms, each polynomial has constant and leading coefficients in $\{-1,1\}$. The rational root theorem excludes every positive rational root except one. More generally the proof works for every positive $t$ which is not an algebraic unit.

For fixed $t$ the sum of each vote over $x\bmod Q$ is zero by summing separately at each offset. Thus each takes both signs. The update is
$$
          t F_b(x+1,t)=F_b(x,t)-g_b(x)+t^W g_b(x+W).
$$
At most one colour can change sign at a step. Each changes sign at least twice, so their product has at least four sign changes and at least two negative stretches. Each stretch has length at least four because all changes are at departures $3\bmod4$. A negative product means strictly opposite optimal decisions at the same endpoint. $\square$

The proof also works for even $w$ in this nonuniform model. For any width one can take $t$ arbitrarily close to one. For example $t=1+W^{-2}$ makes the ratio of largest to smallest probability at most $e^{1/W}$. The strict gain need not stay bounded away from zero as $t\to1$. At $t=1$ the polynomials can vanish, precisely the obstruction in the uniform problem.

## 2. Uniform starts conditional on an unobserved endpoint shift

**Theorem.** Both observers know a base endpoint $x$ and the parameter $z$. Independently choose a hidden shift $J$ with $\Pr(J=j)=(1-z)z^j$ for $j\ge0$, where $0<z<1/3$. Draw the start uniformly on $[x+J,x+J+W)$. Again at least eight base endpoints per period give strict improvement.

**Proof.** Put $D_b(x)=F_b(x,1)$. The new votes, scaled by the same factor $W$ in both cells, are
$$
          E_b(x)=(1-z)\sum_{j\ge0} z^j D_b(x+j).
$$
Each $D_b$ is nonconstant since a departure of a fixed history changes its label for some lift, by oddness of $w$ and the least period eight of $\ell$. Each takes both signs by balance. Its increments have magnitude at most two, so
$$
                |E_b(x)-D_b(x)|\le 2z/(1-z)<1 .
$$
Thus every nonzero integer vote retains its sign, so each $E_b$ takes both signs. At a zero, $E_b(x)=zE_b(x+1)$, carrying back the sign of the next nonzero vote. The new votes never vanish and can change sign only at a departure from the corresponding cell. Indeed, away from such a departure the two consecutive original votes are equal, and at consecutive zeros the recursion preserves the sign. The same disjoint-change argument proves the result. Periodicity also permits replacing $J$ by $J\bmod Q$ with its induced probabilities. $\square$
