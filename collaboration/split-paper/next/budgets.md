### 35. The fixed-budget limit

The extra $\ln\ln n$ in the preceding lower bound can be removed. We keep the entire distribution of the mass in §34 over the possible odd counts.

Write $p=p_*=1/a$, $r=1-p=e^{-\theta}$, $v=a-1$. For $0\le k\le i$ put
$$
      V_i(k)=ak-i,\qquad U_i(k)=r^i u^k R_i(k),\qquad
      H_i=\sum_k V_i(k)U_i(k).
$$
Use zero mass outside that range. Thus $Z_i=\sum_k U_i(k)$ and $Z_0=1$.

**Proposition IV.30.** There is $0\le h<\infty$ such that
$$
 H_i\to h,\qquad \sqrt i\, Z_i\to\zeta=\sqrt{2/\pi}\,h/\sqrt v.
$$
With $\rho(x)=x_+e^{-x^2/(2v)}/v$ we have
$$
        \sqrt i\sum_k\left|U_i(k)-\frac{a\zeta}i
                    \rho\left(\frac{ak-i}{\sqrt i}\right)\right|\to0 .
$$
Thus the early merger term is at least $\tfrac12\ln n-O(1)$ and is within bounded distance of $\tfrac12\ln n$ precisely when $h>0$. The bounded terminal means of §15 are equivalent to the two conditions
$$
            h>0,\qquad \mathcal L_B-\mathcal L_m\le\ln n+O(1).
$$
Both remain open.

**Proof.** Partition the words reaching a depth-$k$ cell according to the outermost letter. For letter one apply $F_1$ to the affordable depth-$(k-1)$ cells at budget $i-1$. For a larger letter halve the affordable depth-$k$ cells at budget $i-1$. Each map is injective on its own cells. The overlap gives the nonnegative defect
$$
 E_i(k)=r U_{i-1}(k)+p U_{i-1}(k-1)-U_i(k)\ge0
$$
for $i\ge1$, including zero defect at $k=0$. In the $V$ coordinate this is a centred walk with increments $-1,a-1$ of probabilities $r,p$, variance $v$, and mass removed on arrival. Consequently
$$
 e_i=\sum_k E_i(k)=Z_{i-1}-Z_i,\qquad
 H_i-H_{i-1}=-\sum_k V_i(k) E_i(k).
$$
The $e_i$ sum to one by §34. For some $\delta>0$,
$$
        \sum_{i,k}|V_i(k)|e^{\delta(-V_i(k))_+} E_i(k)<\infty .
$$
Indeed $\sum_i(i+1)^{1/4} e_i<\infty$ by summation by parts using §34. This handles $0<-V\le A\ln(i+1)$ for $\delta A<1/4$. Further out use $U_i(k)\le e^{\theta V_i(k)}$ from §34, hence $E_i(k)\ll e^{\theta V_i(k)}$, taking $A$ sufficiently large and $\delta<\theta/2$. The same split gives $\sum_{V<0}|V|U_i(k)\to0$. The first-moment identity now proves summability also on $V\ge0$, with $H_i\to h=-\sum_{i,k}V_i(k)E_i(k)\ge0$.

For a row $D_i$ write $\widehat D_i=\sum_k e^{-\lambda V_i(k)}D_i(k)$ and put $s=\ln(r e^\lambda+p e^{-(a-1)\lambda})=v\lambda^2/2+O(\lambda^3)$. For $0<\lambda<\delta$, $\widehat U_i$ stays bounded by the geometric estimate and $Z_i\le1$. Iteration gives
$$
 \widehat U_i=\sum_{j>i}e^{-s(j-i)}\widehat E_j,\qquad
 (1-e^{-s})\sum_{i\ge0}e^{-si}Z_i
   =\sum_{j\ge1}(1-e^{-sj})e_j=\lambda h+o(\lambda).
$$
For the last equality take $i=0$ in the first and apply dominated convergence to the difference quotients. Thus $\sqrt s\sum e^{-si}Z_i\to\sqrt{2/v}\,h$. The measures $N^{-1/2}\sum Z_i\delta_{i/N}$ converge on bounded intervals to $\zeta x^{-1/2}dx$. Indeed, after weighting by $e^{-x}$ and mapping by $x\mapsto e^{-x}$ the transform gives every nonnegative integer moment including total mass. Use polynomial approximation on $[0,1]$ and undo the weight on bounded intervals. Averaging on either side of $N$ over lengths $\epsilon N$ and letting $\epsilon\downarrow0$ gives the mass limit by monotonicity.

Take $\lambda=t/\sqrt i$ for fixed $t>0$. In the first transform identity replacing $\widehat E_j$ by $e_j$ costs $o(i^{-1/2})$ by the tail of the summable bound. The measures $\sqrt i\sum_{j>i}e_j\delta_{j/i}$ have tails converging to $\zeta/\sqrt y$ for $y\ge1$. Hence
$$
 \sqrt i\,\widehat U_i\longrightarrow
 \frac\zeta2\int_1^\infty y^{-3/2}e^{-vt^2(y-1)/2}\,dy
         =\zeta\int_0^\infty e^{-tx}\rho(x)\,dx
$$
by integration by parts and completion of the square. Moving negative rescaled positions to zero costs $o(1)$ by the same logarithmic cutoff and the mass limit. Polynomial approximation as above gives weak convergence to $\zeta\rho(x)dx$.

To pass to the sum of absolute differences, evolve $U_{i-b}$ by $b=\lfloor\epsilon i\rfloor$ free steps for $0<\epsilon<1/2$. This dominates $U_i$ with mass difference times $\sqrt i$ tending to $\zeta((1-\epsilon)^{-1/2}-1)$. Spread each point of the rescaled free measure of mass $\sqrt i Z_{i-b}$ over its interval of width $a/\sqrt i$. Its densities converge in $L^1$ to the convolution of the limit measure contracted by $\sqrt{1-\epsilon}$ and multiplied by $(1-\epsilon)^{-1/2}$ with the centred Gaussian of variance $v\epsilon$. Indeed Stirling gives convergence of the spread binomial kernel uniformly on compact sets with a global bound for fixed $\epsilon$. Apply weak convergence and tightness for pointwise convergence, then integrate the minimum with the limiting density and use convergence of masses. As $\epsilon\downarrow0$ these limits converge in $L^1$ to $\zeta\rho$ by continuity of dilation and Gaussian smoothing. The step approximation of this density also converges in $L^1$, giving the assertion.

Finally, if $h=0$ then for every fixed integer $c$ the fraction of cells affordable at budget $s_n+c$ tends to zero. To see this start at $(i,k)=(s_n+c,n)$ and read the row recurrence backwards, dropping the nonnegative defects. At each step decrease the budget by one and the depth by an independent Bernoulli variable of parameter $p$. Stop after $\lfloor i/2\rfloor$ steps or when $V$ first drops more than $b>0$ below its initial value $V_0'=an-i$. The crossing contribution to the bound for $U_i(n)$ is at most $e^{\theta(V_0'-b)}$. Without crossing, the probability of any given final depth is $O_b(1/i)$ by flat survival for the first half of the steps and the binomial local bound on the rest. The flat bound follows by stopping a centred walk with bounded increments at the exits of $[0,\sqrt i)$ from $b$. The stopped mean bounds the upper exit probability by $O_b(i^{-1/2})$ and the stopped square bounds the expected exit time by $O_b(\sqrt i)$. Thus the remaining contribution is $O_b(Z_{\lceil i/2\rceil}/i)=o_b(i^{-3/2})$. Divide by $e^{\theta V_0'}\asymp_c i^{-3/2}$ and let $b\to\infty$. Bounded terminal means would give positive coverage at some such budget by Markov on the prescribed first trit. They therefore require $h>0$. The remaining equivalence and the merger estimates follow from §§33–34.
