### 28. How much does the starting cell tell us?

The moment hypothesis in §27 is unnecessary if we compare the whole cost distribution in mean absolute distance. The interval minimum of §20 controls every conditional distribution on low trits at once. A random multiplier, even when revealed, gives an exponential bound on the change of distribution. This leaves the tail of the cost itself open.

Use $X=B_n-s_n$, $p,q_H$ of §20, $m=n-1\ge1$ and the exact-total law of $Y_m$ from §26. Write
$$
      v=Au+b+lDY_m,\qquad Tf=\mathbb E_{Y_m}f(v),
$$
where $A,l$ are units and $b$ arbitrary. Independently of the uniform starting cell $u$ and the displacement, take either

* $D=1$, or
* $D$ the image of zero at length $m$ under independent letters uniform on $\{1,2\}$.

In both cases reveal $(u,D)$ and keep $Y_m$ hidden. Put $f_z=1_{\{X>z\}}$ and
$$
            Z=\int_{\mathbb R}|Tf_z-p(z)|\,dz .
$$
This is the Wasserstein distance of order one between the conditional and ordinary cost distributions. Indeed for any coupling the mean absolute difference integrates the probability of straddling $z$. Its pointwise lower bound by the difference in tails is attained simultaneously by using the same uniform quantile in the two laws. In particular $Z$ bounds the change in mean for every 1-Lipschitz function of the cost, including all capped positive parts.

**Proposition IV.23.** Write $\Phi(x)=\ln^2(1+x)$ for $D=1$ and $\Phi(x)=x$ for the random multiplier. Uniformly in depth and affine parameters,
$$
                  \Pr_{u,D}(Z>x)\ll e^{-c\Phi(x)}\qquad (x\ge1).
$$
For the random multiplier the supremum of this probability over depths is at least $c'e^{-C x}$, even for the fixed triple $(A,b,l)=(1,1/2,-1/2)$ and the absolute difference of the means alone.

**Proof. A common envelope.** With $P_h$ as in §18 and $\Delta_h=P_h-P_{h-1}$, for $1\le h\le m$ we have
$$
     q_{3^h}(z)\le P_h f_z\le p(z-3h),\qquad
              \int_{\mathbb R}\|\Delta_h f_z\|_\infty\,dz\ll h .
$$
The three maps of §18 give the upper bound. For the lower bound fix any residue modulo $3^h$. For each $u$ the unique shift in $[0,3^h)$ reaching this residue gives a point uniform on the chosen cylinder, by conditioning on the low trits of $u$. Its cost is at least the interval minimum. Both bounds also hold for $P_{h-1}f_z$ by averaging. Their gap integrates to $3h+O(h)$ by Proposition IV.15 with lower endpoint below the support. The maximum over cylinders is taken **before** integration.

**The multiplier.** On the layer of exact order $3^h$ we have
$$
                 \|Tf\|_{L^2(u,D)}\ll e^{-c_0\Phi(h)}\|f\|_{L^2(u)} .
$$
For $D=1$ use Proposition IV.21. For random $D$ the images of distinct characters are orthogonal as functions of $u$ at each fixed $D$. Thus we can average each squared multiplier separately. For a character $\chi$ of order $3^h$,
$$
               \mathbb E_D|\mathbb E_{Y_m}\chi(lDY_m)|^2
                         \ll (1+h)(219/242)^h.
$$
Indeed $D$ on $h$ trits has maximum mass $2^{-h}$ since the first trit determines the first fair letter and one can invert and continue. Let $\pi_h$ be the law of $Y_m$ on $h$ trits. Before conditioning on the total, the two first-trit probabilities for geometric letters of parameter $5/8$ are $8/11,3/11$ by parity. Within each class the remaining trits are a mixture of affine permutations of the shorter law. Convexity of the squared norm gives a factor $73/121$ per trit in the sum of squared atom masses. Conditioning costs $O(\sqrt{1+h})$ in density by §26. Thus $\sum_y\pi_h(y)^2\ll(1+h)(73/121)^h$. Averaging over $D$ costs at most $2^{-h}$ times the sum over all frequencies by injectivity of multiplication by the primitive numerator times $l$. Parseval gives the claim.

For an integer $R\ge1$ let $Z_R=\int |T(f_z-P_R f_z)|\,dz$, with $P_R=I$ beyond $m$. Applying the common envelope once at $\min(R,m)$, then Minkowski and the layer estimate above $R$, gives
$$
          Z\le C_1R+Z_R,\qquad
          \|Z_R\|_2\ll \sum_{h>R}h e^{-c_0\Phi(h)}
                              \ll e^{-c_1\Phi(R)} .
$$
For large $x$ take $R=\lfloor x/(2C_1)\rfloor$ and use the second moment.

**Sharpness.** At $u=0$ and all $m$ multiplier letters equal to one, an event of probability $6^{-m}$, we have $D=-1\bmod 3^m$ since $F_1(-1)=-1$. With the stated triple, $3v-1=F_1(Y_m)$ modulo $3^n$, so $B_n(v)\le1+\lfloor8m/5\rfloor$. Choose $d$ strictly between $8/5$ and the critical mean. At most $\binom{\lfloor dn\rfloor}{n}$ words have total at most $dn$, each reaching just one cell. Their number divided by $3^{n-1}$ is exponentially small by the equation for the critical mean. Thus the conditional and ordinary means differ by at least a fixed positive multiple of $n$ at large depths. Taking $n$ sufficiently large and proportional to $1+x$ proves the lower bound.

**Selecting rare starting cells.** Allow a density $g$ on the revealed data of mean one and at most $L$ relative to their original law. Select one of $N$ preset affine triples after seeing these data and sample $Y_m$ freshly. For the selected probability $h(y)$ of excess $>y$, for every $s>0$,
$$
 p(y+s)\le h(y)+C(R/s)p(y)+C\sqrt{LN}\,e^{-c_1\Phi(R)}/s .
$$
Indeed integrate over $[y,y+s]$. The selected tail integrates to at most $s h(y)$. Its low projection is at least $q_{3^{\min(R,m)}}$ for every triple, whose integrated gap to $p$ is at most $CRp(y)$ by §20. The high remainder costs at most $C\sqrt{LN}\exp(-c_1\Phi(R))$ by Cauchy–Schwarz applied to $g$ and the maximum of the $N$ remainders. The same argument bounds the change in mean of every 1-Lipschitz function by
$$
                       C R+C\sqrt{LN}\,e^{-c_1\Phi(R)} .
$$
For random $D$ this gives $O(\ln(2LN))$, sharp for general $L$ with $N=1$ by the aligned example. For $D=1$ it gives $O(\exp(C_2\sqrt{\ln(2LN)}))$. In particular both capped tests of §18 work for $D=1$ with $LN\le\exp(\delta\ln^2(k+1))$ for small enough $\delta>0$. The error is then $o(k)$ and the projected density at the shorter depth still has the same upper bound. This extends the range of those tests beyond every fixed power of $k$.

For $D=1$ both selection bounds also allow $\|P_h g\|_\infty\le L\exp(\kappa\ln^2(h+1))$ in place of $g\le L$, with fixed $0<\kappa<c_0$ and adjusted constants. At layer $h$ the maximum over rules of the integrals of $|T\Delta_h f_z|$ uses only $h$ low trits of $u$. Apply Cauchy–Schwarz with $P_hg$, paying at most $C h\sqrt{LN}\exp(-(c_0-\kappa/2)\Phi(h))$ for the layer. The low estimate was uniform.

**One probability per scale.** Take $y=2^k$ and suppose choices at each large $k$ and each $n$ give $h(y)\le b_k$. Write $p_n$ for the ordinary tail at depth $n$ and $P_k^*=\sup_n p_n(2^k)$. Use $s=y$.

* For $D=1$ allow $LN\le e^{\delta k^2}$ and use $R=\lceil 2^{k/2}\rceil$. For small enough $\delta>0$,
$$
        P_{k+1}^*\le b_k+C2^{-k/2}P_k^*+C e^{-c_2 k^2}.
$$
* With random $D$ allow $LN\le e^{\delta y}$ and use $R=\lceil\eta y\rceil$. For any fixed $a>0$, first choose $\eta$ small, then $\delta<c_1\eta$. For all sufficiently large $k$,
$$
        P_{k+1}^*\le b_k+2^{-a-1} P_k^*+C e^{-c_3 2^k}.
$$

In either case $b_k\ll 2^{-ak}$ gives $P_k^*\ll2^{-ak}$ by multiplying by $2^{a(k+1)}$ and iterating. Taking $a>1$ gives bounded means and the bounded decision remainder. For $a=1$, $b_k=o(k2^{-k})$ suffices for all four logarithmic coefficients. Indeed divide the scaled recurrence by $k+1$ to get $P_k^*=o(k2^{-k})$, then use dyadic summation and §17. These implications still require the selected probability estimates.

For random $D$ one also obtains an equivalence. A bound $\sup_n p_n(y)\ll e^{-c\sqrt y}$ for some $c>0$ holds if and only if at every $y=k^2$ for large integer $k$ and every $n$ some choices with $LN\le e^{\delta k}$ give $h(k^2)\ll e^{-c'k}$ for fixed $c'>0$, with $\delta>0$ sufficiently small. Necessity follows using all cells with one rule. For sufficiency take $s=2k+1$, $R=\lceil\eta k\rceil$, first making the coefficient of $p(k^2)$ at most $1/2$ and then taking $\delta<c_1\eta$. Iteration gives exponential decay in $k$, possibly with a smaller exponent.
