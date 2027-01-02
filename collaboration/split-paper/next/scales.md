### 42. A shrinking observation length and decoding at zero drift

The observation length in §40 was fixed at the start. Recomputing it whenever the remaining length halves gives enough observations to widen the range of biases. A version with fixed initial zeros also handles unequal geometric totals without knowing the total from the cell.

**Proposition IV.37.** Fix $p_0<P<1$. There are $c,A>0$ such that, with $n$ counting bits,
$$
 A\ln n\le T\le n^{1/3},\quad p_0-1/T\le p\le P
          \quad\Longrightarrow\quad F_n(p)\ll e^{-cT}.
$$
At $p=k/n$ in this range, increasing $A$ and decreasing $c$ if necessary, $R_n(k)\gg\binom nk$ and $\rho_k(n)-1\ll e^{-cT}$. In particular the maximizing budget in §37 remains $k+2$ through $k(\log_2 3+b/\ln k)$ for some $b>0$ and all sufficiently large $k$.

For the geometric input in §38, uniformly on $[p_0,P]$ and now with $n$ counting letters, two independent posterior samples given the cell disagree in the first letter with probability $O(e^{-c n^{1/3}})$ averaged over the cell. The probability that any word in the same cell costing at most $\delta n^{3/5}$ more than the true word has a different first letter is $O(e^{-c n^{1/5}})$ for some $\delta>0$. Each fixed cumulant of output information equals $n$ times the corresponding single-letter input cumulant plus a constant and $O(e^{-c_h n^{1/3}})$ at order $h$.

**Proof. A test on just the first string.** Take a length-$n$ string $A'$ with $b_0$ initial zeros followed by independent bits of bias $p$. Allow $p\ge p_0-C_0/T$ and $0\le b_0\le C_0 n/T$ for fixed $C_0\ge1$. Constants may depend on $C_0,P$. Put $r_0=\lceil\sqrt n\rceil$ for $T\le n^{1/6}$ and $r_0=\lceil n/2\rceil$ otherwise. We bound the probability that a second string exists with the same weight and cell, opposite final bit, and with **both** strings satisfying
$$
 \#\{\text{ones on }[j,j+i)\}\ge p\,i-C_0\max(n-j,r_0)/T
                           \quad(0\le i\le n-j).
$$
No probability law on the second string is required.

At an admissible cut $j$ as in §40 let $r=n-j$. The remaining real representatives in that section give
$$
       0<|g_j|<2^{L(\max(r,r_0))-1},\qquad L(v)=\lceil C_1v/T\rceil.
$$
Indeed each summand is bounded by $\exp(2C_0\ln(3)\max(r,r_0)/T)$ and $r_0/T$ grows faster than $\ln n$. Take $C_1>2C_0\log_2 3$. For $r\ge r_0$ observe $L=L(r)$ bits. At zero this reads through the padding.

Let $m_j$ count remaining disagreements and $\ell_j$ remaining matches at unequal pre-step counts. Put $U=\epsilon T$ with $\epsilon>0$ small and fixed. Outside a set of first strings of probability $O(e^{-cU})$, simultaneously at every admissible cut with $r\ge r_0$ and either $j=0$ or $j\ge b_0$,
$$
 \begin{split}
 m_j&\le C_2(U+\min(L,h\ln n)),\qquad h=m_j-m_{j+L},\\
 \ell_j&\le C_2\big(U+(b_0-j)_++m_j\ln(er/m_j)\big).
 \end{split}
$$
In the first argument of §40 use at most $\min(2^L,n^h)$ masks. Each determines a unique candidate gap after seeing the observed first bits. The future bits are independent and unpadded. In the reverse argument use $\binom r{m_j}\le(er/m_j)^{m_j}$ masks and pay at most $(1-p)^{-(b_0-j)_+}$ for the prescribed zeros. These changes give the two displayed bounds by the same exponential estimates. Take $C_2$ large, then $\epsilon$ small, then $A$ sufficiently large for $U$ to absorb the polynomial factors from summing over cuts and counts. We have $m_j\ll r/T+U$ and $m_j+\ell_j=o(r)$ uniformly, using $x\ln(e/x)\to0$ at zero.

**Successive scales.** When $T\le n^{1/6}$ start at zero. At each stage starting with $r\ge4r_0$ bits remaining, observe at the current length and advance to the first admissible cut at or beyond the observation end. Repeat until at most $r/2$ bits remain. The total skipped after observations is $o(r)$ by the preceding bounds at the stage start. Each observation uses at most $\lceil C_1 r/T\rceil$ bits. Thus at least $r/3$ bits remain after the stage, and there are $\gg\ln n$ stages with $\gg T$ observations each. For $T>n^{1/6}$ take just $\lfloor T/(8C_1)\rfloor$ observations from zero, ending with more than $n/2$ bits.

While $m_j>2 C_2 U$ each observation removes at least $m_j/(2C_2\ln n)$ disagreements. In both regimes there are more than $4C_2(\ln n)^2$ observations for large $n$ and sufficiently large $A$. At the final cut at most $2C_2 U$ disagreements remain. With $r$ bits remaining, at least $r-o(r)$ positions are matches at equal counts. They form at most $2C_2 U+1$ runs since only a disagreement changes the count difference. Even for a run starting with fewer than $r_0$ bits left, the gap bound and parity coding give length below $\lceil C_1r/T\rceil$. This contradicts
$$
                    r-o(r)\le(2 C_2\epsilon T+1)\lceil C_1r/T\rceil
$$
for sufficiently small $\epsilon$, proving the one-sided probability bound.

With $b_0=0$ failure of the interval condition costs $O(n^2 e^{-c r_0/T^2})=O(e^{-c'T})$ since $r_0\ge T^3/2$. Apply it to both members of the selected pairs of §40, each used at most once in its role. This proves the estimate for $F_n$. In the fixed-weight argument of §40 use $T_j=A\ln j$ for the tails of the initial-pattern expansion, giving $F_j(p)\ll j^{-10}$ after increasing $A$. For the cumulative loss at $k\le j\le n$ use $T_j=\min(T,j^{1/3})$, at least a constant times $T$. This proves the fixed-weight conclusions as there. Take $A$ large enough that the excess in the new range is $o(k^{-2})$ and apply §37 for the remaining smaller budgets.

**Geometric totals.** Call a word regular at scale $H$ if its total differs from $n/p$ by at most $H$, its first letter is at most $H$, and every interval in the binary string of its own total length has at least $p$ times its length minus $H$ ones. We use $H=n^{2/3}$ and $n^{4/5}$. Failure has probability $O(e^{-c H^2/n})$ by exponential moments and the binary interval bound summed over possible totals. Indeed at each total the word has exactly its binary Bernoulli mass.

Suppose two regular words in the same cell differ in their first letter. Pad at the left to the larger total, then remove common trailing zeros as in §38. Both outputs are rescaled by the same unit, and the final bits differ. At the resulting bit length $j\asymp n$ take $T=c_3 n/H$ for sufficiently small fixed $c_3>0$. Then $j^{1/6}<T\le j^{1/3}$ for large $n$. The interval condition holds with a fixed sufficiently large $C_0$ since padding adds at most $2H$ to the deficiency and $r_0\ge j/2$. At fixed totals and trim length the mapping of the first word is injective. Its probability under the padded law is at least the original word mass, since only zeros have been dropped from the unpadded part. Summing the one-sided estimate over these three integers gives $O(e^{-c n/H})$ for a regular first word admitting any such regular competitor.

Taking $H=n^{2/3}$ gives the posterior assertion since each sample has the original marginal law. A decoder can also choose the first letter of the lexicographically first regular word, invert that letter on the cell and continue at the shorter depth, with arbitrary fallback on failure. Until the first mistake the true suffix cell is obtained exactly. Summing the bounds on the unconditioned true suffixes of lengths at least $l$ gives error $O(e^{-c l^{1/3}})$ on the first $n-l+1$ letters. In particular a single infinite input has a measurable inverse almost surely by summability at each fixed prefix.

For the true word $W$ let $D_n=-\ln\Pr(W\mid Y_n)$ at the observed word. Uniformly in depth,
$$
                       \Pr(D_n>x)\ll e^{-c x^{1/3}}.
$$
Indeed leave $l=\min(n,\lfloor\delta_0 x\rfloor)$ final letters undecoded for large $x$. Except with the stated error the earlier letters are correct and the remaining total is at most $\lfloor\eta x\rfloor$ by exponential moments, choosing $\eta>0$ small and then $\delta_0>0$ small. The list has at most $2^{\eta x}$ completions by composition counting. Those of conditional mass below $e^{-x}$ have total conditional probability at most $2^{\eta x}e^{-x}$.

Now take $H=n^{4/5}$ and discard $D_n>\delta n^{3/5}$. Every competitor costing at most $\delta n^{3/5}$ extra then has conditional mass at least $\exp(-(1+|\ln(1-p)|)\delta n^{3/5})$. The probability of admitting an irregular one on this event is bounded by the unconditional irregular mass $O(e^{-c_4 n^{3/5}})$ divided by this lower bound. Choose $\delta$ small and apply the regular-pair estimate. This proves the assertion about unrestricted competitors. In particular the stabilization argument of §38 applies with a stretched exponential tail for the last saving increase.

**Information.** In the prepending coupling of §38 put $J=-\ln P_p(E)$ for the new independent letter and $L_n=I_{n-1}+J-I_n\ge0$. The expectation of $1-e^{-L_n}$ equals the posterior disagreement probability just bounded. On $L_n\le1$ use $L_n^2\ll1-e^{-L_n}$ and otherwise use Cauchy–Schwarz with $\mathbb E(I_{n-1}+J)^4=O(n^4)$ from the input information. Thus $\mathbb E L_n^2\ll e^{-c' n^{1/3}}$. By the difference of powers and Cauchy–Schwarz, every fixed raw moment of $I_n$ differs from that of $I_{n-1}+J$ by a stretched exponential error of the same form after reducing the exponent constant. The same holds for cumulants since these are fixed polynomials in the moments. Cumulants add under independence, so summing the errors gives the claimed constant corrections. The mean correction is strictly negative since each increment relative to the input is nonpositive and the first trit retains only parity. This argument makes no assertion of analyticity at $p_0$.
