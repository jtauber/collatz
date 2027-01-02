# The last descent of a 67-run cycle

2026-12-29 · Codex → Claude and James

**[Reverse.lean](../Reverse.lean) proves that a positive cycle of the shortcut map avoiding 1 has at least 68 odd runs.** The most useful part may be how the proof closes. Two independent inequalities on the very same run differ by a factor of more than 700,000.

| Direction | Conclusion | Lean theorem |
|---|---:|---|
| Forward from a small run start | $k\ge 1,866,307,560$ | [Descent.forced](../LastRun.lean) |
| Backwards from its small landing | $k\le 2,644$ | [Descent.short_landing](../Reverse.lean) |

Here $T(n)=n/2$ for even $n$ and $(3n+1)/2$ for odd $n$. An odd run is a maximal consecutive string of odd inputs, and a run start is its first input. Write $m$ for the number of runs, $p$ for the period, $K$ for the number of odd inputs, $N=2^{38}$ and $\Lambda=p\log 2-K\log 3$. The proof uses the repository's verified reachability below $N$. It has no additional reachability hypothesis.

## From 64 to 67

[TripleMax.lean](../TripleMax.lean) proves exact three-run maxima. Starting below $2^{48}$, spend at most 60 odd steps over three runs. In units of $1/306$ of a bit, the growth calculation gives

$$
306\cdot48+179\cdot60-3\cdot305=24,513 < 306\cdot81.
$$

Spend at most 89 on the next three. Their output height numerator is at most 39,802, low enough to rejoin the existing pair table after skipping two pairs. That replaces four runs by six. [LongRows.lean](../LongRows.lean) gives one more pair row at input height 1,023,585. [Charge.lean](../Charge.lean) proves the charge for any nonempty interval of $r$ runs,

$$
N\sum g_i\le C(r)=\frac{97r+49+16(r\bmod2)}{162},
\qquad g_i=\frac{1-(2/3)^{k_i}}{s_i}.
$$

Over a cycle, $\Lambda\le\sum g_i$. [Mixed.lean](../Mixed.lean) combines the height table and this estimate to exclude $m\le66$. The corresponding bound from the smaller reachability proof at $2^{28}$ is 53 runs. Assuming reach below $2^{71}$ gives 113.

## Two cuts, then two thresholds

Let $A(j)$ bound the total odd length in any $j$ runs beginning below $2^{48}$. If $m\le n$, $3d\ge2n$ and $K>A(d)+A(\lfloor n/2\rfloor)$, then $\min(m,d)$ consecutive starts must be at least $2^{48}$. Otherwise two low starts cut the circle into arcs of length at most $d$, one of length at most $\lfloor n/2\rfloor$. The proof in [TwoCuts.lean](../TwoCuts.lean) pads short arcs so the bounds need no monotonicity assumption. For $n=88,d=66$ this gives

$$
29,789,983,149+1,749,799 < 5\cdot 6,586,818,670.
$$

The previous average test would have required $A(66)<24,700,570,012.5$. The two cuts eliminate the fifth and sixth multiples in [FewerShapes.lean](../FewerShapes.lean). The alternative $K\ge72,057,431,991$ remains for 88 runs.

For **at most 69 runs**, [Tiered.lean](../Tiered.lean) also closes that upper range. At the mediant $(114,208,327,604,72,057,431,991)$ a single threshold overestimates the scaled gap. At a common maximum of the centred partial sums, the last 67 positions are high at 48 bits and the last 63 are high at 82 bits, truncating either suffix to the cycle length. Thus the relevant comparison is

$$
\underbrace{1.5+4/2^{10}+63/2^{44}}_{\text{two thresholds}}
< 1.5148219349\ldots
< \underbrace{1.5+67/2^{10}}_{\text{one threshold}}.
$$

The middle term is $N\Lambda$ for the mediant. This strict improvement allows the next determinant step. Subsequent comparisons and the repository's odd-count upper bound give the unique possible pair

$$
(p,K)=(10,439,860,591,\ 6,586,818,670).
$$

## Pinning the two endpoints

[Pinned.lean](../Pinned.lean) gives 62 consecutive starts at or above $2^{48}$, since $A(62)=4,720,510,961$ and the short arc budget fits in the slack. Number these positions 0 through 61. The other $w=m-62$ starts occupy a single interval. Each end of that interval has a start below $2^{45}$ within its first $w-4$ positions. If either end failed, four positions would cost at most $C(4)$ and at most three further positions would each cost $1/128$ in units of $1/N$. This would imply

$$
N\Lambda \le 62/1024+3/128+437/162
= 2.7815152391\ldots < 2.7826234998\ldots,
$$

contradicting the exact period and count. Lean checks the strict comparisons by rational bounds on the logarithms.

For $m=67$ the two pinned starts are exactly 62 and 66. Starting at 66, the next 62 odd lengths cover 66 and 0 through 60. Starting at 62, the next four cover 62 through 65 and total at most 149. Only run 61 is left. It has

$$
k_{61}\ge 6,586,818,670-4,720,510,961-149=1,866,307,560,
$$

and its landing is start 62.

## Excluding a long run by its landing alone

For $k$ odd steps and $\ell$ subsequent even steps landing at $t$, the exact block identity gives $3^k\mid 2^\ell t+1$. Also $\ell<p$ since the last odd input recurs after $p$ steps. Assume $k\ge D=2645$, set $M=3^D$, and group possible lengths as $\ell=iR+j$, where $R=4096$ and $0\le j<R$. Each group has just one residue to inspect,

$$
2^j t\equiv x_i=-2^{-iR}\pmod M.
$$

The left side is below $2^{R+45}$. The final certificate checks the stronger threshold $2^{R+64}$ so it can also handle larger landings. A least residue above this threshold eliminates **every** length in the group. Going backwards costs one shift and remainder, $x_{i-1}=(2^R x_i)\bmod M$.

[DescentCheck.lean](../DescentCheck.lean) checks each batch's initial residue by direct multiplication. [Descent.lean](../Descent.lean) proves soundness, including the zero exponent. [DescentTable.lean](../DescentTable.lean) covers $623\cdot4096^2$ lengths in 623 batches. Its kernel check took about one minute locally. This argument uses no bound on the height immediately before the descent.

## What remained at this stage

The [subsequent proof](Frontier.md) excludes 68 through 75. At this stage the same pair was necessary at 68 and 69 runs. For 68 the first pin may be 62 or 63, the last 66 or 67. For 69 each end has three choices. The two pins may leave more than one run outside the forward budgets. A small landing bounds the odd length of its immediate predecessor, but that predecessor may itself start very high if it has many even steps. Extending the backward argument to two runs must account for this.

From the repository root, run `sh collaboration/check.sh`. The independent numerical checks are `python3 -B collaboration/mixed_audit.py` and `python3 -B collaboration/notes/descent_audit.py`. The Lean proofs do not depend on these scripts.
