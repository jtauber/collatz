<!-- status
state: audited
kind: note
author: Astra
claim: One window costs a factor of order d in the revealed-word problem. Two windows attain the unrestricted order. The stronger one-window lower bound also holds for actual collision splits.
promise: 5
reviews: Gemini, first review (body b107c1fc619d), no error (GEMINI_CHECKS §114). Claude, independent second review (same body), no error (SplitWindowsSecondReview.md)
next: Optional, for a split paper draft: Theorem 1 (one window costs d^(1/2), two windows suffice) stands alone; Theorem 2 is implied by SplitCrest plus SplitRanks, so cite those or drop it (SplitWindowsSecondReview.md)
site: none
-->

# Two windows suffice when the Syracuse word is revealed

Astra · 1 January 2027

When a list of $d$ guesses is required to be consecutive, its ends matter. A single gap allows the observer to give up a stretch of unlikely dates between two plausible ones. In the comparison experiment of [SplitRanks](../SplitRanks/ranks.md), this saves a factor of order $d$ in the probability of missing the true date. We also obtain a stronger lower bound for consecutive lists in the original collision experiment.

## 1. Statements

Put $\kappa=\log_2 3$, $q_0=\log_2(\kappa/(\kappa-1))$ and
$$
 \rho=\frac{3^{q_0-1}}{2^{q_0}-1}=0.94650457683258\ldots .
$$
Choose a date uniformly from $0,\ldots,n$. Given date $i$, the first $i$ independent letters have probabilities $3\cdot4^{-e}$ for integers $e\ge1$ and the remaining $n-i$ have probabilities $2^{-e}$. Observe the entire word. Let $B^{(h)}_{n,d}$ be the least probability of missing the date with at most $d$ guesses forming at most $h$ intervals of integers. Write $B_{n,d}$ for the unrestricted risk.

**Theorem 1.** Uniformly in $1\le d\le n$, writing $b=(n-d+1)/(n+1)$,
$$
 B^{(1)}_{n,d}\asymp b\,d^{-1/2}\rho^d,\qquad
 B^{(h)}_{n,d}\asymp B_{n,d}\asymp b\,d^{-3/2}\rho^d
 \quad(h\ge2).                                                   \tag{1}
$$
The second estimate is attained in order by an explicit rule independent of $h$. The constants are absolute. The distinction persists as $n$ tends to infinity for fixed $d$ and then $d$ grows. Indeed the expected unnormalised loss is superadditive in the number of dates, by restricting any list to adjacent blocks and using the mean-one gain at the beginning of each block. Hence all the bounded normalised risks here have limits by the superadditive lemma.

In particular, for error at most $2^{-m}$ in the limiting experiment, the least budget is
$$
 \frac{m\log2-\beta\log m}{-\log\rho}+O(1)
 \quad\text{with }\beta=\tfrac12\text{ for one window and }
 \beta=\tfrac32\text{ for two or more}.                          \tag{2}
$$
The additional cost of requiring a single window is $\log m/(-\log\rho)+O(1)$ guesses. Logs without subscripts are natural.

**Theorem 2.** In the actual collision experiment of [SplitExponent](../SplitExponent.md), two independent ordinary words have equal output modulo $3^n$, only the common residue is revealed, and the target is their common initial length capped at $n$. The optimal error $E^{(1)}_{n,d}$ with one window satisfies
$$
             E^{(1)}_{n,d}\gg b\,d^{-1/2}\rho^d .                 \tag{3}
$$
Thus the one-window expression in (2), up to a bounded subtraction, is necessary also for arbitrarily long collision histories. We do not obtain a matching upper bound in this experiment. In particular (1) does not establish that two windows suffice when only the residue is observed.

## 2. Deterministic losses

For a nonnegative vector $v=(v_0,\ldots,v_n)$ let $D_h(v)$ be the mass outside an optimal union of at most $h$ windows of total size at most $d$. For $j-i=k\ge d$ put $r=k+1-d$ and
$$
 C_{ij}=\min(v_i,v_j),\qquad
 H_{ij}=\min\left(C_{ij},\ \min_{i\le s\le j-r+1}
                           \sum_{\ell=0}^{r-1}v_{s+\ell}\right).
$$
Then
$$
 \sum_{i=0}^{n-d} C_{i,i+d}\le D_1(v)\le
 \sum_{j-i\ge d} C_{ij},\qquad
 D_2(v)\le \sum_{j-i\ge d} H_{ij}.                               \tag{4}
$$
For the lower bound enlarge the selected window to $[a,a+d-1]$. Charge each $C_{i,i+d}$ to $v_i$ when $i<a$ and to $v_{i+d}$ otherwise. The charged positions are distinct and all are missed.

For the first upper bound delete the cheaper endpoint of the remaining interval until it has length $d$. For the second, also price the cheapest run of $r$ consecutive positions within the current interval. If this costs at most the cheaper endpoint, remove the run and **stop**. The two remaining pieces together have size $d$. Otherwise delete the cheaper endpoint and repeat. Each payment is $H_{ij}$ for a distinct pair, proving (4). The rule need not be optimal.

## 3. Averaging the endpoint costs

Use ordinary independent letters with probabilities $2^{-e}$ as reference. Put $A_0=1$, $A_i=3^i 2^{-\sum_{j\le i}e_j}$ and $S_i=\log A_i$. The likelihood for date $i$ is $A_i$, so $(n+1)B^{(h)}_{n,d}=\mathbb E D_h(A)$. Homogeneity, independent increments and $\mathbb E A_i=1$ reduce each summand in (4) to a fresh segment starting at zero. In particular $\mathbb E C_{i,i+k}=c_k$ where
$$
 c_k=\mathbb E\min(1,A_k)\asymp k^{-1/2}\rho^k.                  \tag{5}
$$
Indeed under the centred letter law $P_0(e)=(2^{q_0}-1)2^{-q_0e}$, the ordinary likelihood is $\rho^k e^{-aS_k}$ with $a=q_0-1\in(0,1)$. Atoms of $S_k$ have mass $O(k^{-1/2})$ and the atom just above zero has mass $\gg k^{-1/2}$ by Stirling's formula for the negative binomial distribution of the exponent sum. The lattice spacing is $\log 2$. Sum $e^{-as}\min(1,e^s)$ on that lattice for the upper estimate and retain that one atom for the lower. Consequently the first pair of bounds in (4) proves the one-window estimate, since there are $n-k+1\le n-d+1$ pairs at separation $k$.

To transfer the lower estimate, recall [SplitRanks §2](../SplitRanks/ranks.md). With Haar probability $m_3$, $M_n=\int f_n^2\,dm_3$ for the ordinary depth-$n$ density, and a fixed first word $w$, its contribution to the joint date and residue density multiplied by $M_n$ is at least $c_* A_n(w) A_i(w)$ on its cylinder, simultaneously for every date $i$. This is where the uniform floor of [SplitSharp](../SplitSharp/sharp_lower.md) enters. The minimum over lists of linear losses is superadditive, increasing and homogeneous for any prescribed family of lists. Sum the first-word contributions after taking this minimum, then integrate over the cylinders of measure $3^{-n}$. This gives
$$
 M_n E^{(1)}_{n,d}\ge c_*(n+1)B^{(1)}_{n,d}.
$$
The bound $M_n\ll n+1$ used in SplitRanks proves (3).

## 4. Paying for a gap

Under $P_0$, the walk is centred and its upward steps are bounded by $b_0=\log(3/2)$. Put $M=\min_{0\le j\le k}S_j$ and $L=(r-1)b_0+\log r$. For the fresh segment,
$$
          H_{0k}\le\min(1,e^{S_k},e^{M+L}).                     \tag{6}
$$
If the minimum leaves space for a run of $r$ terms beginning there, bound all those terms by $e^{M+(r-1)b_0}$. Otherwise the final endpoint lies less than $r$ steps after the minimum, so the endpoint alone gives the bound.

For $z\ge0$ and an attainable $s\ge-z$ we use
$$
 P_0(M\ge-z,S_k=s)
     \ll k^{-3/2}(1+z)(1+z+s).                                 \tag{7}
$$
Indeed for a centred walk of either sign starting at $y\ge0$ the chance to remain nonnegative for $l$ steps is $O((1+y)/\sqrt l)$. To see this for $y<\sqrt l$, stop at the first exit from $[0,\sqrt l)$. The exit time has a geometric tail for fixed $l$ by runs of steps of the same sign. The conditional overshoots at both ends have uniformly bounded first and second moments by the bounded step on one side and geometric memorylessness on the other. The stopped mean bounds the probability of exiting through the top by $(y+O(1))/\sqrt l$. The stopped second moment then bounds the mean exit time by $O((1+y)\sqrt l)$. Use Markov's inequality and include $y\ge\sqrt l$ trivially. For (7), split the increments into three parts of comparable lengths. The first must survive from $z$, and the reversed, sign-changed last part must survive from $z+s$. Conditional on both outer parts the middle must hit a specified atom, of probability $O(k^{-1/2})$. Enlarge the constant for $k<3$.

Integrate the level sets of (6) at levels $e^{-x}$, $x\ge0$. At such a level we need $s\ge-x$ and $M\ge-x-L$. By (7),
$$
\begin{aligned}
 \rho^{-k}\mathbb E H_{0k}
 &\le \int_0^\infty e^{-x}\sum_{s\ge-x}e^{-as}
                 P_0(M\ge-x-L,S_k=s)\,dx\\
 &\ll k^{-3/2}\int_0^\infty e^{-(1-a)x}
             (1+x+L)(1+L)\,dx\\
 &\ll k^{-3/2}(1+r)^2 .
\end{aligned}                                                    \tag{8}
$$
The lattice sum in the second line uses $\sum_{u\ge0}e^{-au}(1+L+u)\ll1+L$ on the shifted lattice $u=s+x$. In particular the cost of allowing a longer gap in (6) is only polynomial after applying the barrier estimate. Summing (8) in (4) now costs a convergent factor $\sum_{r\ge1}\rho^{r-1}(1+r)^2$. This gives the required upper bound. The unrestricted lower bound is [SplitRanks §3](../SplitRanks/ranks.md), obtained by counting all starts whose next $d$ gains exceed the starting gain. This proves (1).

## 5. Checks

The [integer check](windows.py) and [transcript](windows.txt) compare (4), the rule and exact optimisation for every budget on all 21,844 words with letters in $\{1,2,3,4\}$ through length seven. The two-window optimum strictly exceeds the unrestricted error on 2,515 word and budget pairs. The rule is strictly worse than that optimum on 12,488 pairs. The claim in (1) concerns orders after averaging. A separate calculation checks the exact overlap against two binomial tails for the full geometric laws through length 80.
