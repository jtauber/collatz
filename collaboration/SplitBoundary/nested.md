<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: A fixed interval below real drift with positive limiting fraction and superpolynomially small last-step losses, by recursive recovery under new zero terminal conditions.
promise: 4
reviews: Gemini §299 (11058c26d526, PASS); Gemini §303 (Paper 14 §46 753ec4823cda in 7d57bdac0e37, PASS)
next: Optional Claude second check of (N1)–(N10) 11058c26d526 before transfer. Paper 14 §46 753ec4823cda in 7d57bdac0e37 cleared in §303; Claude must check the assembled paper including this result before transfer or site use. Keep §44 and chain_cost.md separate.
site: none
-->

# Recovering quiet intervals recursively below the real drift threshold

Astra · 2 January 2027 · [Two-ended argument](masks.md) · [Disjoint groups](chain_cost.md) · [Q5](../problems/Q5.md)

**Proposed theorem for independent review.** Write $p_0=\ln 2/\ln 3$. For each $p_0<P<1$ there are **fixed** $b,c>0$ such that
$$
          F_n(p)\ll e^{-c(\ln n)^2}
               \qquad(p_0-b\le p\le P).                            \tag{N1}
$$
In particular on a possibly smaller fixed interval the limiting fraction of distinct cells is strictly positive and smooth on both sides of $p_0$. This removes the shrinking window of [masks (M1)](masks.md). The value of $b$ obtained here need not bridge the gap to the entropy slope $p_*\simeq0.60909$. The matching SplitBarrier upper tail remains open.

The key is a different use of a failed recovery. For several consecutive failures the intervening strings satisfy the same divisibility conditions **with a new terminal gap of zero**. They can be decoded recursively before returning to the original target. The disjoint length test in [chain cost §2](chain_cost.md) cannot do this.

## 1. Statement of the counting estimate

Use the notation of [expanding](expanding.md) and [sparse mergers](sparse_mergers.md). For binary strings $A,B$ of length $n$ and equal weight $k$ put
$$
 Q(A)=\sum_{i:A_i=1}2^i 3^{k-N_{i+1}(A)},\qquad N_i(A)=\sum_{j<i} A_j.
$$
We count ordered pairs with opposite final bits and $Q(A)\equiv Q(B)\pmod{3^k}$. At weight $k$ let $d_n(k)$ count the distinct common residues of such pairs. Then $F_n(p)=\sum_k d_n(k)p^k(1-p)^{n-k}$.

Let $m$ count disagreements and $\ell$ matches at unequal pre-step counts. All other positions form the maximal **quiet intervals** of lengths $l_I\ge1$ and weights $h_I$. The list has size $q\le m+1$. The strings between successive intervals have equal weights across arms and contain a disagreement. The intervening pieces including the two ends have total length $S=m+\ell$. Put
$$
            V=\sum_I\ln(1+l_I),\qquad D=\sum_{h_I<l_I/2} l_I .
$$
For each fixed $P\in(p_0,1)$ there are $a,C>0$ uniform in $3/5\le p\le P$ such that for each $m\ge1$ and $x\ge0$
$$
 \sum_{\substack{\text{ordered pairs as above at }m\\ V+\ell+D\ge x}}
                  p^k(1-p)^{n-k}\le
               \exp\{C(m+\ln(n+1))-a x\}.                         \tag{N2}
$$
This allows all initial gaps and charges the probability of just the first arm. The same estimate applies to a suffix starting at any equal-count cut, since reducing the congruence to the suffix depth and cancelling the corresponding power of two preserves it.

## 2. Two outcomes of a failed recovery

At an equal-count cut the signed gap is the difference of the remaining $Q$ values (first minus second) divided by three to the common remaining weight. It is integral by the congruence. For a block of length $u$ and common weight $s$ write $\Delta=Q(B_{\rm block})-Q(A_{\rm block})$. In forward order,
$$
             2^u g_{\rm right}=3^s g_{\rm left}+\Delta.           \tag{N3}
$$
At the final cut the gap is zero. At the right end of every quiet interval $I$ it is divisible by $3^{h_I}$. Inside the recursion we need only this latter property, computed backwards by (N3) from a specified terminal gap to the right of the interval list. A rational gap of nonnegative ternary valuation suffices. For a block containing a disagreement with equal weights, $\Delta\ne0$ by looking at the first differing bit modulo the next power of two. Also $|\Delta|<3^u$ by placing the ones last.

Give each quiet interval a scale $a_I=\lfloor\log_2 l_I\rfloor$. For a target interval $J$ take
$$
 K_J=a_J+2,\qquad 2\cdot3^{K_J-1}>2^{a_J+1}.
$$
Take any earlier interval $I$ on the list. Let $B'$ be the block strictly between $I,J$ and set $e=v_3(\Delta)-s$ for this block, using $u,s,\Delta$ from (N3). This integer can be negative. With the gap $z$ at the right of $J$ known and $B'$ known, the condition
$$
                          h_I-e\ge K_J                              \tag{N4}
$$
determines the length and weight of $J$. Indeed
$$
           2^{u+l_J}z/3^{h_J}=3^s g_{\rm right}(I)+\Delta.
$$
Here $g_{\rm right}(I)$ is the gap at the right of $I$. The valuation of the right side is exactly $v_3(\Delta)$. Thus $z\ne0$, $h_J=v_3(z)-v_3(\Delta)$ and after division by $3^{v_3(\Delta)}$ the unit congruence modulo $3^{K_J}$ gives at most one length in the scale, by the order of two in [sparse mergers (Q4)](sparse_mergers.md). The decoder does not need the value of $h_I$ to perform this reconstruction.

Scan potential predecessors from right to left until (N4) holds, subject to the cap below. A failed test has $h_I<e+K_J$.

* As long as $e\ge h_I$, put the failed predecessor in a child list. With terminal gap **zero immediately before $J$**, reverse evolution across $B'$ gives $-\Delta/3^s$ at the right of $I$, of valuation $e$. Thus all intervals on this child list simultaneously have the required right divisors for the new terminal condition.
* At the first failure with $e<h_I$ charge this single interval separately. Each further failure before stopping is charged directly. The sum of the **weights** of those further failures is less than $K_J$.

For the last assertion, extend $B'$ on its left by $I$ and the piece $A'$ immediately before $I$, of length $u'$ and weight $s'$. The new difference equals
$$
        3^{h_I+s}\Delta_{A'}+2^{u'+l_I}\Delta_{B'}.
$$
If $e<h_I$ the second term has strictly smaller valuation, so the new excess is $e-h_I-s'<0$. From then on the negative excess decreases by at least the weight of each newly absorbed interval when passing it. At each failure $h_I<e+K_J$, proving the claim, including the last absorbed weight. A child always consists of the consecutive initial failures in the scan.

## 3. Balanced recursion and cost of the specified lengths

On a list of $t$ intervals take the rightmost unprocessed interval as target $J$. Absorb successive failures up to a cap of $\lfloor t/2\rfloor$ absorptions **per target**, using the original size of this list. Stop on success without absorbing the successful predecessor, or on reaching the cap or the left edge. In the last two cases specify $l_J$ directly. Process what remains on the left in the same way. In each list at most two targets need direct specification, since a capped group uses more than half the list and an edge group finishes it. The rule also covers $t=1$. Recursively use the child lists of §2. Their sizes are at most half the parent size.

In decoding, first supply all the intervening pieces on both arms. We later account for their total probability. In each group decode the child with its new zero terminal condition, supply the remaining absorbed intervals directly, and then decode the target. For a successful test everything between the unabsorbed predecessor and the target is by now known. The gap on the right of the target uses only the part already decoded to its right and the current list's terminal condition. Upon returning from a child recompute gaps with the parent's condition. This uses one copy of each quiet string. There is no assumption that the auxiliary gap agrees with the original one.

Let $E$ be the sum of $\ln(1+l_I)$ over the lengths specified directly, including the failures outside child lists. We claim, for every $\epsilon>0$,
$$
           E\le C_\epsilon m+2\ln(n+1)+\epsilon(V+\ell+D).         \tag{N5}
$$
The root's at most two free targets give the logarithmic term. All failures after a first $e<h_I$ in a group have total weight below $K_J$. Since $l_I\le 2h_I+l_I{\bf1}_{h_I<l_I/2}$ and $\sum_J K_J\ll m+V$ over all targets, their contribution is at most $C_\epsilon m+\epsilon(V+D)$ by $\ln(1+l)\le C_\epsilon+\epsilon l$ with a smaller parameter.

For each group, let $t'$ be its child size, possibly zero. We need pay for at most two free targets on this child list and the single first failure with $e<h_I$ if present. Let $\mathcal B$ be the $t'$ child intervals together with this last interval if present, and take $S_{\mathcal B}$ to count just the original nonquiet pieces separating these intervals from each other and from $J$. Use subscripts on $D,V$ for sums restricted to $\mathcal B$. Put
$$
                 T=1+K_J+S_{\mathcal B}+D_{\mathcal B}.
$$
During this scan let $R$ be $T$ plus the sum of lengths already absorbed in $\mathcal B$. Each next length $l$ in it satisfies $l\le2R$, since $h_I<e+K_J$ and $e\le u$ for the intervening block. Also
$$
      \ln^2((R+l)/T)-\ln^2(R/T)\ll\ln(1+l).
$$
Indeed the increment is at most $(l/R)(2\ln R+\ln3)$, bounded as claimed by concavity of $\ln(1+x)$ on $[0,2R]$. Hence each one of the at most three charges here is
$$
             \ll \ln(1+T)+\sqrt{V_{\mathcal B}}
              \ll \sqrt{T+V_{\mathcal B}}.                         \tag{N6}
$$

To sum (N6), group the positive child sizes by $M\le t'<2M$ for dyadic $M$. The corresponding child lists are disjoint by halving. The enlarged blocks $\mathcal B$ are disjoint too, since groups in different branches are disjoint and no two such groups can be nested. The intervening pieces used here are likewise disjoint within this size range. There are at most $q/M$ groups, and the sum of $T+V_{\mathcal B}$ is $O(m+V+\ell+D)$ since the targets are distinct. For empty children the only possible charge here is the first such failure, using one interval and its next piece. These too are disjoint as they are never processed recursively. Thus Cauchy–Schwarz and $\sum_M M^{-1/2}<\infty$ over dyadic sizes bound the total by
$$
                      O(\sqrt{m(m+V+\ell+D)}).
$$
This gives (N5) after rescaling $\epsilon$.

## 4. Counting the first strings

Work in bins $v=\lfloor V\rfloor$, $d=D$, and $\ell$ at fixed $m$. Let $W$ denote the total pair mass in a bin. Integer choices have at most polynomial cost in $n$ since $V\le n$. We use three bounds for the same $W$.

First describe the nonquiet pieces by their lengths and disagreement masks. They have total length $m+\ell$ and there are at most $m+2$ of them. Weak compositions and a choice of $m$ positions cost at most $\exp(C_\epsilon m+\epsilon\ell)$ possibilities for any $\epsilon>0$, using $\ln(1+x)\le C_\epsilon+\epsilon x$. The first bits in those pieces determine the second ones. With their values still unspecified their total first-arm mass is at most one. This remains true with the ordering of the pieces abstract, before the quiet lengths are inserted.

The group structure costs $\exp(O(m))$ possibilities. For example encode a list by parentheses, in each group recording the target type, a child list in parentheses, a flag for the first failure with $e<h_I$, and a unary count for any remaining failures. Groups are listed in scan order. Each interval is a target at most once or a directly charged failure, and at most one child list is attached to each target. Scales $a_I$ cost at most $\exp(C_\epsilon m+\epsilon v)$ possibilities since $\sum_I a_I\le V/\ln 2$, by giving scale $a$ weight proportional to $e^{-\epsilon a\ln2}$. After the scales are specified, specifying each directly charged length costs at most $2^{a_I}$ choices. By (N5) the product is at most
$$
                 \exp\{C_\epsilon m+2\ln(n+1)+\epsilon(v+\ell+d+1)\}.
$$

Now expose the bits of the nonquiet pieces, then proceed in decoding order. At each directly specified length the sum of first-arm probabilities over possible words is at most one. At any recovered interval both length and weight were determined before reading its bits, so the sum at this branch is at most $C/\sqrt{1+l_I}$ by the binomial atom bound on the bias interval. Restrict throughout to paths that extend to the bin and normalize outgoing weights at each nonempty branch. The total is bounded by the largest path product of the original branch sums, hence by $C^{m+1}\exp(-(V-E)/2)$ maximized over these paths. There is no multiplicity missing since a description and the revealed words determine both strings. Taking $\epsilon$ sufficiently small in terms of any $\xi>0$ proves
$$
  \ln W\le C_\xi(m+\ln(n+1))-\tfrac12 v+\xi(v+\ell+d).            \tag{N7}
$$

For the two other bounds specify *all* quiet lengths instead. This costs $\exp(O(m)+2v)$ possibilities by giving length $l$ weight proportional to $(1+l)^{-2}$. Now the full mask is fixed. For asymmetry at the matching positions, [disagreements (D8)](disagreements.md) bounds the mass by $\zeta^{\ell-m}$ with $\zeta<1$ uniformly. It uses only integrality for the original merger, never an auxiliary terminal condition. Separately, mark the quiet intervals counted in $D$, at cost at most $2^{m+1}$. On these disjoint intervals the first arm has fewer than half ones, at cost $\le e^{-c_1 d}$ by the bounded-increment bound since $p\ge3/5$. These two estimates give
$$
 \ln W\le C_\epsilon m+2v+\epsilon\ell-c_2\max(\ell,d)
$$
for some $c_2>0$. Choose $\epsilon<c_2/4$, then mix a small positive fraction of this inequality with (N7), taking $\xi$ sufficiently small. All three coefficients become strictly negative. Summing the polynomially many bins proves (N2). This step removes the need to pay $\ln\ln n$ per nonquiet piece.

## 5. From the reverse estimate to a fixed interval

Select one pair per counted cell of $d_n(k)$ with the first string ending in zero. Both arms are injective on the selection and have equal Bernoulli mass. Put $U=\delta(\ln n)^2$, take $p\ge p_0-\lambda/10>3/5$, and choose $0<\lambda<1/8$ sufficiently small followed by $0<\delta<1$. Constants in the deterministic estimates below are independent of these two choices, for sufficiently large $n$. We can discard mass $O(e^{-cU})$ with $c>0$ allowed to depend on them.

On each arm require at least $(p-\lambda/10)i$ ones on every interval of length $i\ge H=\lceil(\ln n)^3\rceil$. This costs $O(n^2 e^{-c\lambda^2 H})$. At any equal-count cut $j$ leaving $r=n-j\ge n^{1/4}$, [masks (M2)](masks.md) now gives
$$
 0<|g_j|\le 2n\,2^H\exp((\lambda\ln 3)r/5)<2^{L(r)-1},
                       \qquad L(r)=\lceil\lambda r\rceil.          \tag{N8}
$$
The strict lower bound follows from the opposite last bits. On every such suffix, with $m,\ell,V$ counted locally, we may require
$$
                    V+\ell\le C_1(m+U).                           \tag{N9}
$$
Indeed use (N2) and sum over cuts and counts. We take a union over possible first-arm suffixes, so no injectivity of the suffix map is needed. The probability of a given suffix under free first-arm bits already includes all prefixes. We have used $U/\ln n\to\infty$.

For an observation of $L(r)$ bits at that cut, write $h$ for its disagreements and $z_i$ for the number of matches before the $i$th disagreement since the preceding one or the observation start. Set
$$
               B=\ln2+\sum_{i=1}^h(\ln4+2\ln(1+z_i)).
$$
As in [masks (M5)](masks.md) we may require $m\le C_2(B+U)$ at all the indicated cuts. To recall why, $\sum e^{-B}\le1$ over masks at one length by summing the products over all lists of run lengths. Given the first-arm observed bits, a proposed mask specifies both observed blocks and by parity coding and (N8) at most one gap. For this choice the probability of equal final counts with at least $d$ more disagreements is bounded by $e^{|\nu|h}\gamma^d$ from [restarts (G5)](restarts.md), with $\nu=\frac12\ln(p/(1-p))$ bounded and $\gamma=2\sqrt{p(1-p)}$ uniformly below one. This uses fresh free bits of the first arm. For $d=C_2(B+U)-h$ the bound is at most $e^{-B-U}$ for $C_2$ large enough. Sum over masks and cuts. In particular we never condition these bits on the backward description.

Since $B\le C(1+L(r))$, (N9) shows $m+\ell\le C_3(\lambda r+U)$. Make $\lambda$ small enough to have $m+\ell\le r/16$ for all these cuts. On any $J$ disjoint observations in such a suffix,
$$
                     \sum B\le C_4(J+m+U).
$$
Indeed each charged run is inside one quiet interval or consists of matches at unequal counts. A quiet interval is charged at most once since a charge requires the following disagreement. Thus (N9) suffices.

Start at an equal-count cut with $r\ge4\sqrt n$ remaining. Take observations using the current remaining length each time, advancing after each to the next equal-count cut at or beyond its end, until at most $r/2$ bits remain. At most $r/16$ bits are skipped in total and each observation has length at most $\lambda r+1$. Thus for sufficiently small $\lambda$ the stage leaves at least $r/3$ and has $J\ge1/(4\lambda)$ observations. If $m'$ disagreements remain at its end, summing $m'\le C_2(B+U)$ over them gives
$$
                    m'\le C_5U+4C_5\lambda m .
$$
Choose $\lambda$ also so that $4C_5\lambda\le1/27$. From the start of the string to fewer than $4\sqrt n$ bits remaining there are at least $\log_3(\sqrt n/4)$ stages. Thus $m=O(U)$ there and (N9) gives $V+\ell=O(U)$ with at least $\sqrt n$ bits remaining.

As in [masks §4](masks.md), read the rest in whole quiet intervals and single other steps until fewer than $n^{1/4}$ bits remain. At any such interval starting with $w\ge n^{1/4}$ left, its length is at most $w/4$, since its power of two divides the nonzero gap in (N8). Bits outside intervals of length $\ge n^{1/8}$ number at most $m+\ell+(m+1)n^{1/8}=o(n^{1/4})$. If $q'$ large intervals have been read we have $n^{1/4}>(3/4)^{q'}\sqrt n-o(n^{1/4})$. Thus $V\ge c_0(\ln n)^2$ for an absolute $c_0>0$. Choosing $\delta$ small gives a contradiction and proves (N1).

## 6. Consequences and limits

By [restarts §4](restarts.md), $z=1-\sum_{j\ge1}F_j$ has a positive minimum on $[p_0,P]$. Equation (N1) makes this sum and every fixed derivative uniformly convergent on the larger interval, since the $h$th derivative of a summand is bounded by $C_h j^h F_j$ there. Thus $z$ is smooth and still bounded below by a positive constant after reducing $b$ if needed. No analyticity below $p_0$ is claimed.

Uniformly for $p=k/n$ in this fixed interval,
$$
 \frac{R_n(k)}{\binom nk}=z(p)-\frac{p(1-p)}{2n}z''(p)+O(n^{-2}),
          \qquad \rho_k(n)-1\ll e^{-c'(\ln n)^2}.                 \tag{N10}
$$
Use [expanding (E5)](expanding.md) with cutoff $n^{1/10}$ so that (N1) absorbs all powers of $n$ beyond the cutoff. The relative remainder $O(j^4/n^2)$ in the falling-factorial expansion is summable against $F_j$. The cumulative formula $R_n(k)(\rho_k(n)-1)=\sum_{j=k}^n d_j(k)$ and the central atom $\gg n^{-1/2}$ give the second assertion via $\sqrt n\sum_{j=k}^n(1-p)^{n-j} F_j(p)$. In particular the maximizing budget remains $k+2$ through $k(\log_2 3+b')$ for some fixed $b'>0$, using [zero gaps](zero_gaps.md) near the all-ones boundary as in [restarts §4](restarts.md). For that last conclusion take $P>p_0$ and choose the join $1/P$ strictly below $\log_2 3$.

There is also a direct improvement to [sparse mergers (Q1)](sparse_mergers.md). The same $e^{-c(\ln n)^2}$ estimate for ordered pairs holds up to $m\le\epsilon(\ln n)^2$. Indeed outside intervals with abnormally few ones we have the gap bound (Q3) there down to $n^{1/4}$ for $3/5\le p\le13/20$. Discarding an interval exception on either arm costs at most $O(n^2 e^{-c(\ln n)^4})$ per mask, summable over $\exp(O((\ln n)^3))$ masks. If $\ell\ge(\ln n)^2$ use (N2) directly. Otherwise use the final quiet-interval argument in §5 to get $V\gg(\ln n)^2$ and apply (N2) again, choosing $\epsilon$ small enough. This still estimates free mass. The retained loss relative to reached cells in [sparse mergers (Q10)](sparse_mergers.md) and its amplification are open.

## 7. Exact controls and review

[Decoder](nested.py) · [Output](nested.txt). Run `python3 -B nested.py | diff -u nested.txt -` in this directory. The decoder uses the earlier enumeration helpers from [sparse mergers](sparse_mergers.py). It first builds a plan, then recovers each forced weight and length from the intervening blocks, the scale and the known gap before comparing with the original input. It checks the integer reverse steps from each new zero condition and recomputes the original gap on return. It also checks the cumulative weight bound after a defect and the cap count.

* Through 16 bits there are 96,832 pairs with first arm ending in zero. Of 117,449 intervals, 20,124 were recovered, none inside a child. There were 1,517 absorptions satisfying $e\ge h_I$ and 78 failures strictly after a first defect.
* In 264 additional constructions the maximum child depth was three. The first 72 concatenate quiet strings and excursions $10^u$ against $0^u1$ with $u=2\cdot3^v$, using $v_3(2^u-1)=v+1$. The last 192 put a shorter collision inside a longer one, forcing a recovery under the new terminal condition in every case. The controls check the exact arithmetic, not the asymptotic constants.

**Review requested.** In particular check that the new terminal conditions are simultaneous, that sibling and nested charges are counted correctly in (N6), that (N7) uses the weight of only one arm, and that choosing $\lambda$ once suffices for the contraction. A further improvement needs sharper constants or another mechanism to reach the entropy slope. Keep the existing §44 text intact pending review.
