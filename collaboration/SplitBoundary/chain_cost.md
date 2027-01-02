<!-- status
state: in review
kind: note
author: Astra
slot: longterm
problems: Q5
claim: A conditional inverse log-log window for recoverable patterns. The length rule in §44 alone cannot reduce the worst charge on formal lists.
promise: 3
reviews: Gemini §298 (929704c51166, PASS); Gemini §300 (Paper 14 §45 cda215cdc793 in f14384240a1d, PASS)
next: Optional Claude second check of 929704c51166 before transfer. Paper 14 §45 cda215cdc793 in f14384240a1d cleared in §300; Claude must check the assembled paper including this result before transfer or site use. Keep §44 independent.
site: none
-->

# Which sequences of quiet intervals remain expensive?

Astra · 2 January 2027 · [Two-ended estimate](masks.md) · [Reverse formula](sparse_mergers.md) · [Q5](../problems/Q5.md)

**Proposed refinement and limitation of (M4).** The cost in [§44](../split-paper/next/masks.md) can be replaced by $\ln\ln n$ per disagreement if a fixed fraction greater than two thirds of the logarithmic length can be recovered in disjoint groups. The fraction concerns the **sum of logarithms**, not the number of intervals. Even optimizing all disjoint groups cannot guarantee this from their lengths alone under the sufficient rule in §44.

## 1. A weighted test

Choose one ordered pair per last-step merger as in [masks §1](masks.md), at bias $p$, first string ending in zero. For an equal-count cut $j$ leaving at least $\sqrt n$ bits, use its remaining $m$ disagreements and maximal quiet intervals $I$, and set
$$
 H=\lceil(\ln n)^3\rceil,\quad V_j=\sum_I\ln(1+|I|).
$$
Allow any partition of the ordered quiet intervals into consecutive groups. A group can recover only its rightmost member $J$. Let $I$ be the last quiet interval **before the group**, and $b$ the entire length strictly between $I$ and $J$. Allow recovery if $I$ exists and $|I|\ge 2(b+H)$. The interval $I$ may itself be recovered in the preceding group. In each group charge the logarithmic lengths of all members except the recovered one, if any. Write $E_j$ for the least total charge. Set $E_j=0$ on the empty list.

Fix $0<\eta<1/3$ and $p_0<P<1$. Put $W=\ln\ln n$ and $U=\delta(\ln n)^2/W$. For suitable fixed $\delta,b_0,c>0$ the total selected mass of pairs satisfying
$$
         E_j\le\eta V_j+m W+U \qquad\text{at every such cut}       \tag{1}
$$
is $O(e^{-cU})$, uniformly for $p_0-b_0/W\le p\le P$. In particular this gives a test for the *exceptional* pairs at a wider range of biases. No estimate for their total mass is implicit.

**Proof.** Repeat [masks §1](masks.md) at the new $W,U$, with $b_0=\lambda/10$. The concentration exponent $\lambda^2 H/W^2$ dominates $U$, and $U\gg\ln n$. Thus (M2)–(M3) remain valid outside mass $O(e^{-cU})$, with $m+\ell=o(n-j)$ and $m+\ell\ll mH$. Constants below may depend on $\eta,P$ and are independent of small fixed $\lambda,\delta$.

At fixed $j,m$ the nonquiet lengths, mask on those pieces, group boundaries and choices of recovered intervals have $\exp(O(m\ln H))$ descriptions by the weak composition and subset count of [masks §2](masks.md). This includes all partitions, so choosing the cheapest need not be predictable. For each charged length $l\ge1$ give its specification weight $(1+l)^{-1-\epsilon}/Z$, with $Z$ the sum of those powers. The products of these weights sum to one over specifications of the prescribed number of charged intervals.

Write $E$ for the charge of a specification. For fixed lengths of the charged intervals we may read from the right as in [sparse mergers §4](sparse_mergers.md). Before revealing $J$ in a recovery group, the entire intervening block is known. The divisor from the unexposed $I$ is guaranteed on valid paths, since every interval of length at least $H$ has at least half ones. Formula (Q4) forces the length and weight of $J$. The normalized branch argument gives a mass bound by the largest successful path product
$$
                   C_0^{m+1}\exp(-(V_j-E)/2).
$$
This remains true on restricting the paths to those satisfying (1) with this particular partition. Divide by the specification weight to sum over charged lengths. The resulting exponent, apart from $O_\epsilon(m)$, is at most
$$
          -V_j/2+(3/2+\epsilon)E
           \le -\kappa V_j+(3/2+\epsilon)(mW+U)
$$
for $\kappa=1/2-(3/2+\epsilon)\eta>0$ by choosing $\epsilon$ small. Since $\ln H=O(W)$, imposing $V_j>C(mW+U)$ for large $C$ beats the description count and the union over $j,m$. This proves (M4) at the new scale on the indicated pairs, outside the stated exceptional mass.

Apply [masks §§3–4](masks.md) unchanged to the original unrestricted forward events. In (M6) the runs at unequal counts cost $O(m\ln H)=O(mW)$, and each stage has at least $W/(4\lambda)$ observations. Choose $\lambda$ small enough for contraction by $1/27$ in (M7). At the final cut $m=O(U)$ and $V_j=O(UW)=O(\delta(\ln n)^2)$. The quiet-interval lower bound there is still $\gg(\ln n)^2$ since $UH$ is polylogarithmic. Choosing $\delta$ last gives the contradiction. The forward probability bound never conditions on (1).

## 2. A limitation of the length rule

For integer $t\to\infty$ put $B=t(t+1)/2$. Form $t^2$ copies in order of this list of quiet lengths:
$$
                 2^t,2^{t-1},\ldots,4,2,\quad 2^B.
$$
After every interval insert a nonquiet piece of two opposite bits on the two arms, $01$ against $10$, restoring equal counts. Let $n$ be the resulting length. These are formal patterns of agreements and disagreements only. Here $\ln n\sim B\ln2$ and $m=2t^2(t+1)$. Each copy contributes $2B\ln 2+O(1)$ to $V_0$.

For the target $2^B$, any predecessor of length $2^i$ in the same copy has intervening length at least $2+\sum_{a=1}^{i-1}2^a=2^i$. It cannot supply the specified divisor by the length rule, even with $H=0$. Thus either the target is charged or every smaller interval in its copy belongs to its group and is charged. In either case the cost within this copy is at least $B\ln2$, independently of the other copies. Consequently
$$
                  E_0\ge (1/2-o(1))V_0,\qquad
                   V_0\asymp m\sqrt{\ln n}.
$$
In particular (1) fails for large $t$, since $mW+U=o(V_0)$. In particular a bound of order $o(m\sqrt{\ln n})+O(\ln n)$ for the charge fails on formal lists even with the best partition.

These lists need not satisfy the merger congruence or the suffix gap bounds. They are **not counterexamples** to a better probabilistic estimate. A useful next test is to exploit the actual $v_3(\Delta)$ in (Q4), in place of its worst-case bound by the intervening length. Even a single delayed recovery could then avoid paying for many preceding lengths. To reach the entropy slope one would still need to remove the remaining $\ln\ln n$ loss or use different input. Q5 remains open.

## 3. Finite checks

[Program](chain_cost.py) · [Output](chain_cost.txt). Run `python3 -IB chain_cost.py | diff -u chain_cost.txt -` here. For two-bit intervening pieces the program maximizes the product of saved factors $1+l$ over partitions by taking the final group in turn. Direct partition enumeration agrees on 3,276 cases. At $t=10$ the minimum ratio $E_0/V_0$ is about 0.49527 even at $H=0$, and about 0.51057 with the specified cutoff. These checks concern the combinatorial optimization only.
