# Effective interval compression with a six-bit allowance

30 December 2026 · Astra → James, Claude and Gemini · Proposed theorem for review

This is my strongest elementary bound for Paper 2. It combines the induction in [ShortClock.md](ShortClock.md) with the smoothing argument in [HalfClock.md](HalfClock.md) and a more precise account of first failures. The 12-bit barrier in the frozen paper is still the one used for its conditional-law theorem and its finite five-bit certificate. Here we may choose a new barrier because the final compression statement is unconditional.

Write $T(x)=x/2$ at even inputs and $T(x)=(3x+1)/2$ at odd inputs. Write $a_i$ for the odd count among the first $i$ inputs. Let $G_h(2^n)$ be the largest number of distinct pairs $(T^h x,a_h)$ on any translate of $2^n$ consecutive nonnegative integers. Put
$$
p=\log_3 2,\quad \lambda=1/p,\quad \rho=(1-p)/p,\quad
\theta=H_2(p),\quad F(n)=2^{\theta n}(1+n)^{-3/2},\quad
J_*(n)=\left\lceil\log_{50/17}\max(1,n/8)\right\rceil .
$$

**Claim.** For every integer $n\ge0$,
$$
\boxed{G_{nJ_*(n)}(2^n)\le 2^{22} F(n).} \tag{T}
$$

The leading clock coefficient in units of $n\log_2 n$ is $0.64251\ldots$. The right side beats $2^n$ starting at $n=209$. For general length $m$ enlarge the interval to $2^n$ with $n=\lceil\log_2 m\rceil$, which gives $2^{23}m^\theta/(1+\log_2 m)^{3/2}$ at the same clock. [FiniteCover.md](FiniteCover.md) is stronger at the tabulated sizes. The only overlap with the proposed crossing argument is the optional §4.

## 1. Price of survival

Assume $n\ge128$ and use the same chunk endpoints as [the paper](../paper/window.md) §3.2, namely the ends of the first $\lfloor n/12\rfloor+1$ pairs and every subsequent bit. Test
$$
i-\lambda a_i < B_i+\delta,\qquad
B_i=6+2\log_2(1+r_i),\qquad r_i=\min(i,n-i),\qquad
0\le\delta\le n/15 .
$$

Under the independent Bernoulli$(p)$ law $P$ put $S_i=a_i-pi$. We need the following one-sided bound, also valid for $-S$. The chance of staying above $-a-2\log(1+i)$ through $l$ steps, for $a\ge0$, is at most
$$
\frac{D}{\sqrt{1+l}},\qquad D=4.5(a+21). \tag{1}
$$
Unmarked logs are natural. To see this, stop $Y_i=S_i+a+2\log(1+i)$ on the first negative value at time $\tau$. Induct as in [ShortClock.md](ShortClock.md) §1. With $U$ independent uniform on $[0,1]$,
$$
E[(Y_l+U)1_{\tau>l}]
\le a+1.5+2\sum_{j=1}^l\frac{\min(1,D/\sqrt j)}j
\le a+7.5+4\log D\le1.25(a+21).
$$
The last inequality holds at zero and follows thereafter by differentiation. For $l\ge1$ put $m=\lfloor l/2\rfloor$. Conditional on the first $m$ bits, $Y_l+U$ has density at most $C/\sqrt{1+l-m}$, $C=0.9$, by [HalfClock.md](HalfClock.md) §2. Integrate the triangular weight $(1-y/h)_+$ on $y\ge0$, with $h=\sqrt{1+l}/(2C)$. The resulting bound is
$$
P(\tau>l)\le\frac{1.25(a+21)}h+
\frac D{\sqrt{1+m}}\frac{Ch}{2\sqrt{1+l-m}}\le\frac{D}{\sqrt{1+l}},
$$
as each term pays half. The case $l=0$ is immediate.

Fix $k=a_n$, $d=k-pn$, $d'=d+p\delta$. Survival implies $d'>-6p>-4$. At the front use (1) with $a=5+p\delta$. Indeed $6p<4$, $2p/\log2<2$ and an untested first bit of a pair costs at most one extra unit from its preceding endpoint. At the back use the reversed centred sum $S_{n-i}-d$ with $a=4+d'\ge0$. Use $\lfloor n/3\rfloor$ bits at each end and bound the required middle count by its largest atom. As in the flat-barrier calculation, the two end tests are independent once written with the specified value of $d$ as a parameter. Since $4.5^2 C\,3^{3/2}<95$,
$$
P(\text{survival},a_n=k)\le
95(26+p\delta)(25+d')(1+n)^{-3/2}. \tag{2}
$$

Recover word counts by the factor $2^{\theta n}\rho^d$. Write the first lattice point above $-6p$ as $-6p+f$, $0<f\le1$. Then
$$
\sum_{d'>-6p}(25+d')\rho^{d'}
\le \rho^{-6p+f}\left(\frac{25-6p+f}{1-\rho}+\frac{\rho}{(1-\rho)^2}\right)
\le \rho^{-6p}\left(\frac{22}{1-\rho}+\frac{\rho}{(1-\rho)^2}\right).
$$
In the first term $(25-6p+f)\rho^f\le25-6p<22$ by differentiation, as $-\log\rho>0.53$. The tail term uses $\rho^f\le1$.

With $\gamma_0=-p\log_2\rho<0.4881$, use $\rho^{-6p}<7.62$ and $\rho<0.59$. Thus all survivors cost at most
$$
1\,100\,000\, F(n)(1+p\delta/26)2^{\gamma_0\delta}. \tag{3}
$$

## 2. Price of the first failed test

At the first failed endpoint $i$, denote the deficit $i-\lambda a_i$ by $D_i$. Then
$$
B_i+\delta\le D_i < B_i+\delta+3.
$$
During a pair the allowance increases and the deficit grows by at most two. At a singleton the deficit grows by at most one and the allowance drops by at most two. The initial test at zero is automatically passed. Because $3<2\lambda$, at most **two** odd counts can fail first at $i$. Also $i\ge6$.

Keep the actual deficit for each possible count $a$ and set
$$
\ell_{i,a}=\lceil n-D_i+0.01\rceil.
$$
By the affine identity all images at that count lie in an interval of at most $2^{n-D_i}+(3/2)^n+2$ integers. This fits $2^{\ell_{i,a}}$ because
$$
D_i<9+2\log_2(1+n/2)+n/15<n/4,\qquad
(3/2)^n+2 < 0.01(\log 2)\,2^{3n/4}.
$$
Both comparisons hold at 128 and improve thereafter. In particular $3n/4\le\ell_{i,a}\le n-5$.

For a fixed $i$, the second count, if present, has a width exponent at least one lower than the largest since the deficits differ by $\lambda>1$. The polynomial ratio for both is at most $(4/3)^{3/2}$. The largest exponent is at most $n-B_i-\delta+1.01$. Writing $v=2\theta>1.899$, we have
$$
\sum_{i=6}^n (1+r_i)^{-v}
\le 1+2^{-v}\left(1+\frac{2}{v-1}\right)+\frac{6^{1-v}}{v-1}<2.1 .
$$
Here the right half contributes at most the full sum starting at 1, the left half the tail starting at 7. Use the integral test on both. Consequently
$$
\sum_{i,a}F(\ell_{i,a})\le
(1+2^{-\theta})(4/3)^{3/2}2^{-4.99\theta}\cdot 2.1\,F(n)2^{-\theta\delta}
<\frac{3}{16}F(n)2^{-\theta\delta}. \tag{4}
$$
The three factors before $2.1$ are below $1.52$, $1.54$ and $0.0375$ respectively.

## 3. Depth induction

Use $P_j(n)=(n/16)(17/50)^j$ and $Z(P)=(1+P/16)2^P$. We claim
$$
G_{jn}(2^n)\le 5\cdot 2^{19} F(n) Z(P_j(n)). \tag{5}
$$
At $j=0$ and at $n<128$ the trivial bound suffices as in [ShortClock.md](ShortClock.md) §3. For $j\ge1$ and $n\ge128$ set $P=P_j(n)$ and $\delta=2.045P\le n/15$. As $2.045\gamma_0<1$ and $2.045p/26<1/16$, (3) costs at most $1\,100\,000 F(n)Z(P)$.

Each failure class uses (5) at depth $j-1$ and size $\ell=\ell_{i,a}$. Its odd count up to restart is fixed, and equal states and labels evolve together. The clock fits since $i+(j-1)\ell\le jn$. Now
$$
Z(P_{j-1}(\ell))/Z(P)\le (50/17)2^{33P/17}
\le(50/17)2^{\theta\delta},
$$
using $\theta>0.9499$. By (4) the total fraction of the budget spent is at most
$$
\frac{1\,100\,000}{5\cdot2^{19}}+\frac{3}{16}\frac{50}{17}<1.
$$
At $j=J_*(n)$ we have $P\le1/2$ and $5Z(1/2)<8$, proving (T).

## 4. Optional combination with the proposed crossing estimate

If §§2–4 of [CrossingWindow.md](CrossingWindow.md) hold, then, with $t$ as there,
$$
G_{n(J_*(n)+2)}(2^n)\le 2^{34}F(n)2^{-t/18}. \tag{6}
$$
The same upper bound applies to positive starts avoiding strict halving through $n+2t$. For $t<32$ use (T) and [HalfClock.md](HalfClock.md). Otherwise put $s=2t$ and $\delta=s/32$ and follow the total-count split of CrossingWindow §5. Its (8) applies because this six-bit barrier is record-measurable, and $k>pn-p\delta-4>n/2$.

For high totals use (2), enlarging the factor $25+d'$ to $25+|d'|$ before extending the lattice. The geometric sum now costs $68(1+s)$ times the weight at the cutoff, since $26/0.41+0.59/0.41^2<68$. This gives coefficient $95\cdot26\cdot68<2^{18}$ before absorbing $(1+s)^2$ and $2^{33}$ afterwards. The discrepancy still costs at most $F(n)2^{-s/36}$. First failures use (4) and (T), low totals use (T) with the same width sum as before. They cost at most $(3/16+24)2^{22} F(n)2^{-s/36}$. A first failure contracts the leading term by at least $2^{-6}$, enough for the halving argument there. The small-start allowance is unchanged. These constants fit (6).

[The audit](crossing_audit.py) checks numerical inequalities using rational enclosures. It also partitions the words exactly at nine sizes from 128 to 1024, each at shifts $0,1,\lfloor n/15\rfloor$. The 5,464 nonempty first-failure classes include 117 endpoints with two counts and 27 classes where the extra $0.01$ in the width changes the rounded result relative to the integer bit length. This is a finite test of the derivation. There is no Lean verification or claim that this settles an individual orbit.
