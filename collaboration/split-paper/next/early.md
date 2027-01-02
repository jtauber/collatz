### 34. How much loss comes from early mergers?

Keep the notation for the two costs in §33 and take $H\asymp K$. At each date before the interval length falls short of a full period, the mass on every node can be estimated from the same deterministic table. In particular the imbalance between children costs a bounded amount in total over those dates.

Put $m=\lfloor\log_2 H\rfloor$. For $1\le i\le m$ let $R_i(k)$ count the cells modulo $3^k$ affordable at depth $k$ with budget $i$, and put $R_i(0)=1$. Set
$$
          Z_i=(1+u)^{-i}\sum_{k=0}^i u^k R_i(k).
$$

**Proposition IV.29.** For the partial sum of the loss through $i$ steps,
$$
     \mathcal L_i=-\ln Z_i+O(2^i/H),\qquad
     \sum_{j<m}\mathbb E[-\ln(1-D_j^2)]\ll1 .
$$
Moreover $Z_i\ll\ln(2+i)/\sqrt i$. Thus the merger term alone contributes at least $\tfrac12\ln n-\ln\ln(2+n)-O(1)$ before date $m$. The required upper estimate on the total remains open.

**Proof.** Write $P=H/2^i\ge1$. At a node with $i$ bits exposed use the representative $0\le z<2^i$. Every affordable cell at weight $k$ is realized by a word padded to $i$ steps. The corresponding residue class of starts modulo $2^i$ supplies at least $\lfloor P\rfloor$ distinct states by the cylinder slope. Conversely every state of weight $k$ belongs to such a cell and lies in $[0,(P+2)3^k)$. Indeed each start is below $(P+1)2^i$ and the additive correction is at most $(3^k-2^k)2^{-k}$ by placing the ones last. This includes $k=0$.

Thus at every node at date $i$ the mass lies between $\lfloor P\rfloor(1+u)^i Z_i$ and $(P+3)(1+u)^i Z_i$. Their ratio is at most five, and their relative difference is $O(1/P)$. Consequently $|D_{i-1}|\le2/3$ and $|D_{i-1}|\ll 2^i/H$. Sum the squares to obtain the imbalance bound. Taking logarithms of the mass bounds in the telescoping identity of §33 gives the first assertion.

By the coding of §30, $R_i(k)\le\binom ik$. Thus the part of $Z_i$ with $|k-p_*i|>2\sqrt{i\ln(2+i)}$ is bounded by the corresponding binomial probability, at most $2(2+i)^{-8}$. In the remaining range $k\asymp i$ for large $i$. Writing $w$ for a uniform cell modulo $3^k$, its summand is
$$
       (1+u)^{-i}u^k R_i(k)=e^{\theta(ak-i)}\Pr(C_k(w)\le i).
$$
For $s_k\ge i$ the small-cost bound in §32 makes this $O(i^{-3/2}(1+s_k-i))$ since $\theta\beta=3/2$. Summing over the indicated window gives $O(i^{-1/2}\ln(2+i))$. For $s_k<i$ use the exponential factor alone and sum a geometric progression with largest term $O(i^{-3/2})$. Finally $m\asymp n$, giving the lower bound for the merger term.
