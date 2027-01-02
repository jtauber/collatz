### 24. One height for a block of depths

At scale $m$, §23 controls the expected number of observations in a block. We can bound that number without estimating every depth individually. Write $T_j(z)=Q_0\{R_{0,j}>B_j+z\}$ on the single row with $i=r=0$.

**Proposition IV.19.** The exponential upper bound on all rows of (IV.24) is equivalent to the following two tests for some $D,\epsilon>0$ and $0<\xi<1/2$. For every dyadic integer $m\ge2$ require
$$
 \sum_{j=m}^{2m-1}T_j(D\ln m)\ll m^{1/2-\xi},
 \qquad
 \sup_{u\ge m}\ \min_{u\le j<u+m}T_j(D\ln m)\ll m^{-\epsilon},
$$
where $u$ ranges over integers. Thus a sum over the first block and a single good date in each translate suffice. Neither test is known to hold.

**Proof.** Necessity follows by choosing $D$ large. For sufficiency, use $X_j=C_j-s_j^*$ on a Haar unit as in §23. At every tested depth,
$$
             U(X_j>F\ln m)\ll T_j(D\ln m)+m^{-2}
$$
for a fixed large $F$. Indeed choose $q<v<2$ in §12. On the event on the left, if $R_{0,j}-B_j\le D\ln m$, then $\log_2 U_j(v)>((2-v)F-D)\ln m-O(1)$. Choose $F$ so that (IV.27) gives the second term. The row density is bounded below on units, giving the first term.

Sum the first test over powers of two, bounding lag one separately. Since $\ln(l+1)\ge\ln m$ for $m\le l<2m$,
$$
        \sum_{l=1}^h U(X_l>F\ln(l+1))\ll(h+1)^{1/2-\xi}.
$$
With $D'=F+\beta+4/\ln2$, the conditional comparison in §23 now gives, on the finite part of any stopping date $\tau$,
$$
 \sum_{l=1}^h \Pr\{X_{\tau+l}-X_\tau>D'\ln(l+1)\mid\mathcal F_\tau\}
                        \ll(h+1)^{1/2-\xi}.
$$
Use $D'$ for the increment threshold in the selection argument there. With $h=(\Delta+1)M^\Delta$ the last display bounds the conditional expected number of choices by $O(M^{(1/2-\xi/2)\Delta})$, uniformly in $M\ge2$. This supplies exactly the estimate used in counting lists, with $B'=1/2+\xi/2$. Hence
$$
      U(\max_{j\le n}X_j>z)\ll e^{-c z}
                        \qquad(z\ge K_0\ln(n+1))
$$
for some $K_0,c>0$.

Finally take $z$ large and $m$ the largest power of two at most $e^{\eta z}$. Choose $\eta>0$ small enough that both $K_0\ln(2m+1)$ and $F\ln m+4+\beta\ln(m+1)$ are at most $z/2$. For $n<2m$ use the maximum estimate. Otherwise use the second test at $u=n-m$. It supplies a deterministic date $j\in[n-m,n-1]$ with $U(X_j>F\ln m)\ll m^{-\min(\epsilon,2)}$. At this date restart to obtain
$$
                 X_n\le X_j+4+\beta\ln(m+1)+X'_{n-j}.
$$
The exceptional probability at $j$ and the chance that $X'_{n-j}>z/2$ are both exponentially small in $z$, the latter by the maximum estimate. This proves the uniform exponential upper bound on the costs. Proposition IV.6 transfers it to every row.
