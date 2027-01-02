### 21. Gaps at a single budget

Section 20 tests a different set of cells at each excess. We can use just one set at each depth. Keep $B_n,s_n,V_n$ from §19. On the cycle of $N=3^{n-1}$ arguments mark the cells $u$ with $B_n(u)\le s_n$. The word of all ones marks zero. Let $d$ run over the distances between successive marks, including the wrap, so that a single mark gives $d=N$. For uniform $u$ put
$$
 D_n(u)=\min\{h\ge0:B_n(u+h)\le s_n\},\qquad
 G_n(u)=\lceil\log_3(D_n(u)+1)\rceil .
$$

**Proposition IV.16.** Uniformly for $n\ge1$ and $0<t\le\infty$,
$$
 1+\mathbb E\min(t,V_n)
 \asymp 1+\mathbb E\min(t,G_n)
 \asymp 1+\frac1N\sum_d d\min(t,\log_3 d).
$$
Consequently the condition $M(2^k)=o(k^2)$ of §17 is equivalent to
$$
        \sup_{n\ge1}\frac1N\sum_d d\min(2^k,\log_3 d)=o(k^2).
$$
Without the cap the gap sum divided by $N$ is the entropy lost in sending $u$ to the next mark, including $u$ itself if marked. Indeed the output probabilities are $d/N$, with entropy measured in base three. Uniformly bounded loss would suffice for the bounded errors in Proposition IV.10.

**Proof.** Within a gap, $D_n+1$ runs through $1,\ldots,d$. The mean shortfall of their logarithms from $\ln d$ is at most one by integrating $\ln x$. Capping cannot increase this shortfall and taking ceilings costs at most one. This proves the second comparison. The unit coupling of §18 then gives the assertions about $M$ and bounded errors once we have the first comparison.

Write $p(s)=\Pr(V_n>s)$ for $s\ge0$ and $g(b)=\Pr(G_n>b)$. For integers $b\ge1$ the latter is the probability of missing all marks in the next $3^b$ cells beginning at $u$. We first show, with absolute $c,\delta>0$,
$$
                     g(b)\le p(\delta b)+O(2^{-cb}).
$$
We can assume $b<n$. Set $m=n-b$. The all-ones prefix used for sharpness in §20 gives
$$
                     g(b)\le\Pr(B_m>s_n-b).
$$
Only the marginal on the right matters. Sample it afresh by keeping the low $m-1$ trits of a uniform depth-$n$ argument. Since the cost is integral, $B_m>s_n-b$ implies
$$
              B_m-s_m^*>s_n^*-b-s_m^*\ge(a-1)b .
$$
Apply the first probability estimate in the proof of Proposition IV.10 with slope $a-1$ and time difference $b$. Conditioning the unit input on first trit two costs a factor of two. Except on a set of probability $O(2^{-cb})$ we have $B_n-s_n^*>\delta b$ on this event. This implies $V_n>\delta b$ and proves the estimate. The recoupling is essential since the original interval search fixes different low trits.

Conversely, for real $s\ge2A$ and $b=\lfloor s/A\rfloor$, apply Proposition IV.15 on $[s/2,s]$ with $H=3^b$. The interval-minimum tail on that range is at most $g(b)$. Thus
$$
          \tfrac s2(p(s)-g(b))\le C(1+b\ln3)p(s/2).
$$
Taking the absolute constant $A$ large gives $p(s)\le g(s/(2A))+p(s/2)/4$. Integrate up to $t$ and absorb half the capped mean of $V_n$. Integrating the first estimate with $b=\lfloor s\rfloor\ge s/2$ for $s\ge2$ gives the reverse bound.

It remains to estimate the weight of the long gaps. A sufficient bound for the displayed condition is $N^{-1}\sum_{d>3^b}d=o((\ln b)/b)$ uniformly in $n$, by integrating in $b$ through $2^k$. A lower bound on the proportion of marks alone would still allow a single gap of length comparable to $N$.
