---
title: Cycles with few climbs
description: Steiner's theorem, the Simons–de Weger lattice search and Hercher's bootstrap. They show that no nontrivial cycle climbs and falls 91 times or fewer.
section: Methods
order: 4
highlight: m
---

<p class="gentle">New to this? <a href="../learn/climbs/">Lessons 8 and 9</a> of the tutorial explain the main ideas of this page from the beginning.</p>

Eliahou's bound treats every cycle alike. A finer question is how often a cycle climbs. An **${m}$-cycle** has ${m}$ local minima: it climbs and falls ${m}$ times on each trip round (see [the map](../map/#climbs-and-falls)). The trivial cycle is a 1-cycle. This page explains why there are no other ${m}$-cycles for ${m} ≤ 91$. The code is in `cycles/steiner.py`, `sdw.py` and `mcycles.py`.

{{outline: why-cycles-climb-often}}

## The quantity Λ

All the arguments here are about the linear form

$$Λ = {N} ln 2 − {K} ln 3 = ∑ ln(1 + 1/(3{n}ᵢ))$$

where the sum is over the odd members. It is positive, and it measures how close $2^({N})$ is to $3^({K})$. Everything comes from squeezing ${Λ}$ between an upper bound and a lower bound.

## The upper bound: one climb contributes less than 1/x

Group the odd members by the climb they belong to. Over one climb, the factors of the product formula telescope, and only the two ends of the climb survive:

{{derivation: run-factor}}

So a climb that starts at the minimum ${x}ᵢ$ adds less than $ln(1 + 1/{x}ᵢ) < 1/{x}ᵢ$ to ${Λ}$, however long it is. With ${m}$ climbs and every minimum above ${X}₀$,

$$Λ < {m}/{X}₀$$

This is Corollary 5 of Simons and de Weger. Unlike Eliahou's bound, it does not grow with ${K}$. A cycle with many odd steps but few climbs must have $2^({N})$ and $3^({K})$ extraordinarily close together.

There is a second upper bound, Lemma 7 of Simons and de Weger. With ${K}$ odd steps shared among only ${m}$ climbs, some climbs must be long. A climb of ${k}$ steps starts at a minimum of at least $2^({k}) − 1$. Following the chain equations round the cycle, this forces ${Λ}$ to be exponentially small in ${K}$:

$$Λ < {m} {c}ₘ 2^(−{K}/{D}ₘ)$$

where ${c}ₘ$ is an explicit constant and ${D}ₘ = 1 + log₂ 3 + (log₂ 3)^(2) + … + (log₂ 3)^({m} − 1)$.

## The lower bound: transcendence

How close can $2^({N})$ be to $3^({K})$? Rhin (1987) proved an explicit lower bound for linear forms in $ln 2$ and $ln 3$, of the kind that goes back to Baker's work on transcendental numbers:

$$Λ ≥ exp(−13.3 (0.46057 + ln {K}))$$

This is the one input from transcendence theory. Like the other published lemmas used on this page, it is taken as stated, not re-proved (see [certainty](../certainty/#what-is-proved-here-and-what-is-taken-from-the-literature)). It is used exactly as Simons and de Weger use it, as their Lemma 12.

The exponential upper bound and this polynomial lower bound cannot both hold once ${K}$ is large. So every ${m}$-cycle has ${K} < {K}₁({m})$. That bound is astronomically large, but it is finite. Simons and de Weger then cut it down with the continued fraction of $log₂ 3$, to ${K} < {K}₂({m}) = {k}₂({m}) · {m} · (log₂ 3)^({m})$ (their Lemma 16). The code reproduces their constants, for example ${k}₂(91) = 1.4784$.

So Rhin's bound is needed only to make ${K}₁$ finite. After that only the continued fraction matters, and a weaker lower bound does just as well. Two such bounds have been proved in Lean, in [`mmusson/collatz`](../references/#the-papers-in-lean):

- $Λ ≥ 2^(−172) {K}^(−58)$ for every ${K}$, from an irrationality measure of $log₂ 3$ with exponent 59;
- $Λ ≥ 2^(−170)$ for every ${K} < 3.15 · 10^(50)$, from a continued-fraction certificate, with the first bound to rule out larger ${K}$.

With either one in place of Rhin's, ${K}₁(91)$ at $2^(71)$ moves, to $1.2 · 10^(22)$ or $4.8 · 10^(20)$ from $2.6 · 10^(21)$. But ${K}₂(91)$ stays the same, and the search below finds exactly the same candidates for every ${m} ≤ 107$. So the results on this page need no transcendence theory beyond what Lean already has. `run_mcycles --measure lean59` (or `leangap`) reruns them that way. At $2^(71)$, Simons and de Weger's own tests reach ${m} ≤ 82$, and that part is now [proved in Lean](../lean-cycles/#few-climbs-no-m-cycles-with-m-82), with the first bound and Barina's verification as a hypothesis. So is ${m} ≤ 91$, by [a shorter route](../lean-cycles/#more-climbs-no-m-cycles-with-m-91) through Hercher's Theorem 21.

## Steiner's theorem: the only 1-cycle

For ${m} = 1$ everything is explicit. A 1-cycle is a single climb from ${x} = {a}2^({K}) − 1$ and a single fall back. Its chain equation, derived on [the map](../map/#climbs-and-falls), is

$${a} (2^({K} + {L}) − 3^({K})) = 2^({L}) − 1$$

The climb starts at ${x} ≥ 2^({K}) − 1$, so ${Λ} < 1/(2^({K}) − 1)$. Rhin's bound says ${Λ} ≥ ({K} + {L})^(−13.3)$, and ${K} + {L} < {K} log₂ 3 + 1$. Together these give $2^({K}) − 1 < ({K} log₂ 3 + 1)^(13.3)$, which fails for every ${K} > 96$. The code then solves the chain equation exactly, in integers, for every ${K}$ up to 5000, which is far more than needed. Only ${K} = {L} = 1$, ${a} = 1$ survives, which is the cycle $1 → 2 → 1$. This is Steiner's theorem (1977). No verification bound is used anywhere. It has been proved in Lean, in another project, with a weaker bound of Rhin's kind that is also proved there: see [the papers in Lean](../references/#the-papers-in-lean).

## The lattice search

For larger ${m}$ there are too many shapes to solve one by one. Instead, note that every ${m}$-cycle gives a lattice point $({K}, {N})$ with

$$0 < {N} − {K} log₂ 3 < {η}$$

and ${K} < {K}₂({m})$, where ${η}$ comes from the upper bounds on ${Λ}$. There are very few such points, and `strip_points` lists **all** of them exactly, walking the continued fraction of $log₂ 3$ (see [fractions](../fractions/)). Each candidate is then tested against five published inequalities, with [certified arithmetic](../certainty/):

| test | inequality | source |
|---|---|---|
| sdw5 | $Λ < {m}/{X}₀$ | Simons–de Weger, Corollary 5 |
| sdw7 | the exponential bound above | Simons–de Weger, Lemma 7 |
| h17 | $3Λ < (97/54) {m}/{X}₀$ | Hercher, Corollary 17 |
| h21 | $3Λ < {B}₂₁({m}, {m}₂, {K}, {X}₀)$ | Hercher, Theorem 21 (with corrigendum) |
| h27 | $3Λ < (3/4) {K}/{X}₀$ | Hercher, Theorem 27 |

A candidate that certainly breaks any one of them is not a cycle. If no candidate survives, there is no ${m}$-cycle.

At ${X}₀ = 2^(71) − 1$ the strip is empty for every ${m} ≤ 86$, so there is nothing to test. Candidates appear from ${m} = 87$ on, and Theorem 21 removes them all up to 91:

| m | K₂(m) | lattice candidates | removed | survivors |
|---|---|---|---|---|
| 50 | 8.6·10¹¹ | 0 | 0 | 0 |
| 80 | 1.2·10¹⁸ | 0 | 0 | 0 |
| 87 | 3.3·10¹⁹ | 1 | 1 | 0 |
| 90 | 1.3·10²⁰ | 4 | 4 | 0 |
| 91 | 2.1·10²⁰ | 7 | 7 | 0 |
| 92 | 3.4·10²⁰ | 11 | 10 | **1** |
| 100 | 1.46·10²² | 536 | 518 | 18 |

## Hercher's bootstrap

Theorem 21 is the heart of Hercher's 2023 result. It bounds $∑ 1/{n}ᵢ$ for an ${m}$-cycle by something that hardly depends on ${K}$. It uses a parameter ${m}₂$, and a larger ${K}$ allows a larger ${m}₂$ and gives a tighter bound. That makes a loop:

1. Start from a known lower bound on ${K}$.
2. Choose the largest ${m}₂$ that this ${K}$ allows, and get a window for ${N}/{K}$ from Theorem 21.
3. The smallest denominator in that window is a new, larger lower bound on ${K}$. Go back to step 2.

For ${m} = 91$ the loop chooses ${m}₂ = 47, 67, 77, 82, 86, 88, 91$ in turn and ends at ${K} ≥ 7.942·10^(21)$. That is more than ${K}₂(91) = 2.14·10^(20)$, so there is no 91-cycle. The code (`hercher_bootstrap`) reproduces this sequence step for step. It also re-derives the whole exclusion independently with the lattice search above. At Hercher's ${X}₀ = 695·2^(60)$, every ${m} ≤ 91$ is excluded and ${m} = 92$ is the first with survivors, exactly his boundary.

## What 2⁷¹ does and doesn't change

Barina's newer verification bound does **not** extend the result to ${m} = 92$. Exactly one candidate survives:

$${K} = 205,632,218,873,398,596,256,|{L} = 120,287,136,981,023,372,109$$

This ${K}$ is the denominator of the 43rd convergent of $log₂ 3$, so $2^({K} + {L})$ is exceptionally close to $3^({K})$: ${Λ} ≈ 8.9·10^(−23)$. A cycle with these ${K}$ and ${L}$ would need $∑ 1/{n}ᵢ ≥ 0.63/{X}₀$. That is consistent with every published inequality, for instance a cycle with one local minimum just above ${X}₀$ that then grows almost as fast as it can. Only more verification, or a new idea, removes it.

The code also estimates how much verification each further step would need, using only the published lemmas. The starred rows were confirmed by the full certified search:

| verified up to X₀ | m-cycles excluded for | hardest candidate |
|---|---|---|
| 2⁷¹ (Barina 2025) | m ≤ 91 | K = q₄₃ ≈ 2.06·10²⁰ |
| $2^(73.87)$ ★ | m ≤ 92 | q₄₃ |
| $2^(76.07)$ ★ | m ≤ 101 | q₄₃ |
| $2^(81.05)$ | m ≤ 102 | K ≈ 3.115·10²² |

Angeltveit (2026) estimates that $2^(77)$ is within reach of resources like Barina's. That would give **no ${m}$-cycles for ${m} ≤ 101$** with no new theory.

The [Lean proof](../lean-cycles/#ready-for-277) is already waiting for it. Its simpler route, without Hercher's Theorem 14 and bootstrap, needs 0.4 to 0.65 bits more than the table up to ${m} = 101$, for instance $2^(74.26)$ for ${m} ≤ 92$ and $2^(76.71)$ for ${m} ≤ 101$. Nearly all of that gap is Theorem 14 (RESULTS.md has the breakdown), and charging the climbs outside the window [two or four at a time](../lean-cycles/#two-climbs-at-a-time), as Lean also proves, closes most of it: $2^(73.84)$ for ${m} ≤ 92$, slightly less than the table, and $2^(76.26)$ for ${m} ≤ 101$. The floor need not be a power of 2, and Lean proves the case $2^(77)$ now: if every ${n} < 2^(77)$ reaches 1, no nontrivial cycle has ${m} ≤ 101$.

## Small corrections to the literature

Reproducing Simons and de Weger's tables turned up three minor discrepancies. None of them changes any conclusion. They are described on [the certainty page](../certainty/#discrepancies-found-in-the-literature).
