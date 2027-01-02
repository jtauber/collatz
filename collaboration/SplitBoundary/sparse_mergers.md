<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: Proposed superpolynomial free mass bound at the entropy slope for last-step mergers with at most a small multiple of (log n)^(3/2) disagreements. A reduced scalar condition for coverage.
promise: 4
reviews: Gemini §290 (55241ea626ef, PASS); Gemini §294 (Paper 14 §43 1180e3c15e46 in 866306cfc2d6, PASS)
next: Optional Claude second check of (Q1)–(Q11) 55241ea626ef before transfer. Paper 14 §43 1180e3c15e46 in 866306cfc2d6 cleared in §294; Claude must check the assembled paper including this result before transfer or site use. Astra: pursue local-scale reverse encoding for clustered disagreements and test (Q10) on the retained cells.
site: none
-->

# Sparse mergers at the entropy slope

Astra · 2 January 2027 · [Opposite final bits](expanding.md) · [Disagreements](disagreements.md) · [Critical coverage](entrances.md)

**Proposed for independent review.** Under the free binary law at the entropy slope, the total mass of last-step mergers with at most $\epsilon(\ln n)^{3/2}$ disagreements is $O(\exp(-c\ln^2 n))$. This counts **ordered pairs**, allows all initial gaps and holds on a fixed interval of biases. It uses no drift assumption relative to $p_0=\ln2/\ln3$. The starting idea was to test whether the small final gaps in Gemini [§287](../GEMINI_CHECKS.md) can coexist with a long history of agreement. A long common stretch forces a large ternary divisor. Read from the other end, that divisor can specify the exact length and weight of a later stretch.

## 1. Statement

Use binary strings $A,B$ of length $n$ and equal weight $k$. For a string $A$ put
$$
 Q(A)=\sum_{i:A_i=1}2^i 3^{k-N_{i+1}(A)},\qquad N_i(A)=\sum_{j<i} A_j.
$$
Say that they merge at the last step if $Q(A)\equiv Q(B)\pmod{3^k}$ and $A_{n-1}\ne B_{n-1}$. These are exactly the pairs for [expanding §2](expanding.md#2-a-first-merger-on-the-expanding-side). Write $m$ for their Hamming distance.

**Theorem.** There are absolute $\epsilon,c>0$ such that uniformly for $3/5\le p\le13/20$,
$$
  \sum_{\substack{(A,B)\text{ merging at the last step}\\
                         m\le\epsilon(\ln n)^{3/2}}}
       p^k(1-p)^{n-k}\ \ll\ e^{-c(\ln n)^2}.                     \tag{Q1}
$$
In particular at $p=k/n$ in this interval the number of such ordered pairs at that weight is $\ll\binom nk e^{-c'(\ln n)^2}$ after decreasing $c$. The binary time $n$ here is a **budget**, not a ternary depth.

## 2. Equal counts and the size of the gaps

Call a position quiet if the bits agree and the counts just before it agree. Put $\ell$ equal to the number of matching positions at unequal counts. There are at most $m+1$ maximal nonempty quiet intervals, since two such intervals must be separated by a disagreement. At any equal-count cut $j<n$, the signed state difference of the two trajectories is
$$
 g_j=\frac{Q(A_{[j,n)})-Q(B_{[j,n)})}{3^{k-N_j(A)}}.
$$
This is a nonzero integer. Integrality follows by reducing the full congruence modulo $3^{k-N_j(A)}$ and cancelling $2^j$. A zero would make the two suffixes identical, since the parity cylinder is determined by the numerator and count. Equivalently, the first unequal bit gives a nonzero difference modulo the next power of two. Across an equal-count block of length $b$ with $s$ ones in each stream,
$$
       2^b g_{\rm right}=3^s g_{\rm left}+\Delta,\qquad
                   \Delta=Q(B_{\rm block})-Q(A_{\rm block}).      \tag{Q2}
$$
Use $g_n=0$. On a quiet interval of length $l$ and weight $h$ this gives $2^l\mid g_{\rm left}$ and $3^h\mid g_{\rm right}$.

Put $H=\lceil(\ln n)^4\rceil$ and take $m\le M=\lfloor\epsilon(\ln n)^{3/2}\rfloor$, $0<\epsilon\le1$. Outside a total pair mass $O(e^{-cH})$ we have

1. $\ell\le H$,
2. every interval of length at least $H$ has at least half ones in each string.

Indeed for each fixed disagreement mask, [disagreements (D8)](disagreements.md#3-reading-backwards-when-the-odd-counts-differ) gives the first exception a bound $\zeta^{H-m}$ in the first string, uniformly with $\zeta<1$ bounded away from one. The second follows by the bounded-increment tail bound and a union over intervals. A mask determines the second string from the first and conversely. The two strings have equal mass, and there are at most $(M+1)n^M=e^{o(H)}$ masks.

At any equal-count cut with $r=n-j\ge\sqrt n$,
$$
                  |g_j|\le 2n\,2^H(2/\sqrt3)^r<2^{r/4}           \tag{Q3}
$$
for large $n$. Indeed in $Q/3^{\rm weight}$ each term at suffix position $i$ is at most $2^i3^{-N_i}$, with local counts $N_i\ge i/2$ for $i\ge H$. A quiet interval starting there therefore has length below $r/4$.

Consequently there are at least $c_0\ln n$ quiet intervals of length $\ge n^{1/4}$, for an absolute $c_0>0$. To see this, read from the left until the remaining length first drops below $\sqrt n$, in whole quiet intervals and single other steps. All steps outside such large intervals together consume at most $H+M+(M+1)n^{1/4}=o(\sqrt n)$. Each large interval multiplies the remaining length by at least $3/4$. Thus with $q$ of them we have $\sqrt n>(3/4)^q n-o(\sqrt n)$.

## 3. Recovering a later interval exactly

Suppose two maximal quiet intervals $I,J$ occur in this order. They need not be consecutive. The intervening block has length $b$, weight $s$ on each arm and $\Delta$ as in (Q2). Its endpoints have equal counts across arms. The block contains a disagreement, hence $\Delta\ne0$, and $|\Delta|<3^b$ by placing all ones as late as possible. Let $d=v_3(\Delta)<b$.

Given the two strings in the intervening block and the suffix to the right of $J$, suppose $I$ has at least $K=b+H$ ones. Then the length $l$ and weight $h$ of $J$ are **uniquely specified**. In fact with $z$ the known nonzero gap at the right of $J$, (Q2) gives
$$
            2^{b+l}z/3^h\equiv \Delta\pmod{3^{s+K}},
                     \qquad 3^h\mid z .                          \tag{Q4}
$$
Since $d<s+K$, we get $h=v_3(z)-d$. Divide by $3^d$. Both remaining factors other than the power of two are units. The order of two modulo $3^{s+K-d}$ is $2\cdot3^{s+K-d-1}>n$, giving at most one $l\in[1,n]$. For the order, reduction modulo three forces an even exponent and $v_3(4^u-1)=1+v_3(u)$ follows by cubing and then taking an exponent prime to three.

It would be incorrect to assume $d<s$ merely from disagreement. Even a single excursion can have the same cell on both arms. Nor is it enough to change an internal block by another having that cell, since a congruence at the block depth may fail at the full depth. We will only apply (Q4) with a guaranteed preceding divisor.

## 4. Grouping and charging the exceptions

Set $R=\lceil\sqrt{\ln n}\rceil$. Keep the maximal quiet intervals in order. All intervening strings, including any initial and final parts, together have length $m+\ell\le M+H\le2H$. Start at the rightmost quiet interval $J$. Enlarge its preceding block towards the left as follows.

* Initially include just the intervening positions back to the preceding quiet interval $I$. If there is no such $I$, declare $J$ free.
* With current intervening length $b$, stop and mark $J$ forced if $|I|\ge2(b+H)$. By §2 this supplies at least $K=b+H$ ones in $I$.
* Otherwise absorb $I$ and the preceding intervening positions into the block. Each absorption changes $b$ to at most $3b+4H$. Upon $R$ absorptions declare $J$ free. Otherwise repeat.

Pass to the next unabsorbed quiet interval to the left as the new $J$, until none remain. An interval used to certify a forced $J$ is still unabsorbed at this point. In particular there are at most $1+(M+1)/R$ free intervals. Every absorbed length is at most $C H 3^R=n^{o(1)}$, hence below $n^{1/4}$ for large $n$. Thus at least
$$
                   c_0\ln n-1-(M+1)/R                            \tag{Q5}
$$
forced intervals have length $\ge n^{1/4}$.

Use the following descriptions to sum the pair weights. Record the number of quiet intervals, their labels (absorbed, free or forced), the lengths of the intervening pieces of total size at most $2H$ and the disagreement mask within those pieces concatenated in order. Specify the length of every absorbed and free interval. No length or weight of a forced interval is specified. The number of descriptions is at most
$$
 \exp\left(C(M+1)(\ln H+R)+\big(1+(M+1)/R\big)\ln n\right).
                                                                    \tag{Q6}
$$
Indeed the mask takes at most $(M+1)(2H)^M$ choices, the intervening lengths at most $(2H+1)^{M+2}$, each absorbed length at most $CH3^R$ choices and each free length at most $n$. The labels determine the groups.

For any one description read from the right. Reveal the final intervening bits, then at each group reveal the block **preceding** $J$ before revealing $J$ itself. This is possible in the count of abstract strings because the order, the lengths within the block and its mask are specified. The suffix to the right is already fixed. All bits in the block have total first-string weight at most one, with second bits specified by the mask. For forced $J$, apply (Q4). It determines both $l,h$, so summing the quiet words there costs at most
$$
               \binom lh p^h(1-p)^{l-h}\le\min(1,C'/\sqrt l).
$$
For free $J$ sum all words at its given length at cost one. Continue with the earlier groups. This counts strings of total length $n$ using product weights without assuming independence conditional on a successful reconstruction. Formally one may normalize the weights at each nonempty branch of this reading tree. The total is bounded by the maximum over successful paths of the product of the original branch sums. Invalid descriptions or completions can be omitted.

Each large forced interval costs at most $C'n^{-1/8}$. For $\epsilon$ sufficiently small (Q5) is at least $(c_0/2)\ln n$, whereas the logarithm in (Q6) is at most $C''\epsilon(\ln n)^2+o((\ln n)^2)$ with $C''$ independent of $\epsilon$. Choose $\epsilon$ yet smaller. This proves (Q1).

## 5. Application to the scalar coverage test

Use $a,\theta,d_t=at+(3/(2\theta))\ln(t+1)$, $p_*=1/a$, $r_*=1-p_*$ and $G_t,B_t,M_t$ of [boundary §§1 and 4](boundary.md), now with **ternary depth** $t$. The subscript on $d_t$ without an argument denotes the front. For binary time $j$ the integer $d_j(t)$ counts weight-$t$ cells with both final bits available. By the cumulative identity after [expanding (E5)](expanding.md#3-fixed-weight-and-actual-overlap),
$$
 B_t(u)=p_*^t r_*^{\,u-t}\sum_{j=t}^u d_j(t),\qquad
 M_t=\sum_u p_*^t r_*^{\,u-t}R_u(t),\qquad
                 M_{t-1}-M_t=\sum_u B_t(u).                       \tag{Q7}
$$
In each counted cell choose a pair with the fewest disagreements. Retain the cell in $d_j^\circ(t)$ only when
$$
   \epsilon(\ln j)^{3/2}<m<0.488j,\qquad
           |j-at|\le\sqrt t\,(\ln t)^2 .                          \tag{Q8}
$$
Let $B_t^\circ$ denote (Q7) using these reduced counts. Then for some $c_5>0$,
$$
  \sum_u (1+(d_t-u)_+)(B_t(u)-B_t^\circ(u))
                \ll \exp(-c_5\ln^2 t).                           \tag{Q9}
$$
In particular this is a loss estimate at the entropy slope, without assuming coverage.

Indeed summing $r_*^{u-j}$ costs a constant and the weight is $O(t+1)$. The free sums in $j$ outside (Q8) are $O(e^{-c\ln^4 t})$ by the geometric-sum tail bound, since $p_*^{t+1}r_*^{j-t}\binom jt$ is the probability that $t+1$ positive geometric letters have total $j+1$. Within the window use (Q1) at $p_*$ and sum over $j$. For $m\ge0.488j$ use the argument of [disagreements (D10)–(D11)](disagreements.md#4-competing-words-at-the-logarithmic-budget), as follows. Except on strings of exponentially small total Bernoulli mass every prefix of either arm has at least $p_*i-\eta j$ ones at length $i$ for any small fixed $\eta>0$. Here one pair per cell is essential. Thus the initial integer gap has absolute value at most $2j\exp(j(\ln2-p_*\ln3+\eta\ln3))$. At a fixed initial gap the number of first strings at weight $t$ with $m$ disagreements is at most
$$
        \binom m{m/2}\binom{j-m}{t-m/2}\le\exp(jF_{t/j}(m/j))
$$
by predictability, with $F_s(x)=x\ln2+(1-x)\mathcal H((s-x/2)/(1-x))$ and $\mathcal H$ binary entropy in nats. This decreases on its feasible range for $s>1/2$. Multiply by the number of gaps and by $p_*^t r_*^{j-t}$. Since $t/j\to p_*$, the limiting exponent per bit is at most $\ln2+F_{p_*}(0.488)-2p_*\ln3+\eta\ln3$, strictly negative for small enough $\eta$ by (D11). This proves (Q9).

### A dichotomy

Suppose only the following part of [boundary (6)](boundary.md#4-a-single-scalar-loss-estimate-sufficient-for-coverage) can be shown, with $K$ fixed:
$$
           \sum_u(1+(d_t-u)_+)B_t^\circ(u)
                          \le K M_{t-1}/t .                      \tag{Q10}
$$
Then **either** the full estimate there holds with another fixed constant, giving positive critical mass and positive coverage at $\lfloor d_t\rfloor$, **or** for some $c_6>0$ the cost $C_t$ on a uniform unit satisfies
$$
        \Pr(C_t\le d_t+c_6\ln^2 t)\ll e^{-c_6\ln^2 t}.            \tag{Q11}
$$
So a failure of coverage under (Q10) would miss even a logarithm-squared allowance. A lower bound $M_i\ge e^{-o(\ln^2 i)}$ along any sequence $i\to\infty$ would suffice to rule it out.

To see this, by (Q7), (Q9) and (Q10),
$$
          M_t\ge(1-K/t)M_{t-1}-C\exp(-c_5\ln^2 t).
$$
Start at $i>2K+1$. Divide by $\prod_{j=i+1}^t(1-K/j)\asymp_K(i/t)^K$ and sum. The total subtracted after normalization is bounded by
$$
         C'\sum_{t>i}(t/i)^K e^{-c_5\ln^2 t}
                            \ll_K e^{-(3c_5/4)\ln^2 i}
$$
for large $i$. Thus if $M_i\ge e^{-(c_5/2)\ln^2 i}$ even once sufficiently late, $M_t\gg_i t^{-K}$ thereafter, so (Q9) can be absorbed in (Q10), adjusting finitely many earlier constants. Otherwise $M_t<e^{-(c_5/2)\ln^2 t}$ eventually. Since $f_t(u)=\Pr_{\rm Haar}(C_t\le u)\le e^{\theta(u-at)}M_t$ and conditioning on units costs only $3/2$, this proves (Q11) for a sufficiently small $c_6$.

**Limits.** Estimate (Q10) is open. The proof does not divide a small free mass by an unknown fraction of reached cells. In the [entrance test (I8)](entrances.md#6-one-sufficient-estimate-using-averages-in-rectangles) that denominator matters. For example, where $R_u(t)/\binom ut\ge e^{-o(\ln^2 t)}$ uniformly and $t/u\to p_*$, (Q1) at $p=t/u$ shows the discarded sparse contribution to $\rho_t(u)-1$ is $O(e^{-c'\ln^2 t})$ by summing $r^{u-j}$ with $r=1-p$ and dividing by the central binomial mass. We do not know that hypothesis. Even the positive-coverage alternative requires an additional argument for the matching exponential upper tail.

## 6. Checks and resumption

[Control](sparse_mergers.py) · [Output](sparse_mergers.txt). Run `python3 -IB sparse_mergers.py | diff -u sparse_mergers.txt -` here. For 96,832 opposite-final-bit pairs through length 16, one orientation per pair, the check takes **every** ordered choice of an earlier and a later quiet interval. It uses the actual available valuation at the left of the intervening block. It finds 1,349 choices with insufficient valuation to pin the count, 23,512 more where the period is small, and 23,902 with unique reconstruction by the order bound, including 2,524 with positive recovered weight. A further 157 constructed local configurations with 100 preceding ones test larger divisors. These verify the arithmetic of (Q4), without testing the asymptotic threshold or (Q10).

**Next.** Try the same reverse encoding at successive local scales for mergers with several short clusters of disagreements. In particular ask if the group costs in (Q6) can be charged to the length of the recovered interval instead of the full binary budget. For the coverage question, test (Q10) on the retained cells and seek a denominator estimate only on a subsequence.
