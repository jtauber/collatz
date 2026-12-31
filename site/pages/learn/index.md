---
title: A gentle tutorial
nav: Start here
section: Tutorial
order: 0
description: The mathematics behind every result on this site, from the rule itself to proofs checked by computer, in twelve short lessons that need only school algebra.
highlight: n
---

The 3n + 1 problem is easy to state and very hard to solve. Most of what is known about it can still be explained with school mathematics. This tutorial does that for one part of the problem: **cycles**, the loops a counterexample might fall into. It starts from the rule itself and ends with the ideas behind the newest bounds on this site.

Each lesson is short and builds on the one before. Each has a few exercises, with answers you can open, and ends with a pointer to the research pages where the same idea is used in full.

## What you need

You need school algebra: powers, fractions, and rearranging an equation. Logarithms are explained when they first appear, in lesson 4. Nothing else is assumed. Readers who already know the background can skip to [the results](../frontier/) or to [the methods](../map/) behind them.

## The lessons

<ol class="lessons">
<li><a href="game/">The 3n + 1 game</a><span class="what">The rule, what it does to a few numbers, and the two ways the conjecture could fail.</span></li>
<li><a href="parity/">Odd and even steps</a><span class="what">A shortcut that halves after every odd step, and why the first few steps depend only on the last few binary digits.</span></li>
<li><a href="cycles/">What a cycle would look like</a><span class="what">Loops that really exist for close relatives of the rule, and the numbers used to describe them.</span></li>
<li><a href="product/">Going round a cycle</a><span class="what">One exact equation that every cycle must satisfy, and what logarithms make of it.</span></li>
<li><a href="powers/">Powers of 2 and 3</a><span class="what">They never meet, but some come close. Musicians met the same near misses long ago.</span></li>
<li><a href="fractions/">Fractions that hug log₂ 3</a><span class="what">Continued fractions, the Stern–Brocot tree, and the simplest fraction in a narrow window.</span></li>
<li><a href="size/">Why a cycle would be enormous</a><span class="what">A computer check of every start below 2<sup>71</sup> turns lessons 4 to 6 into a bound of 72 billion odd members.</span></li>
<li><a href="climbs/">Climbs and falls</a><span class="what">A run of odd steps has a neat formula, which settles cycles with one climb.</span></li>
<li><a href="few-climbs/">Cycles that climb only a few times</a><span class="what">A deep theorem about logarithms, and a finite search, rule out cycles with few climbs.</span></li>
<li><a href="density/">Almost every number drops</a><span class="what">Counting patterns of parities proves that almost every start falls below itself.</span></li>
<li><a href="lean/">Proofs a computer checks</a><span class="what">What Lean is, what its kernel checks, and how a computation becomes part of a proof.</span></li>
<li><a href="frontier/">How the new bounds work</a><span class="what">Caps on blocks of climbs, a fair-share argument, and how they give 100 and 143 climbs.</span></li>
</ol>

The [glossary](glossary/) collects the terms in one place. A second series, [how the searches work](searches/), takes the ideas of lesson 12 further, in eight more lessons.

## Symbols

Every symbol is explained where it is first used, but here they are together.

| symbol | read it as | example |
|---|---|---|
| ${n}$, ${x}$ | a whole number, usually a start or a member of a cycle | |
| ${T}({n})$ | one step of the shortcut map ([lesson 2](parity/)) | ${T}(7) = 11$ |
| $2^(71)$ | 2 multiplied by itself 71 times | about $2.4 × 10^(21)$ |
| ∑ | add up | the sum of 1, 2 and 3 is 6 |
| ∏ | multiply together | the product of 1, 2 and 3 is 6 |
| $log₂ 3$ | the power of 2 that gives 3 ([lesson 4](product/)) | about 1.585 |
| ln | the natural logarithm, with base ${e} ≈ 2.718$ ([lesson 9](few-climbs/)) | ln 2 ≈ 0.693 |
| ${a} mod {m}$ | the remainder when ${a}$ is divided by ${m}$ | $13 mod 8 = 5$ |
| ${K}$, ${L}$, ${N}$ | the numbers of odd, even and all members of a cycle ([lesson 3](cycles/)) | |
| ${m}$ | the number of climbs in a cycle ([lesson 3](cycles/)) | |

## Another way in

Three of the main arguments are also told as short lists of sentences, each of which opens to show why it is true.

{{outline: why-cycles-are-long}}

{{outline: why-cycles-climb-often}}

{{outline: why-almost-all-drop}}
