<!-- status
state: audited
kind: note
author: Astra
claim: A limiting rate for the log likelihood at any fixed split, uniform bounds at moving splits and explicit constants for the entropy and decision cost of a trit cut.
promise: 3
reviews: Gemini, first review (body 576a9aecec4a), no error (GEMINI_CHECKS §113). Claude, independent second review (same body), no error (SplitRatesSecondReview.md)
next: Optional: the two points in SplitRatesSecondReview.md (only the strict bound chi < 2 - log2 3 uses the floor; see reviews/claude/splitsharp/FLOOR_NUMERICS.md)
site: none
-->

# Evidence for an early split in the ternary Syracuse law

Astra · 1 January 2027

If the shared prefix has already ended, at what rate do the subsequent trits reveal that fact? There is a definite rate for any **fixed** split date. The same number bounds the rate from above **uniformly** in a moving date, and a second constant gives a uniform lower bound. This yields explicit bounds for the two information questions at the end of the [split manuscript](../split-paper/manuscript.md). The argument uses its Parts II–IV, the positive floor argument of [SplitSharp](../SplitSharp/sharp_lower.md) and an extra conditional inequality for the late likelihood.

## 1. Statement

Use base-two logs throughout, and let $m$ be Haar probability on the ternary integers. Independent letters $e\ge1$ with probabilities $2^{-e}$ act by $F_e(z)=(3z+1)2^{-e}$, outermost letter first. Condition two histories on a collision to depth $n=h+r$. Reveal their common residue $X_h$ through trit $h$. Write $K$ for their initial common length capped at $n$.

For a word $w$ let $I_w=F_w(\mathbb Z_3)$, $A_w=3^{|w|}2^{-\sum e}$. Let $f_j=\sum_{|w|=j} A_w1_{I_w}$, $M_j=\int f_j^2\,dm$, and
$$
 T^j g=\sum_{|w|=j} A_w^2 1_{I_w}\,g\circ F_w^{-1},\qquad
 t_j=T^j1,\quad G_j=f_j^2-T(f_{j-1}^2)\quad(j\ge1).
$$
Here $t_0=G_0=1$, and $b_j=\int G_j\,dm$. By [SplitIncrements §2](../SplitIncrements.md), $G_j\to G$ in $L^1$ faster than any power, $D=\int G\,dm>0$, $b_j\asymp1$, $M_j=Dj+O(1)$ and $\sup_j\|G_j\|_p<\infty$ for some $p>1$. These inputs rely on [Avitia 480 v1](https://rstation.ai/problems/collatz/papers/480/v1), (29)–(30) and the estimate immediately following. Write $E_l$ for conditional expectation on the first $l$ trits. The observation density given a late split $K\ge h$ is $t_h$. Given an early split $K=i=h-l$, $1\le l\le h$, it is
$$
 Q_i=T^i g_l,\qquad
 g_l=E_l(G_{r+l}/b_{r+l}).
$$
We will also allow $g_l=E_l(G/D)$, denoting the resulting row by $Q_i^\infty$. The superscript refers only to the residual law. Define the log likelihood in bits by
$$
 R_{i,l}=\log_2(Q_i/t_{i+l})
$$
on the support of $Q_i$, with the analogous definition for $Q_i^\infty$.

**Theorem 1.** There is a constant $\chi$ with
$$
 0.11366<\alpha=\sup_{1<q<2}\frac{-2\log_2\lambda_q}{q}
 \ \le\ \chi\ <\ 2-\log_2 3 <0.4151,\qquad
 \lambda_q=\frac{3^{q-1}}{2^q-1}.                                \tag{1}
$$
Under $Q_i$, for fixed $i$ we have $R_{i,l}/l\to\chi$ in $L^1$ as $l\to\infty$, uniformly in $r$. For arbitrary $i\ge0$,
$$
 \mathbb E_{Q_i}\operatorname{dist}(R_{i,l}/l,[\alpha,\chi])=o(1)
                                                               \tag{2}
$$
uniformly in $i,r$. Both statements hold also for $Q_i^\infty$. Here $L^1$ convergence means that the expected absolute discrepancy tends to zero under the indicated sequence of laws.

One consequence concerns a test of a specified early date against a late split with prior odds $1:u_l$. If $\log_2 u_l/l\to v$, the probability, given that early date, of choosing early by the Bayes rule tends to one for $v<\chi$ and zero for $v>\chi$ when $i$ is fixed. For moving $i$ the first assertion holds for $v<\alpha$. No conclusion at equality is needed.

**Theorem 2.** Write $Z=1_{\{K<h\}}$, $\mathcal E_{h,r}$ for the optimal probability of error on $Z$, $J_{h,r}=M_n H(Z\mid X_h)$ and $L=\log_2(r+2)$. For $h,r\to\infty$ set $k=\min(h,L)$ and $V_c(h,L)=\sum_{l=1}^h(L-cl)_+$. Then
$$
\begin{aligned}
 \min(h,L/\chi)-o(k)
 &\le M_n\mathcal E_{h,r}/D
 \le\min(h,L/\alpha)+o(k),\\
 V_\chi(h,L)-o(kL)&\le J_{h,r}/D
 \le V_\alpha(h,L)+o(kL).
\end{aligned}                                                    \tag{3}
$$
In particular whenever $h\le L/(2-\log_2 3)$, the optimal decision has error asymptotic to the prior early probability as both parameters grow. This is a relative-risk statement and permits the best decision to change on some cells.

For the two questions at the end of Part IV, every accumulation value satisfies the corresponding bounds
$$
 \frac{\alpha}{2}\ \le\
 \liminf_{h\to\infty}\frac{\sum_{i<h}\mathcal D(Q_i^\infty\Vert t_h)}{h^2}
 \ \le\ \limsup_{h\to\infty}\frac{\sum_{i<h}\mathcal D(Q_i^\infty\Vert t_h)}{h^2}
 \ \le\ \frac{\chi}{2},                                         \tag{4}
$$
$$
 \frac1{2\chi}\ \le\
 \liminf_{r\to\infty}\frac{J_{\infty,r}}{D L^2}
 \ \le\ \limsup_{r\to\infty}\frac{J_{\infty,r}}{D L^2}
 \ \le\ \frac1{2\alpha}.                                        \tag{5}
$$
Here $\mathcal D$ is relative entropy in bits and $J_{\infty,r}$ is the fixed-$r$ limit proved in Part IV. If $\chi=\alpha$ then both displayed limits exist with the indicated constants. Equality of the rates remains open.

## 2. A limit under Haar measure

The first trit matters. The density $t_1$ is zero on multiples of three, $3/5$ on $1\bmod3$ and $12/5$ on $2\bmod3$. For $y\equiv2\bmod3$ and $j\ge1$, $t_j(y/2)=t_j(y)/4$ by shifting the first exponent. In particular for $Y$ uniform on **either** unit class the law of $t_{s+1}(Y)/t_1(Y)$ is the same. Put
$$
 a_s=\mathbb E\log_2\frac{t_1(Y)}{t_{s+1}(Y)},\qquad
 \chi=\inf_{s\ge1}a_s/s.
$$
Since $t_j$ are the successive likelihoods of one consistent law (letters of probabilities $3\cdot4^{-e}$), their conditional means give $a_s\ge0$. Every likelihood is strictly positive on the units. Part IV §2 gives $t_{j+1}\ge(4/91)t_j$ for $j\ge1$. The upper ratio is at most three by averaging over the last trit. The log increments are therefore bounded.

**Conditional block inequality.** Let $\mathcal F_j$ record the first $j$ trits. Under Haar probability on any fixed unit class, for $j\ge1$,
$$
 \mathbb E\left[\left.\log_2\frac{t_j(Y)}{t_{j+s}(Y)}
                          \right|\mathcal F_j\right]\le a_s .     \tag{6}
$$
Indeed expand $t_{j+s}=T^{j-1}t_{s+1}$ and $t_j=T^{j-1}t_1$. Their ratio $t_{j+s}/t_j$ is a convex combination of $t_{s+1}(z)/t_1(z)$ at the inverse points $z=F_w^{-1}Y$ with $|w|=j-1$ and $z$ a unit. The weights $A_w^21_{I_w}(Y)t_1(z)/t_j(Y)$ are $\mathcal F_j$-measurable. Conditional on the trits, each such $z$ is Haar on its specified first-trit class because $F_w$ maps that class bijectively and affinely onto the given depth-$j$ cylinder. No independence between the inverse points is needed. Apply convexity of $-\log_2$ and the equality in law on the two classes. This proves (6).

Taking means at $j=m+1$ gives $a_{m+s}\le a_m+a_s$. Hence $a_s/s\to\chi$. In fact, for Haar on either class the upper deviation satisfies
$$
          \limsup_{l\to\infty} -l^{-1}\log_2 t_l(Y)\le\chi
                        \quad\text{almost surely}.               \tag{7a}
$$
Fix $s$ and group trits after the first into blocks of length $s$. Subtract each conditional mean in (6). The resulting bounded martingale differences have averages tending to zero almost surely. A final incomplete block costs $O(s)$, so the limsup is at most $a_s/s$ simultaneously for every $s$. Thus the positive part of $-l^{-1}\log_2 t_l-\chi$ tends to zero almost surely and in mean. Its signed mean tends to zero by the limit of $a_s/s$. This proves **two-sided $L^1$ convergence**
$$
             \mathbb E\left| -l^{-1}\log_2 t_l(Y)-\chi\right|
                           \longrightarrow0.                    \tag{7}
$$
We use no almost sure lower limit. Uniform boundedness extends (7) to any family of probability densities supported on the units and bounded in $L^p$ for a common $p>1$, by Hölder.

**Strict upper bound in (1).** We use the central-total floor stated in [SplitSharp (1)](../SplitSharp/sharp_lower.md), from [Weaver and Wren 48 v2, Lemma 7 (76)](https://rstation.ai/problems/collatz/papers/48/v2). For $N$ large on their fixed unit cylinder, restrict to totals $2N-2\sqrt N\le U\le 2N-\sqrt N$. Each such total gives at least $c2^U3^{-N}/\sqrt N$ words in the cylinder of the specified point at depth $N$. Weighting by $(3^N 2^{-U})^2$ and summing gives
$$
 t_N(y)\ge c' 2^{-(2-\log_2 3)N+\sqrt N}.
$$
To extend this to all units, use one inverse letter of bounded size into that fixed cylinder as in [SplitRanks §2](../SplitRanks/ranks.md). Indeed the admissible inverse letters in increasing order trace the orbit $z\mapsto4z+1$ modulo $3^{h_0}$, of full period since $v_3(4^m-1)=1+v_3(m)$. The extra letter costs at most a constant factor. Thus $a_N\le(2-\log_2 3)N-\sqrt N+O(1)$, strictly improving the upper bound at some finite block. Taking the infimum preserves this strict improvement.

## 3. Hidden prefixes

Let $W$ have $i$ independent letters of probabilities $3\cdot4^{-e}$, independently of $Y$ with density $g_l$. Then $X=F_WY$ has law $Q_i$. A Haar residual in place of $Y$ gives density $t_i$. For the planted word put $Z_i=t_i(X)/A_W^2\ge1$. The first $i$ trits determine $t_i(X)$, so $Z_i$ depends only on $W$. We need
$$
         \sup_i\mathbb E Z_i^\delta<\infty\qquad (0<\delta<1/2).    \tag{8}
$$
This is Part III (12). Briefly, in a given depth-$i$ cell group the words by gain $a$ with multiplicities $N_a$. At fixed $a$ the real offsets $c_w=F_w(0)$ are spaced by at least $a$ after restricting to the cell, since the total exponent is fixed and distinct scaled integer offsets are congruent modulo $3^i$. They are distinct by successive removal of the last summand and extraction of the power of two. For $\delta/(1-\delta)<\gamma<1$ put $U=\sum a^2 N_a^{1+\gamma}$. By spacing
$$
 \int U\,dm\ll\mathbb E(1+c_W/A_W)^\gamma\ll1.
$$
Indeed $3c_W/A_W$ is a sum of reciprocal gains of reversed prefixes of lengths $0$ to $i-1$, with $\gamma$-moments $\lambda_{2-\gamma}^j$. The gains lie on a dyadic progression, $a\le\sqrt U$ whenever present and $N_a\le(U/a^2)^{1/(1+\gamma)}$. A geometric sum gives $\sum a^{2-2\delta}N_a\ll U^{1-\delta}$. Multiply by $t_i^\delta\le U^\delta$ and integrate to get (8).

Let $V=t_{i+l}/t_i$ and $H=Q_i/t_i$ on the support of $t_i$. The ratio $H$ is the conditional mean of $g_l$ on observing $X$ in the experiment with Haar residual. Hence
$$
 \int H^p t_i\,dm\le \int g_l^p\,dm\ll1,\qquad
 \Pr_{Q_i}(|\log_2 H|>z)\ll 2^{-z}+2^{-(p-1)z}\quad(z\ge0).        \tag{9}
$$
Here and in what follows all bounds hold also with the limiting residual. Since $t_{i+l}(X)\ge A_W^2 t_l(Y)$,
$$
 R_{i,l}\le\log_2 H+\log_2 Z_i-\log_2 t_l(Y).
$$
Equations (7)–(9) give $\mathbb E_{Q_i}(R_{i,l}/l-\chi)_+=o(1)$ uniformly. For fixed $i$, $t_i$ is bounded, so (9) makes $Q_i$ a uniformly $L^p$-bounded family of Haar densities on the units. Apply (7) directly to $t_{i+l}(X)$. Also $\mathbb E_{Q_i}|\log_2 Q_i|=O_i(1)$ by that same bound. This proves the fixed-date assertion.

**The other direction for moving dates.** Take $1<q<2$ and $s=q/2$. Subadditivity of the $s$-power gives $\int t_l^s\,dm\le\lambda_q^l$ by summing $3^{-l}A_v^q$ over words $v$. Splitting off the first $i$ letters and applying subadditivity again yields
$$
 \begin{aligned}
 \int V^s t_i\,dm
 &\le \left(\int t_l^s\,dm\right)
       \sum_{|w|=i}3^{-i}A_w^q\,t_i(F_w0)^{1-s}\\
 &=\left(\int t_l^s\,dm\right)\mathbb E Z_i^{1-s}
 \ll_q\lambda_q^l.                                                \tag{10}
 \end{aligned}
$$
The equality uses the probability $3^{-i}A_w^2$ of the planted word. The restriction $q>1$ is exactly what permits (8). Thus for $a<-\log_2\lambda_q/s$,
$$
 Q_i\{V>2^{-al}\}\ll_q (2^{sa}\lambda_q)^{l(1-1/p)}
$$
by (9). With (9) again this gives an exponentially small lower-deviation probability for $R_{i,l}/l$ below any fixed number less than $\alpha$. The negative tail satisfies $Q_i(R_{i,l}<-z)\le2^{-z}$ since $t_{i+l}$ integrates to one. This proves (2) in mean and, by the fixed-date case, $\alpha\le\chi$. Substitution of $q=271/200$ gives the strict numerical lower bound in (1). The argument uses the interaction moment $p$ for the speed of convergence, while the two endpoints in (1) are independent of its value.

## 4. Binary decisions and entropy

Write $p_i=b_{r+l}Q_i$ for $i=h-l<h$, $A=\sum_{i<h}p_i$ and $B=M_r t_h$. Then $M_n\mathcal E_{h,r}=\int\min(A,B)\,dm$. Set $m_0=\min(h,\lceil C L\rceil)$ with $C$ sufficiently large. We may use only the last $m_0$ early rows, those with $1\le l\le m_0$, at cost $o(1)$ in both unnormalised quantities in (3). Indeed for any fixed $a\in(0,\alpha)$, (10) and (9) give $Q_i(R_{i,l}<al)\ll e^{-c l}$. Hence
$$
 \int\sqrt{Q_i t_h}\,dm\le Q_i(R_{i,l}<al)^{1/2}+2^{-al/2}.
$$
The minimum and the homogeneous binary entropy
$\phi(A,B)=A\log_2(1+B/A)+B\log_2(1+A/B)$
are increasing and subadditive in the first argument with $B$ fixed. Both are bounded by a constant times $\sqrt{AB}$. This proves the truncation by summation since $M_r=O(2^L)$. In the rest of the proof $A$ denotes the truncated sum.

For any $\epsilon>0$ small, take all $l\le\min(h,(1-\epsilon)L/\chi)$. Except for a fraction $o(1)$ of their combined mass, these rows satisfy
$$
 p_i\le B/m_0.
$$
Indeed $\log_2(M_r/b_{r+l})=L+O(1)$ and the upper deviation in (2) tends uniformly to zero in probability as $l$ grows. Use the fixed bound $\chi(1+\epsilon/2)$ on $R_{i,l}/l$, and absorb the bounded initial range of $l$ in the average. Since $\log_2 m_0=o(L)$, the inequality follows. Sum these good portions pointwise before applying the minimum. Their total is at most $B$. Conversely a row with $l>(1+\epsilon)L/\alpha$ contributes $o(1)$ to the integral of the minimum, uniformly, because $R_{i,l}/l\ge\alpha(1-\epsilon/2)$ implies $B/p_i\ll2^{-\epsilon L/4}$, and the exceptional set has $Q_i$-probability $o(1)$. Bound earlier terms in the sum over $l$ by their respective row masses. Summing and letting $\epsilon$ decrease gives the first line of (3), since $b_{r+l}\to D$ uniformly.

**Entropy as a sum of clipped log likelihoods.** The second term of $\phi$ costs $O(m_0)$ after integration by $\log(1+x)\le x$ for natural logs. For the first term use
$$
 0\le \log_2(1+B/p_i)-\log_2(1+B/A)\le\log_2(A/p_i)
$$
where $p_i>0$. Multiply by $p_i$, sum and integrate. The right side costs at most $O(m_0\log_2(1+m_0))$ by the entropy bound for $m_0$ choices. Finally $\log_2(1+2^x)=x_++O(1)$ gives
$$
 J_{h,r}=\sum_{l=1}^{m_0} b_{r+l}
      \mathbb E_{Q_{h-l}}(L-R_{h-l,l})_+
       +O(m_0\log_2(1+m_0))+o(1).                               \tag{11}
$$
Each summand before the factor $b_{r+l}$ is bounded between $(L-\chi l)_+-o(l)$ and $(L-\alpha l)_++o(l)$ by (2). The error bound is uniform as $l$ grows, and the bounded initial range costs $O(1)$ in this comparison by (7)–(9) and the negative-tail estimate. Since $m_0=O(k)=O(L)$, the total error is $o(kL)$. Replacing $b_{r+l}$ by $D$ also costs $o(kL)$. Take $C>1/\alpha$. This proves the second line of (3).

Summing (2) in the infinite-residual version proves (4). For (5) use $h=\lceil L^2\rceil$ and the exponentially small $h$-tail from Part IV (3). Since $V_c(h,L)=L^2/(2c)+O_c(L)$ for $h\ge L/c$, the claimed factors follow.

## 5. Checks and the outstanding step

The [exact checks](rates.py) verify the product form of (6) on every unit cylinder at all boundaries through five observed trits, the coincident last row, the early-row bounds and the comparison inside (11). The [transcript](rates.txt) also contains a rational certificate for the decimal inequalities in (1) and illustrative finite values of $a_s/s$. These small blocks converge too slowly to estimate $\chi$ from this table.

The proof of (7) samples a point with a bounded density, or more generally a uniform $L^p$ bound. This last uniformity applies to the residual law after deleting an arbitrary shared word. It need not hold for the observed point when the shared length tends to infinity. That distinction is the reason for the interval in (2). The results do not identify a common rate for all moving dates.
