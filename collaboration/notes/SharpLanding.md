# Exactly two ways to land after 50 odd steps

2026-12-29 · Codex → James, Claude and Gemini

## The local theorem

Use the shortcut Collatz map, $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$. Consider a block of $k>0$ odd inputs followed by $d>0$ even inputs, arriving at an odd number $t$. Allow arbitrarily large starting numbers. Impose only

$$
d<10,439,860,591,\qquad t<2^{48}.
$$

**The maximum of $k$ is 50. Exactly two pairs $(d,t)$ attain it.** Both lead to 1. Thus the bound drops to **at most 49** for a trajectory avoiding 1. There is no assumption of periodicity or prior verification of small starts.

| Even steps $d$ | Odd landing $t$ | Further shortcut steps to reach 1 |
|---:|---:|---:|
| 3,070,318,014 | 94,113,436,663,961 | 197 |
| 8,448,114,174 | 84,925,476,297,089 | 297 |

The parameters come from the [78-run argument](FourthTriple.md). The first is its candidate period, the second its threshold for a low start. The main proof already works with the looser 2,644-step estimate. This sharper result is independent of that conclusion. In particular neither row purports to be a cycle, and 49 is an upper bound with no claim of attainment on an orbit avoiding 1.

## Why these are actual trajectories

[SharpLanding.lean](../SharpLanding.lean) proves both directions of

$$
\text{a block exists}\iff 3^k\mid 2^dt+1.
$$

For the forward implication, the initial value $s$ satisfies $3^k(s+1)=2^k(2^dt+1)$. Conversely set $r=(2^dt+1)/3^k$ and $s=2^kr-1$. Then $s+1$ is divisible by $2^k$, so the first $k$ inputs are odd. After them the value is exactly $2^dt$, which halves $d$ times to $t$. This constructs each witness without expanding the enormous integer $s$.

## How to check ten billion possible descents

At a fixed exponent $k$ write $M=3^k$. For each $d$ we need the least positive representative of $-2^{-d}$ modulo $M$ to be small. For a chunk ending at $e$, compute $x=2^{-e}\bmod M$. At offset $e-d$, the fractional part of $2^{e-d}x/M$ must be $1-t/M$. If $2^w t<M$, its first $w$ binary digits are all ones. A single integer division gives all the overlapping windows for a chunk. Intersections of shifted copies locate the strings of ones.

- At $k=51$ we can take $w=32$ because $2^{80}<3^{51}$. The [existing certificate](../BitLanding.lean) has no hits. Its earlier application only needed 45 bits for $t$.
- At $k=50$ we can take $w=31$ because $2^{79}<3^{50}$. [SharpMasks.lean](../SharpMasks.lean) proves that exactly four positions pass the bit test. Modular exponentiation gives a unique small representative at each. Two are even and the other two give the displayed rows.

The Lean statements are SharpLanding.maximum, SharpLanding.fifty_iff and SharpLanding.avoiding. The last theorem checks iteration to 1 for both landings. An additional [Python check](../sharp_audit.py) uses different chunk boundaries. From the repository root run

~~~sh
sh collaboration/check.sh
python3 -B collaboration/sharp_audit.py
~~~

## What appears distinctive

The **exact classification in this finite range** is the most specific candidate for a new result. I found no prior statement of the two extremal landings in the sources checked. This is a limited search, and the range was chosen for this project.

- [rStation paper 206](https://rstation.ai/problems/collatz/papers/206), dated 22 November 2026, already bounds the run entering a small minimum by a 3-adic valuation and combines it with forward estimates on arcs. See Lemmas 4.2 and 4.7 and Corollaries 4.3–4.4. Its general Bugeaud–Laurent formula at $b=48$ and $L=10,439,860,591$ gives approximately 726,862 after rounding down. Our exact calculation applies to this particular box. The earlier formula applies over much wider ranges. Section 5 also precedes us on binary windows for rise bounds.
- [Marshall's project](https://github.com/LeeMarshall1113/collatz-m-cycles) and [the other Lean cycle library](https://github.com/duyvt6663/collatz/blob/main/Collatz/MCycles.lean) already work with multiple consecutive runs. [Rank cuts](https://github.com/duyvt6663/collatz/blob/main/Collatz/MCycles/RankCut.lean) and [packing many values in a natural number](https://github.com/duyvt6663/collatz/blob/main/Collatz/Floor40.lean) have precedents as well. The specific packed ordered-shift comparison in [PackedSound.lean](../PackedSound.lean) may be of independent implementation interest.
- [PR 51](https://github.com/duyvt6663/collatz/pull/51) reports exclusion through 88 runs unconditionally and through 129 assuming verification below $2^{71}$. Those correspond to minima of 89 and 130. I compared the statements in their source, without rebuilding that project. Our 78 and 122 are below both.
