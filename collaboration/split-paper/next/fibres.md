### 19. Competing prefixes of equal total

The translations in §18 serve to compare averages. Here the translations come from alternative prefixes of the same input. A cheap continuation at **any one** of them supplies an upper bound. This gives a test at a single suffix depth, with a choice of how many letters to put before it.

Keep $B_j,V_j,w_j(t)$ from §18, including $j=1$ with $B_1=1$, and put $s_j=\lfloor s_j^*\rfloor$. Use Haar probability on the class of inputs $x$ with first trit two. Fix integers $J,b\ge1$. For each of $b$ successive blocks choose a cheapest word of length $J$ at the current input, breaking ties in a fixed order. Raise its final letter by $2i$ or $2i+6$, where $0\le i\le2$ puts the residual in trit two. Indeed each increase by two acts on the residual by $y\mapsto4y+1$, cycling the trits. The choice of $i$ needs just the next trit. Each branch leaves the higher digits Haar.

Given $x\bmod 3^{bJ+1}$ these $2^b$ words and their totals are fixed. Put
$$
 W_J=\max_{x\equiv2\bmod3} C_J(x),\qquad R_J=(W_J-aJ)_++10 .
$$
Choose a largest group of common total $S$, again breaking ties in advance. It has at least $2^b/(1+b(W_J+10))$ words since $S\le b(W_J+10)$. Write $y_v$ for the residual under word $v$ and $u_v=(y_v+1)/3$. Each $u_v$ is Haar given the cylinder. All are translates of any one of them by ordinary integers.

To see distinctness before projection put $l=bJ$ and let $S_i$ be the partial totals of $v$. Then
$$
       y_v=(2^S x-N_v)/3^l,\qquad
       N_v=\sum_{i=1}^l 3^{i-1}2^{S-S_i}.
$$
Words differ at the first differing block. At the last differing partial sum, the smaller power of two in the difference has strictly lower valuation than every earlier term. Thus the numerators differ. The residuals belong to the same trit class, giving integrality of the shifts of $u_v$. Since $0<N_v/3^l<2^S$, they remain distinct at suffix depth $j$ if $3^{j-1}>2^{b(W_J+10)}$. Otherwise use the actual projections.

Define the mean saving
$$
 D_j(b,J,t)=w_j(t)-\mathbb E\min_v\min(t,V_j(u_v)),
$$
where the minimum ranges over the chosen group. Given the prefix cylinder this requires just one Haar argument and the list of translations. In particular $D_j$ uses the positions of costs at depth $j$, with no costs at the longer depth in its definition.

**Proposition IV.14.** For any fixed $J$, boundedness of the means $\mu_j$ is equivalent to the following condition at $t=\infty$. For some constants $C,L>0$, whenever $w_j(t)>L$ there is an integer $1\le b\le Cw_j(t)$ such that
$$
                          D_j(b,J,t)\ge bR_J+1 .
$$
Likewise $M(t)=o((\ln t)^2)$ of §17 is equivalent to this condition at $t=2^k$ for all large $k$, with a common $C$ and thresholds $1\le L_k=o(k^2)$. The required lower bound on the saving is open.

**Proof.** Each compared suffix is individually Haar, so $D_j\ge0$. Every completion costs at most $S+B_j(u_v)$ when we use its minimum suffix. Since $s_{j+bJ}-s_j\ge abJ-1$, taking positive parts and capping gives
$$
                   w_{j+bJ}(t)\le w_j(t)-D_j(b,J,t)+bR_J+1 .
$$
Start at depth one, of mean zero. At or below the threshold move one step, costing at most four by §11. Above it use the indicated jump. The mean at the destination does not increase. The visited depths therefore have means at most $L+4$, and each omitted depth is at most $4CJ(L+4)$ above the mean at the preceding visit. The same proof applies with $L_k$ at each cap. Use the unit coupling of §18 and monotonicity between dyadic caps. Conversely take a threshold above the supremum in depth at the stated cap.

**A consequence of failure.** Suppose $m=w_n(t)$ is a running maximum up to $n$ and tends to infinity along a sequence, allowing the cap to vary. By the worst cost estimate used in §17 we have $m=o(n)$ and $R_J/J\to0$. Given $K>0$ and $0<\epsilon<1$, fix $J$ with $KR_J/J<\epsilon/2$. Take $b=\lceil Km/J\rceil$ and $j=n-bJ$. The suffix depth is positive for large $m$ and the group gives at least $\exp(c_{K,\epsilon}m)$ distinct projections. Yet
$$
       \mathbb E\min_v\min(t,V_j(u_v))\ge m-bR_J-1\ge(1-\epsilon)m .
$$
Equivalently, on the product of sampling probability and Lebesgue measure on $0\le z<t$, restrict to $V_j(u_v)>z$ for one word selected from the group using just the cylinder. After normalisation the probability that **all** the words pass the same threshold is at least $1-\epsilon$, since the denominator is $w_j(t)\le m$. The group size alone gives no contrary estimate for this intersection.

