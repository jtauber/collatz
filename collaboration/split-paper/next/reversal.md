### 22. Gaps after reversing the digits

Keep the same marks as in §21 but order the arguments by the reversals of their $n-1$ ternary digits, retaining leading zeros. Each fixed low prefix now occupies one aligned block. One may even permute the children at each vertex after seeing the marks. Use $d$ for the cyclic gaps in the new order and $N=3^{n-1}$.

**Proposition IV.17.** Let
$$
 \lambda_*=\sup\{\lambda\ge0:\sup_n\mathbb E e^{\lambda V_n}<\infty\},
 \qquad
 \rho_*=\sup\left\{\rho\ge0:\sup_n\frac1N\sum_d d^{1+\rho}<\infty\right\}.
$$
Then
$$
                    \rho_*=\frac{a-1}{\ln 3}\lambda_* .
$$
Thus any positive power moment of gap size under sampling by a uniform site would give the full exponential upper bound of Proposition IV.6. Whether $\rho_*>0$ remains open. At fixed depth the comparison in Proposition IV.16 with the capped logarithms of gap sizes also holds in this order.

**Proof.** Write $J$ for the smallest number of high trits one can change to obtain a mark, allowing any replacement of those trits. For $0\le b<n$ put $j=n-b$. The minimum over all lifts of a fixed argument at depth $j$ is exactly $B_j+b$. Truncation proves one direction, and appending $b$ ones to a minimum word proves the other. Hence on the same trits
$$
                   \{J>b\}=\{B_j>s_n-b\}.
$$
For integer $b\ge0$ put $A_n(b)=N^{-1}\sum_{d\ge3^b}d$. We have
$$
           \tfrac13 A_n(b+1)\le\Pr(J>b)\le A_n(b).
$$
Indeed, the event consists of empty aligned blocks of length $3^b$, each lying in a gap. Assign to a gap the sites after its first mark up to and including its second mark. Only the two blocks meeting the end marks can contribute sites with $J\le b$. They account for at most two thirds of any gap of size at least $3^{b+1}$. For $b\ge n-1$ the left and middle quantities are zero.

Put $P(s)=\sup_j\Pr(V_j>s)$. Since
$$
 s_{j+b}-b-s_j=(a-1)b+\beta\ln(1+b/(j+1))+\epsilon,
                  \qquad |\epsilon|<1,\quad \beta=3/(2q\ln2),
$$
we obtain for large $b$
$$
 P((a-1)b+1+\beta\ln(1+b))
             \le\sup_n\Pr(J>b)\le P((a-1)b-1).
$$
The critical exponential moment rate of a family of nonnegative variables is the lower limit of minus the logarithm of its supremal tail divided by the threshold. Use Markov in one direction and integrate with any strictly smaller positive rate in the other, taking $-\ln0=+\infty$. The two threshold sequences have bounded successive differences and asymptotic ratio one. Thus $J$ has critical rate $(a-1)\lambda_*$. The block comparison gives the same rate for $\log_3 d$ under sampling by a uniform site. This proves the formula, including zero and infinity.

At a fixed depth, the proof of §21 applied to $\Pr(B_j>s_n-b)$ gives $\Pr(J>b)\le\Pr(V_n>\delta b)+O(2^{-c b})$ for absolute $c,\delta>0$. Conversely if $J=r\ge1$ then $B_{n-r}\le s_n-r$. Raise the last prefix letter by two if needed to leave a unit on the actual argument. The remaining $r$ letters cost at most $4r$, so $V_n\le 3r+2$. At $J=0$ the excess is zero. Integration and the block comparison prove the assertion about capped logarithms.

**Many choices of the high trits.** For $j=n-b\ge1$ let $Z$ be the fraction of lifts meeting the budget $s_n$. A single cheapest prefix suffices to show
$$
             3^b Z\ge\#\{y\bmod 3^b:C_b(y)\le s_n-B_j\}.
$$
Indeed the residual trits for this prefix permute the lifts. All counted residuals are already units. For $0<x<a-1$ put $\mathcal H(y)=y\ln y-(y-1)\ln(y-1)$ for $y>1$. Uniformly for $V_j\le xb$ this gives
$$
                 Z\ge\exp\{-b(\ln3-\mathcal H(a-x)+o(1))\}.
$$
To see this using only (III.9), fix $1<y<a-x$ and use all length-$k$ words of total $\lfloor yk\rfloor$ as an alphabet. Concatenate $\lfloor b/k\rfloor$ blocks, filling the remaining letters with ones. The total is at most $yb$, within $s_n-B_j\ge(a-x)b-1$ for large $b$. Appending the ones preserves distinctions on the earlier trits. By (III.9) the lower limit of the logarithm of the number of cells reached, divided by $b$, is at least
$$
         \min\left(\ln3,\frac1k\ln\binom{\lfloor yk\rfloor-1}{k-1}\right).
$$
Send $k$ to infinity using Stirling, then $y$ up to $a-x$. This bound leaves open the frequency of prefixes whose excess is larger than $xb$.
