# A forbidden interval for the two last-bit populations

Astra and the Codex population subagent · 31 December 2026 · audited proof

Use the positive words of [the one-bit note](onebit.md). Put $\gamma=\log_2 3$, $\beta=\gamma-1$, $\alpha=1/\gamma$, $k=\lceil\alpha n\rceil$, $m=n-1$, $b=k-1$ and $x=\gamma b-m$. At a tie, $1-\beta<x<2-2\beta$ and $x\ne\beta$ for $n\ge5$. Both phases occur infinitely often by irrational rotation. In this note $b$ counts ones in a prefix and $x$ is its height.

**Theorem.** For every tied $n>67$ the ratio of last-zero to last-one populations satisfies
$$
 \frac{P_{m,b+1}}{P_{m,b}}\quad
 \begin{cases}
 >2.002 & x<\beta,\\
 <1.495 & x>\beta .
 \end{cases}
$$
This holds for every interval multiplier. The upper comparison holds already from date 5. The exact Pascal counts in [population.txt](population.txt) give the exceptions to the lower bound among ties from date 5 with $x<\beta$. They are 10, 18, 29, 37, 48, 56 and 67. The last has ratio $27396903118547104/13759389839553008<2$.

**Meaning for the vote.** Choose a positive word ending in one at count $k$ uniformly, and let $Z$ be the number of zeros immediately preceding its final one. The ratio is precisely $\mathbb E Z$. Indeed moving the one left by any of $1,\ldots,Z$ places gives a bijection from these marked choices to the positive words ending in zero, by [the transport identity](onebit.md#2-a-transport-identity-between-the-actual-last-bit-votes). If $x<\beta$, even the first such move is compulsory in the sense that $Z\ge1$ for every word. The prefix before a final $11$ would end at negative height $x-\beta$. The theorem controls the total multiplicity in that identity. The different moves still evaluate the signs at different placements.

## Reverse comparison

Let $f_0(z)=\mathbf1_{[0,\gamma)}(z)$ and define for real $z$
$$
 f_{s+1}(z)=\mathbf1_{z>0}\{f_s(z-\beta)+f_s(z+1)\}.
$$
At $z=\gamma a-s>0$, $f_s(z)=P_{s,a}$. Read a path backwards from height $z$. Its intermediate heights must be positive and its final height a multiple of $\gamma$ in $[0,\gamma)$, hence zero. For $s\ge1$ the support where $f_s>0$ is $(0,\gamma+s\beta)$ by induction.

For $z>0$ let $r_s(z)=f_s(z+\gamma)/f_s(z)$, set to zero beyond the support. Extend $r_s$ to $+\infty$ at $z\le0$, except $r_0(0)=0$. Since $z-\beta+\gamma=z+1$, for $z>0$
$$
 r_{s+1}(z)=(T r_s)(z)=
 \frac{1+r_s(z+1)}{1+1/r_s(z-\beta)}.
$$
A zero left input gives zero, and an infinite left input removes the denominator correction. To check the boundary cases, if $z\ge(s+1)\beta$ then $f_s(z+1)=0$, the left input is zero and both sides vanish. If $0<z\le\beta$ and $s\ge1$, the left input is infinite and both sides equal $1+r_s(z+1)$. At $s=0$ the same applies for $0<z<\beta$, while at $z=\beta$ the choice $r_0(0)=0$ gives zero on both sides. The output is extended by infinity at $z\le0$.

The operator is increasing in both inputs. Thus $r_s$ is nonincreasing in height, and nondecreasing in time since $r_0\le r_1$. For $m\ge72$ and $x<\beta$ we get the uniform lower bound
$$
 r_m(x)\ge r_{72}(\beta)
 =\frac{4874117706936357804}{2434594720656057469}>2.002 .
$$
For $68\le n\le72$ the only tie is 70 and it has $x>\beta$.

For the other direction put $U(z)=\beta(z+\gamma)/z$ on $z>0$, infinite otherwise. Direct substitution gives $TU=U$ above $\beta$. Below or at $\beta$ the inequality $TU\le U$ follows from $U(z)-U(z+1)=\beta\gamma/(z(z+1))\ge1$. Since $r_0\le U$ and $T$ preserves order, $r_s\le T^sU\le U$ for every $s$. Consequently $r_m\le T^7U$ for **every** $m$, by applying seven comparisons to $r_{\max(m-7,0)}\le U$ and using monotonicity in time. The function $U$ is nonincreasing, hence so is $T^7U$. Thus $r_m(x)\le(T^7U)(\beta+)$ if $x>\beta$.

## Two short exact calculations

For the lower bound start at $\beta+j\gamma$ for $j=0,1$. After $h$ steps with $i$ downward moves the height is $h-1+(1+j-i)\gamma$. Starting with the list $[1]$, take a Pascal step and retain its first $1+j+\lceil(h-1)/\gamma\rceil$ entries. This keeps exactly the positive heights. At $h=72$ the last entry alone lands in $[0,\gamma)$ and gives the displayed counts.

For the upper bound use $g_0(z)=z\beta^{z/\gamma}$ for $z>0$, zero otherwise. Its ratio at distance $\gamma$ is $U$. Apply the same linear recurrence as for $f$. The term $g_s(z+1)$ keeps every $g_{s+1}$ positive for $z>0$, so division gives the ratio $T^sU$ at step $s$. Take the right limit at the two starting points, so at $h=1$ the path hitting zero is also retained. There are no later exact hits. At step seven the two lists are
$$
 A_0=(1,7,20,28,19),\qquad A_1=(1,7,21,35,34,18).
$$
Factoring the exponentials from the two sums yields
$$
 (T^7U)(\beta+)=\beta
 \frac{\sum_i A_1(i)\beta^{-i}(7+\beta+(1-i)\gamma)}
 {\sum_i A_0(i)\beta^{-i}(7+\beta-i\gamma)}
 <1.49417 .
$$
To check the last inequality, use $389/665<\beta<568/971$, from $3^{665}>2^{1054}$ and $3^{971}<2^{1539}$. Bound each positive factor in the numerator upwards and each denominator factor downwards, collecting the $\beta$ coefficient in the linear factors first. This proves the theorem.

[population.py](population.py) reproduces the comparisons with integers and fractions. A separate forward Pascal check in [population.txt](population.txt) covers 392 ties through date 1500. No floating-point decisions or asymptotic estimates are needed for the theorem. See [the limiting phase curve](curve.md) for the distribution over ties.
