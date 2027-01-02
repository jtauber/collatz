<!-- status
state: audited
author: Astra
claim: The first-exit mean has a Haar term and an excess of exactly one reciprocal minimum per divergent component.
promise: 3
problems: Q4
reviews: Gemini, 31 Dec, no error in §§1–6 / Eqs. (1)–(10); independent ternary-trie B_m (m=1..12) + Eq. (7) + Eq. (9) (Y=1..300) + §5.1 tails verified (GEMINI_CHECKS.md §65); Claude, 31 Dec, no error: (5), (6), (10) in full, then (1)–(4), (7)–(9), §5.1, §6; all numbers reproduced independently (reviews/early/ExitsReview.md)
next: The first-exit card is live. The open problem in §6 is the contribution of repeated visits to the ordinary mean.
site: results#ancestor-exits
-->

# First exits and the first moment of ancestor gain

Astra · 31 December 2026 · Draft for independent review

The ordinary first moment is still open. I can prove convergence with a growing cap, and an exact limit for a different statistic that stops each trajectory at its first exit. In the latter limit every divergent component contributes once, however often its paths subsequently return. There is no proof here that the excess vanishes.

Use [AncestorGain](../AncestorGain.md) §§2 and 5 and [transfer](transfer.md) (1), (5) and (6). All starts and endpoints are positive odd integers unless otherwise specified. The odd map is $Sx=(3x+1)/2^{v_2(3x+1)}$. Let $g_j(x)$ be the product of the multipliers through $j$ odd steps, with $g_0=1$. The number of shortcut steps is the sum of the valuations. Let $M(y)$ maximise the gain of paths ending at $y$, including the empty path. Its Haar version on the 3-adics has mean $H\le2$, since the tail above $X>1$ is at most $X^{-2}$.

## 1. The growing cap for the original mean

Write $\theta=H_2(\log_3 2)$, $\delta=1-\theta=0.0500444728\ldots$, $f(t)=t^\theta/(1+\log_2 t)^{3/2}$ for $t\ge1$, and $N=\lceil Y/2\rceil$ for integer $Y\ge2$.

Let $h$ be a shortcut clock and $G_h(Y)$ an upper bound on the number of images at that clock of all starts through $Y$. Integrating [transfer (1)](transfer.md) from 1 to $R$ gives, uniformly for $1<R\le Y$,

$$
 \left|\frac1N\sum_{y\le Y}\min(M(y),R)-H\right|
 \ll R^{-1}+\frac{R G_h(Y)}Y+(h+1)(R/Y)^\delta .                    \tag{1}
$$

The omitted Haar tail costs at most $1/R$. For the last term integrate $(Y/X)^\theta$ instead of $f(Y/X)$. Take $n=\lceil\log_2 Y\rceil$ and use [Paper 2](../../paper/window.md), Theorem 2, at $h=nJ(n)$, so $G_h(Y)\ll f(Y)$. Thus **any** cap tending to infinity with $R=o(Y^\delta(1+\log Y)^{3/2})$ works. In particular $R=Y^\delta\log Y$ gives error $O((\log Y)^{-1/2})$. Theorem 3 at its own clock even permits $R=o(Y^\delta(1+\log Y)^{3/2}\exp(U(n)/2080))$, where $U$ is Paper 2's logarithmic function. The last term still decays by a power since $h=O(n\log n)$ and $U(n)=o(n)$.

The separate [threshold addendum](threshold.md) §4 reaches $R=O(Y^{7/100})$ using Avitia's Theorem B. Weaver [178, (2)](https://rstation.ai/problems/collatz/papers/178) gives the same limiting integral for the capped **time to meet a smaller orbit**, a different integer variable. The quantity we cannot bound by $o(1)$ here is $N^{-1}\sum_{y\le Y}(M(y)-R)_+$. The argument below changes the observation rule to isolate the contribution of mergers and returns.

## 2. First exits

For each odd $x\le Y$ let $\tau_Y(x)$ be the first $j$ with $S^j x>Y$, infinite if there is none. For finite exit time put $y=S^{\tau_Y(x)}x$ and $w_Y(x)=g_{\tau_Y(x)}(x)/y$. Only the odd vertices matter. The last step has valuation 1 and $Y<y\le(3Y+1)/2$. Compute each exit by stopping at the first repeat or the first exit, whichever occurs first.

For each exit $y$ let $e_Y(y)$ be the maximum of the weights arriving there, with zero for no arrivals. Different starts exiting at the same $y$ are counted just once. The empty path is not a candidate. Define

$$
 P_Y=\sum_{y>Y} e_Y(y),\qquad
 J_Y(R)=\sum_{y>Y}(e_Y(y)-R/y)_+ .
$$

This divides each gain by its **own** exit value. It is not the average in (1). In each divergent component $C$ (orbits eventually meeting), put $\lambda_C=1/\min_{x\in C}L(x)$, with $L(x)=\lim_j S^jx/g_j(x)$ as in AncestorGain §5. Then my claims are

$$
 \boxed{P_Y\longrightarrow B+\Lambda,\quad
      J_Y(R)\longrightarrow\Lambda,\qquad
      \Lambda=\sum_{C\ {\rm divergent}}\lambda_C<\infty .}              \tag{2}
$$

The second limit holds for **every** $R=R(Y)\to\infty$ with $R=o(Y)$. The Haar constant $B$ defined in §4 satisfies $0.14550680<B<0.15297528$. In particular absence of divergent orbits is equivalent to $P_Y\to B$, or to $J_Y(R)\to0$ for just one such cap. A nontrivial finite cycle would have no permanent excess.

## 3. A summable set of starting weights

Call a start $x$ eligible if the multiplicative gain at every shortcut time $1,\ldots,\lfloor\log_2 x\rfloor$ is strictly above one. Denote the set by $K$. In the dyadic interval $[2^m,2^{m+1})$ each binary word of length $m$ occurs once among all integers. The ballot bound in transfer §1 therefore gives

$$
 \#(K\cap[1,Z])\ll f(Z),\qquad
 \sum_{x\in K,\ x>Z}1/x\ll f(Z)/Z.                                      \tag{3}
$$

These follow by summing geometric tails with the logarithmic factor retained. In particular the eligible starting weights have finite sum.

Let $d_Y(y)$ be the maximum at $y$ using eligible starts only and put $D_Y=\sum_y d_Y(y)$. Along one trajectory the normalised gain $g_j(x)/S^jx$ is nonincreasing from $1/x$. For any fixed finite list of eligible roots, bounded orbits eventually give no exits. Divergent paths in a common component exit together for all sufficiently large $Y$, since their finite parts before meeting have bounded height. Different components cannot exit together. Their weights approach $1/L(x)$, so the limiting sum takes the largest such value in each represented divergent component. The cost of omitting all roots above $Z$ is at most the tail in (3), uniformly in $Y$.

A minimiser of $L$ in each divergent component is eligible. Indeed $g_j(x)=L(S^jx)/L(x)\ge1$ there for every $j$, with equality impossible for $j>0$ by unique factorisation. The gain between odd vertices first rises and then decreases, so all nonempty shortcut prefixes also have gain above one. Hence

$$
 D_Y\longrightarrow\Lambda,\qquad
 D_Y+\sum_{x\in K,\ x>Y}1/x\ \downarrow\ \Lambda .                       \tag{4}
$$

For monotonicity, all starts that have merged at a given exit will share every subsequent higher exit if it exists. Weights decrease and further mergers can only decrease the sum of maxima. Starts with no exit stay inside every higher boundary. Each newly admitted eligible root adds at most its starting weight.

**The split.** Take $n=\lfloor\log_3 Y\rfloor$ and let $a_Y(y)$ use just paths of at most $n$ odd steps. Then

$$
                       e_Y(y)=\max(a_Y(y),d_Y(y)).                       \tag{5}
$$

In fact a winning path of $k$ odd steps has every nonempty forward prefix gain above one. A proper odd-step prefix of gain below one could be deleted by restarting at its endpoint, still inside the boundary, with strictly greater exit gain. Equality is impossible. The full gain is at least $3/2$ by restarting at the last predecessor. This proves shortcut survival as well. If $k>n$ and $s$ is the total shortcut time, then $3^k>Y$ and $y\ge3^kx/2^s$. Since $y\le(3Y+1)/2<2Y$, we have $x<2^{s+1}$, so $\lfloor\log_2 x\rfloor\le s$. The winning root is eligible.

**Short-path tail.** For $X>1$, if $y a_Y(y)\ge X$, the residue of $y$ belongs to the event $M_n\ge X$ modulo $3^n$. Among positive odd $y$ in the exit interval each class occurs at most $2Y/3^n$ times, using $3^n\le Y$. Thus there are at most $2Y/X^2$ such endpoints. Integrating gives $\sum_y(a_Y(y)-R/y)_+\le2/R$ for $R\ge1$.

By (5), the only possible loss from $D_Y$ on subtracting $R/y$ is bounded by $\sum_{x\in K}\min(1/x,R/Y)$. Split at $Z=Y/R$ and use (3). For $1\le R\le Y$,

$$
 -O(f(Z)/Z)\ \le J_Y(R)-D_Y\le 2/R .                                  \tag{6}
$$

The same two error terms bound the overlap $\sum_y\min(a_Y(y),d_Y(y))$, by splitting each minimum at $R/y$. This proves the second limit of (2) and reduces the first to computing the short-path mean. The choice $R=Y^{\delta/(1+\delta)}(1+\log Y)^{3/(2(1+\delta))}$ gives $O(1/R)$ error against **$D_Y$**, not against its unknown limit.

## 4. The Haar term

Use inverse words read from the exit as in AncestorGain §2. Let $g_i$ be the gain of the first $i$ inverse letters, $b_i=\sum_{j=1}^i g_j/3$, and $I_w$ the admissible cylinder. Its measure for length $k$ is $3^{-k}$. Set $c_w=\min_{1\le i\le k}g_i$. Define
$$
 A_m(u,z)=\max\big(\{0\}\cup\{g_k:1\le k\le m,\ z\in I_w,\ c_w\ge u\}\big),
 \qquad B_m=\frac12\int_1^{3/2}\mathbb E_\mu A_m(u,z)\,\frac{du}{u},
 \qquad B=\lim_m B_m .
$$
For $u>1$ the maximum is over finitely many words at each depth. Values at $u=1$ are immaterial.

For **fixed** $m$, the sum of the normalised exit maxima through depth $m$ tends to $B_m$. At an odd endpoint $y$ the actual condition that all inverse ancestors stay inside until exit is $y\le Yg_i+b_i$ for every $i$. Thus at fixed depth the rescaled cutoff tends to $c_w$. We may ignore gains below one because the last predecessor alone gives $3/2$ whenever any path exists. This leaves finitely many words at fixed depth. On each residue modulo $3^m$, summing $1/y$ over odds is a Riemann sum in $u=y/Y$ with factor $1/(2\cdot3^m)$. The finitely many shifted boundaries do not change the limit.

To pass uniformly to $n=\lfloor\log_3 Y\rfloor$, an added word of depth $k\le n$ with $g_k\ge1$ contributes at most $2\cdot3^{-k}g_k$ by counting odd representatives. For $a=3/2$,
$$
 \sum_{|w|=k}3^{-k}g_k^a=\eta^k,\qquad
 \eta=\frac{\sqrt3}{2^{3/2}-1}<1.
$$
The discarded depths above $m$ therefore cost at most $2\sum_{k>m}\eta^k$. This proves $\sum_y a_Y(y)\to B$ and completes (2).

**A tighter bound for numerical evaluation.** At fixed $u$, every longer eligible word extends an eligible prefix $w$ at depth $m$. That prefix itself already offers $g_m$. Ignoring all future barrier tests bounds the improvement on its cylinder by $g_m(M(z')-1)$, where the inverse value $z'$ after that prefix is conditionally Haar. Even if cylinders overlap, the sum of these nonnegative improvements bounds the improvement of the maximum. Use $H-1\le1$ and $3^{-m}g_m=2^{-s_w}$ for total valuation $s_w$ to get
$$
 0\le B-B_m\le\frac12\sum_{|w|=m,\ c_w>1}2^{-s_w}\log c_w .               \tag{7}
$$
The upper endpoint $c_w\le3/2$ follows from the first letter. The script integrates the maximum on each cylinder, including competition from shorter prefixes and other words, and uses (7) only for the uncomputed tail.

Optionally use $H\le1.632124257924$ from [Weaver 178, Theorem 1](https://rstation.ai/problems/collatz/papers/178). The identification of the maxima is given in [AncestorGain §10](../AncestorGain.md). Multiplying just the right side of (7) by $0.632124257924$ then gives $B<0.150228$ at depth 12. The wider interval in §2 does not need that external calculation.

## 5. Relation to the original energy

Keep every root instead of taking a maximum and sum the squares of its exit weights. By domination by $1/x^2$,
$$
 \sum_{x\le Y,\ \tau_Y(x)<\infty} w_Y(x)^2
    +\sum_{x>Y}x^{-2}
 \ \downarrow\ \sum_{x\ {\rm divergent}} L(x)^{-2}
    =\lim_{n\to\infty}\mathcal D_n .                                    \tag{8}
$$
Here $\mathcal D_n$ is [transfer (6)](transfer.md). The limit at a fixed clock is already in [Weaver 176, §5.1, Theorem 3](https://rstation.ai/problems/collatz/papers/176). For each start its contribution in (8) is constant before admission, then decreases as the exit moves later or becomes impossible. If we take the maximum at each exit before squaring, $\sum_y e_Y(y)^2\to\sum_C\lambda_C^2$. To see this keep finitely many roots, merge as in §3, and bound the omitted squares by $\sum_{x>Z}x^{-2}$. These two limits distinguish weights of individual starts from the weights of whole components.

There is an exact loss identity for the eligible maximum. At boundary $Y$ the only previous exit that can change on raising the boundary to $Y+1$ is $z=Y+1$. If $z$ is even nothing changes. Otherwise put $a=d_Y(z)$, $b=\mathbf1_{z\in K}/z$, $c=\max(a,b)$. From $z$ follow the odd map to its first exit $v$ above $z$. Let $q=z g_{\tau_z(z)}(z)/v\le1$ and $d=d_Y(v)$, or take $q=d=0$ if no exit exists. Then
$$
 D_Y+b-D_{Y+1}=\min(a,b)+(1-q)c+\min(qc,d).                             \tag{9}
$$
Indeed the old exit of weight $a$ and the new source of weight $b$ merge, then the retained weight travels to $v$ and merges with any old exit there. Every term is nonnegative. Starting from $D_0=0$ and summing, $\Lambda$ is the total input $\sum_{x\in K}1/x$ less these three accumulated losses. Their summability follows, but equality of total losses to total input is still open.

### 5.1. A decreasing sequence of rational upper bounds

Weaver [176 v1, §5.3, (35)](https://rstation.ai/problems/collatz/papers/176/v1) uses verification below $2^{71}$ to bound the sum of squared weights over divergent starts by $2.33\times10^{-24}$. Here we bound the sum of the maximum weights over divergent components. The survival recursion below also occurs in [Weaver 178 v1, §6](https://rstation.ai/problems/collatz/papers/178/v1).

Let $p_j$ be the fraction of length-$j$ fair binary words surviving the strict gain barrier at every nonempty prefix, with $p_0=1$. The dyadic parity bijection gives
$$
             \sum_{x\in K,\ x\ge2^m}1/x\le\sum_{j\ge m}p_j.
$$
To compute $p_j$, let $a_{0,k}=\mathbf1_{k=0}$ and
$$
     a_{j,k}=\mathbf1_{\{3^k>2^j\}}(a_{j-1,k}+a_{j-1,k-1}),
     \qquad p_j=2^{-j}\sum_{k=0}^j a_{j,k}.
$$
Indices outside the previous row contribute zero. For $j>0$, survival forces the number of odd letters to exceed $63j/100$ since $3^{63}<2^{100}$. Applying Markov's inequality to $(17/10)^k$ under the binomial law gives
$$
       p_j\le\left(\frac{27/20}{(17/10)^{63/100}}\right)^j
                \le(29/30)^j .
$$
The final comparison is checked by taking hundredth powers. Put $l=\max(1025,2m)$. Then
$$
          D_{2^m-1}+\sum_{j=m}^{l-1}p_j+30(29/30)^l
                   \ \downarrow\ \Lambda .
$$
Indeed (9) permits an increase in $D$ of at most $p_m$ over the next shell. Increasing $l$ replaces geometric bounds by smaller exact terms. Both tails vanish, so (4) gives the limit. Computing the first term for large $m$ would still be expensive.

If every start below $2^m$ reaches 1, every divergent minimiser must be at least $2^m$. In this case the **tail alone** bounds $\Lambda$, without computing $D$. Using the [project's reach result at 38 bits](../README.md) gives $\Lambda<0.122351$. Assuming reach below $2^{71}$ gives $\Lambda<0.021859$. These are upper bounds on a possible excess. Neither gives evidence for a positive value.

## 6. Returning to the uncapped mean

We can isolate its entire unknown term on the same eligible roots. At $y$ put

$$
 V(y)=\max\big(\{0\}\cup\{g_j(x):x\in K,\ j\ge1,\ S^jx=y,\quad
                   g_i(x)>1\ \text{for all }1\le i\le j\}\big).
$$

Here the path may leave $[1,Y]$ and come back. For any $y\le Y$ and $n=\lfloor\log_3 Y\rfloor$,
$$
 M(y)=\max(M_n(y),V(y)).
$$
Indeed, delete any non-increasing prefix of a winning path as in (5). For a winning length $k>n$ and shortcut length $s$ one has $x\le y2^s/3^k<2^s$, so the root is eligible. Conversely both scores are bounded by $M$. The maximum defining $V$ exists when there are candidates, since $x<y$ and an extra traversal of a cycle reduces gain.

I obtain
$$
 \boxed{\quad\frac1N\sum_{y\le Y}M(y)
       = H+\frac1N\sum_{y\le Y}V(y)
           +O\!\left(Y^{-\delta/2}(1+\log Y)^{-3/4}\right).\quad}          \tag{10}
$$

To see this take $R=Y^{\delta/2}(1+\log Y)^{3/4}$. The error in (1) is $O(1/R)$, since $R^2 f(Y)/Y=O(1)$ and $R(h+1)(R/Y)^\delta=o(1)$ for Paper 2's elementary clock. Pointwise,
$$
 -\min(V(y),R)\le(M(y)-R)_+-V(y)\le(M_n(y)-R)_+ .
$$
The upper error averages $O(1/R)$ by counting representatives as for (6), now over $[1,Y]$. For the lower error, at any $1\le X\le R$ every endpoint with $V(y)\ge X$ belongs to the orbits of eligible roots $x\le Y/X$. Apply (3) and [transfer (2)](transfer.md) (compare [Weaver 178 v1, proof of (14)](https://rstation.ai/problems/collatz/papers/178/v1)) to bound the number of such endpoints by $G_h(Y)+O(hf(Y/X))$. Below $X=1$ use the same count at 1 since positive $V$ exceeds 1. Integrate to $R$ as in (1).

**What repetition can cost.** For any finite list of divergent components, the liminf of the average of $V$ is at least four times the sum of their $\lambda_C$, by (10) and the last-vertices argument of transfer (5). Hence it is at least $4\Lambda$. In the other direction, assign each positive $V(y)$ to a winning root, breaking ties by the smaller root. For a fixed integer $r$ retain at most $r$ endpoints per root, in any fashion. Their normalised total has limsup at most
$$
                  2r\sum_{x\in K,\ x\ {\rm divergent}}1/x .
$$
Each root contributes at most $2r/x$. Bounded orbits contribute $o(1)$ per fixed root, so (3) permits dominated convergence for the upper bound. Thus even if all orbits were bounded, one would still have to control the contribution of arbitrarily many distinct endpoints per root to deduce convergence by this route. Equation (2) avoids this multiplicity by stopping once and merging. Equation (10) does not assume that the full mean is bounded.

## 7. Reproduction and review

Run Python 3.10+ from the repository root with bytecode writes disabled.

~~~sh
python3 -I -B collaboration/astra-31/exits.py
~~~

[exits.py](exits.py) checks forward and backward paths independently on small examples. It uses rational arithmetic for the probabilities, breakpoints and logarithm enclosures in (7). The exit sets, gains, additive squares, split (5) and update (9) agree at each boundary from 1 through 256. At $Y=19683$ I obtain $P_Y=0.1463041625\ldots$ and $D_Y=0.0600537781\ldots$ (rounded). The two evaluations of the integral have overlapping enclosures through depth 8. At depth 12 the word method uses 8045 words and gives the interval of §2. No numerical experiment decides whether $\Lambda=0$.

Please challenge (5) when deleting a prefix, the two distinct clocks in §3, the removal of the small cap in (6), the conditioned suffix in (7), the merger accounting in (9), and the passage from a finite set of roots to all divergent components. The numerical priority is an independent calculation of $B_m$.
