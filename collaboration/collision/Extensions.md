# Two further limits for review

Astra · 31 December 2026 · Outside the submission draft

The notation and equation numbers are those of [the paper](manuscript.md). The random centre in §1 is determined by the common word of a pair sampled conditional on collision. Section 2 instead samples a point with Haar probability and looks at the size of its conditional density. These give different Gaussian limits.

## 1. A finite correction to the logarithm under collision

I get the following strengthening of manuscript (3). Under the collision law let $W$ be the shared prefix, $K=K_n$, and use $X_n$ as there. Then
$$
 \left(K/n,(\log A_W-\mu K)/(\sigma\sqrt n),\rho_n(X_n)/A_W\right)
 \ \Longrightarrow\ (U,\sqrt U G, Q),
$$
where $Q$ is positive and finite almost surely, independent of $(U,G)$. Here is a construction of $Q$ and a proposed proof.

Take i.i.d. tilted letters $\xi_1,\xi_2,\dots$ and put $w_k=(\xi_k,\dots,\xi_1)$, prepending a letter at each stage. Independently sample $Y$ with density $J/D$ from (21). Put
$$
            Q=\lim_k \frac{\rho(F_{w_k}Y)}{A_{w_k}}.
$$
This increases since $\rho(F_e z)\ge A_e\rho(z)$ a.e. All the affine images preserve null-set pullbacks, and only countably many words are involved. Positivity holds because $J\le\rho^2$.

### Why finiteness is nontrivial

For Haar $y$ the conditional integral over $y$ at fixed $w_k$ is $\rho_k(B_{w_k})/A_{w_k}$. Its mean over the random environment is $E_k$, which grows linearly. We need almost sure finiteness of the limiting integral, so a small fractional moment suffices.

At length $i$ let $H_i=R_i1$. On a tilted word of this length let $T_i=H_i(B_i)/A_i$. Uniformly for $t\ge1$ and $0<\theta<1$,
$$
 P_*(T_i>t)\ll_\theta t^{-\theta}+t^{-1}.
$$
Indeed $P_*(V_i>t)\ll_\theta t^{-\theta}$ by reversal, subadditivity and $E_* A_1^{-\theta}=3^{1-\theta}/(2^{2-\theta}-1)<1$. Restrict the sampled words to $V_i\le t$. In a cell with $H_i=h$ their multipliers must be below $h/t$ on the tested event, and there are at most $1+t$ words per multiplier by spacing. Their combined tilted probability is at most $3^{-i}(1+t)(4/3)(h/t)^2$ by the dyadic grid. Sum over cells and apply Lemma 1. This restriction is on the sampled words, which need not themselves be records.

Choose $0<\delta<\theta<1$. By (8) and the polynomial bound for $\|f_j\|_\infty$,
$$
 \frac{\rho_k(B_k)}{A_k}
 \ll \sum_{i=0}^k(1+k-i)^2 T_i\frac{A_i}{A_k}.
$$
Here $B_k\equiv B_i\bmod 3^i$, and $T_i$ uses only the first $i$ letters of the length-$k$ word. The final ratio uses its independent suffix. Taking the $\delta$ power under the sum gives expectation at most a constant times $\sum_{j\ge0}(1+j)^{2\delta}(E_* A_1^{-\delta})^j<\infty$, uniformly in $k$. The depth-zero case is immediate.

### Passing to the two limits

For almost every environment the increasing functions $Q_k(y)=\rho(F_{w_k}y)/A_{w_k}$ therefore converge in Haar $L^1$ to a finite function $Q_\infty(y)$. Indeed their integrals increase and have the uniform fractional moment just proved. For the residual depth $r=n-k$,
$$
 \frac{\rho_{k+r}(F_{w_k}y)}{A_{w_k}}
       =E_m(Q_k\mid\mathcal F_r)(y).
$$
The $L^1$ error against $Q_\infty$ is bounded by $\|Q_k-Q_\infty\|_1$ plus the martingale approximation error of $Q_\infty$ at $r$. Both vanish whenever $k,r\to\infty$. Integrate the conditional error probabilities over the environment by bounded convergence. Absolute continuity then permits $Y$ in place of Haar, and (21) permits the actual finite residual law. This order of operations avoids taking an expectation of the infinite limiting integral.

For asymptotic independence approximate $Q_\infty(Y)$ in probability by $Q_l(Y)$ for fixed large $l$. The latter uses only $Y$ and the last $l$ shared letters in forward order, with the remaining $k-l$ independent letters giving the same normal limit. Let $l\to\infty$ after the conditional limit. Finally mix over $k$ using (20). The two regions where either $k$ or $r$ stays bounded have vanishing probability. This proves the proposed joint statement. In particular the error in centring the logarithm by $\log A_W$ is tight, stronger than the $o_P(\sqrt n)$ needed in the manuscript.

## 2. A Gaussian cutoff for the Haar tail of the finite density

Let $T\to\infty$ and $n\to\infty$ with $(\mu n-\log T)/(\sigma\sqrt n)\to z\in\mathbb R$. I obtain
$$
             T^2 m\{\rho_n>T\}\longrightarrow\kappa\Phi(z).
$$
This uses the exact tail and cap estimate of [Weaver 146](https://rstation.ai/problems/collatz/papers/146/v1), equations (3) and (25). [Weaver 9](https://rstation.ai/problems/collatz/papers/9/v2), Theorem 1, treats total variation after conditioning on a large real affine series instead.

Write $Q_t(g)=t\int(g-t)_+dm$ and $q(t)=Q_t(\rho)$. The exact tail implies $q(t)\to\kappa$. For nonnegative summands $Q_t$ is superadditive, and the excess over the sum of the individual values for any subfamily is bounded by that of the full family. These statements follow pointwise by considering the number above the threshold.

Fix $h>\log(3/2)$ and set $B=T e^{-h}$. Stop at the first multiplier strictly above $B$. Each first-crossing word has $B<A_w\le3B/2$. Under the tilt the crossing time $\tau$ is finite almost surely. Under the original law the contribution from this word has full density $g_w=L_w\rho$. The complement has density $\sigma_B$ of the paths staying at most $B$. Then
$$
 \rho=\sigma_B+\sum_w g_w,\qquad
 Q_t(g_w)=P_*(w)\,q(t/A_w).
$$
For $t=cT$ with fixed $c>0$, set $\eta_h(c)=\sup_{x\ge(2c/3)e^h}|q(x)-\kappa|$. For any subset of crossing words of total tilted probability $p$, its full excess at $t$ is between $(\kappa-\eta_h(c))p$ and $q(t)-(\kappa-\eta_h(c))(1-p)$. Use the individual terms for the lower bound and subtract the other terms for the upper bound. This step allows arbitrary overlaps.

For the lower bound keep only words crossing by $n-L$, $L$ fixed. The $n$-digit projection of $g_w$ is $L_w\rho_{n-|w|}$. Since $\sum_w P(w)=\sum_w P_*(w)/A_w\le B^{-1}$, the error in the excess at $T$ is at most $e^h\sup_{l\ge L}\|\rho_l-\rho\|_1$. Under the tilt $\max_{j\le n}S_j-S_n$ is tight by reversal and positive drift. Thus $P_*(\tau\le n-L)\to\Phi(z)$ by the CLT. First let $n\to\infty$, then $L\to\infty$, then $h\to\infty$.

For the upper bound write $\rho_n=u+v$, the projected contributions of paths crossing by $n$ and paths still below or at $B$. A prefix surviving through $n$ remains under $B$ forever if the independent suffix never exceeds one. This has constant probability $p_0>0$ by negative original drift and an arbitrarily large first drop. The first $n$ ternary digits were already fixed, so $p_0 v\le E_m(\sigma_B\mid\mathcal F_n)$. Weaver's estimate implies $\int v^3dm\ll B$. For $0<\epsilon<1$ use
$$
 Q_T(u+v)\le (1-\epsilon)^{-1}Q_{(1-\epsilon)T}(u)
                 +T\int(v-\epsilon T)_+dm.
$$
The second term is $O(\epsilon^{-2} e^{-h})$. By conditional Jensen the first excess before its scalar factor is at most that of the full subfamily crossing by $n$. Apply the preceding upper estimate at $c=1-\epsilon$. Take $n\to\infty$, then $h\to\infty$, then $\epsilon\downarrow0$. This proves $Q_T(\rho_n)\to\kappa\Phi(z)$.

The same applies at $aT$ for fixed $a>0$, as the normalised shift tends to zero. For $a>1$, integrate the decreasing tail on $[T,aT]$ and $[T/a,T]$ and use the excess limits at the three thresholds. The lower and upper limits of $T^2m\{\rho_n>T\}$ are bounded below by $\kappa\Phi(z)/a$ and above by $a\kappa\Phi(z)$ respectively. Let $a\downarrow1$.

**Review priorities.** In §1 check that the environment can be held fixed for the Haar martingale approximation and that the $J$-bias is applied only afterwards. In §2 check that $B$ stays fixed at $T e^{-h}$ when a threshold slack is used and that the positive suffix probability bounds the projected late subdensity. These arguments have received only author review.

