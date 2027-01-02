### 15. Charging the decision error to one terminal mean

The decision estimate in §14 sums probabilities over many depths. Uniformly bounded means at the separate depths would give only a harmonic bound by Markov's inequality. We show that one can sum first, at a cost controlled by the mean at a single depth.

Write $\mu_j=\mathbb E_U(X_j)_+$ with $X_j=C_j-s_j^*$ as in §11 and $\mu_0=0$.

**Proposition IV.10.** For $n=h+r\ge h\ge1$ we have
$$
 \left|\frac{M_n\mathcal E_{h,r}}{D}-\min(h,m_L)\right|
                  \ll 1+\mu_{m_L}.
$$
If $\sup_j\mu_j<\infty$, all four inequalities in (IV.25) become equalities up to the displayed errors, as does the entropy estimate in (IV.26). The uniform bound on the means remains open.

The key comparison is unconditional. Fix any $b>0$. For every integer $M\ge1$,
$$
  1+\sum_{s=1}^{M-1} U(X_{M-s}\ge bs)\asymp_b 1+\mu_M .
$$
For each $s$, choose any row of (IV.24) with $l=M-s$, allowing its own shared date $i_s$ and hidden length. Then
$$
   \sum_{s=1}^{M-1}Q_{i_s}\{R_{i_s,M-s}-B_{M-s}\ge bs\}
                    \ll_b 1+\mu_M .
$$
After adding one to the left, the reverse inequality up to a constant holds for the choice $i_s=r_s=0$ at every $s$.

**Proof.** Couple all costs on one Haar unit. We first show that for constants $\delta_b,c_b>0$,
$$
 U\{X_j\ge bs,\ X_{j+s}\le\delta_b s\}\ll_b 2^{-c_b s},
                           \qquad j,s\ge1 .
$$
For $v>q$ recall $d_v=va-\kappa-\log_2(2^v-1)$ and the sum $U_j(v)$ of §11. Given the first $j$ trits, each fixed compatible word leaves a Haar residual on the whole ring. Each suffix of length $s$ therefore fits with conditional probability $3^{-s}$. Summing its weight gives
$$
 \mathbb E_U[U_{j+s}(v)\mid\mathcal F_j]
       =2^{s d_v}\left(\frac{j+s+1}{j+1}\right)^{3v/(2q)}U_j(v),
$$
where $\mathcal F_j$ is the information in those trits. Here $j\ge1$, so the first trit already determines membership in the units.

Since $d_q=0$ and the derivative at $q$ vanishes, take $\eta>0$ so small that $v=q+2\eta<2$ and $d_v\le b\eta/4$. On $X_j\ge bs$ every term in the sum gives the comparison
$$
                      U_j(v)\le 2^{-\eta bs}U_j(q+\eta).
$$
By (IV.27) we may discard $\log_2 U_j(q+\eta)>b\eta s/4$ at exponentially small cost in $s$. On the remaining event the conditional expectation above is at most $(s+1)^{3v/(2q)}2^{-b\eta s/2}$. But on $X_{j+s}\le\delta_b s$ a cheapest word alone gives $U_{j+s}(v)\ge 2^{-v\delta_b s}$. Take $\delta_b=b\eta/(4v)$ and apply conditional Markov. This proves the claimed bound.

Now set $j=M-s$. Summing the exceptions costs $O_b(1)$ and the remaining sum is at most $\mu_M/\delta_b$. Conversely $X_M-X_{M-s}\le4s$, so $X_M\ge(b+4)s$ suffices for the earlier event. Since $X_M\le4M$, the integer sum counts at least $(X_M)_+/(b+4)-1$ such dates.

**The same terminal depth for every row.** Put $l=M-s$ and $u=b/4$. By Proposition IV.6 and its proof, a row deviation of at least $bs$ requires $X_l(Y)\ge us$ apart from probability exponentially small in $s$, where $Y$ is the row residual. Take $k=\lfloor us/16\rfloor$ and ignore bounded $s$ so that $k\ge1$. For $l\le k$ this cost event is impossible. Otherwise replace the residual density $E_l(G_{r+l}/b_{r+l})$ or $E_l(G/D)$ by $\rho_k=G_k/b_k$. The $L^1$ error is $O_{b,A}(s^{-A})$ for each $A>0$ by (II.4), since $\rho_k$ is unchanged by projection at $l$ and the normalized densities before projection are within $O_A(k^{-A})$ of $G/D$.

In each depth-$k$ cell of the replacement law the continuation is Haar. Correct a cheapest prefix as in §12. By $s_l^*\ge s_{l-k}^*$,
$$
                       X_l\le4k+4+X'_{l-k}
$$
with $X'_{l-k}$ of the ordinary unit law. For large $s$ this forces $X'_{l-k}\ge us/2$ on the cost event. Apply the joint probability bound with distance $t=s+k$ and slope $b'=u/(2(1+u/16))$. Indeed $b't\le us/2$ and $(l-k)+t=M$. Thus each row contributes at most
$$
                      U(X_M>\delta_{b'}s)+O_b(s^{-2}).
$$
Summing proves the row bound. For the reverse comparison at $i=r=0$, use the lower density bound on units and the opening inequality of §12. For fixed $q<v<2$ the event $X_l\ge b''s$ forces the tested row deviation if $b''$ is sufficiently large, except where $\log_2 U_l(v)>s$. This exception is summable by (IV.27). Use the cost comparison at $b''$.

**Applying the comparison.** In the last part of §14 put $M=m_L$ and retain $l\le\min(h,M)$. For $s=M-l$ large, $L-B_l\ge\alpha s$. The probability that $\log_2(B/A)<0$ is bounded by the row probability at $b=\alpha/3$ plus $O(2^{-\alpha s/6})$ by (IV.29). Unused rows can be filled arbitrarily. Bounded $s$ costs $O(1)$, including the cases $M\le1$. This gives the missing lower decision bound with error $O(1+\mu_M)$, since the weights $b_{r+l}/D$ are bounded and their differences from one sum absolutely with a uniform bound. The upper bound is in (IV.25).

Finally suppose the means $\mu_j$ are uniformly bounded. Under Haar on any unit cell of depth $k<l$ the conditional mean of $(X_l)_+$ is at most $4k+4+\mu_{l-k}$ by the same prefix correction. For $k\ge l$ use $4l$. Start with $\rho_1$ and telescope the normalized densities. Each difference $\rho_{j+1}-\rho_j$ is constant on cells of depth **$j+1$**, so its contribution in absolute value is at most
$$
                   O(1+j)\|\rho_{j+1}-\rho_j\|_1 .
$$
These bounds sum by (II.4). Take the limit for fixed $l$ by $L^1$ convergence, since the integrand is bounded at that depth. Projection at $l$ preserves the integral. The row upper comparison in §11 and (IV.24) now give uniformly bounded mean absolute deviations. This is all the divergence, entropy and information arguments at the end of §14 require. This proves the proposition.
