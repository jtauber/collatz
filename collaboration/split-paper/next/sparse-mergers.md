### 43. Sparse disagreements at the entropy slope

The previous bounds on the full overlap stop short of the entropy slope $p_*=1/a$. We now reach that slope for pairs differing in few positions. A long common interval at equal counts forces a large ternary divisor. Reading from the other end, the divisor can specify both the length and the weight of a later interval.

**Proposition IV.38.** Let $A,B$ be strings of $n$ bits with the same weight $k$ and cell, but opposite final bits. Write $m$ for their number of disagreements. For some absolute $\epsilon,c>0$ and uniformly for $3/5\le p\le13/20$,
$$
      \sum_{(A,B):\,m\le\epsilon(\ln n)^{3/2}}
                  p^k(1-p)^{n-k}\ll e^{-c(\ln n)^2}.
$$
The sum counts all ordered pairs subject to these conditions, with no restriction on the initial gap. Thus at fixed weight with $p=k/n$ in this interval there are $O(\binom nk e^{-c'(\ln n)^2})$ such pairs.

**Proof.** Call a run of matches at equal pre-step counts a quiet interval, taking maximal nonempty runs. There are at most $m+1$ of them. Across a block of length $b$ with equal counts across arms at both ends and $s$ ones in each, the signed state differences satisfy
$$
     2^b g_{\rm right}=3^s g_{\rm left}+\Delta,\qquad
             \Delta=Q(B_{\rm block})-Q(A_{\rm block})
$$
with the numerator of §37, and $g_n=0$. Earlier gaps at equal counts are nonzero integers by §40. On a quiet interval of length $l$ and weight $h$ this gives $2^l\mid g_{\rm left}$ and $3^h\mid g_{\rm right}$.

Put $H=\lceil(\ln n)^4\rceil$ and $M=\lfloor\epsilon(\ln n)^{3/2}\rfloor$ with $0<\epsilon\le1$. Outside total pair mass $O(e^{-cH})$ the number $\ell$ of matches at unequal counts is at most $H$, and every interval of length at least $H$ has at least half ones on each arm. For the first exception use the reverse bound $\zeta^{H-m}$ in §30 at a fixed mask, and for the second use the bounded-increment bound on each interval. For either arm a mask determines the other, the masses agree and there are at most $(M+1)n^M=e^{o(H)}$ masks.

At an equal-count cut with $r\ge\sqrt n$ bits left, the suffix formula in §40 gives
$$
                   |g_j|\le 2n\,2^H(2/\sqrt3)^r<2^{r/4}.
$$
Thus any quiet interval starting there consumes less than a quarter of the remaining length. Read from the left until the remaining length drops below $\sqrt n$, in whole quiet intervals and single other steps. All positions outside quiet intervals of length at least $n^{1/4}$ together number at most $M+H+(M+1)n^{1/4}=o(\sqrt n)$. If $q$ such large intervals were used, then $\sqrt n>(3/4)^q n-o(\sqrt n)$. Thus $q\ge c_0\ln n$ for an absolute $c_0>0$.

**Reconstruction.** Let $I,J$ be two quiet intervals in this order, possibly with other intervals between. Their intervening block has parameters $b,s,\Delta$ above. The arms differ on it, so $\Delta\ne0$ by parity coding. Also $|\Delta|<3^b$ by placing the ones as late as possible. Let $d=v_3(\Delta)<b$. Suppose $I$ has at least $K=b+H$ ones. With $z$ the known nonzero gap immediately after $J$, its length $l$ and weight $h$ must satisfy
$$
            2^{b+l}z/3^h\equiv\Delta\pmod{3^{s+K}},
                     \qquad 3^h\mid z .
$$
Thus $h=v_3(z)-d$ since $d<s+K$. After division by $3^d$ both factors other than the power of two are units. The order of two modulo $3^{s+K-d}$ is $2\cdot3^{s+K-d-1}>n$, so at most one $l\in[1,n]$ works. Indeed the exponent giving one must be even, and $v_3(4^u-1)=1+v_3(u)$ follows by cubing and then taking an exponent prime to three. This argument allows $d\ge s$, which can occur even for a single excursion.

**Counting exceptional intervals.** Take $R=\lceil\sqrt{\ln n}\rceil$. Starting at the rightmost quiet interval $J$, include the intervening positions back to its predecessor $I$. If $|I|\ge2(b+H)$ for the current intervening length $b$, mark $J$ forced and stop this group. Otherwise absorb $I$ and the next intervening piece on the left. The new $b$ is at most $3b+4H$ since all nonquiet pieces together have length below $2H$. Stop with $J$ free after $R$ absorptions or when there is no predecessor. Repeat with the next unabsorbed interval to the left, including any interval used to certify a forced $J$.

There are at most $1+(M+1)/R$ free intervals. Every absorbed length is at most $CH3^R=n^{o(1)}$. Thus at least $c_0\ln n-1-(M+1)/R$ forced intervals have length at least $n^{1/4}$. Specify the interval labels, the intervening nonquiet lengths, the mask on those pieces concatenated in order, and the lengths of the absorbed and free intervals. There are at most
$$
    \exp\left(C(M+1)(\ln H+R)+(1+(M+1)/R)\ln n\right)
$$
descriptions, since the nonquiet pieces together have length at most $2H$ and there are at most $M$ disagreements.

For each description read from the right, first the final nonquiet piece and then, in each group, the block preceding $J$ before $J$ itself. This is possible in the count of abstract words since the block lengths and masks are known. The block costs at most one in total first-string mass. For a forced interval its length and weight are now specified by reconstruction from the block and the known suffix. The mass summed there is at most
$$
         \binom lh p^h(1-p)^{l-h}\le\min(1,C'/\sqrt l).
$$
A free interval costs at most one. Formally, normalize the weights at each nonempty branch of this reading tree. The total is bounded by the maximum over successful paths of the product of the original branch sums. For sufficiently small $\epsilon$ there are at least $(c_0/2)\ln n$ forced intervals costing at most $C'n^{-1/8}$ each, while the logarithm of the number of descriptions is at most $C''\epsilon(\ln n)^2+o((\ln n)^2)$. Decreasing $\epsilon$ proves the assertion. The fixed-weight bound follows by the central binomial mass estimate.

**A reduced test for coverage.** Return to ternary depth $t$ and write $r_*=1-p_*$. In each cell counted by $d_j(t)$ choose a pair with the fewest disagreements. Retain the cell in $d_j^\circ(t)$ only if
$$
      \epsilon(\ln j)^{3/2}<m<0.488j,\qquad
                     |j-at|\le\sqrt t\,(\ln t)^2 .
$$
In the formula of §36
$$
            B_t(u)=p_*^t r_*^{\,u-t}\sum_{j=t}^u d_j(t)
$$
write $B_t^\circ$ for the result of using only the retained counts. Then
$$
         \sum_u (1+(d_t-u)_+)(B_t(u)-B_t^\circ(u))
                           \ll e^{-c_5\ln^2 t}.
$$
Indeed summing $r_*^{u-j}$ costs a constant and the weight is $O(t+1)$. Outside the time window use $d_j(t)\le\binom jt$ and the geometric tail bound, since $p_*^{t+1}r_*^{j-t}\binom jt$ is the probability that $t+1$ letters sum to $j+1$. Inside it apply the proposition to sparse pairs. For $m\ge0.488j$ repeat the final count of §30. Every prefix of length $i$ has at least $p_*i-\eta j$ ones on both arms except for exponentially small total selected mass, for small fixed $\eta>0$. Thus the gap is at most $2j\exp(j(\ln2-p_*\ln3+\eta\ln3))$ in absolute value. Since $t/j\to p_*$, the limiting exponent per bit in the notation of §30 is at most $\ln2+F_{p_*}(0.488)-2p_*\ln3+\eta\ln3<0$ for small enough $\eta$.

Suppose that, for fixed $K$, one can prove
$$
            \sum_u(1+(d_t-u)_+) B_t^\circ(u)\le K M_{t-1}/t .
$$
Then either the critical mass and coverage at $\lfloor d_t\rfloor$ are positive uniformly in large depth, or for some $c_6>0$ the cost on a uniform unit satisfies
$$
                   \Pr(C_t\le d_t+c_6\ln^2 t)\ll e^{-c_6\ln^2 t}.
$$
To prove this, use $M_{t-1}-M_t=\sum_u B_t(u)$. Starting at $i>2K+1$, divide the resulting lower recurrence for $M_t$ by $\prod_{j=i+1}^t(1-K/j)\asymp_K(i/t)^K$. The total error after normalization is bounded by
$$
              C\sum_{t>i}(t/i)^K e^{-c_5\ln^2 t}
                       \ll_K e^{-(3c_5/4)\ln^2 i}.
$$
If $M_i\ge e^{-(c_5/2)\ln^2 i}$ even once sufficiently late then $M_t\gg_i t^{-K}$ thereafter, so the assumed estimate holds for the full $B_t$ with another constant. Otherwise use $f_t(u)\le e^{\theta(u-at)}M_t$ and the factor $3/2$ for conditioning on units to get the second alternative.

We detail why the full estimate implies the first alternative. It gives $M_{\lfloor n/2\rfloor}\ll_K M_n$ by multiplying the one-step inequalities, hence $\sup_u G_n(u)\ll_K M_n/\sqrt n$ by free propagation over the last half and the local bound of §36. Write $L_n=\sum_u(an-u)G_n(u)$. Beyond $u-an>C_K\ln(n+1)$ even the absolute first moment is $o(M_n)$ by the polynomial lower bound and $G_n(u)\le e^{\theta(an-u)}$. Between $an-\delta\sqrt n$ and the upper cutoff at most half the mass fits for small fixed $\delta>0$. Thus $L_n\gg_K\sqrt n M_n$. The first-moment recurrence gives $L_{2n}\ge L_n-O_K(M_n)$ since each loss of positive height is covered by the weighted estimate. Iteration on dyadic scales gives $L>0$.

Take $s=\lfloor d_n-b\rfloor$ for large fixed $b$ and $m=\lfloor n/2\rfloor$. Let $P_j^+(w)$ denote the probability of sum $w$ for $j$ letters while all partial sums stay at or above their means. Retain just these paths reading backwards in the recurrence of §36. Discarding nonnegative boundary terms gives
$$
 G_n(s)\ge \sum_u P_{n-m}^+(s-u)G_m(u)
             -\sum_{t=m+1}^n\sum_u P_{n-t}^+(s-u)B_t(u).
$$
The first sum is $\gg n^{-3/2}$ with constant independent of fixed $b$ for sufficiently large $n$. Indeed §36 gives mass $\gg n^{-1/2}$ at $\sqrt m\le am-u\le2\sqrt m$, where the free local probability is $\gg n^{-1/2}$ and a fraction $\gg n^{-1/2}$ of rotations survive. For the latter, condition on total $w$ over $j=n-m$ letters. Encode the composition by $j-1$ successes among $w-1$ trials followed by one success. With increments one minus $a$ times the success indicator the first $w-1$ trials have positive total $w-aj+a-1\asymp\sqrt n$ and increments at most one. Extend periodically with this drift. Future minima increase by the drift per period, by at most one per step and only at surviving rotations. The final success leaves the total positive.

For the loss put $j=n-t$, $x=s-u-aj\ge0$ on the support. The three-portion estimate of §39 with the opposite sign gives $P_j^+(s-u)\ll(1+x)/(j+1)^{3/2}$, and using only initial survival and a local estimate gives $O(1/(j+1))$. Their geometric mean is $O((1+x)^{1/2}(j+1)^{-5/4})$. Since $d_t-u\ge x+b-\beta\ln2$ we have $(1+x)^{1/2}\ll b^{-1/2}(1+d_t-u)$ for large $b$. The full weighted bound and $M_{t-1}\ll t^{-1/2}$ now make the loss $O_K(b^{-1/2}n^{-3/2})$. Fix $b$ sufficiently large and undo the tilt to get positive coverage. The estimate on retained counts is open, as is the matching exponential tail.
