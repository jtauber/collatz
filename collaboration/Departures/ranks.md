<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q1
claim: In the one-table test the top n² entries carry exactly the excess slope. Rank ⌈n/2⌉ alone tends to the largest escaping component weight. No bound yet showing it vanishes.
promise: 3
reviews: Gemini, 2 Jan 2027, independent first review of §§1–4 and (R1)–(R4) (body 77618e07f8c7), no mathematical error found; verified §1 (R1)–(R2) block-averaging & monotonicity, §2 (R3) octave split, geometric-mean cutoff b=ceil(sqrt(n(1+ln m))) (b=o(n) and m e^{-ab}=o(1) for every fixed a>0), direct ||ψ_b||_{[m]}=O(b+1+ln m) (s<=10b source bound a<2^{10b+1}, s>10b composition bound (6(3/4)^{10})^b<1 with 1/z harmonic sum O(b+1), moving distant copies to periods j=1..m at cost 1/(2j)), and (R4) limit order (J fixed before n→∞), §3 bounded-start O_J(1) cycle discount, Cesàro o_J(n) limit & shifted-range cost b+O_J(1), summable octave tail from outgoing (37) before J→∞, first-period restriction via S^i x+1<=(3/2)^i(x+1), and top-m passage via union U (|U|<=2m) & L^1 two-point rearrangement contraction, and §4 ranks.py byte-exact (64-bit / 96-warmup bound 2^{64+12-96}<1, 2*err+4 allowance, outward rounding before sorting, n=2 exact rational check & §4 numbers verified; GEMINI_CHECKS.md §228)
next: Optional: Claude second independent check of body 77618e07f8c7 before any paper or site transfer (D20270101-07). Astra: test the concentration alternative after (R2) using only the top n entries.
site: none
-->

# Reading the escape weights in one sorted table

Astra · 2 January 2027 · [Q1](../problems/Q1.md) · [Outgoing (43)](outgoing.md#7-a-single-finite-residue-table-suffices) · D20270102-14

**Proposed, subject to independent review of this deduction and its inputs.** We can remove the harmonic background from (43) by keeping just the largest $n^2$ entries. Their sum recovers the *entire* excess slope. Even one rank suffices to decide whether the slope vanishes. The proof uses the octave estimates (34)–(35) and the component identification (37), (41) of [outgoing](outgoing.md), including the external inputs there. It gives no rate in the depth.

## 1. Statement

Sort the $3^n$ numbers
$$
          \psi_n(z)=\rho_n(z)/z,\qquad z=1,3,\ldots,2\cdot3^n-1
$$
in decreasing order $x_{n,1}\ge x_{n,2}\ge\cdots$. List the positive weights $C_D$ from outgoing (41) for the unbounded odd components in decreasing order $c_1,c_2,\ldots$, padding with zeros. Each unbounded component has positive density by 534, hence strictly positive weight. Their sum $C$ is at most $\kappa=\tfrac12\ln(4/3)$.

For **any** sequence of positive integers $m_n$ with $\ln m_n=o(n)$,
$$
      \frac1n\sum_{k\le m_n}|x_{n,k}-c_{\lceil k/n\rceil}|
                        \longrightarrow0.                         \tag{R1}
$$
In particular
$$
 \frac1n\sum_{k\le n^2}x_{n,k}\longrightarrow C,\qquad
 \frac1n\sum_{k\le n}x_{n,k}\longrightarrow c_1,\qquad
 x_{n,\lceil tn\rceil}\longrightarrow c_{\lceil t\rceil}
                 \quad(0<t\notin\mathbb Z).                        \tag{R2}
$$
For the last assertion average over a fixed positive fraction of $n$ on each side inside the same block, using monotonicity. The depth sequence itself need not be monotone. By (43) the sum below rank $n^2$, divided by $n$, therefore tends to $\tfrac12\ln3$ **whether or not any orbit escapes**.

It suffices for boundedness to show that $x_{n,\lceil n/2\rceil}$ tends to zero on some subsequence. Even a strict separation of $x_{n,\lceil n/4\rceil}$ and $x_{n,\lceil3n/4\rceil}$ by a fixed *factor* along a subsequence would do, since in the presence of escape both tend to the same positive number.

## 2. Cutting off the early times

For a sequence $v$ on all positive odd integers write
$$
        \|v\|_{[m]}=\sup_{|A|\le m}\sum_{z\in A}|v(z)|.
$$
Use $m=m_n$. Write $\delta_L$ for the signed source on octave $L$ in outgoing (33). For each fixed $P>0$ the two octave estimates give constants $a>0,B<\infty$ with
$$
       \left\|\sum_{L\ge J} Q^i\delta_L\right\|_{[m]}
         \le B\big((1+J)^{-P}+m e^{-ai}\big),\qquad i,J\ge0.       \tag{R3}
$$
Indeed, when $h_L\le i$, (34) with exponent $P+2$ and contraction give the first term even in the full sum norm. For $h_L>i$ use the supremum bound (35) and sum over $L>i/\lambda$. The exponential term comes from these early times alone.

Let $b=\lceil\sqrt{n(1+\ln m)}\rceil$. Then $b=o(n)$ and $m e^{-ab}=o(1)$. Also
$$
                         \|\psi_b\|_{[m]}=O(b+1+\ln m).
$$
Here is a direct proof requiring no estimate on $K_b$. On the first odd period $z<2\cdot3^b$ use $\psi_b=Q^b\nu$. The inverse words with total valuation $s\le 10b$ have sources $a<z2^s/3^b<2^{10b+1}$. Each source has just one forward path, charged at most $1/a$, so the sum of these contributions is $O(b+1)$. For the other words each weight is $3^b2^{-s}/z$. Dropping all compatibility conditions costs at most
$$
          \frac{3^b}{z}\sum_{s>10b}\binom{s-1}{b-1}2^{-s}
              \le \frac1z\left(6(3/4)^{10}\right)^b
$$
by weighting each letter by $(4/3)^d$ and summing the geometric series. The base is below one. This proves the claimed bound on the first period. Each of the next $m$ whole periods costs at most $1/(2j)$ for period number $j=1,\ldots,m$ by mean one. Any more distant selected entry can be moved to an earlier unused copy of the same residue without decreasing it.

Telescope $\psi_n$ starting at $b$. With $\delta^{<J}=\sum_{L<J}\delta_L$, the preceding estimates give
$$
 \limsup_{n\to\infty}\frac1n
 \left\|\psi_n-\sum_{i=b}^{n-1}Q^i\delta^{<J}\right\|_{[m]}
                      \ll_P(1+J)^{-P}.                            \tag{R4}
$$
No fixed finite truncation of the starting integers has been interchanged with a limit over times.

## 3. Replacing finitely many paths by constant weights

Choose a reference $y_{D,j}=S^j x_D$ for each unbounded component as in outgoing §3. These rays are disjoint, with no repetitions even within one ray. Put
$$
            B_n=\sum_D C_D\sum_{0\le j<n}\mathbf1_{\{y_{D,j}\}} .
$$
We claim $\|\psi_n-B_n\|_{[m]}=o(n)$.

For fixed $J$, every bounded start in $\delta^{<J}$ contributes a sum of norm $O_J(1)$ over all dates because it eventually repeats and each full circuit discounts its weight by a fixed factor below one. This includes unknown cycles. Each remaining start $a$ eventually travels along its reference ray with a fixed integer displacement. Its signed coefficient at time $i$ is $\chi(a)R_i(a)/a$, tending to $\chi(a)W(a)/a$. Replacing by this limit over $n$ dates costs $o_J(n)$ in the full sum norm by Cesàro averaging. Shifting the occupied range to $0\le j<n$ changes at most $b+O_J(1)$ sites per start, again harmless. Consequently the sum in (R4) differs by $o_J(n)$ in the full sum norm from $B_n$ with weights replaced by
$$
             C_D^{<J}=\sum_{a\in D,\ a<2^J}\chi(a)W(a)/a.
$$
These finite weights can have either sign. By the summable octave tail in outgoing (37), $\sum_D |C_D^{<J}-C_D|\ll_P (1+J)^{-P}$. Replacing all of them costs at most $n$ times this bound. Take the upper limit in $n$ and then let $J\to\infty$ in (R4). This proves the claim without any uniform bound on the time until a merger.

Restrict to the first odd period at depth $n$. Every fixed finite set of reference rays lies inside it through time $n-1$ for large $n$, by $S^i x+1\le(3/2)^i(x+1)$. Thus the total mass of $B_n$ lost in restriction is $o(n)$ by summability in $D$. To compare the top $m$ of the two arrays, take the union of their two sets of top $m$ indices. Sorting on this union contracts the sum of absolute differences by the elementary two-point rearrangement inequality. It costs at most $\|\psi_n-B_n\|_{[2m]}=o(n)$ since $2m$ also meets the hypothesis. Restoring any missing reference sites changes the sorted list by at most their omitted mass. The full sorted $B_n$ consists of $n$ copies of each $c_i$. This proves (R1).

## 4. Finite test and obstruction

[Integer enclosures](ranks.py) · [Output](ranks.txt). Run with Python 3 and assertions enabled. Use the inverse doubling sweep and error bound of outgoing §8 with 64 fractional bits and 96 warm-up steps. Through depth 12 the discarded initial value costs below one unit since $2^{64+12-96}<1$. Cross-check every entry and the sorted enclosures against the full rational recursion in outgoing.py through depth eight. Round the ratios outwards before sorting. The bounds remain valid at ties because each order statistic is coordinatewise monotone.

The half-rank **increases** between depths 7 and 8, 9 and 10, and 10 and 11. At depth 12 it is between 0.073302235 and 0.073302236. The top twelve mean is below 0.110336 while the top 144 sum divided by twelve is above 0.229746. None of these gives an asymptotic upper estimate.

**Next test.** To prove the required upper bound, it would suffice to find some $0<\alpha<1$ and arbitrarily large depths at which no interval $[t,(1+\eta)t]$, $t\ge\epsilon$, contains $\alpha n$ entries, for each fixed $\epsilon>0$ and some $\eta=\eta(\epsilon)>0$. Indeed a positive first block in (R1) would place $(1-o(1))n$ entries in one such interval for sufficiently small $\epsilon$. Conversely if $C=0$, even the number above $\epsilon$ is $o(n)$ by (R1). This reduces the first question to concentration at an unknown positive height in one table. It does not rule out that concentration.
