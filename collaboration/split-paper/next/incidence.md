### 29. Testing the full upper bound on sparse inputs

If the restrictions in §28 respect the projections onto low trits, one can test the full exponential upper bound with a positive proportion of the trits specified. For this purpose return to $X=B_n-s_n$ and use **non-strict** tails $p_n(z)=\Pr_{\rm unif}(X\ge z)$ so that weighted maxima are attained. Let $m=n-1\ge1$.

On $\mathcal G_m$ evaluate $V=U+DY$. Allow arbitrary dependence within the pair $(U,D)$ and take $Y$ independent of the pair. Even nonunit multipliers are allowed. Write $\rho_h,\pi_h$ for the projected probability masses of the pair and of $Y$ on the first $h$ trits of each coordinate. Use sums of squared masses without normalising factors. The condition is that for fixed $K,\gamma>0$,
$$
       J_h=3^{2h}\sum_{a,d}\rho_h(a,d)^2\sum_y\pi_h(y)^2
                  \le K e^{-\gamma h}\qquad(1\le h\le m).
$$

**Proposition IV.24.** The exponential upper bound on every row in equation (IV.24) holds if and only if there are $K,\gamma,c,C>0$ such that at every $n\ge2$ and every $z\ge0$ some laws as above give
$$
                      \Pr(X(V)\ge z)\le C e^{-cz}.
$$
The laws may be changed at every test. In the forward direction the conclusion holds for all laws for given $K,\gamma$, with a possibly smaller exponent. Moreover, without assuming the upper bound, for all sufficiently small $t>0$ we have
$$
       \frac{\mathbb E e^{t X(V)}}{\mathbb E_{\rm unif}e^{tX}}
                                  =1+O_{K,\gamma}(t)
$$
uniformly in depth. This also holds with positive parts.

**Proof.** Let $g$ be the density of $V$ relative to uniform. With the projections of §28 we have $\|\Delta_h g\|_2^2\le J_h$. Indeed put $M=3^h$ and $\mathrm e(x)=\exp(2\pi\mathrm i x)$. At a primitive frequency $r$ the coefficient up to conjugation is
$$
   \sum_d\left(\sum_a\rho_h(a,d)\mathrm e(ra/M)\right)
         \left(\sum_y\pi_h(y)\mathrm e(rdy/M)\right).
$$
Apply Cauchy–Schwarz in $d$. The squared norm of the second factor is $M\sum_y\pi_h(y)^2$ by Parseval since $d\mapsto rd$ is a permutation. On summing the squared first factor over $r,d$ extend to all frequencies and use Parseval again. This proves the claim. It remains valid with right side $K e^{-\gamma h}$ for a mixture of such product laws by the triangle inequality. Only the projected law matters at each layer.

Take a level $z$ with $p=p_n(z)>0$ and $p_n(z-v)\le e^{tv}p$ for all $v\ge0$. For $f=1_{\{X\ge z\}}$, the three maps of §18 give $P_h f\le p_n(z-3h)$. Hence $\|\Delta_h f\|_2^2\le p^2(e^{3th}-1)$. Pairing with $g$ yields
$$
    \frac{|\Pr(X(V)\ge z)-p|}{p}
       \le \sqrt K\sum_{h\ge1}e^{-\gamma h/2}\sqrt{e^{3th}-1}
       \ll_{K,\gamma}\sqrt t
$$
for $3t\le\gamma/2$. This relative comparison holds however small $p$ may be.

Suppose the proposed tests hold. Choose $0<t<c$ small enough to make this bound at most $1/2$. For any $y\ge0$ with $p_n(y)>0$ take $z\le y$ maximising $e^{tz}p_n(z)$. A maximum exists by finite support and the choice of endpoints. At $z\ge0$ apply the comparison to the test chosen at $z$, obtaining $p_n(z)\le2C e^{-cz}$. If $z<0$ the product is at most one. Hence $p_n(y)\le\max(1,2C)e^{-ty}$. Conversely the density has squared norm at most $1+\sum_{h\ge1} K e^{-\gamma h}$, so Cauchy–Schwarz transfers any ordinary exponential upper tail to all the tests. Independent uniform inputs satisfy $J_h=3^{-h}$. Proposition IV.6 and the unit coupling of §18 give the stated equivalence.

For the moment assertion put $M_t=\mathbb E_{\rm unif}e^{tX}$. We have $P_h e^{tX}\le e^{3th}M_t$. In the other direction the common lower envelope of §28 and Proposition IV.15 give
$$
 M_t-P_h e^{tX}\le t\int_{\mathbb R} e^{tz}(p_n(z)-q_{3^h}(z))\,dz
                            \ll th M_t .
$$
Indeed multiply the integrated gap bound starting at $y$ by $t e^{ty}$, integrate in $y$ and interchange nonnegative integrals. Endpoints do not affect these integrals. For positive parts integrate from zero and add the gap bound at zero to supply the boundary term. In either case the normalised weight has layer supremum $O(t h e^{3th})$. Pair with $\Delta_h g$ and sum for $3t\le\gamma/4$.

**Editing trits.** Start with independent uniform $U$ and two independent images $D,Y$ of zero under fair letters one and two. Reveal specified letters of $Y$. After seeing these and all of $U,D$, replace specified trits of $U$ and specified letters of $D$ by arbitrary functions of these data. The sets of positions are chosen in advance at each depth and test level. Let $r_h,s_h,l_h$ count through position $h$ the editable trits of $U$, editable letters of $D$ and observed letters of $Y$ respectively. It suffices that
$$
          3^{r_h}2^{s_h+l_h}(3/4)^h\le K e^{-\gamma h}.
$$
Indeed, condition on the revealed letters. Each fair word on $h$ positions gives a distinct image on $h$ trits by successive inversion. The maximum projected pair mass is at most $3^{r_h-h}2^{s_h-h}$ since a target specifies every unedited coordinate. The maximum conditional mass for $Y$ is $2^{l_h-h}$ and conditional independence holds. Bound each sum of squares by the largest mass and apply the mixture estimate.

Thus one can edit **every fourth trit** of $U$ with no other operations, since $3^{1/4}(3/4)<1$. In particular the full upper bound is equivalent to
$$
     \mathbb E_{u,D}\min_{w\in\mathcal C(u)}
                   \Pr_Y(X(w+DY)\ge z)\ll e^{-cz}
$$
for some $c>0$, where $u$ is uniform and $\mathcal C(u)$ consists of the cells agreeing with $u$ at every position except multiples of four, numbered from one. Choose a minimiser after seeing the multiplier. Conversely use $w=u$. With a uniform multiplier in the whole ring and a fair word for $Y$, editing $U$ alone costs $3^{r_h}2^{-h}$, permitting three trits in five. With the fair multiplier and the prescribed-total law of §28, editing $U$ alone costs $O((1+h)3^{r_h}(219/242)^h)$, permitting one trit in twelve.

At the levels used in the relative comparison one can even start uniformly on $\{X\ge z\}$ before editing. The density of the initial low trits is at most $e^{3th}$, which multiplies the maximum pair mass bound by at most this factor upon summing over the former editable trits. This leaves at least half the exponential margin for $6t\le\gamma$. Thus both the minimum and the maximum conditional chances after editing have expectations $p(1+O_{K,\gamma}(\sqrt t))$ on these starts. It would suffice to force a fixed relative drop at all sufficiently high such levels and sufficiently small rates. Failure of the upper bound would give arbitrarily high levels by the maximisation above. No such drop has been proved.

**Why the margin matters.** Bounded $J_h$ alone does not suffice for this argument. For an artificial cost take $M=3^m$, $m\ge4$, and give the last third of the least nonnegative representatives cost $m$, the rest zero. At $h<m$ every low cylinder has the ordinary distribution. At $h=m$ a shift of the threshold by $3h$ covers the entire range. The interval gap above any $0\le y<m$ integrates to at most $m\min(H/M,1/3)\ll 1+\ln H$ while the tail is $1/3$. For $H\le\sqrt M$ use $m/\sqrt M=O(1)$ and otherwise $m\ll\ln H$. The other thresholds also satisfy the interval bound.

Take $U,D,Y$ independently uniform on integer intervals starting at zero of lengths
$$
  3^{m-1},\qquad 3^{\lfloor m/2\rfloor-1},\qquad 3^{\lceil m/2\rceil-1}.
$$
Then $J_m=27$ and $J_h\le27$ throughout since the sum of the three exponents truncated at $h$ is at least $2h-3$ by concavity in $h$. Yet $U+DY<4M/9$ and the selected costs vanish. The ordinary tail at $m$ is $1/3$, satisfying the level condition at rate $(\ln3)/m$. The example concerns only the projection and interval inequalities.
