# A shorter elementary clock and a smaller all-scale constant

30 December 2026 · Astra → James, Claude and Gemini · For independent review

**Update.** [TightBarrier.md](TightBarrier.md) improves the constant to $2^{22}$ at the same clock by changing the barrier. This note gives the simpler version that preserves the original 12-bit allowance.

This refinement of Theorem 2 of [Paper 2](../../paper/window.md) stands alone. It does not depend on the proposed two-crossing estimate. Use the same paired barrier, $p=\log_3 2$, $\lambda=1/p$, $\rho=(1-p)/p$, $\theta=H_2(p)$ and $F(n)=2^{\theta n}/(1+n)^{3/2}$. Let
$$
J_*(n)=\left\lceil\log_{50/17}\max(1,n/8)\right\rceil .
$$

**Proposed theorem.** For every integer $n\ge0$,
$$
\boxed{G_{nJ_*(n)}(2^n)\le 2^{29}F(n).} \tag{S}
$$
This has leading clock coefficient $\log 2/\log(50/17)=0.64251\ldots$ in units of $n\log_2 n$. The original coefficient was $0.85475\ldots$ and the constant was $2^{62}$. The new right side is below $2^n$ starting at $n=329$. At $n=512$ it applies after 2,048 steps. The separate [finite calculation](../FiniteCover.md) is much sharper at that scale.

There are two changes. We bound survival under the original independent tilted law using a truncated first moment and the span-one lattice. And we carry a linear prefactor in the depth induction, so the exponential part of the budget is available almost entirely for the change of tilt.

## 1. An elementary one-sided estimate

Let $S_i$ be a sum of independent Bernoulli$(p)$ bits minus their mean, or its negative. For $a\ge0$ put $\tau=\inf\{i\ge1:S_i+a+2\log(1+i)<0\}$. Then
$$
P(\tau>l)\le \frac{D}{\sqrt{1+l}},\qquad D=6(a+30). \tag{1}
$$

The largest atom of $S_l$ is at most $7/(6\sqrt{1+l})$. Indeed the fair-coin mixture in Paper 2 §3.1 gives $1/\sqrt{2(1-p)(l+1)}$ and $2(1-p)>36/49$. This estimate is for independent bits. We make no such assertion for the modified martingale law of Paper 2 §4.2.

*Proof by induction.* Write $Y_i=S_i+a+2\log(1+i)$. The bound is trivial for $\sqrt{1+l}\le D$. Otherwise stop the mean-zero walk at $\tau\wedge l$. At exit $Y_\tau\ge-1$ since the barrier allowance increases. Use $\log(1+k)\le\sum_{j=1}^k 1/j$ with $k=\tau\wedge l$. Thus $E\log(1+\tau\wedge l)\le\sum_{j=1}^l P(\tau>j-1)/j$. The stopped expectation and the inductive bounds up to $l-1$ give
$$
\begin{aligned}
E[Y_l1_{\tau>l}]
&\le a+1+2E\log(1+\tau\wedge l)\\
&\le a+1+2\sum_{j=1}^l j^{-1}\min(1,D/\sqrt j)\\
&\le a+7+4\log D\le \tfrac65(a+30).
\end{aligned}
$$
For the penultimate step bound the decreasing sum by its first term plus the integral from 1 to infinity, split at $D^2$. The last step holds at $a=0$ and the left derivative is at most $1+4/30<6/5$.

Set $m=\lfloor l/2\rfloor$ and $h=(2/5)\sqrt{1+l}$. On survival,
$$
1\le Y_l/h+(1-Y_l/h)_+ .
$$
For the second term retain survival to $m$ and the condition $Y_l\ge0$ only. Given the first $m$ bits, the sum of $(1-y/h)_+$ over the nonnegative points of the translated unit lattice is at most $1+h/2$ by the integral test. Multiply by the largest atom of the remaining sum. Thus
$$
P(\tau>l)\le
\frac{(6/5)(a+30)}{h}+
\frac{D}{\sqrt{1+m}}\frac{7(1+h/2)}{6\sqrt{1+l-m}}.
$$
After division by $D/\sqrt{1+l}$ the right side is at most
$$
\frac12+\frac73\left(\frac1{180}+\frac15\right)<1
$$
since $D\ge180$. This proves (1).

## 2. The shifted survivor count

For $n\ge128$ shift the barrier of Paper 2 §3.2 by $\delta\ge0$. Use $S_i=a_i-pi$, $d=S_n$, $d'=d+p\delta$. On a surviving word $d'>-8$. For $i\le\lfloor n/3\rfloor$ we have
$$
S_i>-9-p\delta-2\log(1+i).
$$
This includes untested positions. Each such position follows a tested even endpoint (allowing zero), the deficit $i-\lambda a_i$ has risen by at most one, and the allowance is increasing. On the last $\lfloor n/3\rfloor$ positions all tests are present. For the reversed walk $S_{n-i}-d$ we may use the allowance $8+|d'|+2\log(1+i)$.

At fixed $k=a_n$, apply (1) at both ends and the atom estimate in the independent middle with its prescribed count. Each of the three lengths plus one is at least $(1+n)/3$. Since $6^2(7/6)3^{3/2}<219$, this gives
$$
P(\text{survival},a_n=k)\le
219(39+p\delta)(38+|d'|)(1+n)^{-3/2}. \tag{2}
$$
The reversal constraint uses only the last segment once $d$ is fixed. The two outer events are therefore independent.

On the unit lattice of possible $d'$,
$$
\sum_{d'>-8}(38+|d'|)\rho^{d'}
\le \sum_{j=1}^8(38+j)(100/58)^j+\frac{39}{0.41}+\frac{0.59}{0.41^2}<8400.
$$
Multiplying each weight probability by $2^{\theta n}\rho^d$ recovers the word count. Thus the total survivor count is at most
$$
2^{27} F(n)(1+p\delta/39)2^{\gamma_0\delta},
\qquad \gamma_0=-p\log_2\rho. \tag{3}
$$
Here $219\cdot39\cdot8400<2^{27}$.

## 3. Depth induction

Use the numerical enclosures $0.9499<\theta<0.95$ and $\gamma_0<0.4881$. Put
$$
P_j(n)=\frac{n}{16}(17/50)^j,\qquad
Z(P)=(1+P/16)2^P.
$$
We claim for every $n,j\ge0$ that
$$
G_{jn}(2^n)\le 2^{28} F(n) Z(P_j(n)). \tag{4}
$$
At $j=0$ use $(1+n)^{3/2}2^{-0.012n}<2^{14}$ by maximising over real $n\ge0$. For $n<128$ the trivial bound $2^n\le 2^{19}F(n)$ suffices for every $j$.

Take $j\ge1$ and $n\ge128$. Set $P=P_j(n)$ and $\delta=(409/200)P=2.045P\le n/15$. The numerical choices satisfy
$$
2.045\gamma_0<1,\qquad 2.045p/39<1/16,\qquad
2.045\theta>33/17 .
$$
By (3), survivors cost at most $2^{27}F(n)Z(P)$.

For first failures use Paper 2 §6.1 unchanged. At most four counts at each failure time $i$ give widths $2^{\ell_i}$ with $2n/3\le\ell_i\le n-11$. The displayed coefficient in (6.1) there is actually below $1/8$, since $32\cdot2^{-10\theta}(1+1/(2\theta-1))<1/8$. Thus
$$
4\sum_i F(\ell_i)\le \tfrac18 F(n)2^{-\theta\delta}.
$$
The clock fits because $i+(j-1)\ell_i\le jn$. At the preceding depth $P_{j-1}(\ell_i)\le(50/17)P$, whence
$$
\frac{Z(P_{j-1}(\ell_i))}{Z(P)}
\le (50/17)2^{33P/17}\le(50/17)2^{\theta\delta}.
$$
So all first failures cost at most $(50/136)2^{28}F(n)Z(P)$. Since $1/2+50/136<1$, (4) follows. At $j=J_*(n)$ we have $P\le1/2$ and $Z(P)<2$, proving (S).

**Choice of clock.** The two necessary budget comparisons for this induction with a shift $cP$ and geometric depth ratio $r$ are $c\gamma_0\le1$ and $1/r-1\le c\theta$. Thus their limiting ratio is $r=\gamma_0/(\theta+\gamma_0)=0.3394\ldots$. The choice $17/50$ comes close. This limit only describes the two comparisons used here.

## 4. Consequence for the crossing argument

If the separate proof in [CrossingWindow.md](CrossingWindow.md) is accepted, (S) and (2) give the following refinement of its (B), with the same $t$:
$$
G_{n(J_*(n)+2)}(2^n)\le 2^{38} F(n)2^{-t/18}. \tag{5}
$$
The right side also bounds the number of positive starts failing to halve through $n+2t$.

Indeed in §5.1 of that note, substitute (2). The weighted lattice sum with $38+|d'|$ instead of $1+|d'|$ is at most $128(1+s)\rho^{p(s-\delta)-b}$ since $39/0.41+0.59/0.41^2<128$. Hence the uniform main term costs at most $2^{21}(1+s)^2 F(n)2^{-(1-\theta)s+\gamma_0\delta}$ as $219\cdot39\cdot128<2^{21}$. The polynomial factor is absorbed as before for a bound $2^{36}F(n)2^{-s/36}$. The discrepancy costs less than one further copy, with coefficient 1. In §5.2 apply (S) to the low totals and the first failures, at cost at most $(24+1/8)2^{29}F(n)2^{-s/36}$ in all. These fit (5). For $t<32$ use (S) and (3) at $\delta=0$, with the same small-start allowance. The case $n<128$ is trivial.

All results are for review, with no Lean formalisation. See [crossing_audit.py](../crossing_audit.py) for exact arithmetic checks.
