### 41. Testing the loss by the last binary step

At depth $t$ and budget $u$ put $D=d_t-u$, with $d_t=at+\beta\ln(t+1)$ as in §39. We write $d_j(t)$ with an argument for the different quantity in §37, the number of cells of weight $t$ admitting both final bits at binary time $j$.

**Proposition IV.36.** The positive coverage and averaged conclusions of §39 follow if, for some $\eta>0$, either
$$
           g_t(u)\ll (1+D)^{-2-\eta}
     \qquad\text{or}\qquad
           g_t(u)\ll f_t(u)^\eta
$$
holds throughout the restricted bands of that section at sufficiently large $D$. Another sufficient condition is the following estimate at individual binary times for all sufficiently large $t$:
$$
 \frac{d_j(t)}{R_{j-1}(t-1)}
          \ll f_t(j)^\eta,\qquad
             t\log_2 3< j\le d_t .
$$

**Proof.** The bound on a cheap cell used in §32 gives $f_t(u)\ll(1+D)e^{-\theta D}$ for $D\ge0$. In the band $R\le D<2R$ the first hypothesis bounds the restricted rectangle sum of §39 after normalization by $O(R^{-\eta})$, since it has at most $R^3$ entries and divisor $R$. The power of $f_t$ gives exponential decay in $R$.

For the other test, telescoping the binary recursion gives
$$
              g_t(u)=\frac{\sum_{j=t}^u d_j(t)}
                                {\sum_{j=t}^u R_{j-1}(t-1)}
                         \qquad(u\ge t).
$$
Indeed the denominator counts successful outer letters with their cells, while the difference between denominator and numerator is $R_u(t)$. Up to $v=\min(u,\lfloor t\log_2 3\rfloor)$ the numerator is $R_v(t)(\rho_t(v)-1)$ by §37. Its contribution to the quotient is $O(t^{-2})$ by §40. The remaining terms contribute $O(f_t(u)^\eta)$ by monotonicity. Over a restricted rectangle $t\ge T_R$ the extra term contributes at most $O(R^2/T_R^2)$, summable over dyadic $R$ since $T_R\asymp R^2/\ln\ln R$. This proves the proposition.

**Finite comparisons.** We truncated the rectangle sums to $1\le t\le20$ before maximizing over their starting depths, without the lower cutoff $T_R$. For $R=2,4,8$ the maxima divided by $R$ are respectively $0.234436$, $0.133762$ and $0.020166$, rounded to six places. The maximizing starting depths are $3,5,1$. At $R=8$ a complete rectangle would have 64 depths. These figures cannot bound the supremum over later rectangles.

At $t=20$ the six ratios $g_t(u)/f_t(u)$ for $u=\lfloor d_t\rfloor,\ldots,\lfloor d_t\rfloor-5$ are approximately $0.356,0.278,0.224,0.191,0.181,0.194$. To compare the single-step test with a simple reference, the expected intersection of two independent uniform subsets of the units with the two predecessor sizes is
$$
           H_j(t)=\frac{R_{j-1}(t)R_{j-1}(t-1)}{2\cdot3^{t-1}} .
$$

| $j$ | $t$ | $d_j(t)$ | $H_j(t)$ | $d_j(t)/H_j(t)$ |
|---:|---:|---:|---:|---:|
| 28 | 17 | 83,958 | 232,576.5 | 0.361 |
| 29 | 18 | 90,751 | 235,771.5 | 0.385 |
| 30 | 18 | 378,952 | 1,045,542.5 | 0.362 |

The actual images have arithmetic restrictions. We make no independence assumption. To reproduce these entries, count cells of minimum cost at most $u$ to get $R_u(t)$, use $d_j(t)=R_{j-1}(t)+R_{j-1}(t-1)-R_j(t)$, and form the displayed quotient for $g_t(u)$. A uniform upper bound by a constant times $H_j(t)$ in the stated range would imply the single-step test with $\eta=1$, since $R_{j-1}(t)\le 3^t f_t(j)$. A uniform bound of this kind remains open, as does amplification from positive coverage to the matching exponential tail.
