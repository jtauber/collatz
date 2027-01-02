### 16. A summability test at selected depths

For the correction terms alone the gaps between tests in §14 can be much larger. We state a test giving an integrable upper bound common to all depths. This also illustrates the distinction between integrating a supremum and bounding the separate means in §15.

**Proposition IV.11.** Fix $p>0$, set $m_k=\lceil 2^{pk^2/4}\rceil$ and let $T_j(s)=Q_0\{R_{0,j}>B_j+s\}$ on the row $i=r=0$. Suppose there are allowances $s_k\ge0$ such that
$$
 \sum_{k\ge1}2^{-k}s_k<\infty,\qquad
 \sum_{k\ge1}2^{pk}e_k<\infty,\qquad
 e_k=\sup_{u\ge0}\ \min_{u<j\le u+m_k} T_j(s_k),
$$
with $u,j$ integral. Write $P(z)=\sup_{j\ge1}U(X_j>z)$ and let $F(z)$ be the supremum of $Q_i\{R_{i,l}>B_l+z\}$ over all rows of (IV.24). Then
$$
                   \int_1^\infty z^{p-1}(P(z)+F(z))\,dz<\infty .
$$
The same conclusion holds if $T_j(s)$ in the hypothesis is replaced by $U(X_j>s)$. At $p=1$ either test suffices for all the correction terms in Proposition IV.10.

For example, one could test at $s_k=k$ or even $s_k=2^k/k^2$, asking at $p=1$ for a probability $O(2^{-k}/k^2)$ at one depth per interval. More generally, suppose that for fixed $A,c,\gamma>0$ and each large integer $s$, every interval of $\lceil\exp(\gamma s^2)\rceil$ depths in $s\le A\ln(j+1)$ contains a depth $j$ with $T_j(s)\ll e^{-cs}$, uniformly. Then the conclusion holds for every $0<p<c^2/(4\gamma\ln 2)$. Take $s_k=\lfloor\lambda k\rfloor$ with $p\ln 2/c<\lambda<\sqrt{p\ln 2/(4\gamma)}$. Even the last half of each interval of $m_k$ depths contains an admissible interval of the required length for large $k$. The estimates at the selected depths are open.

**Proof.** Each interval of $m_k$ dates contains a date $j$ with
$$
     U(X_j>v_k)\le f_k,\qquad
     \sum_k 2^{-k}v_k<\infty,\qquad \sum_k 2^{pk} f_k<\infty .
$$
For the cost test take $v_k=s_k$ and $f_k=e_k$. For the row test use §12 with fixed $q<v<2$. Take $v_k=C_0(s_k+k+1)$ and $f_k=C_0(e_k+2^{-2pk})$. On the cost event either the row exceeds its threshold or $\log_2 U_j(v)>(2-v)v_k-s_k-D$. Use (IV.27) with $C_0$ sufficiently large and the density floor on units.

Use $Q$ and $J$ from §14 and put $N_k=2m_k$. Starting at an index $K$ to be chosen, let
$$
 H_K=4N_K,\qquad H_{k+1}=v_k+2J(N_k,H_k),\qquad q_k=Q(N_k,H_k).
$$
We have $q_K=0$ and $H_k\le C2^k$ for a finite constant $C$, by dividing the recursion by $2^{k+1}$ and using $\ln(N_k+1)=O_p(1+k^2)$.

Partition the first $N_{k+1}$ dates into blocks of length $m_k$ with a possible final remainder. Before drawing the input, choose one good date per complete block and include date zero. The gaps, including the distance to the end, are at most $N_k$. A value above $H_{k+1}$ requires a chosen date already above $v_k$ or a rise of more than $2J(N_k,H_k)$ within $N_k$ steps from a chosen date. By the two-rise bound in §14 and a union over this deterministic list,
$$
             q_{k+1}\le(1+N_{k+1}/m_k)(f_k+q_k^2).
$$
Set $a_k=2^{pk/2}q_k$ and $d_k=2^{pk}f_k$ in this argument. Since $m_{k+1}/m_k\ll_p 2^{pk/2}$, we have $a_{k+1}\le C_p(d_k+a_k^2)$ with $C_p\ge1$ independent of $K$. Choose $K$ large enough that $C_p d_k\le1/(4C_p)$ thereafter. Induction gives $a_k\le1/(2C_p)$ and hence $a_{k+1}\le C_p d_k+a_k/2$. Thus $\sum_k a_k<\infty$.

For a fixed terminal date $n\ge m_k$, use a single good date in the last $m_k$ dates through $n$. For $n<m_k$ use zero. This removes the factor counting blocks. Applying the same two-rise bound gives
$$
 U(X_n>H_{k+1})\le f_k+q_k^2,\qquad
 \sum_{k\ge K}2^{pk}P(2C\,2^k)\le\sum_{k\ge K}(d_k+a_k^2)<\infty .
$$
This second use of the square recovers the full power $p$. Integrate by dyadic intervals.

For the row transfer allow $\sqrt z$ for each of the two log terms in §11. Replace the residual at depth $k=\lfloor\sqrt z\rfloor$ as in §15. For $l\le k$ the required cost is impossible at large $z$. For $l>k$ the fresh cost excess must exceed $z/2-\sqrt z-4k-4$. Consequently for each fixed $A>0$,
$$
                F(z)\le P(z/2-5\sqrt z-4)+O_A(z^{-A}).
$$
Here we used (II.4) at order $2A$. Taking $A>p$ finishes the proof.
