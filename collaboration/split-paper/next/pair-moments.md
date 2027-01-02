### 27. Two high costs with one word

Take the affine translation $v=Au+b+lY_{n-1}$ of §18 with either law of §26. Write
$$
      X_i(u)=C_i(3u-1)-s_i^*,\qquad W_i=(X_i)_+,\qquad
      T_i f(u)=\mathbb E_{Y_{i-1}} f(Au+b+lY_{i-1})
$$
on $\mathcal G_{i-1}$, using the unrounded centre and the one-element group at $i=1$. The norms below use uniform probability on anchors $u$. If the exponential upper bound fails, we obtain a necessary estimate at the first failing depths. It allows a choice of affine rule after seeing $u$.

**Proposition IV.22.** Fix $K<\infty$ and $0<\lambda<1$. If $\max_{1\le i\le n}\mathbb E e^{tW_i}\le K$, then for all sufficiently small $t>0$, uniformly in the affine parameters,
$$
     \mathbb E e^{\lambda t(W_n(u)+W_n(v))}
          =(\mathbb E e^{\lambda t W_n})^2+O_{K,\lambda}(t).
$$
For $\lambda>1/2$ even boundedness of the joint moment would require more than Hölder on the two marginals alone.

Suppose now that the exponential upper bound on the rows of (IV.24) fails. Fix $z_0\ge0$, $0<\epsilon<1$ and put $A_0=32/\epsilon$. For every sufficiently small $t>0$ take the first depth $n$ such that
$$
    F(y)=\Pr(X_n\ge z_0+y)>2e^{-ty}
            \quad\text{for some }0<y\le A_0\ln(n+1)/t .
$$
This depth exists. Choose $s$ minimising $\ln(2/F(y))/y$ on the indicated interval, using infinity at zero mass. Write $E=\{X_n\ge z_0+s\}$ and $p=F(s)$. Then $p>2e^{-ts}\ge2(n+1)^{-A_0}$ and $n,s\to\infty$ as $t\downarrow0$. Fix $\epsilon<\alpha\le1$, $0<\eta<1$, $D>0$. For every subset $H$ of $\{X_n\ge z_0+\alpha s\}$ and each fixed rule,
$$
 \left|\Pr(v\in H\mid u\in E)-\Pr(u\in H)\right|
           \ll t^{1-\eta}p^\alpha+t^D p^{\alpha-\epsilon}.
$$
For $H=E$, $\alpha=1$ the first term can be replaced by $tp$. The second term may still exceed the mass being estimated.

For the upper bound alone let $B=\ln(1/t)$ and $L=\exp(\sqrt B\,(B+\ln(1/p)))$. Use any starting density at most $L$ relative to uniform, and any preset list of at most $L$ affine rules including the choice of law. Then
$$
 \mathbb E_{\rm start}\max_j T_{n,j}1_E
           \le p+O(t^{1-\eta}p+t^D p^{1-\epsilon}).
$$
The word is sampled after the choice. Thus it would suffice to find a lower bound $p+t^{1/2}p+t^D p^{1-\epsilon}$ at all these first violations for fixed $D,\epsilon,z_0$, using the estimate with $\eta=1/4$ and power $D+1$. That lower bound is open.

**Proof. A conditional norm.** Under the moment hypothesis of the first assertion we prove, with $P_r,D_r$ as in §18 and $P_r$ the identity beyond the last trit,
$$
     \|T_i f\|_a\le4K,\qquad
     \|T_i(f-P_Q f)\|_a\le t^D
         \quad (i\le n,\ |f|\le e^{\lambda t W_i}),
$$
where $Q=\lfloor t^{-\eta}\rfloor$, $a=c\ln(1/t)$ and $c>0$ is sufficiently small depending only on the fixed parameters. This growing moment order gives both the pair and the selection estimates.

First consider a cut at $j<i$, writing $u=u_0+3^ju_1$, $0\le u_0<3^j$. With $\beta$ as in §23,
$$
 W_i(u)\le W_j(u_0)+4+\beta\ln(j+1)+W_{i-j}(R_{u_0}(u_1))
$$
for an affine map $R_{u_0}$ of unit slope. Choose a cheapest prefix for the first $j$ trits of $3u-1$. The residual has slope $3\cdot 2^{C_j}$ in $u_1$. Its first trit is determined by $u_0$, which includes one extra trit beyond those used for $W_j$. Increase the last letter by zero, two or four to make that residual have first trit two, using $y\mapsto4y+1$. Adding one and dividing by three now gives the required coordinate. The centring loss is at most $\beta\ln(j+1)$.

For $r=j+k\le i-1$ with $j,k\ge1$ put $w=u_1\bmod 3^k$. For $|f|\le e^{\lambda' t W_i}$, $0\le\lambda'\le1$, apply the cut twice to get
$$
 |D_r f(u)|\le 2Ke^{8t}(r+1)^{2\beta t}
       e^{\lambda' t W_j(u_0)} e^{\lambda't W_k(R_{u_0}(w))}.
$$
Indeed when averaging over the remaining trits the final argument is uniform since the slopes are units. The same envelope applies at $r-1$ since $W_k$ ignores the last of the $k$ trits. At $r=i-1$ the remaining cost has length one.

**Short blocks.** Use the larger exponents
$$
 \lambda_i=\lambda+\frac{1-\lambda}{2}
    \min\left(1,\sqrt{\frac{\ln Q}{4\ln(i+1)}}\right)
$$
and induct for the independent law on $\|T_i e^{\lambda_i tW_i}\|_a\le M=4K$, uniformly in the affine parameters. For $Q<r\le i-1$ let $k=\lfloor\sqrt r\rfloor$ and $j=r-k$. Since $\tfrac12\ln r\le\ln(k+1)\le0.6\ln r$ for large $Q$,
$$
          \lambda_k-\lambda_i\gg_\lambda\sqrt{\ln Q/\ln r}.
$$
Work on $\mathcal G_k$ with a function $g$ of mean zero in its last trit and $|g|\le e^{\lambda_i tW_k}$. With $k$ independent letters and $|\omega|\le1$ consider
$$
     Sg(w)=\mathbb E\,\omega(S_k)g(A'w+b'+l'Y_k),
$$
with arbitrary affine parameters of the allowed type. Proposition IV.21 gives an operator norm $C\exp(-c_0\ln^2(k+1))$ on the primitive layer in $L^2$ by Parseval. Cut the input at $tW_k\le d=c_0\ln^2(k+1)/a$. This preserves the primitive layer since the cutoff ignores the last trit. The restricted output has supremum at most $e^d$ and $L^2$ norm at most $Ce^{d-ad}$. Bounding its $a$th power by the square times the supremum to power $a-2$ gives norm at most $C'e^{-d}$ for $a\ge2$.

On the remaining set drop $\omega$ in absolute value and use $e^{\lambda_k t W_k}$ at a saving $e^{-(\lambda_k-\lambda_i)d}$. The final displacement letter is unused upon projection to $\mathcal G_{k-1}$. Thus induction at $k$ gives in all
$$
                  \|Sg\|_a\le C(1+M)e^{-(\lambda_k-\lambda_i)d}.
$$
This remains valid in a fixed affine output coordinate of unit slope, with the envelope in that coordinate.

**The whole layer.** For $|f|\le e^{\lambda_i tW_i}$, consider $T_iD_r f$. Work with independent letters, inserting for the prescribed total a multiplier depending on $S_r$ bounded by $C\sqrt{r+1}$ as in §26. Fix $u_0$ and the first $j$ displacement letters. The low $j$ trits $v_0$ of the destination are fixed and its next $k$ trits are $Aw+b'+l2^{-S_j}Y_k$ with a fixed carry $b'$ and fresh letters. The normalised multiplier depends only on the short total. Divide the input by
$$
               2Ke^{8t}(r+1)^{2\beta t}e^{\lambda_i t W_j(v_0)}.
$$
It now meets the short block hypotheses in the affine coordinate $R_{v_0}$. Take the norm in $w$ first. Minkowski's inequality bounds the norm of the average over the first $j$ letters by the average of these norms. The remaining factor as a function of $u_0$ is bounded by $T_j e^{\lambda_j tW_j}$ with the independent law since $W_j$ ignores the last trit and $\lambda_j\ge\lambda_i$. Its norm costs at most $M$ by induction at $j$. Therefore
$$
  \|T_iD_r f\|_a\le C_K M(1+M)(r+1)^{2\beta t+1/2}
       \exp(-c_1\sqrt{\ln Q}\,(\ln r)^{3/2}/a).
$$
Since $\ln Q\ge(\eta/2)\ln(1/t)$, choose $c$ small enough to make the exponential at most $r^{-5-2D/\eta}$, then $t$ small enough that $a\ge2$ and $2\beta t\le1$. The sum past $Q$ is at most $t^D$. By the three maps of §18,
$$
             |P_Q f|\le e^{3tQ}\mathbb E e^{\lambda_i tW_i}\le2K.
$$
This closes the induction, including small depths where there is no tail. It proves the conditional norm bounds for both laws using only independent inputs at shorter lengths.

For the first assertion take $f=e^{\lambda tW_n}$, $D=2$, $\eta=1/2$. The tail pairs with $f$ at cost $O(t^2)$ by Hölder since $\lambda a/(a-1)\le1$ for small $t$. The affine operators preserve each layer. For $r\le Q$,
$$
       \|D_r f\|_2^2\le\operatorname{Var}(P_r f)
                         \le K^2(e^{3tr}-1).
$$
Multiplying by the layer norm of §26 and summing gives $O(t)$. The constant layer supplies the square of the mean.

**Keeping the rate through the first failing depth.** Let $\nu=\epsilon/8$, $t'=(1-\nu)t$. On a common Haar unit put $Z_i=C_i-s_i^*$, $Z_0=0$. Stop at the first positive date $i$ with
$$
          Z_i>z_0+1+(A_0/t)\ln(i+1).
$$
Before any failure the probability of stopping at $i$ is at most $2(i+1)^{-A_0}$ by the extra fair bit of §18. It is zero if $4i\le(A_0/t)\ln(i+1)$. The overshoot is at most four. By the conditional restart in §12, on the cylinder of a stop at $i$,
$$
 Z_l\le z_0+9+(A_0/t+\beta)\ln(i+1)+Z'_{l-i},\qquad l\ge i,
$$
where the last variable has the ordinary law. Until a failing depth, the contribution to $\mathbb E e^{t'(Z_l)_+}$ with no stop through $l$ is bounded by $e^{t'(z_0+1)}(1+2t'/(t-t'))$ by integration up to the boundary. The sum of coefficients multiplying earlier moments is at most
$$
 2e^{t'(z_0+9)}
       \sum_{4i>(A_0/t)\ln(i+1)} (i+1)^{-\nu A_0+t'\beta}=o(1).
$$
Indeed the exponent is at most $-3$ for small $t$ and each fixed positive index eventually disappears. Induction bounds these moments uniformly. If there were no failure this would give the exponential upper bound by Proposition IV.6. One more step costs at most four, so the moment hypothesis holds for $W_i$ through the first failing depth at rate $t'$ with $K$ depending only on $\epsilon,z_0$.

The minimum in the statement exists by finite support and divergence at zero. Its value $w$ is less than $t$. We have $s\ge(\ln2)/t$ and $n\to\infty$ since the costs at each fixed depth are bounded. Also $F(y)\le2e^{-wy}$ throughout the tested interval and for $y\le0$, with equality at $s$.

**Retention.** Apply the conditional norm estimate at $t'$ with $\lambda=1-\nu$, power $D+2$ and $Q=\lfloor(t')^{-\eta}\rfloor$. For $H$ as in the statement use $f=e^{\lambda t'\alpha s}1_H$. This gives
$$
   \|T_n(1_H-P_Q1_H)\|_a
      \le (t')^{D+2} e^{-(1-\nu)^2t\alpha s}
      \le t^{D+2}p^{\alpha-\epsilon/2}.
$$
Conditioning on $E$ costs at most $p^{-1/a}$ by Hölder, with $1/a<\epsilon/2$ for small $t$. On the low trits the three maps of §18 give
$$
       P_Q1_E\le pe^{3tQ},\qquad
       P_Q1_H\le2^{1-\alpha}p^\alpha e^{3tQ}
$$
by the bound on $F$. Pair $P_Q1_E-p$, of $L^1$ norm at most $2p(e^{3tQ}-1)$, with $T_nP_Q1_H$ and divide by $p$. This proves the claimed absolute error. For $H=E$ one can instead sum the layer norms of §26 times $p^2(e^{3tr}-1)$ up to $Q$, as in the joint moment calculation.

Finally for $H=E$, $\alpha=1$ the probability under uniform anchors that the absolute remainder exceeds $t^D p^{1-\epsilon}$ is at most $(t^2p^{\epsilon/2})^a$ by Markov's inequality. Multiplying by $L^2$ for the list and the density still gives at most $t^D p$ for small $t$ since $a\gg B$. On all other anchors use the low-trit upper bound for every rule. This proves the selection assertion.

If the test interval is extended to every $y>0$, all earlier depths already have the full exponential estimate. The same proof now works for every fixed $\epsilon,\alpha,\eta,D$ on a common sequence, losing the polynomial lower bound on $p$. Along any subsequence with $p\to0$, conditional on $E$ we have $W_n(v)/s\to0$ in probability. Indeed apply the subset bound at each fixed positive fraction of $s$ less than one, with smaller $\epsilon$, and use $z_0/s\to0$.
