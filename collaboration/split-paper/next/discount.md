### 17. Comparing the costs at two depths

How much of a saving is possible on joining two halves? We give a test using only two cost histograms. When the two half costs differ we may discount nearly half their difference, provided the comparison holds after capping both sides at any common level. At exactly one half we obtain a different conclusion about the size of the error.

Put $A_j=(X_j)_+$, so that $\mathbb E A_j=\mu_j$ in §15. For each $j\ge1$ take two independent copies $A,B$ of $A_j$ and put
$$
 G_\lambda=\lambda\max(A,B)+(2-\lambda)\min(A,B)
            =A+B-(1-\lambda)|A-B|,\qquad 0<\lambda\le1.
$$
Write $m(V,t)=\mathbb E\min(V,t)$ and set
$$
 K_\lambda(t)=\sup_{j\ge1}\big(m(G_\lambda,t)-m(A_{2j},t)\big)_+,
 \qquad M(t)=\sup_{j\ge1}m(A_j,t).
$$
The positive part is taken after averaging. There is no prescribed coupling to the cost at double depth.

**Proposition IV.12.** For any fixed $\lambda>1/2$ in this range, boundedness of $K_\lambda$ is equivalent to $\sup_j\mu_j<\infty$, hence suffices for all the conclusions of Proposition IV.10. At the endpoint we have the implications
$$
 K_{1/2}(t)=o(\ln t)\ \Longrightarrow\
 M(t)=o((\ln t)^2)\ \Longrightarrow\ \mu_j=o(\ln j).
$$
The middle estimate also follows from $\sup_j U(X_j>s)=o((\ln s)/s)$ by integration. If $K_{1/2}$ is bounded then $\mu_j=O(\sqrt{\ln(j+2)})$.

More precisely let $R(h)=1+\max_{0\le j\le h}\mu_j$ and $H=\min(h,m_L)$. In order down (IV.25) the errors for equality are
$$
 O(hR(h)),\qquad O(R(m_L)),\qquad O((1+H)R(H)),\qquad O(hR(h)).
$$
The entropy in (IV.26) has error $O((1+L)R(m_L))$. Thus even $R(h)=o(\ln h)$ recovers the logarithmic coefficients at the scales where they are visible. The uniform estimates on the histograms remain open.

**Two elementary facts.** First, write $V\preceq W$ when $m(V,t)\le m(W,t)$ for every $t\ge0$. This compares expectations of all increasing concave functions of our nonnegative variables. Indeed, linear interpolation on the two finite supports together with zero gives a constant plus nonnegative multiples of capped functions and the identity. If $m(V,t)\le m(W,t)+K$ for every $t$, decrease $V$ to $V'\preceq W$ at expected cost at most $K$ as follows. Set the smallest positive values to zero until the mean removed is $K$, splitting the last atom at random if necessary. Stop if all values have been removed. Otherwise, at and above the last affected value $h$, $m(V',t)=m(V,t)-K$. From zero to $h$ it is linear, whereas $m(W,t)$ is concave. This proves the assertion, with no change needed at $K=0$.

Second, put $w=1-\lambda/2$, and write
$$
 H^+(x,y)=w\max(x,y)+(1-w)\min(x,y),\qquad
 H^-(x,y)=-H^+(-x,-y).
$$
Apply $H^+$ on a complete binary tree of height $k$ to independent copies in $[0,1]$ of mean $u$, obtaining $V_k$. We claim $\mathbb E V_k\ll_\lambda u^\delta$ uniformly in $k$, for some $\delta>0$. The output is a maximum over linear averages with weight $w$ on one child at each vertex and $1-w$ on the other. The leaf weights $\pi_i$ of any assignment have squared sum $\rho^{2k}$ with $\rho^2=w^2+(1-w)^2<1$. For $V_k^{(i)}$ after resampling leaf $i$ independently,
$$
 \operatorname{Var} V_k\le\sum_i\mathbb E(V_k-V_k^{(i)})_+^2\le\rho^{2k}.
$$
For the first bound reveal the leaves in order. Each martingale difference is the conditional expectation of the output minus its average over the current leaf alone. By Jensen its second moment is at most half the mean squared resampling difference, giving the displayed term by symmetry. For the second bound use one maximizing assignment at the original sample for all replacements. The drop is at most $\pi_i$.

Thus $u_k=\mathbb E V_k\le(2w)^k u$ and $u_{k+1}-u_k=(w-1/2)\mathbb E|V_k-V'_k|\ll\rho^k$ for an independent copy $V'_k$. If $u>0$ use the first bound up to $\lfloor\ln(1/u)/\ln(2w/\rho)\rfloor$ then sum the second. This proves the claim with $\delta=\ln(1/\rho)/\ln(2w/\rho)$. Zero mean is immediate.

**Preventing escape of the mass.** Take $0<p\le1$, put $D_j=A_j^p$ and suppose
$$
                 m(G_\lambda^p,t)\le m(D_{2j},t)+K
                 \qquad(j\ge1,\ t\ge0).
$$
We shall use this at $p=1$ and $p=3/4$. Put $r=2^p$. By concavity of the power, $G_\lambda^p\ge r H^-(A^p,B^p)$. Begin a binary tree with independent copies of $D_j$ at the leaves. At height $i\ge1$ above the leaves take $r H^-$ of the two children and apply the first fact to obtain a value $W_i\preceq D_{2^i j}$, removing a nonnegative amount $L_i$ of mean at most $K$. This is possible by induction since $H^-$ is increasing and concave in each argument and the children are independent. Use independent randomizations at each vertex. Values and losses separately have independent copies within each level.

For $T>0$ put $e_i=(1-W_i/(r^iT))_+$, with $W_0$ the leaf value. At a vertex,
$$
 e_i\le H^+(e_{i-1}^{\rm left},e_{i-1}^{\rm right})+\min(1,L_i/(r^i T)).
$$
Indeed $H^-$ commutes with adding a common constant. Replace negative child deficits by zero and use $e_i\le1$. Iterating by subadditivity of $H^+$ bounds the root deficit by the tree applied to the leaf deficits plus one tree for the loss terms at each level. The second fact gives
$$
 \mathbb E e_k\ll_\lambda
        \Pr(D_j<T)^\delta+(K/T)^\delta\sum_{i=1}^k r^{-i\delta}.
$$
For fixed $j$, $\mathbb E W_k\le\mathbb E D_{2^k j}=o(r^k)$ by the uniform upper bound $C_l\le al+o(l)$ of [3, Theorem 5], which even permits requiring a unit endpoint. Hence $\mathbb E e_k\to1$. Fixing $T$ sufficiently large proves $\inf_j\Pr(D_j<T)>0$.

**Recovering the moment.** Set $p_j(s)=\Pr(D_j>s)$, $P(s)=\sup_j p_j(s)$, $M_p(t)=\sup_j m(D_j,t)$ and $b=\lambda^p$. Since $G_\lambda^p\ge b\max(A^p,B^p)$,
$$
       M_p(bt)+K\ge b\int_0^t(2-p_j(s))p_j(s)\,ds.
$$
Write $\ell=\lim_{t\to\infty}P(t)<1$. We have $M_p(t)/t\to\ell$ by bounding it below by $P(t)$ and above by the average of $P$ through $t$. For any $\epsilon>0$ the integral is at least $(2-\ell-\epsilon)m(D_j,t)-O_\epsilon(1)$. Take the supremum in $j$, divide by $bt$ and let $t\to\infty$ then $\epsilon\downarrow0$. This gives $\ell\ge(2-\ell)\ell$, so $\ell=0$. Now if $2b>1$, take $\epsilon$ with $b(2-\epsilon)>1$ and use $M_p(bt)\le M_p(t)$. This bounds $M_p$ uniformly, hence $\sup_j\mathbb E A_j^p<\infty$. At $p=1$ the converse follows from $G_\lambda\le A+B$.

**Why the cutoff matters.** For general laws the bounded mean conclusion fails at $\lambda=1/2$. Let $A_j=\min(1+\ln(j+1),1/U_0)$ for a uniform $U_0$ in $(0,1)$. For two copies let $v$ be the smaller uniform. Use $2v-v^2$, again uniform, to produce $A_{2j}$. Then $A_{2j}\ge\max(A,B)/2$, so the capped difference is bounded above by $(3/2)\mathbb E\min(A,B)\le3$. The means $1+\ln(1+\ln(j+1))$ diverge. Rounding down preserves this example up to a bounded error. This example tests the abstract argument only.

**The endpoint.** Assume $K_{1/2}(t)=o(\ln t)$. Take $p=3/4$ and $f(x)=(1+x)^p-1$. The identity
$$
 f(x\wedge y)=f'(y)(x\wedge y)+\int_0^y(-f''(s))(x\wedge s)\,ds
$$
gives a bounded difference from above on replacing the two capped inputs by their capped $f$ values. Indeed $K_{1/2}(s)\ll\ln(2+s)$ and $-f''(s)\ll(1+s)^{p-2}$. Since $0\le x^p-f(x)\le1$, we obtain the hypothesis for $D_j$ above. Thus $\sup_j\mathbb E A_j^{3/4}<\infty$ since $2(1/2)^{3/4}>1$. Returning to the integral inequality at $p=1$, now with error $K_{1/2}(t/2)$, the squared tails have uniformly bounded integral. Consequently
$$
              M(t)\le M(t/2)+K_{1/2}(t/2)+O(1).
$$
Summing gives $M(t)=o((\ln t)^2)$, or $M(t)\ll\ln(2+t)$ for bounded $K_{1/2}$.

**Removing the cap.** Starting with $M(t)=o((\ln t)^2)$ alone, the same fractional moment is bounded since $U(A_j>s)\le M(s)/s$. Keep $p=3/4$. Put $N_i=\lfloor\exp(\epsilon i^2)\rfloor$, $t_i=\tau2^{-i}$ with $0<2\epsilon<p(\ln2)/2$. For sufficiently small fixed $\tau>0$,
$$
                     \sup_{j\le N_i}\mathbb E e^{t_i A_j}\le2.
$$
The base case is bounded. At lengths $k\le N_{i-1}$, Cauchy–Schwarz and $(e^x-1)^2\le x^p e^{2x}$ for $x\ge0$ give $\mathbb E(e^{t_i A_k}-1)\ll t_i^{p/2}$ by the preceding bound. Divide $j\le N_i$ into $O(e^{2\epsilon i})$ pieces of length at most $N_{i-1}$. Integrate the last piece first by the conditional comparison in §14, paying $4+\beta\ln(k+1)$ for joining a piece of length $k$. Repeat on the prefix. The natural logarithm of the resulting bound is $O(e^{2\epsilon i}(t_i^{p/2}+t_i(1+i^2)))$, at most $\ln2$ uniformly for small enough $\tau$. This proves the induction. Take $i=\lceil\sqrt{\ln(j)/\epsilon}\rceil$ and $T=t_i^{-1}\ln(2/t_i)$. Integration above the cap gives
$$
             \mu_j\le M(T)+1,\qquad \ln T\ll\sqrt{\ln(j+2)} .
$$

Finally in the last paragraph of §15 the conditional cost bound at depth $k<l$ is at most $4k+4+R(l)$. Summing the density differences by (II.4) therefore gives $\mathbb E_{Q_i}|R_{i,l}-B_l|\ll R(l)$. This gives the divergence error. The decision error is Proposition IV.10. In the entropy argument of §14 retain $l\le H$. The extra log of the mixture has bounded mean by (IV.29), so using the mean log odds now costs $O(HR(H))$. Replacing the main weights costs $O(1)$ since $L\sum_{l\ge1}|b_{r+l}-D|$ stays bounded by (II.4). The opposite error $O(1+\min(h,L))$ fits since $m_L\asymp L$ for large $L$. Take the fixed-$r$ limit for the entropy in (IV.26). For information at $h\le n/2$, (IV.23) bounds each early divergence by $\min(B_l,N)+O(R(l))$. The late contribution, the case $h>n/2$ and both weight replacements use the same $O(h)$ estimates as in §14. This proves the proposition.
