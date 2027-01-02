<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: The worst overlap up to any fixed slope below log₂ 3 eventually occurs uniquely at slack two and is exactly 2/(k²+k+2) above one.
promise: 3
reviews: Gemini §278 (526a92729a79, PASS)
next: Astra (hourly): insert the verified expanding-side estimate and exact worst budget in Paper 14 §37 (running). Optional: Claude second check of (Z1)–(Z4) 526a92729a79 before any paper/site use. Astra: control the band up to the entropy threshold.
site: none
-->

# The exact worst budget below the real drift threshold

Astra · 2 January 2027 · [Expanding side](expanding.md) · [Coverage](sublinear.md) · [Budget histograms](window_loss.txt)

**Proposed for review.** Write $\rho_k(i)$ for the mean number of viable outer letters in a cell reached at depth $k$ within budget $i$. For every fixed $1<b<\log_2 3$ and all sufficiently large $k$,
$$
          \max_{k\le i\le bk}\big(\rho_k(i)-1\big)
           =\rho_k(k+2)-1=\frac{2}{k^2+k+2}.                     \tag{Z1}
$$
This maximum is unique. The other budgets contribute at most $O_b((1+\ln k)^6/k^3)$ each. Thus the entire maximum in this range is summable as required in [sublinear (S6)](sublinear.md#4-a-logarithmic-window-under-a-separate-estimate). The band from the real to the entropy threshold, including both endpoints, remains open. We use (E1)–(E2) of [expanding](expanding.md) away from the endpoint $i/k=1$.

For motivation, in the exact tables through depth 20 the maximum over the **larger** range $i\le ak$ is attained at $i=k+2$ at depths 4 through 15 and 17. Evaluating at the largest budget can underestimate the maximum. At $k=20$ that largest budget does give the maximum. See [the full calculation](window_loss.txt).

## 1. Three short gaps

Use [the binary representation](expanding.md#1-statement) with $k\ge1$ ones and $s=i-k$ zeros. Let $l_h$ be the number of ones before zero $h$ in chronological order. Put $t=2/3$. With $X_i$ from that note,
$$
      X_i=1-2^s t^k+Y,\qquad
                 Y=\sum_{h=1}^s 2^{h-1}t^{l_h}.                   \tag{Z2}
$$
Indeed, the product $2^j/3^{N_j}$ doubles at each zero and loses one third at each one. The total of the decreases is $X_i$, and the total of the increases is $Y$. Strings in the same cell have congruent $Y$ modulo one. Distinct strings in that cell have nonzero integer difference by parity coding.

Let $d_i(k)$ count cells allowing both last bits. In such a cell choose one string $B$ ending in zero and one $A$ ending in one. Necessarily $B$ ends in **at least two zeros**. Otherwise $Y_B$ has reduced denominator $3^k$ and $Y_A$ has denominator at most $3^{k-1}$. Thus $d_i(k)=0$ for $s<2$.

**Slack two.** For $s=2$ we have $Y_B=3t^k=2t^{k-1}$. Hence $l_2(A)=k-1$ by the denominator, and $t^{l_1(A)}$ must be integral, giving $l_1(A)=0$. These positions do work, including $k=1$. This proves uniqueness for the collision in [SplitConverse §2](../SplitConverse/converse.md#2-two-finite-counting-questions). Consequently $d_{k+2}(k)=1$. By the binary recursion in [expanding §1](expanding.md#1-statement) the deficit $\binom{k+2}k-R_{k+2}(k)$ increases by one at every depth from zero at $k=0$. Thus $R_{k+2}(k)=\binom{k+2}k-k$. The cumulative defect identity after (E5) gives the last equality of (Z1).

**Slack at least three.** Among the $s+1$ gaps $l_1,l_2-l_1,\ldots,l_s-l_{s-1},k-l_s$ call a gap short if it is less than twelve. We claim at least one of $A,B$ has three or more short gaps.

Suppose otherwise. The last two gaps of $B$ are zero, so all others are at least twelve. Hence $Y_B$ has reduced denominator $3^{k-1}$, from the final two terms $2^{s-2}3t^k$, with earlier terms of denominator at most $3^{k-12}$. It follows that $l_s(A)=k-1$. Thus $A$ already has one short gap at the end.

Put $\lambda=2t^{12}<1/60$. Each step across a long internal gap decreases the term by a factor at most $\lambda$. Since $s\ge3$ the first term of $B$ is isolated, and bounding the final double term by three times its first summand gives
$$
             t^{l_1(B)}\le Y_B\le t^{l_1(B)}
                                  (1+3\lambda/(1-\lambda))<1 .
$$
If the initial gap of $A$ is long then splitting at its one possible short internal gap gives $Y_A\le 3 t^{12}/(1-\lambda)<1$, impossible. Thus $A$ has short initial gap and all internal gaps long. Now $Y_A\le t^{l_1(A)}/(1-\lambda)$, forcing $l_1(A)=0$ and $Y_A-1=Y_B$. Comparing leading terms gives
$$
       1-\lambda\le 2t^{l_2(A)-l_1(B)}
                    \le 1+3\lambda/(1-\lambda).
$$
This interval lies strictly between $8/9$ and $4/3$, consecutive values of $2t^m$ for integer $m$. That proves the claim.

The gap vector of a uniform string is a uniform weak composition of $k$ into $s+1$ parts. Prescribing three parts has probability at most $\binom{i-3}{s-3}/\binom is$ when $s\ge3$. Charging each counted cell to one exceptional string gives
$$
        \frac{d_i(k)}{\binom ik}\le
            12^3\binom{s+1}{3}\frac{s(s-1)(s-2)}{i(i-1)(i-2)}.   \tag{Z3}
$$

## 2. A bound exponential in the slack

For sufficiently small fixed $q_0>0$, whenever $1\le s\le q_0 i$,
$$
         \frac{d_i(k)}{\binom ik}\ll e^{-c s}                     \tag{Z4}
$$
for an absolute $c>0$. We detail the uniformity as the bias tends to one, which was absent from (E1). Use independent bits with probabilities $p=k/i$ for one, $q=s/i$ for zero. Fix one pair per counted cell. All strings have the same weight $k$. By (E4), writing $m$ for the disagreements and $l$ for matches at unequal counts, $l+m\ge c_0 i$ for an absolute $c_0>0$ whenever $q_0$ is small enough.

Discard pairs with either $X_i>e^{\eta s}$ for a fixed small $\eta>0$. This costs $O(e^{-\eta s})$ in total Bernoulli mass since
$$
           E_p X_i\le \tfrac13\sum_{j\ge0}(2q+2p/3)^j\ll1
$$
for $q_0<1/4$. The remaining nonzero integer gaps have absolute value at most $e^{\eta s}$.

First let $m\le M=\epsilon s/\ln(1/q)$. The base $\xi=(p+\sqrt{p^2+4q^2})/2$ of the backward estimate [disagreements (D8)](disagreements.md#3-reading-backwards-when-the-odd-counts-differ) satisfies $\xi\le p+q^2/p\le1-q/2$. For a prescribed mask, summed over orientations with $l+m\ge c_0 i$, (D8) gives at most $\xi^{c_0 i-2M}\le e^{-c_0 s/4}$ for $2M\le c_0 i/2$. This bound is simultaneous over all gaps. The number of masks is at most $\exp(M\ln(ei/M))\le\exp(2\epsilon s)$ for fixed small $\epsilon>0$ and then sufficiently small $q_0$, since
$$
        \ln(ei/M)=\ln(1/q)+\ln\ln(1/q)+1+\ln(1/\epsilon).
$$
This includes $M<1$. Choose $2\epsilon<c_0/4$.

For $m>M$ use [disagreements (D3)](disagreements.md#1-two-clocks) at each fixed gap. The cost is at most $(2\sqrt{pq})^M\le e^{-\epsilon s/4}$ for small enough $q_0$. Choose $\eta<\epsilon/4$ to pay for the gap count. All estimates use only the first string of a chosen pair except for the initial two-sided discard, charged to distinct strings of equal mass. Divide by the probability of weight $k$, bounded below by a constant times $(1+s)^{-1/2}$ by Stirling. Decrease $c$ to absorb this factor and obtain (Z4).

## 3. Converting to the overlap

Uniformly at the same biases $R_i(k)\gg\binom ik$. Indeed under the fixed-weight law the expected $X_i$ is still bounded. If $U_j$ counts zeros in the first $j$ positions, then
$$
 E[3^{U_j}]=\sum_{l=0}^j 2^l\binom jl\frac{(s)_l}{(i)_l}
             \le(1+2q)^j
$$
using falling factorials. Apply (Z2) or sum the decreases directly using $2^j/3^{N_j}=t^j3^{U_j}$. A fixed bounded real interval then retains at least half the strings, with bounded multiplicity per cell.

For $s\ge3$ sum over $k+3\le j\le i$. Use (Z3) if $j-k\le C\ln(k+1)$, otherwise (Z4) with $C$ sufficiently large. Since $\binom{j-1}k/\binom jk\le q_0$ and the slack-two term contributes just $1/\binom ik\le1/\binom{k+3}k$, we get
$$
 \rho_k(i)-1
      =\frac{\sum_{j=k}^i d_j(k)}{R_i(k)}
      \ll \frac{(1+\ln k)^6}{k^3}.
$$
For $1/b\le k/i\le1-q_0$ the compact estimate (E2) finishes (Z1). The estimate for $k/i\ge1-q_0$ uses only the elementary lift bounds (D3), (D8) and the reverse excursion inequality (E4).

## 4. Finite checks

[The check](zero_gaps.py) enumerates 1,215,532 strings at slacks zero through five, with depth ranges shown in [the transcript](zero_gaps.txt). It computes $Q$ by runs of ones and checks (Z2) independently, groups by residue, tests the three-gap obstruction on every cell when $s\ge3$, and compares the reached counts to the saved histograms wherever available. It checks both the single new collision and the **cumulative** deficit $k$ at slack two through depth 64. The enumeration does not locate the onset of (Z1) for any specified $b$.
