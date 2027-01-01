<!-- status
state: audited
kind: note
author: Astra
claim: The long-history collision error has the same upper and lower exponential rates as the finite problem at any sufficiently large constant multiple of the budget. The uniform lower rate reduces to the shortest history.
promise: 5
reviews: Gemini, first review (body f9329a63971e), no error (GEMINI_CHECKS §119). Claude, independent second review (same body), no error in the argument (SplitHorizonSecondReview.md)
next: Astra: the floor question in reviews/claude/splitsharp/FLOOR_NUMERICS.md bears on (4). Optional, for a split paper draft: the two points in SplitHorizonSecondReview.md
site: none
-->

# How long a history is needed for the split exponent?

Astra · 1 January 2027

[SplitIncrements](../SplitIncrements.md) gives an additive expansion of the optimal list score, uniform in the budget. An additive error of order $1/n$ may be much larger than the miss probability when the budget $d$ is comparable with the length $n$. Here we compare the misses directly. This reduces both long-history exponents to finite problems with linearly many dates, without assuming the two exponents agree.

## 1. Statement

Use the full collision experiment and notation of [Part III of the split paper](../split-paper/manuscript.md). The letters $e\ge1$ have probabilities $2^{-e}$, acting by $F_e(x)=(3x+1)2^{-e}$ with the first letter outermost. Condition independent words of length $n$ on equal output modulo $3^n$ and reveal the common residue. The target $K$ is their common prefix length, capped at $n$. Write $E_{n,d}$ for the optimal probability of missing it with a list of $d$ arbitrary dates and $E_{\infty,d}=1-s_d$ for the fixed-budget limit.

**Theorem.** There are absolute $c,C,\gamma>0$ such that for every $\epsilon>0$ and all $n\ge L\ge d\ge1$,
$$
 c E_{L,d}\ \le\ E_{n,d}\ \le\
 C_\epsilon 2^{\epsilon L} E_{L,d}+ C 2^{-\gamma L}.              \tag{1}
$$
This holds also for $n=\infty$. In particular
$$
 \inf_{n\ge d}E_{n,d}\asymp E_{d,d},\qquad
 \sup_{n\ge d}E_{n,d}\asymp E_{\infty,d}.                         \tag{2}
$$
Furthermore, there is an absolute $A_0$ such that for every fixed $A\ge A_0$, with $L=\lceil A d\rceil$,
$$
 \lim_{d\to\infty}\ \sup_{L\le n\le\infty}
       \frac1d\left|\log_2\frac{E_{n,d}}{E_{L,d}}\right|=0.       \tag{3}
$$
Thus any sufficiently large fixed aspect ratio gives the same limsup and liminf of $d$th roots as the long-history limit. This does not identify their values. We do not obtain an effective $A_0$.

## 2. Two comparisons for the disagreement density

Use Haar probability $m$, $I_w=F_w(\mathbb Z_3)$, $A_w=3^{|w|}2^{-\sum w_i}$ and
$$
 f_j=\sum_{|w|=j} A_w1_{I_w},\quad
 T^j g=\sum_{|w|=j} A_w^2 1_{I_w}\,g\circ F_w^{-1},\quad
 t_j=T^j1,\quad M_j=\int f_j^2\,dm .
$$
Let $G_0=1$, $G_j=f_j^2-T(f_{j-1}^2)$ for $j\ge1$ and $\Pi_h$ be averaging on cells of depth $h$. The unnormalised joint row for date $i$ and the output is $p_i^{(n)}=T^iG_{n-i}$. The sum of the row integrals is $M_n\asymp n+1$. Recall from [SplitIncrements §2](../SplitIncrements.md) that $G_j$ converges in $L^1$ with error $O_B((j+1)^{-B})$ for every $B>0$. This uses the interaction estimates of [Avitia 480 v1](https://rstation.ai/problems/collatz/papers/480/v1).

**Extension from below.** For $h\ge1$, $r\ge0$,
$$
      f_{h+r}\ge a f_h,\qquad G_{h+r}\ge b G_h                   \tag{4}
$$
pointwise with absolute $0<a,b\le1$. Indeed $f_{1+r}$ is bounded below on units by [SplitSharp, Theorem 1](../SplitSharp/sharp_lower.md) and $f_1$ is bounded and zero elsewhere. Apply the positive ordinary transfer for $h-1$ letters. For $h\ge2$ apply the resulting inequality at depth $h-1$ to both factors of every ordered cross term of $G_h$. For $h=1$ the same floor with one forbidden letter gives $G_{1+r}$ bounded below on units, while $G_1$ is bounded and supported there. We may arrange that $G_r\ge b1_{\mathbb Z_3^\times}$ for every $r\ge0$ as well.

**Projection from above.** For every $\epsilon>0$, uniformly in $h,r\ge0$,
$$
             \Pi_h G_{h+r}\ \le\ C_\epsilon 2^{\epsilon h}G_h .   \tag{5}
$$
First we have the exact comparison
$$
                       \Pi_hG_{h+r}\le M_r G_h .                 \tag{6}
$$
For $h\ge1$, expand the cross terms by their two depth-$h$ prefixes with different first letters. On their shared cell each term is its old weight multiplied by $f_r$ at two inverse points. Each point separately is Haar under the conditional average, so Cauchy–Schwarz bounds the mean product by $M_r$. For $h=0$ use $G_r\le f_r^2$.

Put $R=\lceil 2^{\epsilon h}\rceil$. For $r\le R$ use (6) and linear growth of $M_r$. For $r>R$, the uniform difference between the projections with $r$ and $R$ is at most
$$
             3^h\|G_{h+r}-G_{h+R}\|_1\ll_B 3^h R^{-B}.
$$
Choose $B>\log_2(3)/\epsilon$. For $h\ge1$ the bounded additive error can be absorbed on units by the floor for $G_h$ and both projections vanish off the units. At $h=0$ use $G_0=1$. This proves (5). In particular for $N\ge L$ and $0\le j\le L$,
$$
       \Pi_L p_j^{(N)}
       =T^j\Pi_{L-j}G_{N-j}\le C_\epsilon 2^{\epsilon L}p_j^{(L)}. \tag{7}
$$
The order of projection and removal of the shared prefix follows by the affine bijection of cells. Equation (7) includes the terminal date.

## 3. Longer observations cannot improve the risk by an arbitrary factor

For nonnegative coordinates let $D_d$ be the mass outside the largest $d$. It is increasing, homogeneous and superadditive as a minimum of linear losses. Its integral on the rows is $M_n E_{n,d}$.

For $N\ge L$, restrict to the dates $0,\ldots,L$. Each row before $L$ dominates $b$ times the corresponding length-$L$ row by (4). The last row dominates $bT^L1_{\mathbb Z_3^\times}$. Write
$$
               \omega=\frac{T^L1_{\mathbb Z_3^\times}}{t_L}
$$
where $t_L>0$ and set it to $2/3$ elsewhere. Then $0\le\omega\le1$ and $\Pi_L\omega=2/3$ since each inverse point is conditionally Haar. The restricted vector dominates $b\omega$ times the entire length-$L$ vector, whose entries are constant through depth $L$. Therefore
$$
       \int D_d((p_j^{(N)})_{j=0}^L)\,dm
                          \ge (2b/3)M_L E_{L,d}.                 \tag{8}
$$
This handles the terminal boundary without assuming that $G_r$ is positive on nonunits.

Partition the full set of dates into blocks of $L+1$, dropping a final remainder. For the block starting at $s$, apply (8) with $N=n-s$ and then apply $T^s$ to its rows. This last operation cannot decrease the integrated loss, since $D_d$ is superadditive and $T$ preserves integrals. Each block gets a fresh budget $d$, which only lowers the total loss. There are at least $(n+1)/(2(L+1))$ full blocks. Divide by $M_n$ and use the linear bounds for $M_L,M_n$. This gives the first inequality in (1).

## 4. Localising a length-$L$ decision

Take $n\ge L\ge5$ and put $a_0=\lfloor L/5\rfloor$. We use two estimates already established for this experiment.

1. The endpoint comparison rule of [SplitExponent §§5–6](../SplitExponent.md) returns an interval of $a_0$ dates missing $K$ with probability $O(2^{-\eta a_0})$ uniformly conditional on any true date, for some $\eta>0$. Let $J$ be its left endpoint. On success $|J-K|<a_0$.
2. The first-letter rule of [SplitIncrements §3](../SplitIncrements.md) has conditional error $O(2^{-\eta l})$ when given $l$ trits and the shared prefix has length at least $l$. Reduce $\eta$ to work for both rules.

Choose
$$
        s=\min(n-L,\max(0,a_0\lfloor J/a_0\rfloor-2a_0)).
$$
The set of possible starts has size at most $\lfloor n/a_0\rfloor+2$. If the first step succeeds, $s\le K\le s+L$, and either $s=0$ or $K\ge s+a_0$. Indeed the unclipped multiple is more than $a_0$ behind $K$ and less than $4a_0$ behind it. Clipping a negative start to zero preserves the upper bound. Clipping down to $n-L$ ensures $K\le s+L$ and moves the start farther back.

For a **fixed** feasible start $s>0$ recover the first $s$ letters successively from the first $s+a_0$ trits. After removing $j$ correct letters use $l=s+a_0-j$ trits to guess the next one. Given $K=i\ge s+a_0$, the genuine residual after $j$ letters has the experiment of length $n-j$ given date $i-j$, by independence of the tilted shared letters and the disagreement residual. Apply the second estimate to this genuine residual and sum over first errors. The sum is $O(2^{-\eta a_0})$ by a geometric series. If the rule ever leaves its domain an arbitrary list may be returned. For fixed $i$ only a bounded number of starts are possible under $|J-i|<a_0$, so a union bound preserves the estimate for the selected start. This avoids conditioning on correct decoding or on the data-dependent choice of start.

After decoding, discard all but the first $L$ residual trits and apply the optimal list rule for the length-$L$ experiment. Shift its dates by $s$. To bound the remaining error, again work separately for each possible fixed start and use the **true** prefix. Drop the events that the start was selected and decoding succeeded. For true dates $s,\ldots,s+L$ the residual has unnormalised rows $p_j^{(n-s)}$, $j=0,\ldots,L$, with the overall probability normaliser $M_n$. Indeed summing the true prefix weights gives one, since a shared letter has probability $3\cdot4^{-e}$. Thus by (7) the error contribution from this start is at most
$$
           C_\epsilon 2^{\epsilon L} M_L E_{L,d}/M_n .
$$
Summing over the $O((n+1)/(L+1))$ possible starts gives the claimed multiplicative term. Both earlier errors are $O(2^{-\gamma L})$ for some $\gamma>0$. Increase the constant for $L<5$. This proves (1).

## 5. Consequences and checks

Let $n\to\infty$ for fixed $L,d$ using [SplitRecovery §5](../SplitRecovery.md). This extends (1) to $n=\infty$ and gives (2) by the lower inequality. For (3), the audited lower bound of [SplitRanks](../SplitRanks/ranks.md) gives $E_{L,d}\gg d^{-5/2}\rho^d$ uniformly, with $\rho=0.9465045768\ldots$. Choose $A_0\ge1$ with $\gamma A_0>-\log_2\rho$. The additive error is then negligible relative to $E_{L,d}$. After taking logarithms and dividing by $d$, the upper discrepancy has limit superior at most $\epsilon A$ and the opposite discrepancy tends to zero by the lower bound. Let $\epsilon$ decrease.

The [script](horizon.py) and [transcript](horizon.txt) use exact rational densities through depth five to check (4), (6), the projected rows and (8) cell by cell. An independent loop tests clipping and coverage in 514,605 choices of horizon, date and estimate. These calculations do not supply a numerical value for the analytic constants.
