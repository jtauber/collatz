### 33. Counting distinct continuations

The mean test of §32 has a leading-order counterpart for shorter intervals. The expected number of distinct states at each odd count gives the difference between the two regimes. It also permits a test for bounded errors that charges each merger just once.

Write $M_t(H)=\max_{0\le i<H}N_t(z+i)$ for $z$ uniform modulo $2^t$, and put $p_*=1/a$, $\lambda=\ln2-p_*\ln3$. Keep $B=s_n$, $K=2^B/3^n$.

**Proposition IV.28.** If $\ln H/t\to\gamma\in[0,\lambda]$, then
$$
          \frac{M_t(H)}t\longrightarrow
               \frac12+\frac{p_*-1/2}{\lambda}\gamma
$$
in mean and in probability, with exponentially small probabilities for each fixed positive deviation for large $t$. In the interior this is strictly below the prediction for independent starts sampled with replacement. For $H\asymp K$, bounded terminal means are equivalent to
$$
                  \mathcal L_B\le\tfrac32\ln(n+1)+O(1)
$$
for the accumulated loss defined below. The reverse bound holds.

**Proof.** For $H\le C K$ let $h_n(k)$ count the distinct states at date $B$ of starts in the interval with $N_B=k$. This number depends only on the initial residue modulo $2^B$, since each further lift adds the same multiple of $3^k$ to those states. We have
$$
                 \mathbb E h_n(k)\ll_C e^{-c(k-n)_+}.
$$
Indeed use $Z$ as in §32. For $k>0$, $d=k-n$, a possible state $w$ has $w=3^k x/2^B+R$ with $z\le x<z+H$, and $C_k(w)\le B$. For $r=\lfloor\log_2\max(1,R)\rfloor$ there are $O_C(3^d+2^r)$ integer shifts from $\lfloor 3^k Z/2^B\rfloor$ to consider. Count each separately, including repeated residues modulo $3^k$. Each gives a uniform cell. The two probability bounds of §32 give an expected count at most
$$
 C'\sum_{r\ge0}(3^d+2^r)(1+d_+)\exp(-\theta\max(ad_+,r)),
$$
using just the correction bound for $d<0$. This gives the claim. For $k=0$ only multiples of $2^B$ occur.

Given the first $B$ bits of $z$, each state receives the fresh lift parameter multiplied by $3^k$, so its own next $s$ steps have a fair binomial count. For $w\ge0$,
$$
 \Pr(M_{B+s}(H)>n+s/2+w)
        \ll_C e^{-cw}+(1+\sqrt s)e^{-c w^2/(1+s)}.
$$
The groups with $k>n+w/2$ cost $O_C(e^{-cw})$. On the rest sum $\mathbb E h_n(k)\exp(-2(w+n-k)^2/(1+s))$, a Gaussian sum below $n$ and a geometric bound above. Picking one leader from the exposed data for the lower bound and integrating for the upper gives
$$
 \mathbb E M_B(H)+s/2\le\mathbb E M_{B+s}(H)
           \le n+s/2+O_C(1+\sqrt{s\ln(2+s)}).
$$

For $H\asymp K$ and fixed $0<\varepsilon<1$ the construction in §32 at $d=\lfloor\varepsilon n\rfloor$ gives $\Pr(M_B(H)<n-d)\ll_\varepsilon e^{-c_\varepsilon n}$. Indeed the allowed price exceeds $a(n-d)$ by a positive multiple of $n$ for large $n$. The uniform worst-cost estimate $C_j\le aj+o(j)$ on units from [3, Theorem 5] then removes the price exception, leaving only the real correction. For $0<\gamma<\lambda$ choose $n$ minimally with $K\ge H$. Successive ratios of $K$ are bounded and $\ln K=a\lambda n+O(\ln(n+1))$, so $K\asymp H$, $B/t\to\gamma/\lambda$ and $B\le t$ eventually. Use the last upper tail and continue a leader at $B$ with the lower binomial tail to prove the assertion. For $\gamma=0$ use one start and the union bound. At $\lambda$ use the union bound above $p_*$ and restrict to a slightly smaller exponent for the lower bound. Probabilities imply convergence in mean by boundedness. For independent samples the limiting fraction solves $\ln2-H_{\rm bin}(p)=\gamma$ on $p\ge1/2$, by Stirling. Strict convexity of the entropy deficit and $H_{\rm bin}(p_*)=p_*\ln3$ give the comparison.

**The loss formula.** Take $H\asymp K$ and reveal the bits of $z$ from the low end. At date $i$ retain the distinct pairs $(k,x)$ of count and current state for the representative $0\le z<2^i$. For the next bit $\epsilon$ first replace $x$ by $x+\epsilon 3^k$, then take the step and update the count. Retain each resulting pair once. Put $u=p_* /(1-p_*)$. At a node and its two children denote the sums of $u^k$ over retained pairs by $S,S'_0,S'_1$ respectively. Define
$$
 C=\sum_{\substack{(k,x)\text{ present}\\(k+1,3x+1)\text{ present}}}u^k,
 \qquad A=\frac{u C}{(1+u)S},\qquad D=\frac{S'_1-S'_0}{S'_1+S'_0}.
$$
A merger requires an odd predecessor of count one less than the even predecessor, and the even state must be three times the odd one plus one. The relation survives lifting, and exactly one of the two bits makes the lower predecessor odd. No output has three distinct predecessors. Thus $S'_1+S'_0=(1+u)S-u C$.

Put $\mathcal L_B=\sum_{i<B}\mathbb E[-\ln(1-A_i)-\tfrac12\ln(1-D_i^2)]$. The first term charges mergers and the second unequal child masses after the mergers. Averaging the two log masses and telescoping gives, for terminal mass $S_B$,
$$
 \mathcal L_B=\ln H+B\ln((1+u)/2)-\mathbb E\ln S_B
           =\tfrac32\ln(n+1)+n\ln u-\mathbb E\ln S_B+O(1)
$$
since $a\theta=\ln3+\ln u$ and $\ln(1+u)=\theta$. Write $M=M_B(H)$, $d_B=\mathbb E(n-M)_+$ and $V=\sum_k h_n(k)/(1+(k-n)^2)$. We have $\mathbb E V\ll1$ and
$$
                   1\le S_B/u^M\ll (1+(M-n)^2)V
$$
by bounding $(1+j^2)u^{-j}$ for $j\ge0$. Jensen and $\mathbb E(M-n)_+\ll1$ from §32 therefore give
$$
          \mathcal L_B=\tfrac32\ln(n+1)+(\ln u)d_B+
                                    O(1+\ln(1+d_B)).
$$
The reverse bound and the equivalence follow from §32. The leading limit above gives only $\mathcal L_B=o(B)$ at this scale. Controlling the sum to bounded error remains open.
