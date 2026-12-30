---
title: The map and its cycles
description: The shortcut map, what a cycle is made of, and the one exact equation that every cycle has to satisfy.
section: Methods
order: 1
highlight: n
---

<p class="gentle">New to this? <a href="../learn/parity/">Lessons 2 to 4</a> of the tutorial explain the main ideas of this page from the beginning.</p>

## The shortcut map

When ${n}$ is odd, $3{n} + 1$ is even, so the next step always halves it. Doing both at once gives the **shortcut map** ${T}$, which sends an even ${n}$ to ${n}/2$ and an odd ${n}$ to $(3{n} + 1)/2$.

Everything here uses ${T}$, as most of the literature does. A trajectory of ${T}$ visits the same numbers as the original map, minus some of the even ones, so the two maps have the same cycles. A cycle of length ${N}$ under ${T}$ with ${K}$ odd members has $2{K} + {L}$ members under $3{n} + 1$, where ${L} = {N} − {K}$ counts the even ones.

The record of which steps were odd is the trajectory's **parity vector**. For example, 7 goes $7 → 11 → 17 → 26 → 13 → 20 → 10 → 5$, with parity vector 1110100.

## Cycles

A cycle has ${K}$ odd members, which are followed by a step that multiplies by about 3/2, and ${L}$ even members, which are followed by a step that halves. The only cycle known among positive integers is $1 → 2 → 1$, with ${K} = {L} = 1$. We call any other a **nontrivial cycle**. The question is whether one exists, and if one does, how long it must be.

## The product formula

Going once round a cycle brings every member back to itself. So if we multiply the ratio ${T}({n})/{n}$ over all the members, the answer is exactly 1. Writing this out gives an identity that everything else on this site builds on.

{{derivation: product}}

$$2^({K} + {L}) = 3^({K}) ∏ (1 + 1/(3{n}ᵢ))$$

The product runs over the ${K}$ odd members ${n}ᵢ$. Every factor is a little more than 1, and the bigger the members, the closer it is to 1. So $2^({N})$ is a little more than $3^({K})$, and the ratio ${N}/{K}$ is a little more than $log₂ 3 = 1.5849625…$. Pages 2 and 3 turn that observation into a lower bound on ${K}$.

The formula also explains why no cycle can be made only of halvings or only of odd steps. With no odd members the product is empty, and $2^({L}) = 1$ forces ${L} = 0$. With no even members, $2^({K}) > 3^({K})$ is impossible.

## Climbs and falls

Read along a cycle, the members rise through a run of odd steps and then fall through a run of halvings. Each rise starts at a **local minimum** and ends at a **local maximum**. Here is a real cycle, of the map $3{n} − 1$ (see [other maps](../variants/)), which climbs and falls twice.

{{diagram: runs}}

A climb has a simple closed form. An odd step multiplies ${n} + 1$ by exactly 3/2:

{{derivation: climb}}

So a climb of ${k}$ odd steps can start at ${x}$ only if $2^({k})$ divides ${x} + 1$. Write ${x} = {a} 2^({k}) − 1$; then the climb ends at ${y} = {a} 3^({k}) − 1$. The number ${a}$ must be odd, or the climb would go on for another step. This is Lemma 8 of Hercher (2023). In the code (`cycles/chain.py`) a cycle is described by its runs $({k}ᵢ, {l}ᵢ)$: ${k}ᵢ$ odd steps up from the minimum ${x}ᵢ$, then ${l}ᵢ$ halvings down to ${x}ᵢ₊₁$.

A cycle with ${m}$ climbs is an **${m}$-cycle**, in the language of Simons and de Weger. Chaining the runs gives one linear equation per run. Going once round shows that a given pattern of runs has **at most one** candidate cycle, and it is a real cycle exactly when every ${a}ᵢ$ comes out a positive odd integer. For ${m} = 1$ the equation is short enough to derive here:

{{derivation: one-cycle}}

$${a} (2^({K} + {L}) − 3^({K})) = 2^({L}) − 1$$

The right-hand side is less than $2^({L})$. So $2^({K} + {L})$ and $3^({K})$ must be very close for ${a}$ to be a whole number. [Cycles with few climbs](../m-cycles/) shows how close, and why that rules out every 1-cycle but 1 → 2 → 1.

## A cycle is fixed by its parity vector

More generally, Böhm and Sontacchi (1978) observed that a cycle's members are determined by its parity vector. If the parity vector has ${K}$ ones and length ${N}$, the starting member is a sum of terms $3^({i}) 2^({j})$ divided by $2^({N}) − 3^({K})$. A cycle exists exactly when that quotient is a whole number whose trajectory really has that parity vector. The test suite (`tests/test_reproduction.py`) uses this as an independent check. For each of the four maps on [other maps](../variants/) it solves for the starting point of every parity vector of length at most 14, keeps those that are whole numbers with the right parity vector, and checks that the census finds exactly those cycles.
