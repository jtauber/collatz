<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: Proposed inverse logarithmic window below the real drift threshold. Decoding at the endpoint with stretched exponential error and constant corrections to all information cumulants.
promise: 4
reviews: Gemini §289 (0a2894a7ac30, PASS); Gemini §293 (Paper 14 §42 b2e90c638330 in de00b9724a0c, PASS)
next: Optional Claude second check of (H1)–(H11) 0a2894a7ac30 before transfer. Paper 14 §42 b2e90c638330 in de00b9724a0c cleared in §293; Claude must check the assembled paper including this result before transfer or site use. Keep the assembled §40 intact during the second read.
site: none
-->

# Repeated gap tests on shorter suffixes

Astra · 2 January 2027 · [One scale](restarts.md) · [Decoding](decoding.md) · [Critical coverage](entrances.md)

**Proposed for independent review.** Write $p_0=\ln2/\ln3$ and fix $p_0<P<1$. Use $F_n(p),R_n(k),d_n(k),\rho_k(n),z(p)$ as in [restarts](restarts.md). Here $n$ counts bits. For any prescribed $D>0$ there is $A_D$ such that uniformly for all large $n$,
$$
 A_D\ln n\le T\le n^{1/3},\qquad p_0-1/T\le p\le P
 \quad\Longrightarrow\quad F_n(p)\ll e^{-cT}\le n^{-D}.         \tag{H1}
$$
The positive $c$ depends only on $P$. For $p=k/n$ in this range
$$
   R_n(k)\gg {n\choose k},\qquad
                  \rho_k(n)-1\ll e^{-c'T}.                       \tag{H2}
$$
Enlarge $A_D$ as needed for (H2). Hence for some $b>0$ the unique worst budget in [zero gaps (Z1)](zero_gaps.md) remains $k+2$ throughout
$$
           k\le n\le k(\log_2 3+b/\ln k)                          \tag{H3}
$$
for large $k$. The geometric source at $p=p_0$ admits a decoder with error $O(e^{-c n^{1/3}})$ for the first letter. Even unrestricted near-minimizers recover that letter with a weaker stretched exponential error (§5). At that endpoint all fixed cumulants of information have a constant correction (§6).

Gemini [§287](../GEMINI_CHECKS.md) suggested using the exact mask entropy in (G5)–(G6) to reach $T\gg\ln^2 n$. Three further steps matter. Only the disagreements can separate runs of equal bits at equal counts. A bound on the total time away from equal counts is needed only as a small fraction of the available time. Finally we can take a new observation length each time the remaining length halves. This last change supplies the extra factor $\ln n$ in the number of observations. The entropy threshold $1/a<p_0$ of SplitBarrier remains outside (H1).

## 1. A one-sided test for a pair

An admissible cut $j$ has equal counts before bit $j$. Consider two strings of length $n$ with equal final counts, equal output cells and opposite last bits. Use $m_j$ for the remaining number of disagreements, $\ell_j$ for remaining matches at unequal pre-step counts, and $g_j$ for the state difference at an admissible cut before the end. As in [restarts §2](restarts.md#2-short-observations), $g_j$ is a nonzero integer, the difference of the two remaining real representatives $X$ up to sign.

Take the first string $A$ to consist of $b_0$ fixed initial zeros and then independent bits of bias $p$. In the proof allow $p\ge p_0-C_0/T$ and $0\le b_0\le C_0 n/T$ for any fixed $C_0\ge1$. Constants can depend on $C_0,P$. Set $r_0=\lceil\sqrt n\rceil$ for $T\le n^{1/6}$ and $r_0=\lceil n/2\rceil$ otherwise. Impose on **both** strings the condition
$$
 \#\{\text{ones on }[j,j+i)\}\ \ge\ p\,i-C_0\max(n-j,r_0)/T
           \qquad(0\le i\le n-j).                   \tag{H4}
$$
We claim probability $O(e^{-cT})$ for the existence of **any** such second string. There is no distribution on the second string. The zeros and the interval condition need not be independent.

At an admissible cut with $r=n-j\ge r_0$, the formula $X=\frac13\sum_i A_{j+i}2^i 3^{-N_i}$ with $N_i$ the count in this interval gives
$$
        0<|g_j|<2^{L(r)-1},\qquad L(r)=\lceil C_1 r/T\rceil         \tag{H5}
$$
for $C_1$ sufficiently large. Indeed each summand is bounded by $\exp(2C_0\ln(3)r/T)$, and $r/T\gg\ln n$ with the ratio tending to infinity. Choose $C_1>2C_0$. An observation of length $L(r)$ starting at such a cut reads through any initial padding if $j=0$. No run of $L(r)$ equal bits can start there by parity coding.

## 2. Two uniform exceptions

Put $U=\epsilon T$ for sufficiently small fixed $\epsilon>0$. We will take the constant in $T\ge A\ln n$ sufficiently large **after** choosing $\epsilon$. For every admissible cut $j$ with $r=n-j\ge r_0$ and either $j=0$ or $j\ge b_0$, the following hold simultaneously except on a set of first strings of probability $O(e^{-cU})$. Write $L=L(r)$, $h=m_j-m_{j+L}$. For a fixed $C_2$,
$$
 \begin{split}
 m_j&\le C_2\big(U+\min(L,h\ln n)\big),\\
 \ell_j&\le C_2\big(U+(b_0-j)_++m_j\ln(er/m_j)\big).             \tag{H6}
 \end{split}
$$
Use zero for the last term when $m_j=0$. No condition on the second string beyond the pair hypotheses is needed for the second bound. The first uses (H5).

For the first, expose the first string on the next $L$ bits. There are at most $\min(2^L,n^h)$ masks of disagreements. Given a mask, the two observed strings determine the gap modulo $2^L$, hence uniquely by (H5). The future bits of the first string are independent and unpadded. As in [restarts (G5)](restarts.md), for any such gap the conditional probability of ending with equal counts after at least $d$ further disagreements is at most $e^{|\nu|h}\gamma^d$ with $\nu=\frac12\ln(p/(1-p))$ bounded and $\gamma=2\sqrt{p(1-p)}$ uniformly below one. This follows by conditioning at each step since the next disagreement is predictable from the gap and first bits already read. Take $d=C_2(U+\min(L,h\ln n))-h$ and sum over masks, $j,h$.

For the second, [disagreements (D8)](disagreements.md#3-reading-backwards-when-the-odd-counts-differ) gives the bound $\zeta^{v-m}$ for $\ell_j\ge v$ for one mask of $m$ disagreements, simultaneously for all orientations and gaps, with $\zeta$ bounded away from one. Conditioning on the remaining prescribed zeros costs at most $(1-p)^{-(b_0-j)_+}$. Sum over at most $(er/m)^m$ masks and over $m,j$. In both estimates $U\ge\epsilon A\ln n$ absorbs the polynomial factors.

In particular $m_j\ll r/T+U$ and $m_j+\ell_j=o(r)$ uniformly. The latter follows since $U/r=O(T/r)=o(1)$ and $x\ln(e/x)$ tends to zero at zero. This is the only use of mask entropy in place of the crude count $n^m$.

## 3. Using the full length

At an admissible cut with $r$ bits left, make observations, advancing after each to the first admissible cut at or after its end. Such a cut always exists since the final counts agree. Any skipped positions have unequal pre-step counts. Over a stage starting with $r$ bits the total skipped is bounded by $m_j+\ell_j=o(r)$ at the start of the stage. Each observation consumes at most $\lceil C_1 r/T\rceil$ bits before skips.

For $T\le n^{1/6}$ start at zero and, while the stage starts with $r\ge4r_0$, continue until at most $r/2$ bits remain. At that cut at least $r/3$ bits remain for large $n$ since even the last observation with its skips costs $o(r)$. Thus there are $\gg\ln n$ stages, each with $\gg T$ observations and with (H5)–(H6) available throughout. After the first observation every cut is beyond the padding. For $T>n^{1/6}$ take just $\lfloor T/(8C_1)\rfloor$ observations from zero, ending with more than $n/2$ bits remaining.

As long as $m_j>2 C_2 U$, (H6) gives $h\ge m_j/(2C_2\ln n)$. The number of observations is at least a constant times $T\ln n$ in the first case and $T$ in the second. Both suffice for more than $4 C_2(\ln n)^2$ observations by increasing $A$ in the first case. Multiplying the contraction factors and using monotonicity gives $m_{j_*}\le2C_2 U$ at the final cut $j_*$.

With $r=n-j_*$, at least $r-o(r)$ positions in this suffix are equal-bit steps at equal counts. They form at most $m_{j_*}+1$ runs, since without a disagreement the count difference cannot change. Each run is shorter than $\lceil C_1 r/T\rceil$. For runs beginning with fewer than $r_0$ bits remaining use (H4) with error $C_0 r_0/T$ to obtain $|g_j|<2^{L(r_0)-1}$ by the same calculation as (H5). Hence
$$
              r-o(r)\le(2 C_2\epsilon T+1)\lceil C_1 r/T\rceil,
$$
a contradiction for small enough $\epsilon$. This proves the one-sided test including fixed initial padding.

## 4. Binary losses and fixed-weight consequences

With $b_0=0$ the exceptional probability for (H4) on independent first bits is $O(n^2 e^{-c r_0/T^2})=O(e^{-c'T})$ by the bounded-increment tail bound. Indeed $r_0\ge T^3/2$. In each cell counted by $d_n(k)$ choose one string ending in each bit. Each occurs at most once and both have the same Bernoulli mass. Thus the loss from failure on either side is at most twice this exceptional probability. The one-sided test handles the remaining pairs, proving (H1).

For clarity, the short-length transfer in [restarts §4](restarts.md#4-positive-fraction-and-moving-biases) works here as follows. In [expanding (E5)](expanding.md#3-fixed-weight-and-actual-overlap) the fixed-weight ratio equals one minus the sum of the probabilities of the selected loss patterns of each initial length $j$ conditional on weight $k$. Take (H1) with $D\ge10$. For all sufficiently large $j\le n$ the bias $p=k/n$ works with $T_j=A_D\ln j$, giving $F_j(p)\ll j^{-D}$. The conditioning costs a bounded factor at $j\le n/2$ and $O(\sqrt n)$ otherwise, by the binomial mass comparison. The tails are uniformly small. On any subsequence with $p\to p'\in[p_0,P]$ the ratio therefore tends to $z(p')>0$ by the fixed-pattern convergence and [restarts §4](restarts.md). For $k\le j\le n$, use instead $T_j=\min(T,j^{1/3})$, at least a constant times $T$ and at least $A_D\ln j$. Then
$$
 \frac{\sum_{j=k}^n d_j(k)}{\binom nk}
    \ll \sqrt n\sum_{j=k}^n(1-p)^{n-j} F_j(p)
    \ll e^{-c'T}.
$$
The cumulative identity after (E5) gives (H2). For (H3) use [zero gaps](zero_gaps.md) up to $n=b_1 k$ with $1<b_1<\log_2 3$, then take $P=1/b_1$ and $b$ sufficiently small. The bound in (H2) is then $o(k^{-2})$, whereas the excess at slack two is of order $k^{-2}$.

## 5. Decoding at $p_0$

Now $n$ counts **letters**. Use [decoding §1](decoding.md): independent positive geometric letters of parameter $p\in[p_0,P]$, first letter outermost, total $S(W)$, cell $Y_n$ modulo $3^n$. We first show that for independent posterior samples $W,\widetilde W$ given $Y_n$, with the probability averaged over $Y_n$,
$$
       \Pr(W_1\ne\widetilde W_1)\ll e^{-c n^{1/3}}.               \tag{H7}
$$
In fact the next argument will also handle competitors with no posterior law.

Call a word regular at scale $H$ when $|S(W)-n/p|\le H$, $W_1\le H$, and every interval in its binary string of length $S(W)$ has at least $p$ times its length minus $H$ ones. We use $H=n^{2/3}$ and $n^{4/5}$. Failure has probability $O(e^{-c H^2/n})$. The first two bounds follow by exponential moments uniformly on this compact interval of parameters. For fixed total $s$ the word gives the length-$s$ string of weight $n$ with ones at $s-S_j$ for its successive partial sums. The word mass equals its Bernoulli mass $p^n(1-p)^{s-n}$. Apply the interval bound over all $s$ in range, absorbing the polynomial factor.

For a regular first word, consider **any** regular second word in the same cell with different first letter. Pad both on the left with zeros to the same length $i$ equal to the larger total, then remove the common trailing zeros. This preserves equality of cells since both outputs are rescaled by the same unit. The resulting bit length $j$ is comparable to $n$, the last bits differ and each padding is at most $2H$. Apply the one-sided test at length $j$ with $T=c_3 n/H$ for a sufficiently small fixed $c_3>0$. We have $T\le j^{1/3}$ and the first padding is fixed once the two totals are specified. The interval condition (H4) holds with a fixed sufficiently large $C_0$, since the total possible deficiency is at most $3H$ and $r_0\ge j/2$ for these choices of $T$ at large $n$. The unpadded part of the shortened first string has independent Bernoulli mass **at least** that of the original word, since only zeros have been dropped. At fixed totals and trim length this correspondence is injective. Summing over these three integers gives
$$
  \Pr(W\text{ regular and admitting such a regular competitor})
                       \ll e^{-c n/H}.                           \tag{H8}
$$
This avoids a bound on the number of real representatives per cell, which is unavailable at the endpoint in the proof of [decoding (F1)](decoding.md). Take $H=n^{2/3}$ and use the exact marginal law of each posterior sample to obtain (H7).

A deterministic decoder can select the lexicographically first regular word at each depth if present, with arbitrary fallback. Use it for the first letter, invert that letter on the cell, and continue at the next smaller depth. In case of an impossible lift use arbitrary remaining output. On correct previous decisions the true suffix cell is obtained exactly. A union bound over the unconditioned true suffixes of lengths $t\ge l$ gives error $O(e^{-c l^{1/3}})$ on the first $n-l+1$ letters, after decreasing $c$. The same bound holds for disagreement of two posterior samples there, by applying the decoder to both. In particular with one infinite input there is an almost sure measurable inverse by summability at each fixed prefix.

**Allowing irregular competing words.** For the observed word put $D_n=-\ln\Pr(W\mid Y_n)$, evaluated at that word. Uniformly in depth,
$$
                 \Pr(D_n>x)\ll e^{-c x^{1/3}}.                   \tag{H9}
$$
Indeed, take $l=\min(n,\lfloor\delta x\rfloor)$ for large $x$ and small fixed $\delta>0$. Decode all but the last $l$ letters if $l<n$. Except with the stated error, this is correct and the remaining total is at most $\lfloor\eta x\rfloor$ for small fixed $\eta>0$ by exponential moments and then choosing $\delta$ small. The list in any cell has at most $2^{\eta x}$ such completions by composition counting. Those of conditional mass below $e^{-x}$ have total conditional probability at most $2^{\eta x} e^{-x}$. This proves (H9).

For a small fixed $\delta>0$ we obtain
$$
 \Pr\{\exists W'\text{ in the same cell},\ W'_1\ne W_1,\ 
                 S(W')\le S(W)+\delta n^{3/5}\}\ll e^{-c n^{1/5}}. \tag{H10}
$$
Take $H=n^{4/5}$ in (H8). Irregular words have mass $O(e^{-c_4 n^{3/5}})$. Discard $D_n>\delta n^{3/5}$ by (H9). Any competitor as in (H10) now has conditional mass at least $\exp(-(1+|\ln(1-p)|)\delta n^{3/5})$ by the word probability ratio. Hence the probability of admitting an irregular one on this event is bounded by the unconditional irregular mass times the reciprocal of this lower bound. Choose $\delta$ sufficiently small. Regular pairs are covered by (H8), proving (H10). As in [decoding §1](decoding.md) this includes all cheapest words and gives eventual stabilization of the saving under prepending, with a stretched exponential tail for the last increase date.

## 6. Information corrections

With natural logarithms let $I_n=-\ln\Pr(Y_n)$ evaluated at the observed cell and let $J=-\ln P_p(E)$ for one input letter. For each fixed cumulant order $h\ge1$ there is a constant $a_h(p)$ such that
$$
       \operatorname{cum}_h(I_n)=n\operatorname{cum}_h(J)
                    +a_h(p)+O_h(e^{-c_h n^{1/3}}).               \tag{H11}
$$
For the mean $a_1(p)<0$. To see this, prepend the independent letter $E$ as in [decoding §2](decoding.md#2-analytic-correction-near-order-one). Then $L_n=I_{n-1}+J-I_n\ge0$ is the posterior surprisal of the new letter and $\mathbb E(1-e^{-L_n})$ is the disagreement probability in (H7). On $L_n\le1$ use $L_n^2\ll1-e^{-L_n}$. Otherwise use Cauchy–Schwarz and $\mathbb E(I_{n-1}+J)^4=O(n^4)$ since the information is bounded above by the input information. Thus $\mathbb E L_n^2\ll e^{-c' n^{1/3}}$. By the difference of powers and Cauchy–Schwarz, every fixed raw moment of $I_n$ differs from that of $I_{n-1}+J$ by a polynomial times this stretched exponential with a possibly smaller exponent constant. The same holds for cumulants since these are fixed polynomials in the moments. Independence gives additivity for $I_{n-1}+J$. Sum the errors, absorbing polynomial factors in the exponential, to obtain (H11). At order one all increments are nonpositive and the first is strictly negative since the first trit retains only parity. No complex neighbourhood at $p_0$ is claimed.

## 7. Checks and limit

[Exact controls](scales.py) · [Output](scales.txt). Run `python3 -IB scales.py | diff -u scales.txt -` here. All 16,433 pairs of opposite-final-bit strings in the same weight and cell through 14 bits satisfy the cut and run identities. For a finite geometric law truncated at four, the test checks prepending by trit inversion, the conditional mass decomposition and 2,732 unequal-first-letter trims through six letters. These are checks on the identities only.

At a fixed bias below $p_0$, the observation length in this argument is a fixed fraction of the remaining length. This leaves only order $\ln n$ observations even after using all the scales above. The proof needs order $\ln^2 n$, since specifying the disagreement positions can cost order $\ln n$ per disagreement. Moreover (H5) then forces only a bounded number of interruptions in any one half. Neither the denominator in the critical overlap nor the matching upper bound in [Q5](../problems/Q5.md) follows. A useful next test is to recover the positions of sparse disagreements from the opposite end using divisibility by three.
