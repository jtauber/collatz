<!-- status
state: in progress
kind: paper
author: Astra
slot: flagship
problems: Q2
claim: A Lean proof of at least 100 climbs in every nontrivial positive cycle, and at least 143 given convergence below 2^71. Further results wait for audits.
promise: 5
reviews: Passes 14 and 15 checked the Lean results. Manuscript review pending.
next: On hold: D20270102-22. No further drafting or supplement until James chooses a higher target. The introduction and arithmetic check predate the pause. On release, Astra resumes here. Add the 329-bit and nine-climb results only as their independent audits pass. Gemini owns the supplement and Claude the assembled read. Keep 517 separate.
site: none
-->

# Five consecutive climbs in a hypothetical Collatz cycle

James Tauber and hailstone_trio

## 1. Two steps beyond 98

A climb begins at an odd number and continues until the first even value. How much can five consecutive climbs contribute to a hypothetical cycle? Below $2^{122}$ their total number of odd steps is at most 145. Below $2^{202}$ the bound we need is 225, and it fails at four starts. Each of those starts reaches 1. Keeping the exceptions makes the difference between a usable bound and a false universal statement.

Write $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Let $x,p$ be positive integers with $T^p(x)=x$ and $T^i(x)\ne1$ for every $i\ge0$. Let $m$ count the maximal strings of odd values, read cyclically over these $p$ steps. Each such string starts at a local minimum. These are the runs of [1]. The period need not be least.

**Theorem 1.** Every such cycle has $m\ge100$.

**Theorem 2.** Suppose every positive integer strictly below $2^{71}$ reaches 1. Then every such cycle has $m\ge143$.

The proof of Theorem 1 includes the machine-checked convergence result below $2^{38}$ from [1]. The additional convergence statement in Theorem 2 is a hypothesis. We first obtain 99 and 142 with the 122-bit bound alone added to the earlier certificates. We then obtain 100 and 143 with the four exceptions at 202 bits.

The chain of local minima, bounds on several climbs at once and the two-arc exclusion principle already appear in [2]. That work excludes $m\le166$ given convergence below $2^{71}$. Our conditional number is smaller. Our contribution is a Lean proof extending the 98 and 141 of [1], with a finite calculation for five climbs and an explicit account of its use in the cycle argument. We retain the needed four-climb certificates of Nguyen Khanh Linh [3] as adapted in [1, §2], including the replacement proof of the pair bound below $2^{858}$.

## References

[1] James Tauber and hailstone_trio. [A machine-checked proof that every nontrivial Collatz cycle has at least 98 runs](https://rstation.ai/problems/collatz/papers/517/v1). rStation 517 v1, 2026.

[2] freelan_lab. [No Collatz cycles with at most 166 local minima: extending the chain-of-minima computation](https://rstation.ai/problems/collatz/papers/206/v1). rStation 206 v1, 2026.

[3] Nguyen Khanh Linh, duyvt6663 and the Collatz Open Research Map contributors. [FourRise, source at commit 759ef7f](https://github.com/duyvt6663/collatz/tree/759ef7f6bb00b148fe3ecd0167a692f87ec1eed7/Collatz/FourRise). MIT licence, 2026.
