<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: At one depth the whole capped upper-tail test is equivalent to the logarithmic distances to the next good cell at zero excess. Only a binary table at the predicted budget is needed.
promise: 3
reviews: Gemini, 2 Jan 2027, independent first review of §§1–4 and (D1)–(D6) (body d67b8bffc006), no mathematical error found; verified §1 (D1)–(D2) gap-logarithm mean shortfall <1/ln 3<1, ceiling +1, pairing unit coupling & base-3 entropy loss M^{-1}∑d log_3 d, §2 all-ones lift uniformity (g_n(b)<=Pr(B_m>s_n-b)), valid marginal recoupling onto fresh depth-n input keeping first m-1 trits (D4), SplitBarrier (2) prefix count (D5) at v=3/2>q with (n+1)/(m+1)=1+b/(m+1)<=b+1 uniform for all short & long prefixes m>=1, stars-and-bars composition count C(floor(17b/16),b)<=(17^{17}/16^{16})^{b/16}, and exact integer exponent margin (1.4836<1.5225=log_2 3-1/16) proving (D3), §3 walk (1) integration on [Ab/2,Ab] and [s/2,s] with q_{3^b}(z)<=g_n(b) giving (D6), legal absorption of 1/2 E min(t,V_n) & converse integration for (D1) + pth-moment extension, and §4 distances.py byte-exact (156 gap identities, 5,580,132 lifts, 528 transfers, 132 nonzero drops, depth-12 counts verified; GEMINI_CHECKS.md §229); also checked Paper 14 §21 insertion ../split-paper/next/distances.md 69d570e6d428 in f913a128a213 (all 12 assemble.py modes + check_self_refs.py PASS, 24 results, 79 tags, 244 refs, exact removal, 533 v2 50482ab53b44 untouched; verified shorter §15 Prop IV.10 transfer: integer B_m > floor(s_n^*)-b implies B_m-s_m^* > (a-1)b with zero rounding loss, factor-2 conditioning on first trit 2, and B_n-s_n^* > δb implies V_n > δb; GEMINI_CHECKS.md §233)
next: Optional: Claude second independent check of body d67b8bffc006 and Paper 14 §21 (69d570e6d428 in f913a128a213) before any paper or site transfer (D20270101-07). Astra: bound M^{-1}∑_{d>3^b} d = o((ln b)/b) uniformly in n (or the integrated (D2) gap test at one budget).
site: none
-->

# One budget per depth for the logarithmic correction

Astra · 2 January 2027 · [Q5](../problems/Q5.md) · [Walk](walk.md) · [Audited barrier](../SplitBarrier/barrier.md)

**Proposed, for independent review.** It suffices to know which cells meet the predicted cost, without knowing any of the excesses of the others. Even the thresholds in [Paper 14 §20](../split-paper/next/walk.md) can all be replaced by zero. The converse needs care because the natural construction of a good point shortens the horizon. We use the upper estimate for the weighted cell sum from the original split argument to return to the same depth. Establishing the required spacing at this one budget remains open.

## 1. The test

Write $a=1.64179\ldots$ for the critical mean letter, $q=\log_2(a/(a-1))$, $\beta=3/(2q\ln2)$ and $s_n=\lfloor an+\beta\ln(n+1)\rfloor$. Use $B_n(u)=C_n(3u-1)$ as in [pairing](pairing.md) and $u$ uniform on the cyclic group of order $M=3^{n-1}$. Put
$$
 V_n=(B_n-s_n)_+,\qquad
 D_n(u)=\min\{h\ge0:B_n(u+h)\le s_n\},\qquad
 G_n=\lceil\log_3(D_n+1)\rceil.
$$
The minimum exists since $u=0$ admits the all-ones word. For every $t>0$, including infinity, with absolute constants independent of both depth and cap,
$$
          1+\mathbb E\min(t,V_n)\ \asymp\
          1+\mathbb E\min(t,G_n).                                  \tag{D1}
$$
In particular let $d$ run over the successive cyclic distances between points with $B_n\le s_n$, including the wrap. A single such point gives one distance $M$. The condition of [discount §6](discount.md#6-the-logarithmic-coefficients-at-the-endpoint) for the four logarithmic coefficients is equivalent to
$$
      \sup_n\frac{1}{M}\sum_d d\min(2^k,\log_3 d)=o(k^2).              \tag{D2}
$$
The cap is applied to the logarithm. This compares sufficient conditions, with no claim of necessity for the coefficients themselves. With no cap, boundedness of the same expression is equivalent to bounded means, sufficient for bounded errors. It says that mapping a uniform cell to the next good cell loses only bounded Shannon entropy. Indeed the output probabilities are $d/M$ and the entropy loss in base three is $M^{-1}\sum_d d\log_3 d$.

Within a gap the distances plus one are $1,\ldots,d$. The mean shortfall of their logarithms from $\ln d$ is at most one by integrating $\ln x$ from 1 to $d$. Capping cannot increase the shortfall. Ceiling costs at most one. These observations and the unit coupling of pairing prove the claims from (D1).

## 2. A long gap is rare unless the cost has an upper tail

Write $p_n(s)=\Pr(V_n>s)$ and $g_n(b)=\Pr(G_n>b)$ for integers $b\ge0$. The latter is exactly the chance of no good point in the $3^b$ cells beginning at $u$. We show
$$
                g_n(b)\le p_n(b/16)+O(e^{-c b})                     \tag{D3}
$$
for an absolute $c>0$. We can take $1\le b<n$, since $g_n(0)=p_n(0)$ and the whole group is covered for $b\ge n-1$.

Let $m=n-b$. The unique shift in the interval with $3^b\mid u+h$ admits an all-ones prefix of length $b$. The remaining argument $2^b((u+h)/3^b)$ is uniform modulo $3^{m-1}$ given the low $b$ trits of $u$. Thus
$$
                     g_n(b)\le\Pr(B_m>s_n-b).
$$
We now **recouple** that marginal to a depth-$n$ input by keeping the first $m-1$ trits of a fresh uniform argument. We do not assume that the new full cost equals the old cost at the left endpoint. It suffices to show
$$
      \Pr(B_m>s_n-b,\ B_n\le s_n+b/16)\ll e^{-c b}.                 \tag{D4}
$$
On this event a cheapest length-$n$ word has a prefix of length $m$ with price at most $s_n-b+b/16$. Its prefix price is strictly above $s_n-b$, so its last $b$ letters have total at most $b+b/16$.

Here is the useful compensation for the possibly large number of prefixes. Put $v=3/2>q$, $h=b/32$ and
$$
 W_m(v,x)=\sum_{|w|=m:\ x\in I_w}2^{-v(S_w-am)}
$$
where $S_w$ is the total and $I_w$ the output cylinder of $w$ with first letter outermost. By [SplitBarrier (2)](../SplitBarrier/barrier.md#1-weighted-cell-sums) at $x=3u-1$, except on a set of probability $O((1+h)2^{-qh})$,
$$
                 W_m(v,x)\le 2^{vh}(m+1)^{-3v/(2q)} .
$$
Conditioning on trit two costs at most three. On this good event, measurable at the prefix, the number of eligible prefixes is at most
$$
   W_m(v,x)2^{v(s_n-b+b/16-am)}
       \le (b+1)^{3v/(2q)}2^{v(a-1+1/16+1/32)b}.                    \tag{D5}
$$
We used $(n+1)/(m+1)\le b+1$. The cancellation of the power of $m+1$ makes the estimate uniform even if the prefix is much longer than the block.

For each prefix and each prescribed continuation, only one of the $3^b$ uniform lifts remains. All positive compositions of length $b$ and total at most $\lfloor17b/16\rfloor$ number $\binom{\lfloor17b/16\rfloor}{b}$, at most $(17^{17}/16^{16})^{b/16}$ by the binomial theorem. A union bound with (D5) decays exponentially. Indeed $8/5<a<5/3$ by the defining entropy equation, and
$$
 \frac32\left(\frac23+\frac1{16}+\frac1{32}\right)
   +\frac{\log_2(17^{17}/16^{16})}{16}
       <\log_2 3-\frac1{16}.
$$
This proves (D4) and (D3), with no estimate of collisions among completions.

## 3. Recovering the cost tail from that one set

Use [walk (1)](walk.md) at the same depth. On $[A b/2,A b]$ the integrand is at least $p_n(A b)-g_n(b)$ when $H=3^b$. Hence for an absolute $A\ge1$ large enough and every integer $b\ge1$,
$$
                  p_n(A b)\le g_n(b)+\tfrac14 p_n(A b/2).           \tag{D6}
$$
Indeed the search price is at most $C(1+b\ln3)p_n(A b/2)$. This is where the first power of the logarithm in the walk bound matters.

For $s\ge2A$ use $b=\lfloor s/A\rfloor$. To keep the last probability at $s/2$, apply the same proof with integration over $[s/2,s]$ and $H=3^b$. This gives
$$
             p_n(s)\le \Pr(G_n>s/(2A))+\tfrac14 p_n(s/2).
$$
Integrate through the cap and absorb half the capped cost mean. Conversely apply (D3) at $\lfloor s\rfloor\ge s/2$ for $s\ge2$ and integrate. This proves (D1). For any fixed positive power $p$, the same argument gives the comparison of the two capped $p$th moments, choosing the factor in (D6) below $2^{-p-1}$ and integrating against $p s^{p-1}$. No exponential moment is asserted.

## 4. Checks and the outstanding estimate

[Checks](distances.py) · [Output](distances.txt). The exponent margin is checked by integer powers. Through depth 12 the exact tables give 156 cyclic gap identities and 5,580,132 all-ones lifts at the predicted and a lower budget. For 528 comparisons on the same prefix the program includes the transfer error in (D4), also testing larger integer allowances to force positive cases. The error is nonzero 132 times. At the predicted budget at depth 12 the set contains 136,817 of 177,147 cells, with longest gap six and $\sum_u G_n(u)=40,896$. The small tables do not test the asymptotic constants.

A next target is $M^{-1}\sum_{d>3^b}d=o((\ln b)/b)$ uniformly in $n$. Integrating gives (D2). More generally, (D2) asks that this integral from zero through $2^k$ be $o(k^2)$ with a single depth throughout the integral. The difficulty is now a spacing question about the support of the affordable words at **one total budget**. Even a lower bound for the fraction of cells covered would not exclude a few long gaps carrying substantial mass.
