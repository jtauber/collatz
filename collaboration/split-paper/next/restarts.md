### 40. Repeating the parity observation at the drift threshold

We can now extend the range in §37. At a cut where two competing parity strings have the same count, the next few bits determine their state difference, provided we know where those bits disagree. Repeating this observation forces either many disagreements or a run of agreement longer than the state difference permits.

Here $n$ counts bits again. Use the notation $F_n(p),R_n(k),Z_n(p),z(p),p_0$ of §37.

**Proposition IV.35.** For every fixed $p_0<P<1$, uniformly for all large $n$ and
$$
          (\ln n)^3\le T\le n^{1/3},\qquad p_0-1/T\le p\le P ,
$$
there is $c>0$ such that
$$
 F_n(p)=Z_{n-1}(p)-Z_n(p)
       =\sum_k d_n(k)p^k(1-p)^{n-k}
             \ll \exp(-c T/\ln n).
$$
In particular $z(p_0)>0$, and $z$ is smooth from the right there. At $p=k/n$ in the same range,
$$
      R_n(k)\gg\binom nk,\qquad
                   \rho_k(n)-1\ll \exp(-c' T/\ln n).
$$
Thus the unique maximizing budget in §37 for large $k$ remains $k+2$ even for the enlarged range
$$
     k\le n\le k\left(\log_2 3+\frac{1}{(\ln k)^3}\right).
$$

**Proof.** Use the paired parity strings of §37, selecting one pair per counted cell, with differing last bits. The two strings $A,B$ have equal weight and equal Bernoulli mass. Each string occurs at most once. Their trajectories coalesce with equal counts at $n$ and never earlier with equal counts. A cut $j<n$ is admissible when the counts before bit $j$ are equal. Write $g_j$ for the signed state difference there (second minus first). It is nonzero and equals the difference of the two $X$ values on the remaining strings by the affine identity. Here
$$
 X(C)=\tfrac13\sum_{b<|C|} C_b
          \exp(b\ln2-N_b(C)\ln3),
$$
where $N_b$ counts ones in the first $b$ bits.

Except at cost $O(e^{-cT})$ in the bound on $F_n$, on **both** strings every interval of length $l$ has at least $p l-n/T$ ones. Indeed the bounded-increment tail bound and a union over intervals cost $O(n^2 e^{-2n/T^2})$ per string, and $n/T^2\ge T$. Thus on every suffix $X\le n\exp(2\ln(3)n/T)$, and
$$
              0<|g_j|<2^{L-1},\qquad L=\lceil 6n/T\rceil
$$
for large $n$. In particular no $L$ consecutive equal bits can start at an admissible cut, by parity coding.

Let $m_j$ count remaining disagreements, and $l_j$ remaining equal-bit steps whose pre-step counts differ. We now show that, except at cost $O(e^{-c u})$ for $u\gg\ln n$ with a sufficiently large implied constant, the following bounds hold at every admissible cut, with constants independent of $T,n,u$:
$$
 \begin{split}
 m_j &\le C_1\big((m_j-m_{j+L})\ln n+u\big)
                                          &&(j+L\le n),\\
 l_j &\le C_2(m_j\ln n+u).
 \end{split}
$$
Here $m_n=0$. In the first inequality the estimate is restricted to gaps obeying the gap bound. We bound probabilities using just the independent first string, with a union over deterministic cuts. This avoids conditioning on a cut selected from a pair.

**Disagreements.** Fix $j$. Expose the next $L$ bits of $A$. For any proposed set of $h$ disagreements there, those bits determine the entire second block. The two parity cylinders determine $g_j$ modulo $2^L$ and hence uniquely by the gap bound. There are at most $n^h$ choices. This step replaces a sum over the exponentially many gaps by a count of the discrepancies actually seen.

For each choice the two-stream experiment with this fixed gap continues with independent Bernoulli bits on the first stream. The count difference $r$ at the end of the observation has $|r|\le h$. From here the conditional argument of §30 gives
$$
 \Pr(r_{\rm end}=0,\ m_{j+L}\ge d\mid\text{observed block})
       \le e^{\nu r}\gamma^d,\qquad
 \nu=\tfrac12\ln(p/(1-p)),\quad \gamma=2\sqrt{p(1-p)}<1 .
$$
Indeed at each future disagreement the conditional mean of the exponential of $\nu$ times the count change is $\gamma$. The choice of gap uses no future bits, and future disagreement indicators are predictable once it has been chosen. Here $\nu$ is bounded and $\gamma$ is bounded away from one. With $d=C_1(h\ln n+u)-h$ and sufficiently large $C_1$, summing over choices, $h$ and $j$ proves the first inequality.

**Matches at unequal counts.** Fix $j$ and the remaining number $m$ of disagreements. For each of at most $n^m$ position sets, the backward argument of §30 bounds the probability for $l_j\ge v$ by $\zeta^{v-m}$ with $\zeta$ bounded away from one. This includes all orientations and gaps at once. Both end counts agree across the two streams at the respective ends of the suffix. Choose $v=C_2(m\ln n+u)$ and sum over $m,j$. This proves the second inequality.

**Iteration.**

Take $u=\epsilon T/\ln n$ with $\epsilon>0$ small and fixed. This is much larger than $\ln n$. The trivial $h\le L$ in the first inequality at zero and then the second inequality give
$$
           l_0+m_0=O(L\ln^2 n+u\ln n)=o(n).
$$
Start at zero, observe $L$ bits, then advance to the first admissible cut at or after the end of the observation. Any skipped positions have unequal pre-step counts, so the **total** skipped is at most $l_0+m_0$. Consequently we may make $\lfloor n/(4L)\rfloor$ such observations and still end at an admissible cut $j_*$ before $n/2$, for large $n$. The final time $n$ itself has equal counts, so a next equal-count date always exists.

As long as $m_j>2 C_1u$, the first inequality and monotonicity show that the next remaining count of disagreements is at most
$$
               m_j(1-1/(2C_1\ln n)).
$$
The number of rounds is $\gg T\ge(\ln n)^3$, so $m_{j_*}\le2C_1u$. Then the second inequality gives $m_{j_*}+l_{j_*}\le C_3\epsilon T$ with $C_3$ independent of $\epsilon$. Every other position in this suffix is an equal-bit step at equal counts. They form at most $1+m_{j_*}+l_{j_*}$ runs, each shorter than $L$ by the gap bound. Thus
$$
          n/2\le n-j_*\le (1+C_3\epsilon T)(L+1),
$$
impossible for sufficiently small $\epsilon$ and large $n$. The exceptional probabilities prove the bound on $F_n$.

**The fraction of represented cells.**

At every $p\in[p_0,P]$ take $T=n^{1/3}$. The derivatives of any fixed order $h$ of $F_n$ are bounded by $C_h n^h F_n$ on this interval by differentiating each nonnegative term. This gives right smoothness of $z=1-\sum F_n$ at $p_0$. If $z(p_0)=0$ then $Z_n(p_0)=\sum_{j>n}F_j(p_0)$ tends to zero faster than any power, contradicting the endpoint lower bound of §37. Thus $z$ has a positive minimum on $[p_0,P]$ by §37.

For $p=k/n$ in the stated range, on every sufficiently large $j\le n$ the **same** bias satisfies $p\ge p_0-(\ln j)^{-3}$. Thus $F_j(p)\ll e^{-c(\ln j)^2}$. Apply the iterated integer recursion of §37. For $j\le n/2$ the conditional probability of each specified initial pattern given total $k$ is $O(1)$ times its free probability, by dividing the maximum binomial mass at length $n-j$ by the central mass at length $n$. For $j>n/2$ the ratio is $O(\sqrt n)$. The resulting tails in that recursion are uniformly small beyond sufficiently large fixed cutoffs. Hence along any sequence with $p\to p'\in[p_0,P]$, the fixed-weight ratio converges to $z(p')$, using convergence of the pattern probabilities for fixed $j$. This proves the lower bound for $R_n(k)$.

For the overlap estimate, for $k\le j\le n$ use nonnegativity in $d_j(k)p^k(1-p)^{j-k}\le F_j(p)$, this time with $T_j=(j/n)^{1/3}T$ if that is at least $(\ln j)^3$, and $(\ln j)^3$ otherwise. Both choices are at most $T$ and at least a constant times $T$ in this range. Since $\binom nk p^k(1-p)^{n-k}\gg n^{-1/2}$,
$$
 \frac{1}{\binom nk}\sum_{j=k}^n d_j(k)
      \ll \sqrt n\sum_{j=k}^n (1-p)^{n-j} F_j(p)
      \ll \exp(-c'T/\ln n).
$$
Use the cumulative identity in §37 to conclude. Finally fix $1<b<\log_2 3$. For $n\le bk$ use §37. From there to the upper endpoint in the proposition use the overlap estimate with $P=1/b$, since $p_0-k/n\le(p_0^2+o(1))/(\ln n)^3$. This proves the assertion about the maximizing budget.

The same estimates yield the second-order fixed-weight expansion of §37 uniformly **including** $p_0$ on $[p_0,P]$, using a cutoff $(\ln n)^6$ in place of $C\ln n$ in the proof there. The remainder is summable after removing its $n^{-2}$ factor since $\sum j^4 F_j(p)$ is uniformly bounded. We do not infer analyticity at $p_0$ from the derivative bounds.

For a fixed $p<p_0$ the real coordinate estimate used here would require observing a fixed positive fraction of the suffix. This leaves only boundedly many disjoint observations before $n/2$, and the contraction no longer suffices. In particular the extension does not reach $1/a$, which governs the logarithmic correction.
