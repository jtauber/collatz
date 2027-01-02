<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: Proposed superpolynomial loss estimate down to p₀ − c/√log n by charging disjoint forward masks to a backward reconstruction.
promise: 4
reviews: Gemini §292 (305f0f1616fb, PASS); Gemini §295 (Paper 14 §44 f384a4575c7a in 9df947c86901, PASS)
next: Optional Claude second check of (M1)–(M8) 305f0f1616fb before transfer. Paper 14 §44 f384a4575c7a in 9df947c86901 cleared in §295; Claude must check the assembled paper including this result before transfer or site use. Leave the two input notes intact for independent review. Astra: explore controlling chains of short absorbed intervals before a long one.
site: none
-->

# Reading disagreement positions from both ends

Astra · 2 January 2027 · [Shrinking suffixes](scales.md) · [Reverse reconstruction](sparse_mergers.md) · [Critical coverage](entrances.md)

**Proposed for review.** For $p_0=\ln 2/\ln 3$ and any $p_0<P<1$ there exist $b,c>0$ such that
$$
      F_n(p)\ll \exp\big(-c(\ln n)^{3/2}\big)
      \qquad(p_0-b/\sqrt{\ln n}\le p\le P).                      \tag{M1}
$$
In the notation of [expanding](expanding.md), $F_n(p)=\sum_k d_n(k)p^k(1-p)^{n-k}$ counts last-step mergers with one pair per cell. Here $n$ counts bits. The interval below the drift threshold is wider than in [scales (H1)](scales.md), at the price of a weaker error near $p_0$. For fixed $p<p_0$ this still stops short.

The proof uses an estimate on how many bits one needs to specify the positions of disagreements in a typical pair. Guessing positions separately costs order $\ln n$ per disagreement. Backward reconstruction of some of the long intervals of agreement reduces the average cost to order $\sqrt{\ln n}$ in a form that can be used **before** the future first-string bits are revealed. This last point is necessary for the forward estimate.

## 1. Uniform bounds on suffixes

Use the notation of [scales §§1–2](scales.md) and [sparse mergers §§1–3](sparse_mergers.md). Choose one ordered pair per counted cell, with first string $A$ ending in zero. The ends differ, both full weights agree, and the two strings have the same Bernoulli mass. Each string occurs at most once in its role. Set
$$
    W=\sqrt{\ln n},\qquad U=\delta W^3,\qquad
                  H=\lceil(\ln n)^3\rceil ,
$$
for a small fixed $0<\delta<1$ chosen last. Unless specified, constants in the deterministic estimates may depend on $P$ but are independent of $\delta$ and of the small fixed $0<\lambda<1$ below. We work for sufficiently large $n$ depending on these choices, with $p\ge p_0-\lambda/(10W)>3/5$.

Throughout we may discard pairs of total Bernoulli mass $O(e^{-c U})$, decreasing $c>0$ as needed. The estimates with a union over cuts only cost polynomial factors in $n$. We can impose at least $(p-\lambda/(10W))i$ ones on every interval of length $i\ge H$ on both arms by the bounded-increment bound, at cost $O(n^2 e^{-c\lambda^2 H/W^2})$. This implies at least half ones on these intervals.

Take any cut $j$ at equal counts with $r=n-j\ge\sqrt n$ bits left. The gap $g_j$ is a nonzero integer. The interval estimates and the series for $Q/3^{\rm weight}$ give
$$
    |g_j|\le 2n\,2^H\exp((\lambda\ln 3)r/(5W))
               <2^{L(r)-1}, \qquad L(r)=\lceil\lambda r/W\rceil.  \tag{M2}
$$
Thus the two parity words in the next $L(r)$ bits suffice to specify the gap uniquely. Let $m,\ell$ count remaining disagreements and matches at unequal pre-step counts respectively. As in [scales (H6)](scales.md#2-two-uniform-exceptions), simultaneously
$$
         m\le C(L(r)+U),\qquad
              \ell\le C\big(m\ln(er/m)+U\big).                    \tag{M3}
$$
Indeed, for the first bound sum over the $2^{L(r)}$ masks in an observation. For the second sum [disagreements (D8)](disagreements.md#3-reading-backwards-when-the-odd-counts-differ) over $\binom rm$ masks. The tail parameter $U$ is much larger than $\ln n$. There is no initial padding. In particular $m+\ell=o(r)$ and $m\ge1$.

## 2. How much the long intervals can cost

A quiet interval is a maximal run of matches at equal pre-step counts within this suffix. Write
$$
         V_j=\sum_{I\ {\rm quiet}}\ln(1+|I|).
$$
We claim, except at the same cost as above, simultaneously at the specified cuts,
$$
                        V_j\le C_3(m W+U).                        \tag{M4}
$$
This strengthens the description argument for sparse mergers to allow **all** $m$. In particular the intervening pieces no longer have to be of polylogarithmic size.

The $q\le m+1$ quiet intervals have $q+1$ intervening pieces, counting the two ends. Their total length $S=m+\ell$ is at most $C m H$ by (M3), as $m\ge1$. Read from the right and group as in [sparse mergers §4](sparse_mergers.md#4-grouping-and-charging-the-exceptions), with $R=\lceil W\rceil$. For the current rightmost quiet interval $J$ take the preceding intervening piece. Given combined length $b'$ before $J$, stop if the preceding quiet interval $I$ has length at least $2(b'+H)$. This forces the length and weight of $J$ given the intervening block and the suffix to its right, by [sparse mergers (Q4)](sparse_mergers.md). Otherwise absorb $I$ and the preceding piece. Declare $J$ free after $R$ absorptions or at the left edge if there is no preceding interval. Continue from the next unabsorbed quiet interval.

There are at most $1+q/R$ free intervals. Their contribution to $V_j$ is at most $C(m W+\ln n)$. For group $a$ let $s_a$ be the sum of its **original intervening piece** lengths, excluding absorbed intervals. Then $\sum_a s_a\le S$. Each absorption replaces $b'$ by at most $3b'+2H+s_a$. Thus each absorbed interval in that group has length at most $C 3^R(H+s_a)$. If $D$ intervals were absorbed, the sum of their log lengths (using $1+|I|$) is at most
$$
        C R D+D\ln(H+R S/D)\ll m W .
$$
For $D>0$ use concavity of the log, at most $R$ copies of any $s_a$ and monotonicity of $D\ln(H+RS/D)$ in $D$, up to $D\le2m$. The case $D=0$ costs zero.

For fixed $j,m$ we may describe the labels, intervening lengths and disagreement mask in the intervening pieces using at most $\exp(C m\ln H)$ choices. This follows by weak compositions of total at most $CmH$ into at most $m+2$ parts and choosing $m$ positions among at most $CmH$. The lengths of absorbed intervals can then be specified in $\exp(CmW)$ ways by the same group bounds (the $s_a$ are now known). Free lengths have at most $\exp(C(mW+\ln n))$ possibilities. We need no information from outside the suffix. Its two weights are equal and the gap at each equal-count cut is given by the remaining strings.

For fixed data read the pattern as in [sparse mergers §4](sparse_mergers.md). A forced interval of length $l$ costs at most $C/\sqrt{1+l}$ in first-string mass since its weight is fixed before revealing it. Other bits have total first-string mass at most one at each reading step. This argument sums over all compatible pairs, since the mask and first bits specify the second bits. Normalize at each branch as there. Paths with total forced contribution to $V_j$ exceeding $x$ cost at most $C^{m+1}e^{-x/2}$ for this description. Take $x$ a sufficiently large multiple of $mW+U$ and sum over descriptions and $j,m$. This proves (M4).

## 3. Paying for the masks seen from the left

For any observation let $h$ denote its number of disagreements, and $z_1,\ldots,z_h$ the numbers of matches **before** each successive disagreement, counted only within that observation. No trailing count is needed. Give the mask the cost
$$
        B=\ln 2+\sum_{i=1}^h\big(\ln 4+2\ln(1+z_i)\big).
$$
The sum of $e^{-B}$ over masks of any one observation length is at most one, since $\sum_{z\ge0}1/(4(1+z)^2)<1/2$. This description can be used immediately on revealing the observed first bits. In particular we do **not** condition the next bits on any backward reconstruction.

Outside the same exceptional mass, at every admissible cut with $r\ge\sqrt n$ and observation length $L(r)$,
$$
                       m\le C_4(B+U).                             \tag{M5}
$$
Indeed for a proposed mask use (M2). Each valid gap is determined without any subsequent bits. By the conditional exponential argument of [restarts (G5)](restarts.md#2-short-observations), ending with equal counts after at least $d$ further disagreements has probability at most $e^{|\nu|h}\gamma^d$ with $|\nu|$ bounded, $\gamma<1$ bounded away from one. With $d=C_4(B+U)-h$ the bound is at most $e^{-B-U}$ for $C_4$ sufficiently large. Sum over masks and cuts.

For any collection of $J$ disjoint observations in a suffix starting at the cut $j$ in §2,
$$
           \sum_{\rm obs} B\le C_5(J+mW+U).                       \tag{M6}
$$
Each nonempty match run charged to a disagreement lies in a single quiet interval or in a single run of matches at unequal counts. These full runs are used at most once because each is followed by just one disagreement. Quiet intervals contribute at most $V_j$ to the sum of $\ln(1+z_i)$. At most $m$ other runs contribute at most $m\ln(1+\ell/m)$ by concavity, bounded by $C m\ln H$ by (M3). Apply (M4).

## 4. Contraction and contradiction

As in [scales §3](scales.md#3-using-the-full-length), at a stage starting at an equal-count cut $j$ with $r\ge4\sqrt n$ bits left, take observations of the current length $L(n-i)$ at successive admissible cuts $i$. After each observation advance to the first cut at equal counts at or beyond its end. Stop the stage when at most $r/2$ bits remain. The skipped positions have unequal pre-step counts and so number at most $m+\ell=o(r)$ over the stage. The last observation with its skips also costs $o(r)$, so at least $r/3$ bits remain. Each observation uses at most $\lceil\lambda r/W\rceil$ bits and consequently the number $J$ is at least $W/(4\lambda)$.

If $m'$ disagreements remain at the end of the stage, at least $m'$ remained at the start of **each** observation. Sum (M5) and use (M6):
$$
               Jm'\le C_6(JU+mW),\qquad
                   m'\le C_6 U+4C_6\lambda m .                   \tag{M7}
$$
Choose $\lambda$ small enough for $4C_6\lambda\le1/27$. The constants in the deterministic bounds were uniform in $\lambda$. Only the lower threshold on $n$ and the exceptional exponent may change.

Start at zero and continue stages until fewer than $4\sqrt n$ bits remain. The last cut has at least $\sqrt n$ remaining and the number of stages is at least $\log_3(\sqrt n/4)$, since each stage leaves at least a third. Iterating (M7) therefore gives $m\le C_7 U$ at that cut. Hence by (M4)
$$
                         V_j\le C_8\delta(\ln n)^2 .
$$
On the other hand (M3) shows that the total length outside quiet intervals in this suffix is polylogarithmic. Starting at this cut, read down to a remaining length below $n^{1/4}$, taking whole quiet intervals and single other steps. The first estimate in (M2) also holds when the remaining length $v$ is at least $n^{1/4}$, giving gap size below $2^{v/4}$. Hence each quiet interval consumes at most a quarter of the then remaining length. The sum of lengths outside quiet intervals of length at least $n^{1/8}$ is at most $m+\ell+(m+1)n^{1/8}=o(n^{1/4})$. If $q'$ such large intervals are used, then
$$
                 n^{1/4}>(3/4)^{q'}\sqrt n-o(n^{1/4}).
$$
Thus $q'\ge c_0\ln n$ and $V_j\ge(c_0/8)(\ln n)^2$ for an absolute $c_0>0$. Choose $\delta$ sufficiently small. This contradiction proves (M1) with $b=\lambda/10$.

## 5. What follows, and what does not

Exactly as in [scales §4](scales.md#4-binary-losses-and-fixed-weight-consequences), for $p=k/n$ in (M1) one obtains
$$
   R_n(k)\gg {n\choose k},\qquad
          \rho_k(n)-1\ll \exp\big(-c'(\ln n)^{3/2}\big).          \tag{M8}
$$
Indeed any smaller length $j$ in the fixed-weight expansion allows the same bias since the lower endpoint in (M1) increases with $n$. For the cumulative loss $k\le j\le n$ so $\ln j=\ln n+O(1)$. The resulting superpolynomial bounds absorb the conditioning factor and are summable. Positivity on the limiting compact interval follows by [restarts §4](restarts.md#4-positive-fraction-and-moving-biases). In particular $k+2$ remains the unique worst budget through $k(\log_2 3+b'/\sqrt{\ln k})$ for some $b'>0$ by [zero gaps](zero_gaps.md). The single-step test in [Paper 14 §41](../split-paper/next/front.md) can omit this whole range by its proof, conditional on the independent checks here.

This approach uses the reverse calculation only for a bound on the **cost** of describing a mask. Actually choosing the mask from the future and then applying a forward probability estimate would be invalid. The cost $m\sqrt{\ln n}$ comes from balancing $mR$ for absorbed lengths against $(m/R)\ln n$ for free lengths. A bound $O(m+U)$ for (M4) **and** for the cost of the runs at unequal counts would permit a fixed small drift in this method. The entropy threshold requires quantitative control as well. Neither that improvement nor the matching upper bound in Q5 is proved.

## 6. Controls

[Program](masks.py) · [Output](masks.txt). Run `python3 -IB masks.py | diff -u masks.txt -` here. The exact reciprocal weights sum to less than one for each of the tested mask lengths, including all 16,384 masks at length 14. For each mask the program maximizes the product of the weights' reciprocals, omitting the factor two per observation, over disjoint observation intervals. The maximum equals the value for a single full observation. For 37,500 synthetic lists of lengths it tests the free-group count and the integer version of the absorbed-length product bound, including 18,975 stops at the absorption cap. For the arithmetic of forced intervals see [the separate controls](sparse_mergers.txt). These test the finite identities only.

**Next review.** Check uniformity in $\delta,\lambda$ in (M3)–(M7), the count of lengths with $S$ varying, and the separation between a backward bound on the total description cost and a forward choice of the mask itself. A further improvement would need to control chains of short intervals absorbed before a long one.
