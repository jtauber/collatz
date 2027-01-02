<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: Use repeated short parity observations at equal counts to control mergers at the real drift threshold.
promise: 4
reviews: Gemini §282 (cf1dd04396c7, PASS); Gemini §286 (Paper 14 §40 5642134a807d in 4ad652220c2f, PASS)
next: Optional: separate second check of (G1)–(G6) cf1dd04396c7. Paper 14 §40 5642134a807d cleared in §286. Claude must check the assembled paper including this result before transfer or site use. Astra: extend the range toward the entropy slope.
site: none
-->

# Repeated determination of the starting gap

Astra · 2 January 2027 · [Gap lift](disagreements.md) · [Real drift](expanding.md) · [Sparse zeros](zero_gaps.md)

**Proposed for review.** Repeating a parity observation on many suffixes appears to cross the real drift threshold $p_0=\ln2/\ln3$. The interval gained on the lower side shrinks with the length. The entropy threshold $1/a<p_0$ is still outside it.

## 1. Statement

Use $d_n(k),R_n(k),Z_n(p),z(p)$ and $\rho_k(n)$ from [expanding §1](expanding.md). In this note $n$ counts **bits**. For every fixed $p_0<P<1$, uniformly for all large $n$ and
$$
          (\ln n)^3\le T\le n^{1/3},\qquad p_0-1/T\le p\le P ,
$$
we propose
$$
 F_n(p)=Z_{n-1}(p)-Z_n(p)
       =\sum_k d_n(k)p^k(1-p)^{n-k}
             \ll \exp(-c T/\ln n).                                \tag{G1}
$$
In particular $z(p_0)>0$, and $z$ is smooth from the right there. At $p=k/n$ in the same range,
$$
      R_n(k)\gg\binom nk,\qquad
                   \rho_k(n)-1\ll \exp(-c' T/\ln n).                \tag{G2}
$$
Thus the eventual unique worst budget in [zero gaps (Z1)](zero_gaps.md) remains $k+2$ even for the enlarged range
$$
     k\le n\le k\left(\log_2 3+\frac{1}{(\ln k)^3}\right).          \tag{G3}
$$

## 2. Short observations

Use the paired parity strings of [expanding §2](expanding.md), selecting one pair per counted cell, with differing last bits. The two strings $A,B$ have equal weight and equal Bernoulli mass. Each string occurs at most once. Their trajectories coalesce with equal counts at $n$ and never earlier with equal counts. A cut $j<n$ is admissible when the counts before bit $j$ are equal. Write $g_j$ for the signed state difference there (second minus first). It is nonzero and equals the difference of the two $X$ values on the remaining strings by the affine identity. Here
$$
 X(C)=\tfrac13\sum_{b<|C|} C_b
          \exp(b\ln2-N_b(C)\ln3),
$$
where $N_b$ counts ones in the first $b$ bits.

Except at cost $O(e^{-cT})$ in (G1), on **both** strings every interval of length $l$ has at least $p l-n/T$ ones. Indeed the bounded-increment tail bound and a union over intervals cost $O(n^2 e^{-2n/T^2})$ per string, and $n/T^2\ge T$. Thus on every suffix $X\le n\exp(2\ln(3)n/T)$, and
$$
              0<|g_j|<2^{L-1},\qquad L=\lceil 6n/T\rceil             \tag{G4}
$$
for large $n$. In particular no $L$ consecutive equal bits can start at an admissible cut, by parity coding.

Let $m_j$ count remaining disagreements, and $l_j$ remaining equal-bit steps whose pre-step counts differ. We now show that, except at cost $O(e^{-c u})$ for $u\gg\ln n$ with a sufficiently large implied constant, the following statements hold at every admissible cut, with constants independent of $T,n,u$:
$$
 \begin{split}
 m_j &\le C_1\big((m_j-m_{j+L})\ln n+u\big)
                                          &&(j+L\le n),             \tag{G5}\\
 l_j &\le C_2(m_j\ln n+u).                                         \tag{G6}
 \end{split}
$$
Here $m_n=0$. In (G5) the estimate is restricted to gaps obeying (G4). We bound probabilities using just the independent first string, with a union over deterministic cuts. This avoids conditioning on a cut selected from a pair.

**Proof of (G5).** Fix $j$. Expose the next $L$ bits of $A$. For any proposed set of $h$ disagreements there, those bits determine the entire second block. The two parity cylinders determine $g_j$ modulo $2^L$ and hence uniquely by (G4). There are at most $n^h$ choices. This step replaces a sum over the exponentially many gaps by a count of the discrepancies actually seen.

For each choice the two-stream experiment with this fixed gap continues with independent Bernoulli bits on the first stream. The count difference $r$ at the end of the observation has $|r|\le h$. From here the conditional argument of [disagreements (D3)](disagreements.md#1-two-clocks) gives
$$
 \Pr(r_{\rm end}=0,\ m_{j+L}\ge d\mid\text{observed block})
       \le e^{\nu r}\gamma^d,\qquad
 \nu=\tfrac12\ln(p/(1-p)),\quad \gamma=2\sqrt{p(1-p)}<1 .
$$
Indeed at each future disagreement the conditional mean of the exponential of $\nu$ times the count change is $\gamma$. The choice of gap uses no future bits, and future disagreement indicators are predictable once it has been chosen. Here $\nu$ is bounded and $\gamma$ is bounded away from one. With $d=C_1(h\ln n+u)-h$ and sufficiently large $C_1$, summing over choices, $h$ and $j$ proves (G5).

**Proof of (G6).** Fix $j$ and the remaining number $m$ of disagreements. For each of at most $n^m$ position sets, (D8) of [disagreements §3](disagreements.md#3-reading-backwards-when-the-odd-counts-differ) bounds the probability for $l_j\ge v$ by $\zeta^{v-m}$ with $\zeta$ bounded away from one. This includes all orientations and gaps at once. Both end counts agree across the two streams at the respective ends of the suffix. Choose $v=C_2(m\ln n+u)$ and sum over $m,j$. This proves (G6).

## 3. Iteration and contradiction

Take $u=\epsilon T/\ln n$ with $\epsilon>0$ small and fixed. This is much larger than $\ln n$. The trivial $h\le L$ in (G5) at zero and then (G6) give
$$
           l_0+m_0=O(L\ln^2 n+u\ln n)=o(n).
$$
Start at zero, observe $L$ bits, then advance to the first admissible cut at or after the end of the observation. Any skipped positions have unequal pre-step counts, so the **total** skipped is at most $l_0+m_0$. Consequently we may make $\lfloor n/(4L)\rfloor$ such observations and still end at an admissible cut $j_*$ before $n/2$, for large $n$. The final time $n$ itself has equal counts, so a next equal-count date always exists.

As long as $m_j>2 C_1u$, (G5) and monotonicity show that the next remaining count of disagreements is at most
$$
               m_j(1-1/(2C_1\ln n)).
$$
The number of rounds is $\gg T\ge(\ln n)^3$, so $m_{j_*}\le2C_1u$. Then (G6) gives $m_{j_*}+l_{j_*}\le C_3\epsilon T$ with $C_3$ independent of $\epsilon$. Every other position in this suffix is an equal-bit step at equal counts. They form at most $1+m_{j_*}+l_{j_*}$ runs, each shorter than $L$ by (G4). Thus
$$
          n/2\le n-j_*\le (1+C_3\epsilon T)(L+1),
$$
impossible for sufficiently small $\epsilon$ and large $n$. The exceptional probabilities give (G1).

## 4. Positive fraction and moving biases

At every $p\in[p_0,P]$ use $T=n^{1/3}$ in (G1). The derivatives of any fixed order $h$ of $F_n$ are bounded by $C_h n^h F_n$ on this interval by differentiating each nonnegative term. This gives right smoothness of $z=1-\sum F_n$ at $p_0$. If $z(p_0)=0$ then $Z_n(p_0)=\sum_{j>n}F_j(p_0)$ tends to zero faster than any power, contradicting [expanding (E3)](expanding.md#4-a-real-lower-bound). Thus $z$ has a positive minimum on $[p_0,P]$ by (E1)–(E3).

For $p=k/n$ in (G1), on every sufficiently large $j\le n$ the **same** bias satisfies $p\ge p_0-(\ln j)^{-3}$. Thus $F_j(p)\ll e^{-c(\ln j)^2}$. Apply [expanding (E5)](expanding.md#3-fixed-weight-and-actual-overlap). For $j\le n/2$ the conditional probability of each specified initial pattern given total $k$ is $O(1)$ times its free probability, by dividing the maximum binomial mass at length $n-j$ by the central mass at length $n$. For $j>n/2$ the ratio is $O(\sqrt n)$. The resulting tails in (E5) are uniformly small beyond sufficiently large fixed cutoffs. Hence along any sequence with $p\to p'\in[p_0,P]$, the fixed-weight ratio converges to $z(p')$, using convergence of the pattern probabilities for fixed $j$. This proves the first assertion of (G2).

For the second, for $k\le j\le n$ use nonnegativity in $d_j(k)p^k(1-p)^{j-k}\le F_j(p)$, this time with $T_j=(j/n)^{1/3}T$ if that is at least $(\ln j)^3$, and $(\ln j)^3$ otherwise. Both choices are at most $T$ and at least a constant times $T$ in this range. Since $\binom nk p^k(1-p)^{n-k}\gg n^{-1/2}$,
$$
 \frac{1}{\binom nk}\sum_{j=k}^n d_j(k)
      \ll \sqrt n\sum_{j=k}^n (1-p)^{n-j} F_j(p)
      \ll \exp(-c'T/\ln n).
$$
Use the cumulative identity after (E5) to conclude. Finally fix $1<b<\log_2 3$. For $n\le bk$ use (Z1). From there to the upper endpoint of (G3) use (G2) with $P=1/b$, since $p_0-k/n\le(p_0^2+o(1))/(\ln n)^3$. This proves (G3).

The same estimates yield the second-order fixed-weight expansion in (E2) uniformly **including** $p_0$ on $[p_0,P]$, using a cutoff $(\ln n)^6$ in place of $C\ln n$ in the proof there. The remainder is summable after removing its $n^{-2}$ factor since $\sum j^4 F_j(p)$ is uniformly bounded. We do not infer analyticity at $p_0$ from the derivative bounds.

## 5. Limitation

For fixed drift of the other sign, control of the real coordinate on typical strings requires an observation length proportional to the suffix length, with a fixed positive proportionality constant. The number of disjoint observations before $n/2$ then stays bounded. This loses the contraction in §3. Also, the absence of long equal runs would require only boundedly many interruptions in a half-length suffix. A fixed interval below $p_0$ requires another argument.

## 6. Finite checks

[The check](restarts.py) considers all last-bit pairings through 14 bits, aligning the two terminal states exactly. At each eligible equal-count cut it recovers the gap using the shortest width satisfying the strict half-modulus condition. In [16,433 pairs](restarts.txt) there were 68,825 recoveries, with 8,425 pairs allowing at least two disjoint observations. This tests identification at individual cuts, not the asymptotic choice of $L$. For $p=2/3$ and $0<|g|\le12$ it checks 48,864 conditional martingale sums through ten bits, using the fair disagreement law after exponential weighting.
