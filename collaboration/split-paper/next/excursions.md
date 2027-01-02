### 14. How often must the upper estimate hold?

The four logarithmic corrections require less than a full exponential upper tail. Even the test in §12 can be restricted to selected depths if we only ask for the corrections.

**Proposition IV.9.** Fix any $c,A_0>0$ and put $g(s)=\lceil\exp(\ln^2(s+1))\rceil$. Suppose that for each sufficiently large integer $s$, every interval of $g(s)$ consecutive positive depths satisfying $s\le A_0\ln(l+1)$ contains at least one depth $l$ at which
$$
                 Q_0\{R_{0,l}>B_l+s\}\le K e^{-cs}
$$
on the row $i=r=0$, with a common constant $K$. Then for some $w,\eta>0$ we have
$$
       Q_i\{|R_{i,l}-B_l|>z\}\ll \exp(-w z^\eta)
                         \qquad(z\ge0)
$$
uniformly on the rows of (IV.24). In particular all four estimates in (IV.25) hold with equality up to the displayed errors, as does the entropy estimate in (IV.26). There is no lower bound on $cA_0$. The hypothesis remains open.

**Proof.** Write $X_j=C_j-s_j^*$ as in §11. The comparison in §12 gives, at each selected depth,
$$
                     U(X_l>D_0s)\ll e^{-cs}
$$
for some large fixed $D_0$. Indeed on this event either the row exceeds its tested threshold or $\log_2 U_l(v)>((2-v)D_0-1)s-D$ in the notation there. The second probability has the required bound for large enough $D_0$.

**Repeated rises.** Use a single Haar unit at all depths and put
$$
       Q(h,y)=U\{\max_{1\le j\le h}X_j>y\},\qquad
       J(h,y)=y+8+\beta\ln(h+1)
$$
for $h\ge1$, $y\ge0$, with $\beta$ as in §12. Given any cylinder at depth $i$, we can couple all the subsequent costs to one process $X'_j$ having the law of the costs of a fresh Haar unit conditionally on that cylinder, so that
$$
             X_{i+j}\le X_i+4+\beta\ln(j+1)+X'_j,\qquad j\ge1.
$$
Choose a cheapest prefix on the cylinder and use the unit correction in §12 just once. The same residual works for all $j$, and $s_i^*+s_j^*-s_{i+j}^*\le\beta\ln(j+1)$. At $i=0$ take $X_0=0$ and use the original unit.

From any stopping date for the trits, the conditional probability of rising by more than $J(h,y)-4$ within the next $h$ steps is therefore at most $Q(h,y)$. Stop at the first such rise and restart from the value actually attained. Each overshoot is at most four by §11. A total increase exceeding $kJ(h,y)$ in $h$ steps forces $k$ successive rises, each within $h$ steps of its predecessor. Conditioning at their successive starting dates bounds its probability by $Q(h,y)^k$. This uses only stopping dates for the original trits. In particular
$$
                     Q(h,kJ(h,y))\le Q(h,y)^k.
$$

**Controlling a whole excursion.** Set $b_0=\min(c A_0/2,1/2)$, $\delta=1-b_0/2$, $b=b_0/4$. Choose an integer $k$ with $k\delta b>1+b$, then $d>1$ with $k\delta^d<1$. We claim that for $H(n)=C\ln^d(en)$ with a sufficiently large $C$,
$$
                        Q(n,H(n))\le n^{-b}.
$$

Put $h=\lfloor n^\delta\rfloor$, $s_*=\lfloor(A_0/2)\ln(n+1)\rfloor$ and $v_*=D_0s_*$. From $\lceil\sqrt{n+1}\rceil$ through $n$, form disjoint consecutive blocks of $g(s_*)=n^{o(1)}$ dates, omitting a final incomplete block. Every date is in range. Before sampling the unit, select one good date per block. The expected number of selected dates with $X_j>v_*$ is $O(n^{1-b_0}/g(s_*))$. Any run of $h$ consecutive dates above $v_*$ anywhere through $n$ contains at least $h/(2g(s_*))$ such selected dates for large $n$. Indeed the omitted initial stretch has length $o(h)$ and partial blocks cost at most two further block lengths. Thus the probability of any such long run is $O(n^{1-b_0}/h)$.

For large $n$,
$$
                v_*+4+kJ(h,H(h))\le H(n),
$$
since $k\delta^d<1$. If the maximum exceeds $H(n)$ during a shorter run, the run began at some $i$ with $X_{i-1}\le v_*<X_i\le v_*+4$. From there it required a rise of more than $kJ(h,H(h))$ in at most $h$ steps. Sum over the at most $n$ possible beginnings. The condition on $X_{i-1},X_i$ is known at $i$, so the repeated-rise bound applies without conditioning on the subsequent duration. The induction step costs at most
$$
                 O(n^{1-b_0}/h)+n h^{-kb}=o(n^{-b}).
$$
The onset is independent of $C\ge1$. Increase $C$ to handle all earlier dates by $X_j\le4j$.

**Filling the gaps.** For $z\ge J(n,H(n))$, use $\lfloor z/J(n,H(n))\rfloor$ repeated rises from zero. For large $n$ the bound is at most
$$
       \exp\left(-\frac{b z\ln n}{2J(n,H(n))}\right)
                    \ll \exp(-w_0 z^{1/d})
$$
for some $w_0>0$, since $J(n,H(n))\asymp\ln^d(en)$. The finitely many smaller depths have bounded costs.

Now take $z<J(n,H(n))$ large and put $s=\lfloor\min(z/(3D_0),(A_0/2)\ln(n+1))\rfloor$. Then $s\gg z^{1/d}$ and $g(s)=n^{o(1)}$, so the last $g(s)$ dates through $n$ are admissible. Select one good date $i$ there. Its chance of $X_i>z/3$ is $O(e^{-cs})$. If $j=n-i>0$, the joining cost $4+\beta\ln(j+1)$ and the threshold $J(j,H(j))$ are both $o(z)$ since $\ln(g(s)+1)=O(\ln^2(s+1))$. Apply the large-height estimate to $X'_j$ at $z/3$. For $j=0$ we need no join. This proves the stretched exponential upper bound at every depth. The comparison in §11 loses only a fixed power of the probability under Hölder, a constant rescaling of the excess and exponentially small errors. Combine with (IV.24) to obtain the asserted row estimate.

**The reverse inequalities.** Take $A=\sum_{i<h}p_i$, $B=M_r t_h$ as in §9. The absolute mean deviation of the row score from $B_l$ is uniformly bounded, giving the divergence estimate. For decision and entropy, (IV.29) gives
$$
        \mathbb E_{Q_i}\sqrt{A/p_i}\le
        \sum_{j<h}\sqrt{b_{n-j}/b_{n-i}}\int\sqrt{Q_i Q_j}\,dm\ll1.
$$
Hence $Y=\log_2(B/A)=L-R_{i,l}-\log_2(A/p_i)+O(1)$ differs from $L-B_l$ by a variable with a uniform stretched exponential tail. Divide the two integrands by $A$, average under the rows with weights $b_{r+l}$ and retain just $l\le\min(h,m_L)$. For entropy use $\phi(A,B)/A\ge Y$. For decision use $\min(1,2^Y)\ge1-1_{\{Y<0\}}$. The exceptional probabilities sum to $O(1)$ because $L-B_l\ge\alpha(m_L-l)$ there. The weight replacement and the fixed-$r$ entropy limit are as in §9.

For information, if $h\le n/2$, (IV.23) bounds each early divergence by $\min(B_l,N)+O(1)$ since $M_n/M_r$ is bounded. The late contribution before normalisation is $O(h)$ as in §8. For $h>n/2$ use $Q_i/P\le M_n/b_{n-i}$ on early rows, costing $N+O(1)$ per row. Replacing $N$ by $\min(B_l,N)$ then costs $O(N^2)=O(h)$ in total. In both cases $\sum_j j|b_j-D|<\infty$ controls the weight replacement on the clipped sum since $B_l=O(l)$, and $n/M_n=1/D+O(1/n)$ gives the stated error.

This argument establishes the conditional correction terms. It leaves open whether the exponent $\eta$ can be taken equal to one under the hypothesis here.
