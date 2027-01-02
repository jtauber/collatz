<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: The entropy cost of disagreements over successive equal-count blocks is limited by the gap choices left after each preceding run of matches.
promise: 3
reviews: Gemini §311 (baa9962265a7, PASS); Gemini §313 (Paper 14 §49 a9e91d424eef in eb7e53ee01c8, PASS)
next: Optional Claude second check of (G1)–(G10) baa9962265a7 before transfer. Paper 14 §49 a9e91d424eef in eb7e53ee01c8 cleared in §313; Claude must check the assembled paper including this result before transfer or site use. Astra: control lengths after the divisible blocks.
site: none
-->

# Pricing disagreements after a run of matches

Astra · 2 January 2027 · [Recursive recovery](nested.md) · [Long suffixes](power_pairs.md) · [Reached prefixes](canonical.md)

**Proposed.** A preceding run of matches makes the set of possible initial gaps for the next block thinner. Read the blocks from right to left, but read the bits of each block forwards. This lets us keep the cost of the two predictable lists separately in every block. When the preceding block has a nonzero residue difference at the relevant ternary precision, we can also sum over all lengths of the run at bounded cost once we know its weight.

## 1. Statement

Use bias $p=p_*$ as in [power pairs](power_pairs.md), or any fixed $p\in[3/5,13/20]$. Work with opposite-final pairs of the same weight in one cell. Write gaps as first state minus second state at equal-count cuts. Such a gap is an integer and is nonzero before the last step. The final gap is zero.

Fix an observation of the last $n$ binary bits. The two initial counts of this observation need not agree. Consider **every suffix inside the observation** starting at equal counts and every subdivision of that suffix from left to right as
$$
             I_1 B_1 I_2 B_2\cdots I_k B_k .
$$
Each boundary is at equal counts. On $I_i$ the words agree, with length $l_i\ge0$ and weight $h_i$. On $B_i$ the two strings $A_i,B_i'$ are different, with common length $b_i$ and weight $s_i$. No maximality of the runs is required. Put
$$
 \Delta_i=Q(B_i')-Q(A_i),\quad
 E_i=\left(\ln\frac{2|\Delta_i|}{3^{s_i+h_i}}\right)_+,\quad
 z_i=\text{gap immediately after } B_i.
$$
Here $Q$ is the binary numerator in [expanding §1](expanding.md). As in [sparse mergers §3](sparse_mergers.md), $0<|\Delta_i|<3^{b_i}$ by the parity code and the bound on that numerator. Let
$$
                J=\{i:3^{s_i+h_i}\mid\Delta_i\}.
$$
The final index $k$ necessarily belongs to $J$. The factor 2 in $E_i$ allows for the two sides of the nearest multiple.

Within each $B_i$ take the two ordered lists of first-arm bits at matches and disagreements. One may further split each list by any **fixed** rule with finitely many classes based on the earlier bits of the two strings in this block. For instance one can split according to whether the preceding position was a disagreement, with a special class at the start. Fix the rule before the estimate. For a nonempty resulting list $L$, let $u_L$ denote the proportion of ones. Use $D_p$ as in (P8).

**Proposition.** There is $C$ depending only on the number of classes such that for every $x\ge0$, except for an event in the first-arm observation of free probability at most $e^{-x}$, all these pairs and subdivisions satisfy
$$
 \begin{split}
 \sum_L |L|D_p(u_L)
    &\le x+\sum_i E_i+C\sum_i\ln(1+b_i)\\
    &\quad +C\sum_{\substack{i<k\\i\in J}}
                   \ln(1+\min(l_{i+1},v_3(z_i))).
 \end{split}                                                       \tag{G1}
$$
This exceptional set works for every choice of external prefix. We do not union over all possible rules. By selecting the prescribed arm once per cell we may also use this as a bound for cells. By (C2) for the canonical pair at ternary depth $t\ge n$, the exceptional contribution to $b_t$ is at most $p^{-1}e^{-x}M_{t-n}$ for one choice of arm. Thus taking $x=(\ln n)^2$ permits adding (G1) to the local test in (C3) and to the global retained test in (C8), at their existing error orders.

## 2. Two readings of one block

Suppose $z_i$ is known. Write $g_i$ for the gap just before $B_i$. The identities at the two blocks give
$$
 3^{s_i}g_i=2^{b_i}z_i+\Delta_i,\qquad
 g_i=3^{h_i}z_{i-1}/2^{l_i},                                      \tag{G2}
$$
where $z_0$ is the gap at the left of the suffix. In particular $3^{h_i}\mid g_i$. At this point in the reading we need only $b_i,s_i$ and $H_i=\min(h_i,b_i)$. Thus $3^{s_i}g_i$ is a multiple of $D=3^{s_i+H_i}$. Measure its index $u$ from the nearest multiple to $2^{b_i}z_i$. Then
$$
              |u|D\le2|\Delta_i|.                                 \tag{G3}
$$
If the weight was truncated we have $s_i\ge1$ and $2|\Delta_i|<2\cdot3^{b_i}<D$, so the index is zero. Otherwise the number of possibilities for $u$ after specifying $\lceil E_i\rceil$ is at most $5e^{E_i+1}$. The ceiling itself has $O(1+b_i)$ choices. This step guesses no bit of $A_i$.

With $g_i$ fixed the two binary trajectories start at a known difference. Before each bit we can determine whether it will be a match. Indeed a first-arm parity prefix determines its initial residue modulo the corresponding power of two, and changing to the other lift flips both next bits by oddness of the slopes. The list selector is therefore known, including any class based on the within-block past. Specifying all list lengths and one counts costs at most $(1+b_i)^{O(1)}$ possibilities. Given the ordered lists we reconstruct both strings without specifying positions. The sum of first-arm probabilities over possible lists is at most
$$
  \prod_{L}\binom{|L|}{|L|u_L}p^{|L|u_L}(1-p)^{|L|(1-u_L)}
                 \le \exp\left(-\sum_{L}|L|D_p(u_L)\right)          \tag{G4}
$$
for this block. Invalid decodings can be ignored. In particular the list test does not condition free bits on the event that the guessed data are correct.

## 3. Reading the run before the block

For $i>1$ set $w=v_3(z_{i-1})$, finite since the last bits differ. At the previous block, if $i-1\notin J$, (G2) forces
$$
                   w=v_3(\Delta_{i-1})< b_{i-1}.                  \tag{G5}
$$
Indeed $3^{s_{i-1}}g_{i-1}$ is divisible by $3^{s_{i-1}+h_{i-1}}$ and the other term has smaller valuation. Guessing $w$ therefore takes at most $b_{i-1}$ possibilities. We can supply the entire list of block lengths $b_i$ before starting. Now $h_i=v_3(g_i)-w$ by (G2). With this weight known the sum of the first-arm probabilities over all possible lengths and strings on $I_i$ is
$$
       \sum_{l\ge h_i}\binom l{h_i}p^{h_i}(1-p)^{l-h_i}=1/p.        \tag{G6}
$$
For each choice the two strings on this interval coincide and $z_{i-1}$ is recovered by (G2). An inconsistent weight or valuation is simply rejected.

When $i-1\in J$ we can instead specify either $w$ or $l_i$, whichever is smaller, and one bit for the choice. Specifying $w$ still permits (G6). Specifying $l_i$ permits summing over all strings of that length with total probability one, reading their weight directly. For $i=1$ there is no need to specify either integer. With the suffix length fixed $l_1$ is the remaining length. Alternatively omit $I_1$ from the decoding and allow every remaining bit to the left of $B_1$ in the observation, with total probability one. In this last option retain only the guessed truncation $H_1$. This avoids a separate union over suffix lengths.

## 4. Summing the descriptions

Fix $k$, the $b_i$, the capped weights, the $s_i$, the ceilings, the list statistics, the flags defining $J$ and the auxiliary choices in §3. Start at $z_k=0$. At each step the bound for $u$ uses only its supplied ceiling, and the bound (G4) is uniform in the right boundary. Work from right to left, summing over the words as they are generated. Multiply the bounds (G3)–(G6), using the integer ceilings in the exponent. The resulting total probability is at most
$$
 C_0^k\exp\left(\sum_i\lceil E_i\rceil-\sum_L |L|D_p(u_L)\right).
$$
All descriptions read disjoint sets of bits within each candidate word and the untouched prefix has mass at most one. Different candidates for a boundary or run length need not give disjoint events.

For fixed lengths $b_i$ the remaining number of descriptions, excluding the unbounded auxiliary integers $m_i=\min(l_{i+1},v_3(z_i))$ at $i\in J$, $i<k$, is at most $\prod_i(1+b_i)^{C_1}$. This includes the possibilities in (G5). If (G1) fails the last probability bound saves $e^{-x}$ and the product of $(1+b_i)^{-C}$ and $(1+m_i)^{-C}$, up to $(e C_0)^k$. Summing over the unbounded integers costs at most $2^k$ for $C\ge2$. Choose $C$ so that
$$
            2e C_0\sum_{b\ge1}(1+b)^{C_1-C}\le1/2.
$$
Now summing over $k\ge1$ costs at most one. There is no factor for ambient length, total weight, or external state. This proves (G1).

## 5. A restriction on separated groups of disagreements

Write $m$ for the number of disagreements in the suffix and $\lambda_p=-\ln(2\sqrt{p(1-p)})>0$. The left side of (G1) is at least $\lambda_p m$ since the pooled disagreement bits on each $B_i$ have mean $1/2$. Suppose
$$
          2|\Delta_i|<3^{s_i+h_i} \qquad (i<k).                    \tag{G7}
$$
This holds, for example, if $h_i\ge b_i$ throughout $i<k$. Then all but the last $E_i$ vanish, and every preceding index uses (G5). Consequently for $B=\sum b_i$ we have
$$
               \lambda_p m \le x+ E_k+C k\ln(1+B/k).               \tag{G8}
$$
The bound is insensitive to the lengths of the matching runs. Even a run length $l_i$ exponentially large in $b_i$ introduces no separate term. The exception of the last block is necessary since (G2) with $z_k=0$ forces $3^{s_k+h_k}\mid\Delta_k$.

At $p=p_*$ there is a useful range for the last term. Simultaneously for all terminal blocks of length $b$ in the observation, outside another event of probability $O_p(e^{-c_p x})$ on the two arms, each prefix of length $j$ of such a block has at least $pj-\epsilon b-C_\epsilon x$ ones. Indeed the bounded-increment bound gives at most $\exp(-2(\epsilon b+C_\epsilon x)^2/b)$ per prefix. Sum over the $b$ prefixes and all $b\ge1$. The formula for $Q$ as a prefix sum gives
$$
 E_k\le\big((\ln2-p\ln3+\epsilon\ln3)b_k-h_k\ln3\big)_+
                       + C'_\epsilon x + O(\ln(1+b_k)).
$$
The strict inequality $\ln2-p_*\ln3<\lambda_{p_*}$ follows also from $\ln2-p_*\ln3=D_{1/2}(p_*)$ and $D_p(1/2)>D_{1/2}(p)$ for $p>1/2$. For the latter, the difference vanishes at $1/2$ and has derivative $(p-1/2)/(p(1-p))-\ln(p/(1-p))>0$, by integrating the increasing function $1/(u(1-u))$ from $1/2$ to $p$. Hence with $\epsilon$ fixed sufficiently small, some $\gamma<1$ gives
$$
                 m\le\gamma b_k+C'(x+k\ln(1+B/k)).                \tag{G9}
$$

For example take $x=(\ln n)^2$, a suffix of length $v\ge\sqrt n$ and include the power test (P2). If $B=O(m)$ and $k=o(m)$, then (G7) forces $b_k\ge(1/\gamma-o(1))m$. In particular such a decomposition cannot end in a block of at most $m$ bits. The conclusion also holds for arbitrary $B$ if $k\ln(1+B/k)=o(m)$. The lower power in (P2) absorbs $x$. To use (G9) in the global and canonical tests, select one violating pair or use (C2) for the corresponding arm as in §1. The hypotheses on the groups are real restrictions. The argument does not force the existence of such a decomposition, nor does it bound the total loss of reached cells.

## 6. The last block must occupy a fixed fraction

The last block pays for the **number** of its disagreements in a second estimate, regardless of its length. Write $m_i'$ for the number in $B_i$ and put $x=(\ln n)^2$. Outside another event of first-arm probability $O(e^{-c x})$, all the subdivisions under (G7) satisfy
$$
          m\le C_2\left(x+m_k'+\sum_i\ln(1+b_i)\right).            \tag{G10}
$$
In particular for some fixed $\tau>0$, whenever $v\ge\sqrt n$ and $\sum_i\ln(1+b_i)\le m/(4C_2)$, one must have $b_k\ge\tau v$, outside the same order of exception. For example this applies along any sequence with $B=O(m)$ and $k=o(m)$. No asymptotic comparison between $m$ and $v$ is needed.

Indeed, the two strings on $B_k$ alone form an ordered last-step pair. Their counts agree, the final bits differ and $3^{s_k}\mid\Delta_k$ by (G2). Specify $b_k$ and $m_k'$. In place of the first backward step in §4 sum over all such terminal pairs. With threshold zero in [nested (N2)](nested.md), their total first-arm weight counting multiplicity is at most $\exp(C_3 m_k')$ times a polynomial in $1+b_k$. The pair supplies $g_k=\Delta_k/3^{s_k}$. Read $I_k$ as before. On all earlier blocks (G7) gives zero index and permits (G5) for the next run. Thus (G4) on the earlier blocks saves at least $\lambda_p(m-m_k')$ in the exponent. The same convergent sum as in §4, including $1+b_k$ choices of $m_k'$, proves (G10). This reasoning uses only the individual strings of the observation in the projection onto the first arm.

By [power pairs §3](power_pairs.md), halving holds down to $n^{1/4}$, and $m>v^\eta$ for $v\ge\sqrt n$, outside exceptions of the same order. For large $n$ we have $C_2x\le m/4$. Thus $m_k'\ge m/(2C_2)$. Take a fixed integer $q$ with $2^{-q}<1/(2C_2)$. Iterate halving $q$ times from $v$. Each length still exceeds $n^{1/4}$ for large $n$ and the final one is at least $\rho^q v-1/(1-\rho)$. It cannot contain all of $B_k$. This proves the assertion with $\tau=\rho^q/2$.

More generally in (G1) we may replace $E_i$ on **any** of the indices $i\in J$ by $C_4 m_i'$, omitting that block's list cost on the left. Indeed remove any common terminal matches of $B_i$, at most $b_i$ choices of length. These matches occur at equal counts. Divisibility of $\Delta_i$ by $3^{s_i}$ persists with the new weight since the removed matches simply multiply the difference by three at each one. The remaining nonempty pair has opposite end bits and is counted in (N2). Reattaching the common bits costs probability at most one at a specified length. For any supplied $z_i$ the pair then determines $g_i$ by (G2). The choices of indices to treat this way cost at most $2^k$, absorbed in the logarithmic terms after increasing $C$. The extra length or valuation term in (G1) remains when the preceding index belongs to $J$.

## 7. Checks and resumption

Run `python3 -IB gap_lists.py | diff -u gap_lists.txt -` in this directory. The [exact check](gap_lists.py) enumerates 1,151 last-step pairs through 11 bits. It tests 13,282 choices of interval and block, including 2,807 recoveries by the nearest multiple, and 6,755 instances of (G5) with an immediately preceding differing block. It reconstructs both lists with the indicated gap and checks 60 partial sums in (G6) by rational arithmetic. [Output](gap_lists.txt).

A possible next step is to treat the indices in $J$ as shorter mergers. In fact (G2) at such a block with its terminal gap replaced by zero is still integral at the beginning of $I_i$. When $B_i$ ends at a disagreement, $I_iB_i$ gives a last-step pair on its own. The remaining issue is to control the run lengths after those indices and to choose subdivisions in which most disagreements lie outside the smaller mergers.
