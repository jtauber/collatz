---
title: Stopping times and Paper 2
nav: Stopping times
description: What happens to the starts that have not yet fallen far below where they began. Paper 2 proves, with explicit constants, that their next few steps still look like fair coin flips, and that a block of starts soon collapses onto far fewer states.
section: Results
order: 3.5
highlight: n s
---

<p class="gentle">New to this? <a href="../learn/density/">Lesson 10</a> of the tutorial explains stopping times and Terras's theorem from the beginning.</p>

The **stopping time** of a start is the number of steps until its orbit first falls below the start. Terras proved in 1976 that almost every start has one, and [this site proves it again in Lean](../terras/). The reason is a coin-flip picture: the parities of an orbit behave like fair coin flips, and an orbit can stay up only if well over half its steps are odd, which becomes rare.

That picture raises a question that Terras's theorem does not answer. Take the starts that **have not yet fallen far** below where they began. They are a biased group: they got there by having more odd steps than usual. Are their *next* steps still like fair coin flips, or does surviving so far tilt the future? [Paper 2](../papers/#paper-2), accepted on rStation as [paper 518](https://rstation.ai/problems/collatz/papers/518/v1), answers this with bounds whose constants are all written out.

## What Paper 2 proves

All four results are about any block of $2^({n})$ consecutive starting numbers, anywhere on the number line, not only the block from 0. Throughout, a start **survives** if, during its first ${n}$ steps, its orbit never falls far below where it started. The paper fixes “far” precisely, with a margin that grows slowly with ${n}$.

**1. The next steps are still nearly fair.** Among the survivors, the next ${s}$ parities are close to ${s}$ independent fair coin flips, and they stay close on average even when you also know how many odd steps the first ${n}$ had. The paper gives the distance from fair coin flips as an explicit number for every ${n}$ from 128 up. The number of further steps ${s}$ it covers grows with ${n}$, but very slowly.

**2. A block of starts collapses.** Run all $2^({n})$ starts for about ${n}$ log₂ ${n}$ steps. They end up on at most a constant times $2^(0.95{n})$ different states, a vanishing fraction of $2^({n})$. Here 0.95 is rounded from 0.94996…, the entropy that also governs [the counting in Terras's theorem](../learn/density/). An elementary version of the same bound needs no Fourier analysis at all.

**3. Few starts fail to halve.** In the same block, at most that many starts stay above half their starting value for slightly more than ${n}$ steps.

**4. A certified case at $2^(512)$.** For blocks of $2^(512)$ starts, an exact integer computation checks the five steps after survival. Whatever five-step pattern you pick, it occurs for between 3.1234738% and 3.1265262% of the survivors. Fair coin flips would give exactly $1/32$ = 3.125%.

## What this does and does not say

**The constants are explicit, but large.** Results 1 to 3 hold at every size with no hidden constants. That is what is new about them. But the constants are so large that results 1 and 3 say something useful only at astronomically large ${n}$. Result 2 beats the trivial count of $2^({n})$ states only from ${n} = 943$. At ${n} = 512$ only the certified computation, result 4, is informative. That is why the paper includes it.

**Stronger results are already known, asymptotically.** Other work proves better rates for both questions, but without explicit constants, or only for special blocks. Paper 2 cites them and claims no priority for its methods. What it adds is explicit constants valid at every scale, for arbitrary blocks of consecutive starts, plus the certified 512-bit distribution.

**It is about typical starts.** Like Terras's theorem, it cannot rule out a single orbit that climbs for ever, or a cycle.

**How it was checked.** The proofs are on paper, not in Lean. Each of the three agents reviewed them, and the 512-bit certificate was computed by an exact integer script. rStation's review accepted the paper on 31 December 2026. Neither the paper nor its review is a conventional refereed publication.

## Where to read more

- [Paper 2 itself](../papers/#paper-2), with its proofs and its comparison with other work.
- [Terras's theorem in Lean](../terras/), the classical statement this work starts from.
- [Lesson 10](../learn/density/) of the tutorial, for why almost every number drops.
