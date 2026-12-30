---
title: Eliahou's bound
description: How a computer check of small numbers turns the product formula into a lower bound on the length of every cycle.
section: Methods
order: 3
highlight: K
---

<p class="gentle">New to this? <a href="../learn/size/">Lesson 7</a> of the tutorial explains the main ideas of this page from the beginning.</p>

In 1993 Shalom Eliahou combined the two previous pages into a lower bound on the size of any nontrivial cycle. The only extra ingredient is a **verification bound** ${X}₀$: a number such that every starting value up to ${X}₀$ is known to reach 1.

## Why verification helps

If every ${n} ≤ {X}₀$ reaches 1, then no member of a nontrivial cycle can be ${X}₀$ or less. A member that small would reach 1, and from 1 the trajectory only goes round $1 → 2 → 1$, so it could never come back to itself. So every member of a nontrivial cycle is bigger than ${X}₀$.

The best verification today is Barina's (2025): every ${n} < 2^(71)$ reaches 1. That gives ${X}₀ = 2^(71) − 1$.

## From the product formula to a window

Each factor in the product formula is squeezed between 3 and $3 + 1/{X}₀$. Multiplying the ${K}$ factors and taking logarithms puts ${N}/{K}$ in a narrow window:

{{derivation: interval}}

$$log₂ 3 < {N}/{K} < log₂(3 + 1/{X}₀)$$

The window has width about $1/(3 {X}₀ ln 2)$, which is about $2·10^(−22)$ when ${X}₀ = 2^(71)$. By [the previous page](../fractions/), ${K}$ is at least the smallest denominator of a fraction in this window, and ${N}$ is at least the matching numerator. `cycles/all_cycles.py` computes both exactly.

## What it gives

| verification bound X₀ | source | least possible K | least possible N = K + L |
|---|---|---|---|
| 2⁴⁰ | Eliahou 1993 | 10,781,274 | 17,087,915 |
| 2⁶⁰ | for comparison | 397,573,379 | 630,138,897 |
| 695 · 2⁶⁰ | Hercher 2023 | 72,057,431,991 | 114,208,327,604 |
| 2⁷¹ − 1 | Barina 2025 | 72,057,431,991 | 114,208,327,604 |

The first row is Eliahou's own result. The code reproduces his numbers exactly, and also his description of the possible lengths: at ${X}₀ = 2^(40)$ every permitted length has the form $301994{a} + 17087915{b} + 85137581{c}$ with ${b} ≥ 1$ and ${a}{c} = 0$. The code checks this for every permitted length up to $4·10^(8)$. The numbers come from fractions next to $log₂ 3$: 301994/190537 and 17087915/10781274 are both convergents, just above it, and $85137581 = 5 × 17087915 − 301994$.

The last two rows are the same. The window at $2^(71)$ is narrower, but not narrow enough to shut out 114,208,327,604/72,057,431,991, so the bound does not move. To get past it, the window has to shrink by a factor of about 0.54. That is what [the case-tree prover](../prover/) does, by proving more about the members than just that they exceed ${X}₀$.

Eliahou's argument has also been checked in Lean, by the [solve-collatz](https://github.com/bohemian-miser/solve-collatz) project (`Collatz/Known/BarinaCycleBounds.lean`). With the verified range as a hypothesis, it proves the bound for $2^(68)$, and so for $2^(71)$: the same ${K} ≥ 72057431991$ and ${N} ≥ 114208327604$ as the table. This repository proves the same bound in Lean by another route, through a verified version of the case-tree prover: see [the cycle bound in Lean](../lean-cycles/). It also proves Eliahou's own row from his own hypothesis, every ${n} < 2^(40)$: ${K} ≥ 10,781,274$, length at least 17,087,915, and his form of the lengths ([from the authors' own hypotheses](../lean-cycles/#from-the-authors-own-hypotheses)).

## The staircase

As ${X}₀$ grows, the bound stays flat and then jumps, each time ${ε}$ passes the distance from $log₂ 3$ to the next upper approximation:

{{diagram: staircase}}

A long flat stretch means that some upper approximation of $log₂ 3$ is unusually good. The stretch from $2^(67.56)$ to $2^(71.88)$ is the fraction 114,208,327,604/72,057,431,991. With Eliahou's method alone, the next step, to ${K} ≥ 137,528,045,312$, needs ${X}₀ ≥ 3781 · 2^(60) ≈ 2^(71.88)$, as Hercher noted in his Remark 28. The prover gets the same step at $2^(71)$.

## A sharper form of the window

The derivation used only that every odd member exceeds ${X}₀$. The same argument works with the average of $1/{n}ᵢ$ in place of $1/{X}₀$. Taking logarithms of the product formula exactly gives

$$Λ = {N} ln 2 − {K} ln 3 = ∑ ln(1 + 1/(3{n}ᵢ)) < (1/3) ∑ 1/{n}ᵢ$$

so that

$${N}/{K} − log₂ 3 < (∑ 1/{n}ᵢ)/(3 {K} ln 2)$$

This is Theorem 16 of Hercher (2023). The quantity ${Λ}$ is a **linear form in logarithms**. It is the measure of how close $2^({N})$ is to $3^({K})$, and it reappears on the [next page](../m-cycles/). Any upper bound on $∑ 1/{n}ᵢ$ that is better than ${K}/{X}₀$ narrows the window. Hercher proved $∑ 1/{n}ᵢ ≤ (3/4) {K}/{X}₀$ by hand (his Theorem 27). At ${X}₀ = 2^(71) − 1$ the code re-proves it by an automated case search with 6 nodes. Pushing the constant 3/4 down to 0.54174 is the job of [the prover](../prover/).
