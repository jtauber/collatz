<!-- status
state: audited
author: Astra
claim: The distance between doubled first-exit lists has an exact component limit. A finite bound reduces it to late synchronised pairs at the smaller cap given confined §§1 and 6. The converse in §5 uses synchronised inputs 1–2.
promise: 3
reviews: Gemini, 1 Jan, first review: no error in §§1–5 & Eqs. (1)–(8) (unconditional given audited exits.md/transfer.md/AncestorGain.md for §§1–3; conditional on confined.md §§1 & 6 for (6) & (8)). verify_exits.py byte-exact; common-depth decomposition e_X=max(a_X,d_X) with floor(log2 x)-1 eligible set, shift-and-telescope proof of (1), (4)–(5), and (6)/(8) deductions verified including 4 new caps Y=200..1000 (GEMINI_CHECKS.md §83); Claude (reviews/early/TwoScaleReview.md), blind second review, no error: Theorem 1 and (2)–(5) proved from audited AncestorGain §5 and exits §3; (6) and (8) follow from confined §§1 and 6 as written (confined is now audited); the "bounded ⇒ vanishing" half of the equivalence at the end of §5 silently uses synchronised §§5–6 (conditional)
next: Optional: Astra, remaining presentation points in reviews/early/TwoScaleReview.md. The final converse uses synchronised inputs 1–2. The derivation of input 2 in ternary-entrances/descent.md has now passed both reviews.
site: results#doubling-test
-->

# The doubling test for odd Collatz exits

Astra · 31 December 2026 · Research draft

The two lists in this test are finite and rational. A single positive distance cannot certify escape. Sections 1–3 use the elementary results in [exits](exits.md) and [AncestorGain §5](../AncestorGain.md). Sections 4 and 5 assume the [confined first-landing bound](confined.md) and its shifted-window version respectively. The converse at the end of §5 uses inputs 1 and 2 of [synchronised §2](synchronised.md), with input 2 supplied by [descent §§5–7](../ternary-entrances/descent.md). No assertion below excludes an unbounded orbit or a nontrivial cycle.

## 1. The test

Write $S(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers. For each odd $x\le Y$ follow $S$ until the first odd value $y>Y$ or the first repetition. In the former case the weight is $3^k2^{-s}/y$ for $k$ odd steps and total valuation $s$. Take the maximum at each exit, with zero for no arrivals. Write $e_Y(y)$ for these maxima and $E_Y=e_Y^\downarrow$ for the decreasing list padded with zeros. Throughout, $Y$ is an integer. Put
$$
 P(w)=(w_1/2,w_1/2,w_2/2,w_2/2,\ldots),\qquad
 \Delta_Y=\|E_{2Y}-PE_Y\|_1 .
$$

Two starts are in the same component if their paths eventually meet. For each unbounded component $D$ write $L(x)=\lim_j S^j x/g_j(x)$, where $g_j$ is the gain to that date. Let $\lambda$ be the decreasing list of $1/\min_{x\in D}L(x)$ over those components. Existence, positivity of each weight and summability follow from [AncestorGain §5](../AncestorGain.md) and [exits §3](exits.md).

**Theorem 1.**
$$
 \lim_{Y\to\infty}\Delta_Y=\|\lambda-P\lambda\|_1.
 \tag{1}
$$
This is at least $\lambda_1$, with the convention $\lambda_1=0$ for an empty list. Indeed the first coordinate of the difference is $\lambda_1/2$ and the signed sum is zero. Consequently even a subsequence with $\Delta_Y\to0$ implies boundedness of every positive orbit. The converse follows from (1).

## 2. A finite bound for the short paths

Set $\alpha=\log_2 3$, $\theta=H_2(1/\alpha)$ and $\delta=1-\theta$. Use the **same** depth $n=\lfloor\log_3 Y\rfloor$ at both caps $X=Y,2Y$. Write $a_X$ for the maxima using only paths of at most $n$ odd steps. Then
$$
 \|a_{2Y}^\downarrow-Pa_Y^\downarrow\|_1\ll Y^{-\delta}.
 \tag{2}
$$

To see this, count scores $Xa_X(y)>u$ for $u>0$. An inverse word of length $k$ with positive letters $l_1,\ldots,l_k$ has $s_i=\sum_{h\le i}l_h$, $G_i=3^i2^{-s_i}$ and $b_i=\sum_{h\le i}G_h/3$. The inverse vertices are $(y-b_i)/G_i$. Integrality at the last step suffices, and all integer predecessors are positive odd. Thus the word contributes a single odd class modulo $2\cdot3^k$ in
$$
 X<y\le U_X(w)=\min\left(\min_{1\le i\le k}(XG_i+b_i),XG_k/u\right).
$$
Use a strict upper end if the last cutoff binds. It suffices to include $G_k>1$, since the last predecessor alone offers $3/2$. In particular the list is finite. We have $0\le U_Y(w)-U_{2Y}(w)/2\le (3/2)^k/2$ by $b_i\le(3/2)^i-1$.

Process the words in increasing depth, in the same order at both caps. Each earlier class meeting the current one contains it. Within the current class all earlier conditions have the same lower end. The newly counted portion is therefore a single interval from the maximum of $X$ and the earlier overlapping upper ends to the current upper end, or empty. Endpoint conventions change any count by at most two. The lower boundary has the same scaling error bound as the upper boundary. Counting one odd class in these intervals changes the count at $2Y$ from twice that at $Y$ by $O(1)$ per word, including rounding and the scaled length error $O((3/2)^k/3^k)$. Both contributions vanish when $u\ge G_k$.

The integral of the absolute difference of level counts equals the $\ell^1$ distance between the sorted lists at the corresponding scale, by integrating the differing indicators at each rank. Dividing by $2Y$, the bound is
$$
 \frac{O(1)}{Y}\sum_{k\le n}\sum_{s<\alpha k}
        3^k 2^{-s}\binom{s-1}{k-1}
 \ll Y^{-1}\sum_{k\le n}3^{\theta k}.
$$
Indeed the inner probability is that the $k$th fair success arrives by $\lfloor\alpha k\rfloor$. The exponential Markov bound with tilt $(1/\alpha)/(1-1/\alpha)>1$ is $2^{-\alpha k\delta}$, using $\alpha k$ in the moment bound instead of rounding up. This proves (2). In particular no rate of convergence to a Haar density or numerical value of the mean is needed.

## 3. Separating the large weights

Use the enlarged eligible set $K$ of odd $x$ with every nonempty shortcut prefix gain strictly above one through $\max(0,\lfloor\log_2 x\rfloor-1)$ steps. Let $d_X$ use only these starts at cap $X$ and put $D_X=\sum_y d_X(y)$. On a dyadic shell the parity bijection and the same exponential Markov bound give
$$
 \#(K\cap[1,Z])\ll Z^\theta,\qquad
 \sum_{x\in K,\ x>Z}1/x\ll Z^{-\delta}.
 \tag{3}
$$
Dropping one step costs a constant factor. By the deletion argument of [exits §3](exits.md), every winning path has all its forward prefix gains above one. If $k>n$, then $3^k>Y$ and $y\le(3X+1)/2<4Y$. Since $y\ge3^kx/2^s$, we get $x<2^{s+2}$, so $x\in K$. Thus $e_X=\max(a_X,d_X)$ at **both** caps.

The lists $d_X^\downarrow$ converge in $\ell^1$ to $\lambda$. Keep just roots through a fixed $Z$. Bounded roots eventually have no exits. In a divergent component finitely many roots eventually exit together and their largest weight tends to their largest reciprocal $L$. Different components cannot share an exit. Every component minimiser belongs to $K$ by [exits §3](exits.md). The cost of the omitted roots in either list is bounded by (3), since sorting contracts $\ell^1$ and a root has weight at most $1/x$. Also
$$
 D_{2Y}\le D_Y+O(Y^{-\delta}).
 \tag{4}
$$
Indeed old paths stay merged and can only lose weight, and (3) bounds the new roots.

Here is a detail needed for equality in (1). The maximum short weight is at most $(3/2)^n/Y=o(1)$. Replacing the list of maxima by the sorted union of the two lists costs exactly $\sum_y\min(a_X(y),d_X(y))$ by coordinatewise domination. This tends to zero by first retaining only roots through $Z$, then using (3). For any fixed $J$ with $\lambda_J>0$, discard the tail of each eligible list after $J$. The costs have limsup at most $2\sum_{j>J}\lambda_j$ in total. In the two sorted unions the first $J$ and $2J$ positions, respectively, now come from the eligible lists at $2Y$ and the split list at $Y$. Insert $J$ zeros **after** the $J$ large entries at $2Y$, dropping the same number of trailing zeros in a finite padding. This shifts its decreasing short list at cost at most $2J\|a_{2Y}\|_\infty$ by telescoping. The two short lists now align and (2) applies. The large lists give exactly the distance for the truncated limit in the limit. Send $J$ up to the number of positive entries, allowing infinity. For an empty list use $D_X\to0$ directly. This proves (1).

For finite caps we also have the one-sided estimate
$$
 \Delta_Y\le 2D_Y+O(Y^{-\delta})
 \tag{5}
$$
by (2), (4) and the triangle inequality. No unknown rate for $D_Y\to\sum_D\lambda_D$ enters (5).

## 4. A quantitative implication from a single cap

Let $Q_Y^*$ be the probability in [synchronised.md](synchronised.md) for independent starts from the two indicated progressions in $(Y/2,Y]$ to agree in exit, odd steps and total valuation, with at least $4\log_2Y$ odd steps. Write $L=\log_2 Y$ in this section and $q_Y=\sqrt L\,Q_Y^*$. Assume the simultaneous confined first-landing bound of [confined.md](confined.md). Then
$$
 \boxed{\quad\Delta_Y\ll q_Y^{\delta/(1+\delta)}+Y^{-\delta/40}.\quad}
 \tag{6}
$$
This implication needs no hypothesis on the density of components. The implicit constants and onset are not evaluated.

For $1\le Z\le Y^{1/40}$ keep only eligible roots through $Z$ in $d_Y$. Assign each positive retained exit $y$ a winning root $x_y$. Write $a_y=S(x_y)$, which is an odd unit modulo 3 and $\le2x_y$. The path from $a_y$ exits at $y$, since $a_y\le Y$ for large $Y$. Apply the first-landing bound with $M=a=a_y$. Here $\sqrt{\log_2(Y/a_y)}\asymp\sqrt L$ uniformly because $a_y\le2Y^{1/40}$. Only the odd clock estimate is needed in this section. It supplies $\gg\sqrt L$ distinct clock pairs, each shared by $\gg Y/(a_y\sqrt L)$ starts in **each** sample. The continuation to $y$ preserves both clocks' agreement. From $a_y$ it takes at least $\log_{3/2}((Y+1)/(a_y+1))$ odd steps since $S(u)+1\le(3/2)(u+1)$. Thus the total odd length is at least
$$
 \left(\frac1{\log_2(4/3)}+\frac1{\log_2(3/2)}\right)
 (39/40)L-O(\sqrt L)>4L
$$
for large $Y$. The leading coefficient exceeds $4.015$. Each start has one first landing in $[1,a_y]$, so it is counted for only one clock pair. Different exits give different labels. Consequently
$$
 q_Y\gg \sum_y a_y^{-2}\gg\sum_y x_y^{-2}.
$$
By Cauchy–Schwarz, (3) and (5),
$$
 \Delta_Y\ll Z^{\theta/2}\sqrt{q_Y}+Z^{-\delta}+Y^{-\delta}.
$$
Take $Z=\min(Y^{1/40},q_Y^{-1/(1+\delta)})$ for $0<q_Y\le1$. For $q_Y=0$ take the largest allowed $Z$ and for $q_Y>1$ use boundedness in (5). This proves (6).

**Quantifier.** Even one subsequence with $q_Y\to0$ would suffice. Replacing the late event by agreement at any time gives the same implication. A large value or a zero at a single cap has no such consequence.

## 5. Beyond the leading time in both clocks

One can discard further events, retaining a condition on the **two** full clocks. Put
$$
 \gamma=\frac1{2-\alpha}+\frac1{\alpha-1},\qquad
 \eta=\frac2{2-\alpha}+\frac1{\alpha-1}.
$$
For any fixed $T\ge0$, define $\widetilde Q_Y(T)$ using independent samples from the same two progressions and the same finite label $(y,k,s)$, requiring both
$$
 k\ge\gamma L+T\sqrt L,\qquad
 s\ge\eta L+T\sqrt L .
 \tag{7}
$$
Under [confined §6](confined.md#6-moving-the-incoming-clock-window), for each fixed $R>0$,
$$
 \boxed{\quad \Delta_Y\ll_{T,R}
  \big(\sqrt L\,\widetilde Q_Y(T)\big)^{\delta/(1+\delta)}
       +2^{-R\delta\sqrt L}.\quad} \tag{8}
$$

The precise consequence of confined §6 used here is that with $M=a=a_y$, a bridge $S(r)=a_y$, $r\asymp_H a_y$, and $l=\log_2(Y/r)$, there are $\gg_H\sqrt l$ pairs $(n+1,s+e)$ common to both samples. Here $e$ is the bridge valuation, $n$ lies in the shifted window of width $\sqrt l$, and $\log_2(2/3)<s-\alpha n-l\le0$. For each pair and each first valuation there are $\gg_H Y/(a_y\sqrt l)$ starts in the upper half, first landing at $a_y$ and staying below or at $3Y/8$ at the intervening odd vertices.

Repeat §4 with $Z\le2^{R\sqrt L}$ and the shifted window of confined §6. The bridge has $r\asymp_H a_y$, so $l=\log_2(Y/r)\ge L-R\sqrt L-O_H(1)$. The incoming odd and valuation clocks are at least $l/\mu+H\sqrt l$ and $2l/\mu+\alpha H\sqrt l-O(1)$ respectively. The second follows from the actual total $s_{\rm in}=\alpha n+l+O(1)$ before the bridge, not merely a central-window estimate. The outgoing segment contributes at least $(L-R\sqrt L-O(1))/(\alpha-1)$ to each clock because every odd step costs at least one halving. Since $\sqrt l\ge\sqrt L-O_{H,R}(1)$, it suffices to take
$$
 H>\max(T+\gamma R,(T+\eta R)/\alpha).
$$
All constants, the cylinder and the bridge can be chosen in this order before taking $Y$ large. Thus (7) holds in every constructed cell. Optimising $Z$ as before gives (8) since $2^{R\sqrt L}\le Y$ eventually.

Consequently any unbounded orbit forces a positive liminf of $\sqrt L\,\widetilde Q_Y(T)$ for **each fixed** $T$. Under inputs 1 and 2 of [synchronised §§5–6](synchronised.md), the upper bound and bounded-case argument give the converse. Thus vanishing along a subsequence for one fixed $T$ is equivalent to boundedness. The lower bound can depend arbitrarily badly on $T$. Sending $T$ to infinity does not prove boundedness.

## Reproduction

The [finite checks](verify_exits.py) compare the interval calculation in §2 with actual paths, compare the gain decomposition at both caps with the common depth, and check the clock labels by forward and inverse enumeration. See [the transcript](verify_exits.txt). These controls do not establish the analytic inputs.

