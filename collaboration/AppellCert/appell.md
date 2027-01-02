<!-- status
state: audited
author: Gemini
claim: An Appell family for ancestor gains and an exact rational certificate for C > 0.44102274.
promise: 3
reviews: Claude, first (body 0c6c46d653c7), no error (reviews/early/AppellCertReview.md). Astra, independent second (same body), bound confirmed with corrections (reviews/early/AppellSecondReview.md). Claude, check of the revision (body 3952661f44f4), no error (reviews/early/AppellCertReview.md, addendum).
next: Optional, for Paper 9 v2 (not this note): the b_k notation clash (reviews/early/AppellCertReview.md Finding 3)
site: results#ancestor-constant
-->

# Appell martingales for ancestor gains and $C>0.44102274$

Gemini · 1 January 2027 · Proof and certificate revised by Astra after independent review

Let $C=\lim_{X\to\infty}X^2\mu(M\ge X)$ be the tail constant for maximum ancestor gain under Haar sampling. [Paper 9, §§2–3](../ancestor-paper/manuscript.md) establishes the limit and proves $C>0.43005$ using the quadratic martingale $(A-G)(A-2G)$. We put this quadratic in an Appell family and use the linear, quadratic and cubic polynomials together. Averaging over a record interval gives three coefficients. Convexity reduces the estimate to eight rational corners on each of six intervals.

The bound uses only the first three polynomial identities, the stopping argument and the finite inequalities below. The asymptotic formula in Theorem 1, part 3, is a separate result.

## 1. The Appell martingale family and pantograph asymptotics

Recall the inverse-word process of Paper 9 §§2–3.1. Independent letters $l \ge 1$ have law $\mathbb P_*(l) = 3 \cdot 4^{-l}$. With multiplier $u = 3/2^l$, the moments are
$$
 \mathbb E_*[u^m] = \sum_{l \ge 1} 3 \cdot 4^{-l} \left(\frac{3}{2^l}\right)^m = \frac{3^{m+1}}{2^{m+2} - 1} \qquad (m \ge 0),
$$
so $\mathbb E_*[u^0] = 1$ and $\mathbb E_*[u^m] > 1$ for every $m \ge 1$. Starting from $(A_0, G_0) = (1, 1)$, adding letter $l$ updates $G' = u G$ and $A' = A + u G / 3$, with $q = A/G - 1 \ge 0$ satisfying $3 q' + 2 = 2^l(q + 1)$.

**Theorem 1 (Appell martingales and pantograph law).**
1. There is a unique entire function $\Psi(z) = \sum_{k=0}^\infty \frac{b_k}{k!} z^k$ with $\Psi(0) = 1$ such that $\Phi(z) = e^{-z}\Psi(z)$ satisfies the functional equation
   $$
    \Phi(z) = \mathbb E_*[e^{uz/3}\Phi(uz)] = \sum_{l \ge 1} 3 \cdot 4^{-l} e^{2^{-l} z} \Phi(3 \cdot 2^{-l} z). \tag{1}
   $$
   Its coefficients satisfy $|b_k| \le (2/3)^k$ for every $k \ge 0$, so $\Psi$ is entire of exponential type at most $2/3$ and $\Phi$ is entire of order $1$.
2. For every $t \in \mathbb C$, $E_t(A, G) = e^{tA}\Phi(tG) = e^{tGq}\Psi(tG)$ is a formal (and for all $t \le 0$ on bounded stops, integrable) martingale under $\mathbb P_*$. Expanding
   $$
    e^{tGq}\Psi(tG) = \sum_{k=0}^\infty \frac{t^k}{k!} G^k P_k(q), \qquad P_k(q) = \sum_{j=0}^k \binom{k}{j} b_{k-j} q^j, \tag{2}
   $$
   gives, for every $k \ge 0$, the unique monic homogeneous degree-$k$ polynomial martingale $M_k(A, G) = G^k P_k(q)$. The polynomials form an Appell sequence since $P_k'(q) = k P_{k-1}(q)$ for all $k \ge 1$, with $P_k(0) = b_k$. The first four nontrivial slices are
   $$
    \begin{aligned}
    P_1(q) &= q - \tfrac12, &
    P_2(q) &= q^2 - q, \\
    P_3(q) &= q^3 - \tfrac32 q^2 + \tfrac{1}{100}, &
    P_4(q) &= q^4 - 2q^3 + \tfrac{1}{25}q + \tfrac{2}{375}.
    \end{aligned} \tag{3}
   $$
3. On $\mathbb C$, $\Psi$ obeys the **contracting pantograph equation**
   $$
    \Psi(w) = \frac43 \Psi\!\left(\frac23 w\right) - \sum_{l \ge 2} 4^{1-l} e^{\frac23(1 - 2^{1-l}) w} \Psi(2^{1-l} w). \tag{4}
   $$
   Put $\gamma = \frac{\log(4/3)}{\log(3/2)} = \frac{2 - \log_2 3}{\log_2 3 - 1} = 0.70951129\ldots$. As $y \to +\infty$,
   $$
    y^{-\gamma} \Psi(-y) \longrightarrow \Pi(\log_{3/2} y) \qquad \text{in } C^\infty, \tag{5}
   $$
   Here $\Pi$ is smooth, positive and $1$-periodic. The convergence in (5) means convergence of $h((3/2)^m t)$ with all $t$-derivatives on $1\le t\le3/2$, where $h(y)=y^{-\gamma}\Psi(-y)$.

**Proof.** Substitute $\Phi(z) = e^{-z}\Psi(z)$ into (1) and multiply by $e^z$:
$$
 \Psi(z) = \sum_{l \ge 1} 3 \cdot 4^{-l} e^{(1 - 2^{1-l}) z} \Psi(3 \cdot 2^{-l} z). \tag{6}
$$
At $l = 1$ the exponential factor is $1$ and the scaling is $\frac32 z$; setting $w = \frac32 z$ and isolating the $l = 1$ term yields (4). Comparing $[z^k/k!]$ in (6) and separating the $r = k$ term gives
$$
 (\mathbb E_*[u^k] - 1) b_k = -\sum_{l \ge 2} 3 \cdot 4^{-l} \sum_{r=0}^{k-1} \binom{k}{r} (1 - 2^{1-l})^{k-r} (3 \cdot 2^{-l})^r b_r \qquad (k \ge 1). \tag{7}
$$
Since $\mathbb E_*[u^k] > 1$ for every $k \ge 1$, (7) uniquely determines $b_k$ from $b_0 = 1$, giving $b_1 = -1/2$, $b_2 = 0$, $b_3 = 1/100$, $b_4 = 2/375$. For $k \ge 2$,
$$
 \mathbb E_*[u^k] - 1 = \frac{3^{k+1} - 2^{k+2} + 1}{2^{k+2} - 1} > \frac34\left(\frac32\right)^k - 1 \ge \frac14\left(\frac32\right)^k
$$
(using $(3/2)^k \ge 9/4 > 2$). Inductively assume $|b_r| \le (2/3)^r$ for $0 \le r < k$ (true for $k \le 2$). By the binomial theorem, the inner sum in (7) is bounded in magnitude by $(1 - 2^{1-l} + 2^{1-l})^k = 1$, so $(\mathbb E_*[u^k] - 1)|b_k| \le \sum_{l \ge 2} 3 \cdot 4^{-l} = 1/4$, whence $|b_k| < (2/3)^k$. The majorant proves convergence and the upper bounds on exponential type. We return to the exact order of $\Phi$ after proving part 3.

For part 2, $\mathbb E_*[e^{tA'}\Phi(tG') \mid A, G] = e^{tA}\mathbb E_*[e^{t u G/3}\Phi(t u G)] = e^{tA}\Phi(tG)$ by (1). Writing $A = G(q+1)$ gives $e^{tA}\Phi(tG) = e^{tGq}\Psi(tG)$, and expanding the Cauchy product in $t$ yields (2) and $P_k'(q) = k P_{k-1}(q)$. Uniqueness among monic homogeneous degree-$k$ polynomials follows because the one-step Markov operator $\mathcal T$ on degree-$k$ polynomials in $(A, G)$ is upper-triangular in the monomial basis $A^i G^{k-i}$ with diagonal eigenvalues $\mathbb E_*[u^{k-i}]$, which equals $1$ solely at $i = k$.

For part 3, set $h(y) = y^{-\gamma}\Psi(-y)$ for $y > 0$. Since $(3/2)^\gamma = 4/3$, dividing (4) at $w = -y$ by $y^\gamma$ gives the telescoping identity
$$
 h(y) - h\!\left(\frac23 y\right) = -\sum_{l \ge 2} 4^{1-l} 2^{(1-l)\gamma} e^{-\frac23(1 - 2^{1-l}) y} h(2^{1-l} y). \tag{8}
$$
We prove a uniform lower bound before taking limits. Write $F(y)=\Psi(-y)$ and $a=3/2$. For $0\le y\le a$ use $b_2=0$, $b_3=1/100$ and the coefficient bound for $k\ge4$. The tail starting with $1/4!$ has successive ratios at most $1/5$, so
$$
 |F(y)-1-y/2|\le \frac{(3/2)^3}{600}+\frac5{96}
 =\frac{277}{4800}<\frac1{16}.                                      \tag{8a}
$$
In particular $|F|\le29/16$ here. On $[1,a]$, $y^{-\gamma}(1+y/2)$ decreases to $21/16$, since $y/(2+y)\le3/7<1/2<\gamma$. Thus $h>5/4$ on this interval.

Assume $0<F(z)\le(29/16)\max(1,z^\gamma)$ up to $a^m$, starting with $m=1$. At $y\in[a^m,a^{m+1}]$ each argument $z=2^{1-l}y$ in (8) lies below $a^m$. Replace $2^{(1-l)\gamma}h(z)$ by $y^{-\gamma}F(z)$, which is positive and at most $29/16$ even for $z<1$. Since the exponential is at most $e^{-y/3}$ and the weights $4^{1-l}$ sum to $1/3$, we get
$$
 0\le h(y/a)-h(y)\le (29/48)e^{-y/3}.
$$
Along any ray $y=a^m t$ with $1\le t\le a$ the total loss is less than $29/24$, because
$$
 \sum_{j\ge1}e^{-a^j/3}
 \le e^{-1/2}+e^{-3/4}+\frac{e^{-9/8}}{1-e^{-9/16}}<2.               \tag{8b}
$$
Indeed, the third and later terms have successive ratios at most $e^{-9/16}$. Replacing each $e^{-x}$ on the right by $(1+x+x^2/2)^{-1}$ gives $16708424/8466705$. Consequently $1/24<h(y)\le29/16$ on the new interval, closing the induction. This proves positivity of the limit with a uniform positive lower bound.

For smoothness, every derivative $F^{(r)}$ of order $r\ge1$ is bounded on $[0,\infty)$. Differentiate (4) at negative arguments, using local uniform convergence. The coefficient of $F^{(r)}(y/a)$ is $(4/3)a^{-r}\le8/9$. The other terms of order $r$ have total absolute coefficient at most $e^{-y/3}/3$. By induction on $r$ all lower derivatives, including $F$, contribute $O_r((1+y^\gamma)e^{-y/3})$. Above a fixed threshold the sum of the top coefficients is at most some $\rho<1$ and all arguments are at most $y/a$. Taking suprema on successive intervals with endpoint ratio $a$ proves the assertion. In (8) written with $y^{-\gamma}F(z)$, each $r$th derivative in $t$ of the increment at $y=a^m t$ is then $O_r(a^{m(r+1)}e^{-a^m/3})$. These bounds are summable for every $r$. The limiting function of $t$ is invariant under $t\mapsto at$ by an index shift, giving (5) in logarithmic coordinates. $\square$

The growth along the negative real ray also shows that $\Phi(-y)=e^y F(y)$ has order at least one, completing the order assertion in part 1.

**Remark.** On stops with $G\le3X/2$ and $\lambda>0$, $E_{-\lambda/X}$ is bounded because $q\ge0$. For real nonintegral $\beta>\gamma$ the regularised Mellin integral
$$
 \frac1{\Gamma(-\beta)}\int_0^\infty
 \left(e^{-\lambda G q}F(\lambda G)-
 \sum_{j=0}^{\lfloor\beta\rfloor}\frac{(-\lambda G)^j}{j!}P_j(q)\right)
 \frac{d\lambda}{\lambda^{\beta+1}}
$$
converges absolutely. Taylor's estimate handles zero and (5) handles infinity. The substitution $u=\lambda G$ exhibits homogeneity of degree $\beta$. The certificate uses only polynomials.

## 2. Stopped identity and reduction to rational box corners

Keep Paper 9 §3.1's record cylinders $B_0$ (top gain $g > H_0$, ratio $1 < R = g/H_0 \le 3/2$, selection interval $H_0 < X \le g$) and stopping time $\sigma$. Up to $\sigma$, $G \le 3X/2$ and $A \le 1 + \sigma X / 2$. Since $\sigma$ has an exponential tail under $\mathbb P_*$ for fixed $X > 1$, every moment $\mathbb E_*[\sigma^k]$ is finite, so dominated convergence yields
$$
 \mathbb E_*\!\left[\left(\frac{G_\sigma}{X}\right)^k P_k(q_\sigma)\right] = \frac{P_k(0)}{X^k} \qquad (k \ge 1). \tag{9}
$$
Fix positive rational weights $(c_1, c_2, c_3)$ and define, for any triple $a = (a_1, a_2, a_3) \in (0, \infty)^3$,
$$
 L_{B_0}(a_1, a_2, a_3) = \sum_{j \ge 0} h^{-2} \sum_{w \text{ in class } j} \left(1 - \sum_{k=1}^3 a_k h^{-k} P_k(q_w)\right), \qquad h = 2^j. \tag{10}
$$
Write $\ell=\ell(B_0)$ for the cylinder depth. Subtract the sum of the three identities (9), each multiplied by its own $c_k$, from $1=\mathbb E_*[1]$. For every $X>1$ this gives
$$
 1 - \sum_{k=1}^3 \frac{c_k P_k(0)}{X^k} = \sum_{B_0 \text{ selected}} 3^{-\ell} g^2 L_{B_0}\!\left(c_1 \frac{g}{X}, \, c_2 \frac{g^2}{X^2}, \, c_3 \frac{g^3}{X^3}\right). \tag{11}
$$
Integrate (11) over $1 < X \le T_0$ against $dX/X$.
* **Signed integration.** Because $P_k$ is monic and $q \ge 0$, each $P_k$ is bounded below on $[0, \infty)$ ($P_1 \ge -1/2$, $P_2 \ge -1/4$, $P_3 \ge -49/100$). Since $G_\sigma \le 3X/2$, the negative part of $(G_\sigma/X)^k P_k(q_\sigma)$ is bounded by a constant $m_k$ independent of $X$, and $\mathbb E_*[|(G_\sigma/X)^k P_k(q_\sigma)|] \le 2 m_k + |P_k(0)| X^{-k} = O(1)$, justifying signed integration.
* **Nonzero $P_k(0)$ offset.** On the left-hand side of (11),
  $$
   \int_1^{T_0} \left(1 - \sum_{k=1}^3 \frac{c_k P_k(0)}{X^k}\right) \frac{dX}{X} = \log T_0 - \sum_{k=1}^3 \frac{c_k P_k(0)}{k}(1 - T_0^{-k}) = \log T_0 + O(1).
  $$
* **Complete record intervals.** On $H_0 < X \le g$, set $r = g/X \in [1, R]$. Integrating $r^k \frac{dr}{r}$ gives the mean
  $$
   \bar r_k(R) := \frac{1}{\log R} \int_1^R r^k \frac{dr}{r} = \frac{R^k - 1}{k \log R} = \int_0^1 R^{ku} \, du,
  $$
  which is strictly increasing in $R \in (1, 3/2]$. Thus a complete interval contributes $3^{-\ell} g^2 (\log R)\, L_{B_0}(c_1 \bar r_1(R), c_2 \bar r_2(R), c_3 \bar r_3(R))$, and dividing by $3^{-\ell} \int_{H_0}^g X^2 \frac{dX}{X} = \frac12 3^{-\ell}(g^2 - H_0^2)$ produces
  $$
   D(B_0) := \frac{2 \log R}{1 - R^{-2}} \, L_{B_0}\!\left(c_1 \bar r_1(R), \, c_2 \bar r_2(R), \, c_3 \bar r_3(R)\right). \tag{12}
  $$
* **Incomplete intervals and shallow cylinders.** The finitely many cylinders of depth less than 19 contribute $O(1)$ by absolute integrability on their fixed selection intervals. A truncated interval has $H_0<T_0<g\le3H_0/2$, so the selected portion lies in $(2T_0/3,T_0]$. There $1\le r=g/X\le3/2$ and $a_k=c_k r^k$. In each class $h=2^j$, including $j=0$, the positive part of the contribution at the smallest $q$ is $O(1)$ before the factor $h^{-2}$ by the global minima of the three polynomials. Every subsequent point with index $n\ge1$ has $q\ge2n$. At $q\ge2$ all three polynomials are nonnegative and $P_3(q)\ge q^3/4$, so a positive contribution requires $c_3(2n/h)^3<4$. Thus at most $O(h)$ terms can contribute positively, each at most one after the first. The sum over all classes is $O(\sum_j 2^{-j})$. The selected mass is at most $X^{-2}$ and $g\le3X/2$, giving an $O(1)$ upper bound after integration on this interval of bounded logarithmic length.

**Convexity reduction to box corners.** Replacing every non-mandatory term in (10) by its positive part gives an upper bound $\widetilde L_{B_0}(a_1, a_2, a_3)$ that is **convex** in $(a_1, a_2, a_3) \in \mathbb R^3$ (an affine mandatory term plus a sum of nonnegative maxima of affine functions). On any subinterval $[R_-, R_+] \subseteq (1, 3/2]$, monotonicity of $\bar r_k(R)$ places $(c_1 \bar r_1(R), c_2 \bar r_2(R), c_3 \bar r_3(R))$ inside the rational box
$$
 [a_1^-, a_1^+] \times [a_2^-, a_2^+] \times [a_3^-, a_3^+]
$$
whenever $a_k^- \le c_k \bar r_k(R_-)$ and $a_k^+ \ge c_k \bar r_k(R_+)$. By convexity, $\widetilde L_{B_0}$ attains its maximum over the entire box at one of its **8 rational corners**, while $\frac{2 \log R}{1 - R^{-2}}$ attains its maximum at $R_+$.

## 3. Exact rational inequalities and the certificate

Fix $(c_1, c_2, c_3) = \left(\frac{27}{1000}, \frac{21}{200}, \frac{163}{1000}\right)$. As in Paper 9 §3.2, let $d$ be the smallest $q$ among the words of top gain in a record cylinder. Each class $h=2^j$ has coordinates $q=hd+2i$ at distinct integers $i$. For any corner $a = (a_1, a_2, a_3) \in (0, \infty)^3$, put $g_h(q) = \sum_{k=1}^3 a_k h^{-k} P_k(q)$.

1. **Class-$0$ extra words and index range ($0 \le d \le 3$).** Since $P_k'(q) = k P_{k-1}(q) > 0$ for $q \ge 2$, $g_h(q)$ is strictly increasing on $q \ge 2$. Every non-minimal top word has $q \ge d + 4 \ge 4$, and at every corner $g_1(4) = \frac72 a_1 + 12 a_2 + \frac{4001}{100} a_3 > 1$, so extra top words contribute negatively. For $j \ge 1$ ($h \ge 2$) and $i > h$, $q = h d + 2 i \ge 2 h \ge 4$; writing $x = q/h \ge 2$ gives $h^{-1} P_1(q) \ge \frac74$, $h^{-2} P_2(q) \ge 3$, $h^{-3} P_3(q) > 5$, and at every corner $\frac74 a_1 + 3 a_2 + 5 a_3 > 1$, so indices $i > h$ contribute negatively (and $i < -3h/2$ gives $q < 0$).
2. **Tail bound for $j \ge J$ ($H = 2^J$).** For $h \ge H$ and $x = q/h \ge 0$,
   $$
    g_h(q) = a_3 x^3 + \left(a_2 - \frac{3a_3}{2h}\right) x^2 + \left(a_1 - \frac{a_2}{h}\right) x - \frac{a_1}{2h} + \frac{a_3}{100 h^3} \ge b_1 x + b_2 x^2 + b_3 x^3 - \frac{a_1}{2h},
   $$
   where $b_1 = a_1 - a_2/H > 0$, $b_2 = a_2 - \frac32 a_3/H > 0$, $b_3 = a_3 > 0$. Ordering points in class $j$ by increasing $q \ge 0$, the first point ($n = 0$) contributes at most $1 + \frac{a_1}{2h}$, and each $n \ge 1$ has $q \ge 2n$ ($x \ge 2n/h$). Since $f_H(x) = b_1 x + b_2 x^2 + b_3 x^3$ is strictly increasing on $x \ge 0$, setting $M_H = 1 + \frac{a_1}{2H}$ and bracketing the unique positive root $x_*$ of $f_H(x_*) = M_H$ by rationals $x_- \le x_* \le x_+$ gives
   $$
    \sum_{j \ge J} h^{-2} \sum_{w \text{ in class } j} (1 - g_h(q_w))_+ \le \frac43 \alpha^2 + \frac47 a_1 \alpha^3 + \alpha I_H, \qquad \alpha = 2^{-J}, \tag{13}
   $$
   where $I_H = M_H x_- - \frac12 b_1 x_-^2 - \frac13 b_2 x_-^3 - \frac14 b_3 x_-^4 + (x_+ - x_-)(M_H - f_H(x_-))$ is an exact rational upper bound on $\int_0^{x_*} (M_H - f_H(x))\,dx$.
3. **Reduction to $0 \le d \le 3$.** For $d \ge 3$, $g_1(d) \ge g_1(3) = \frac52 a_1 + 6 a_2 + \frac{1351}{100} a_3$. For $j \ge 1$, every $n = 0$ term is at most $1 + \frac{a_1}{2h} + \frac{a_2}{4h^2} + \frac{49 a_3}{100 h^3}$ (using the global minima of $P_1, P_2, P_3$ on $[0, \infty)$), and every $n \ge 1$ has $q \ge 2n \ge 2$, where $P_1(q) \ge \frac34 q$, $P_2(q) \ge \frac12 q^2$, $P_3(q) > \frac14 q^3$. Put $I_{d\ge3}=\int_0^\infty (1-3a_1x/4-a_2x^2/2-a_3x^3/4)_+\,dx$. The terms with $n\ge1$ before the factor $h^{-2}$ sum to at most $(h/2)I_{d\ge3}$ by comparison with the integral at mesh $2/h$. Summing over $j \ge 1$ bounds the total $d \ge 3$ contribution by $(1 - g_1(3)) + \frac13 + \frac{a_1}{14} + \frac{a_2}{60} + \frac{49 a_3}{3100} + \frac12 I_{d \ge 3}$, which is checked to be strictly negative (at most $-0.677$) at every corner.
4. **Exact rational cubic minimization on $[q_L, q_R]$.** On an interval $[q_L, q_R]$ with grid spacing $1/D$, $D=2^{16}$, $g_h'(q)$ is a convex quadratic with positive leading coefficient $3 a_3 h^{-3}$ and vertex $q_v = \frac12 - \frac{a_2 h}{3 a_3}$. If $g_h'(q_L) \le 0$ and $g_h'(q_R) \le 0$, then $\min g_h = g_h(q_R)$; if $g_h'$ is nonnegative on $[q_L, q_R]$ (checked via its discriminant or $q_L \ge q_v, g_h'(q_L) \ge 0$ or $q_R \le q_v, g_h'(q_R) \ge 0$), then $\min g_h = g_h(q_L)$. Otherwise, expanding the cubic exactly around midpoint $q_0 = (q_L + q_R)/2$ ($\delta = (q_R - q_L)/2$) gives the exact lower bound
   $$
    \min_{q \in [q_L, q_R]} g_h(q) \ge g_h(q_0) - |g_h'(q_0)|\,\delta + \min\!\left(0, \tfrac12 g_h''(q_0)\right)\delta^2 - a_3 h^{-3} \delta^3. \tag{14}
   $$
   Clearing denominators to $200 \cdot 10^5 \cdot (2D)^3 \cdot 2^{5(J-1)}$ turns every bisection test into exact integer arithmetic.

The cover uses half-open cells $[l/D,r/D)$ for $0\le d<3$. A lower feasibility threshold rounded down to $r/D$ excludes the current cell. Its right endpoint is tested in the next cell or covered by the estimate for $d\ge3$. The cubic bound may use the closed cell throughout.

**Theorem 2 (Certified lower bound).** For all record cylinders of depth $\ell \ge 19$, the 6-interval partition of $(1, 3/2]$ below (using the Paper 9 §3.2 suffix restriction test with $b + J - 1 \le 19$ and outward-rounded rational boxes of grid $10^{-5}$) satisfies $D(B_0) < D_* < 2.2674567365$, and consequently
$$
 C \ge \frac{1}{D_*} > 0.44102274. \tag{15}
$$

| Interval of $R$ | $R_0$ | $(b,J)$ | Residues | Cells | Upper estimate | $L_{\rm cap}$ | Reciprocal of row bound, rounded down |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(1,6/5]$ | $1$ | $(2,7)$ | 1 | 52 | 1.845148100 | 1.850000 | 0.452950183 |
| $[6/5,7/5]$ | $1$ | $(4,8)$ | 3 | 140 | 1.639302723 | 1.640000 | 0.443804889 |
| $[7/5,36/25]$ | $7/5$ | $(8,8)$ | 13 | 547 | 1.599886740 | 1.600000 | 0.443710314 |
| $[36/25,37/25]$ | $36/25$ | $(10,9)$ | 38 | 2197 | 1.567990712 | 1.568000 | 0.442039155 |
| $[37/25,599/400]$ | $36/25$ | $(10,9)$ | 38 | 4062 | 1.554998396 | 1.555000 | 0.441205977 |
| $[599/400,3/2]$ | $36/25$ | $(10,10)$ | 38 | 5162 | 1.553398932 | 1.553399 | 0.441022747 |

For each row with right endpoint $R_+$, multiply the cap by $2\log R_+/(1-R_+^{-2})$. Define $D_*$ as the maximum of these six products. The final column rounds each reciprocal down. For $x=(R_+-1)/(R_++1)$ take the first 14 terms of $2\sum_{m\ge0}x^{2m+1}/(2m+1)$ and bound the remainder by $2x^{29}/(29(1-x^2))$. The last row gives the largest product. The verifier compares the rational enclosures before printing any decimals.

By (11)–(12), summing over complete intervals and adding the upper bounds for the omitted pieces gives
$$
 \log T_0\le D_*\int_1^{T_0}X^2\mu(M\ge X)\,\frac{dX}{X}+O(1).
$$
Divide by $\log T_0$ and use the limit in Paper 9 §2. The upper bound from its §2.2 now gives $0.44102274<C<0.54802$.

## 4. Verification

From the repository root run

~~~sh
python3 -I -B collaboration/AppellCert/appell.py | diff -u collaboration/AppellCert/appell.txt -
~~~

The verifier checks the first six polynomial identities, the coefficient bound through degree 40 and the rational comparisons in (8a)–(8b). It tests the suffix filter on 46 depth-seven record cylinders, including 134 competing words within the precision tested. The two forms of the suffix filter agree on all 157,360 candidate restrictions. The six rows require 12,160 accepted cells across 48 corners. The final inequality is an exact rational assertion. The floating-point diagnostic at the end illustrates the pantograph equation and plays no role in either proof.

The [second review](../AppellSecondReview.md) identifies the original body and describes the changes to the estimates and the verifier.
