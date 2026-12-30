---
title: Climbs and falls
section: Tutorial
lesson: true
order: 8
description: A run of odd steps has a neat formula. It settles cycles with one climb, and shows that each climb, however long, nudges the product formula by less than one over its starting point.
highlight: k x a
---

## A climb in closed form

Add 1 to the result of an odd step:

$$(3{n} + 1)/2 + 1 = (3{n} + 3)/2 = (3/2)({n} + 1)$$

So **an odd step multiplies ${n} + 1$ by exactly 3/2.**

{{derivation: climb}}

Now follow a climb of ${k}$ odd steps from ${x}$. Each step multiplies ${x} + 1$ by 3/2, so at the end ${x} + 1$ has been multiplied by $(3/2)^({k}) = 3^({k})/2^({k})$. Every number on the way is whole, so $2^({k})$ must divide ${x} + 1$. Write ${x} + 1 = {a} 2^({k})$. Then the climb ends at

$${x} = {a} 2^({k}) − 1 → {y} = {a} 3^({k}) − 1$$

The number ${a}$ is odd, because otherwise ${y}$ would be odd too and the climb would go on.

For example, $7 = 1 · 2^(3) − 1$, so 7 climbs three times and ends at $1 · 3^(3) − 1 = 26$: indeed $7 → 11 → 17 → 26$. And $23 = 3 · 2^(3) − 1$ climbs three times to $3 · 27 − 1 = 80$.

In binary, ${x} + 1$ divisible by $2^({k})$ means that ${x}$ ends in ${k}$ ones. So **a long climb needs a start with many ones at the end of its binary digits**, and a climb of ${k}$ steps can only start at $2^({k}) − 1$ or above. That fact is behind almost every bound in this project.

## Cycles with one climb

A **1-cycle** climbs once and falls once. It climbs ${K}$ times from ${x} = {a} 2^({K}) − 1$ to ${a} 3^({K}) − 1$, then halves ${L}$ times back to ${x}$:

{{derivation: one-cycle}}

$${a} (2^({K} + {L}) − 3^({K})) = 2^({L}) − 1$$

The right-hand side is less than $2^({L})$, while ${a}$ is at least 1. So $2^({N}) − 3^({K})$, with ${N} = {K} + {L}$, has to be less than $2^({L})$. That makes $2^({N})$ very close to $3^({K})$ when ${K}$ is large, closer than [lesson 9](../few-climbs/) shows to be possible once ${K}$ passes about 96. Checking every smaller ${K}$ by hand, or by computer, leaves only ${K} = {L} = 1$ and ${a} = 1$: the cycle $1 → 2 → 1$. This is **Steiner's theorem** (1977): there is no nontrivial 1-cycle.

## Each climb nudges the product by very little

Go back to the product formula, $2^({N}) = 3^({K}) ∏ (1 + 1/(3{n}ᵢ))$. Group the factors by climb. Over one climb, they telescope, and only the two ends of the climb survive:

{{derivation: run-factor}}

So the factors of a whole climb from ${x}$ multiply to less than $1 + 1/{x}$, **however long the climb is**. A cycle with ${m}$ climbs, each starting above ${X}₀$, therefore has

$$1 < 2^({N})/3^({K}) < (1 + 1/{X}₀)^({m})$$

When ${m}$ is small, that squeeze is far tighter than the one in lesson 7, which grew with ${K}$. A cycle with few climbs needs $2^({N})$ and $3^({K})$ extraordinarily close. The next lesson shows that they cannot be.

<details class="try"><summary>Try it: a long climb</summary><p class="q">Where does a climb from 63 end, and after how many odd steps?</p><p><span class="label">Answer</span>$63 = 2^(6) − 1$, so it climbs six times and ends at $3^(6) − 1 = 728$: $63 → 95 → 143 → 215 → 323 → 485 → 728$.</p></details>

<details class="try"><summary>Try it: the other map</summary><p class="q">For the $3{n} − 1$ map, show that an odd step multiplies ${n} − 1$ by exactly 3/2. Where does a climb of four steps from 17 end?</p><p><span class="label">Answer</span>$(3{n} − 1)/2 − 1 = (3{n} − 3)/2 = (3/2)({n} − 1)$. From 17, $16 × (3/2)^(4) = 81$, so the climb ends at 82, as in the cycle of lesson 3.</p></details>

<details class="try"><summary>Try it: the trivial cycle</summary><p class="q">Check that ${K} = {L} = 1$, ${a} = 1$ satisfies the equation of a 1-cycle. Which start does it give?</p><p><span class="label">Answer</span>$1 × (2^(2) − 3^(1)) = 1 = 2^(1) − 1$. The start is ${x} = 1 · 2^(1) − 1 = 1$, the cycle $1 → 2 → 1$.</p></details>

<div class="deeper"><span class="label">Going deeper</span><p><a href="../../map/#climbs-and-falls">The map and its cycles</a> writes a cycle as a list of climbs and falls, and <a href="../../m-cycles/#steiners-theorem-the-only-1-cycle">Steiner's theorem</a> is proved in full on the page about few climbs.</p></div>
