### 45. What disjoint groups can recover

In §44 we bounded the cost of describing the quiet intervals by grouping them from the right. Even the best partition into disjoint groups has a limitation. We give a weighted test that makes this precise.

At each equal-count cut $j$ leaving at least $\sqrt n$ bits, let $V_j=\sum_I\ln(1+|I|)$ over quiet intervals in the suffix, with $m$ disagreements there. Put $H=\lceil(\ln n)^3\rceil$. Partition the intervals into consecutive groups. A group can recover only its rightmost member $J$, and only if the interval $I$ immediately before the group exists and has length at least $2(b+H)$, where $b$ is the entire length strictly between $I$ and $J$. The interval $I$ can itself be recovered in the preceding group. Let $E_j$ be the minimum sum of $\ln(1+|I|)$ over unrecovered intervals, taking zero on the empty list.

**Proposition IV.40.** Fix $0<\eta<1/3$ and $p_0<P<1$. Put $W=\ln\ln n$ and $U=\delta(\ln n)^2/W$. For suitable fixed $\delta,b_0,c>0$ the pairs selected as in §44 satisfying
$$
             E_j\le\eta V_j+mW+U
$$
at every indicated cut have total mass $O(e^{-cU})$ for $p_0-b_0/W\le p\le P$. On formal lists of intervals the minimum charge can be at least $(1/2-o(1))V_0$ with $V_0\asymp m\sqrt{\ln n}$ and $mW+U=o(V_0)$.

**Proof.** Set $b_0=\lambda/10$ with $\lambda$ small. The preliminary estimates of §44 still apply since $\lambda^2 H/W^2$ dominates $U$, which dominates $\ln n$. In particular the length of the nonquiet pieces is $O(mH)$. At fixed $j,m$ the nonquiet lengths, mask on those pieces, group boundaries and choices of recovered intervals have $\exp(O(m\ln H))$ descriptions by the same count. This includes every partition.

Give each specified length $l\ge1$ weight $(1+l)^{-1-\epsilon}/Z$, normalized to sum to one. For a fixed specification with charge $E$, read from the right as in §43. Reveal the block preceding a recovered $J$ before $J$ itself. Its prescribed divisor forces both the length and weight of $J$. The normalization over successful branches used there bounds the first-arm mass by the largest path product $C^{m+1}\exp(-(V_j-E)/2)$. Keep only paths with $E\le\eta V_j+mW+U$. Dividing by the product of the specification weights costs $O_\epsilon(m)$ in the exponent in addition to $(1+\epsilon)E$. The resulting exponent apart from that $O_\epsilon(m)$ term is at most
$$
       -V_j/2+(3/2+\epsilon)E
       \le -\kappa V_j+(3/2+\epsilon)(mW+U),
       \qquad\kappa=1/2-(3/2+\epsilon)\eta>0
$$
for small enough $\epsilon$. Since $\ln H=O(W)$, imposing $V_j>C'(mW+U)$ for large $C'$ absorbs the descriptions and the union over cuts and counts.

Use the unrestricted forward probabilities in §44 so that no mask is chosen from future bits. The runs at unequal counts cost $O(m\ln H)=O(mW)$ and the number of observations in each stage is at least $W/(4\lambda)$. Thus the same contraction gives $m=O(U)$ at the final cut and $V_j=O(UW)$. The lower bound there is still $\gg(\ln n)^2$ since $UH$ is polylogarithmic. Choose $\delta$ last to obtain the contradiction.

For the limitation take $B=t(t+1)/2$ for integer $t\to\infty$ and concatenate $t^2$ copies of the list of lengths
$$
                    2^t,2^{t-1},\ldots,4,2,\quad 2^B.
$$
After every interval insert a piece $01$ against $10$, restoring equal counts. Then $\ln n\sim B\ln2$ and $m=2t^2(t+1)$. Each copy contributes $2B\ln2+O(1)$ to $V_0$. For the target $2^B$, every predecessor of length $2^i$ in its copy has intervening length at least $2+\sum_{a=1}^{i-1}2^a=2^i$. It fails the length rule even with $H=0$. Thus either the target is charged or every smaller interval in the same copy is charged. Each copy costs at least $B\ln2$. This proves the assertion. These lists need not obey the merger congruence or the suffix gap bounds. The limitation concerns only the specified rule for recovering lengths.
