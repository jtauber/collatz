### 49. Predicting a block after a run of matches

We can charge a separate cost for the gaps on successive blocks while keeping the list estimate of §47. The blocks will be read from right to left, but their bits from left to right. In many cases the price of specifying a run of matches depends only on the length of the previous differing block.

Use either arm first and let $p=p_*$, or any $p\in[3/5,13/20]$. Work within the last $n$ binary bits of an opposite-final pair. Take any suffix starting at equal counts and divide it from left to right as
$$
                       I_1 B_1 I_2 B_2\cdots I_k B_k .
$$
Each boundary is at equal counts. On $I_i$ the two strings agree, with length $l_i\ge0$ and weight $h_i$. On $B_i$ the strings $A_i,B_i'$ are different, with common length $b_i$ and weight $s_i$. The runs need not be maximal. Put
$$
 \Delta_i=Q(B_i')-Q(A_i),\qquad
 E_i=\left(\ln\frac{2|\Delta_i|}{3^{s_i+h_i}}\right)_+,\qquad
 J=\{i:3^{s_i+h_i}\mid\Delta_i\}.
$$
By §43, $0<|\Delta_i|<3^{b_i}$. Write $g_i$ and $z_i$ for the gaps before and after $B_i$, taking first state minus second state. Thus $z_k=0$. In each $B_i$ use the two lists of §47. We may subdivide each list by a fixed rule with finitely many classes depending on earlier bits of the two strings within this block. For instance one can distinguish whether the last position was a disagreement, with a special class at the start.

**Proposition IV.44.** For any fixed such rule and $x\ge0$, outside a set of first-arm observations of free probability at most $e^{-x}$, every such subdivision satisfies
$$
 \begin{split}
 \sum_L |L|D_p(u_L)
   &\le x+\sum_i E_i+C\sum_i\ln(1+b_i)\\
   &\quad + C\sum_{\substack{i<k\\i\in J}}
                          \ln(1+\min(l_{i+1},v_3(z_i))).
 \end{split}
$$
The sum on the left uses nonempty lists and $C$ depends only on the number of classes. The exception works for all external prefixes.

In particular suppose $2|\Delta_i|<3^{s_i+h_i}$ for $i<k$. This holds if $h_i\ge b_i$ for all such $i$. Let $m$ count the disagreements in the suffix and $m_k$ those on $B_k$. With $x=(\ln n)^2$, outside exceptions of mass $O(e^{-c x})$,
$$
               m\le C_2\left(x+m_k+\sum_i\ln(1+b_i)\right).
$$
Consequently if the suffix length is $v\ge\sqrt n$ and $\sum_i\ln(1+b_i)\le m/(4C_2)$ then $b_k\ge\tau v$ for some fixed $\tau>0$. These conclusions can be added to the global and canonical tests of §48 at the same orders of error.

**Proof.** With $z_0$ denoting the initial gap we have
$$
   3^{s_i}g_i=2^{b_i}z_i+\Delta_i,\qquad
             2^{l_i}g_i=3^{h_i}z_{i-1}.
$$
In particular $k\in J$. Given $z_i$ specify $b_i,s_i,H_i=\min(h_i,b_i)$. Then $3^{s_i}g_i$ is a multiple of $D=3^{s_i+H_i}$. Its index relative to the nearest multiple to $2^{b_i}z_i$ has magnitude at most $2|\Delta_i|/D$. If the weight was truncated this index is zero since $s_i\ge1$. Otherwise specifying $\lceil E_i\rceil$ leaves at most $5e^{\lceil E_i\rceil}$ choices of the index. The ceiling has $O(1+b_i)$ possibilities.

The index determines $g_i$. As in §47, the earlier bits in this block now determine which list to read at each step. For given list lengths and one counts we reconstruct both strings from the ordered lists. Their summed first-arm mass is at most
$$
 \prod_L\binom{|L|}{|L|u_L}p^{|L|u_L}(1-p)^{|L|(1-u_L)}
                 \le \exp\left(-\sum_L |L|D_p(u_L)\right)
$$
on the block. The number of choices of the statistics is polynomial in $1+b_i$ for the fixed number of classes.

For $i>1$ let $w=v_3(z_{i-1})$. When $i-1\notin J$ the preceding block identity forces $w=v_3(\Delta_{i-1})< b_{i-1}$, since the valuation of the other term is larger. Thus guessing $w$ costs at most $b_{i-1}$ choices. We recover $h_i=v_3(g_i)-w$. Summing over the length and common string on $I_i$ costs at most
$$
           \sum_{l\ge h_i}\binom l{h_i}p^{h_i}(1-p)^{l-h_i}=1/p.
$$
This gives $z_{i-1}$ for the next step. When $i-1\in J$ specify either $w$ or $l_i$, whichever is smaller, and a flag. In the latter case sum over all strings of that length with probability one and read their weight directly. For $I_1$ we can simply allow all remaining first-arm bits with probability one, retaining only the guessed truncation $H_1$. This avoids a separate union over suffix lengths.

Fix the block lengths $b_i$ and all the data just specified except the indices and strings. Starting from the right, the bounds multiply since each step is uniform in the gap supplied by the later blocks. For each description the resulting first-arm mass is at most
$$
 C_0^k\exp\left(\sum_i\lceil E_i\rceil-\sum_L |L|D_p(u_L)\right).
$$
Other than the unbounded minima at $i\in J$, $i<k$, the descriptions at fixed $b_i$ number at most $\prod_i(1+b_i)^{C_1}$. On failure of the first estimate each unbounded minimum contributes a summable factor $(1+j)^{-C}$, costing at most two for $C\ge2$. Choose $C$ so that $2eC_0\sum_{b\ge1}(1+b)^{C_1-C}\le1/2$. Summing over the positive lengths $b_i$ and then over $k\ge1$ costs at most one after taking out $e^{-x}$.

Under the extra hypothesis the nearest multiple is forced on every block before the last and the valuation bound applies at every preceding block. The terminal block alone is a last-step pair since $3^{s_k}\mid\Delta_k$. Instead of specifying its index, fix $b_k,m_k$ and use the counting estimate in §46 at threshold zero. Summing over all such terminal pairs costs at most a polynomial in $1+b_k$ times $\exp(C_3 m_k)$ in first-arm mass. The pair supplies $g_k=\Delta_k/3^{s_k}$. All possible values of $m_k$ cost at most $1+b_k$ choices. On the other blocks the list bound saves at least $-(m-m_k)\ln(2\sqrt{p(1-p)})$ in the exponent, since pooling their disagreement bits gives mean $1/2$. Repeating the summation gives the second estimate.

By §47, $m>v^\eta$ and halving holds down to $n^{1/4}$, outside exceptions of the same order. Thus $C_2 x\le m/4$ for large $n$, whence $m_k\ge m/(2C_2)$ under the stated size bound. Iterate halving a fixed $q$ times with $2^{-q}<1/(2C_2)$. The final length is at least $\rho^q v-1/(1-\rho)$ and cannot contain all of $B_k$. Take $\tau=\rho^q/2$. Projection onto either arm as in §48 gives the claimed relative error. The existence of a subdivision with the required hypotheses and a short final block is a separate issue. The relative loss bound is still open.
