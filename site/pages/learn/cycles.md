---
title: What a cycle would look like
section: Tutorial
lesson: true
order: 3
description: Loops that really exist for close relatives of the rule, what a loop is made of, and the numbers K, L, N and m used everywhere on this site.
highlight: K L N m
---

## Cycles

A **cycle** is a start whose trajectory comes back to it. Under the shortcut map, $1 → 2 → 1$ is a cycle. Any other cycle is called a **nontrivial cycle**. The question this tutorial is about is whether one exists among the positive whole numbers.

## Close relatives have them

It helps to know that nothing about the *shape* of the rule rules cycles out. Change the rule slightly and cycles appear.

Take the map that halves even numbers and sends an odd ${n}$ to $(3{n} − 1)/2$ instead. Then

$$5 → 7 → 10 → 5$$

is a cycle, and so is

<p class="chain">17 → 25 → 37 → 55 → 82 → 41 → 61 → 91 → 136 → 68 → 34 → 17</p>

Or send an odd ${n}$ to $(5{n} + 1)/2$. Then $13 → 33 → 83 → 208 → 104 → 52 → 26 → 13$ is a cycle, and so is $17 → 43 → 108 → 54 → 27 → 68 → 34 → 17$.

<div class="aside"><p>The $3{n} − 1$ map is the $3{n} + 1$ map in disguise, run on negative numbers. Under the shortcut map ${T}$ of lesson 2, $−5 → −7 → −10 → −5$. So the 3n + 1 problem does have other cycles, just not among the positive numbers, as far as anyone knows.</p></div>

So if $3{n} + 1$ has no nontrivial cycle, the reason must be subtle, because $3{n} − 1$ uses the same numbers 3 and 2 and does have cycles. [Lesson 5](../powers/) shows the property of 3 and 2 that every known bound rests on.

## Counting a cycle

Three numbers describe the size of a cycle:

- ${K}$, the number of **odd** members;
- ${L}$, the number of **even** members;
- ${N} = {K} + {L}$, the number of members in all, which is also the number of steps round the cycle.

For $5 → 7 → 10 → 5$, ${K} = 2$, ${L} = 1$ and ${N} = 3$. For $1 → 2 → 1$, ${K} = {L} = 1$ and ${N} = 2$.

## Climbs and falls

Read round a cycle, the members rise through a run of odd steps, then fall through a run of halvings, then rise again. A run of odd steps is a **climb** and a run of halvings is a **fall**. Each climb starts at a low point and ends at a high point.

The second $3{n} − 1$ cycle climbs four times from 17 to 82, falls once to 41, climbs three times to 136, and falls three times back to 17:

{{diagram: runs}}

A cycle with ${m}$ climbs is an **${m}$-cycle**, so that one is a 2-cycle, with ${K} = 7$ and ${L} = 4$. The number of climbs turns out to be the most useful measure of a cycle's complexity. It is the measure in this site's headline results: any nontrivial cycle of the 3n + 1 map has at least 100 climbs, and at least 143 if every start below $2^(71)$ reaches 1, as computers have checked. [Lesson 12](../frontier/) explains how.

<details class="try"><summary>Try it: count a cycle</summary><p class="q">Find ${K}$, ${L}$ and ${N}$ for the cycle $13 → 33 → 83 → 208 → 104 → 52 → 26 → 13$ of the $5{n} + 1$ map. How many climbs does it have?</p><p><span class="label">Answer</span>13, 33 and 83 are odd, so ${K} = 3$. 208, 104, 52 and 26 are even, so ${L} = 4$ and ${N} = 7$. It climbs once, from 13 to 208, and falls once, so it is a 1-cycle.</p></details>

<details class="try"><summary>Try it: the lowest member</summary><p class="q">Show that the smallest member of any cycle of ${T}$ is odd.</p><p><span class="label">Answer</span>If the smallest member were even, the next member would be half of it, which is smaller still. So it is odd, and it is where a climb starts.</p></details>

<details class="try"><summary>Try it: all one kind</summary><p class="q">Explain why a cycle cannot consist only of odd steps, or only of even ones.</p><p><span class="label">Answer</span>An odd step always makes the number bigger, since $(3{n} + 1)/2 > {n}$, and an even step always makes it smaller. A trajectory that only rises, or only falls, never comes back to where it started. The next lesson gets the same answer from a formula.</p></details>

<div class="deeper"><span class="label">Going deeper</span><p><a href="../../variants/">Other maps</a> lists every cycle of $3{n} − 1$ and $5{n} ± 1$ that the programs here find, and shows that the bounds of this site are exactly right for them. <a href="../../map/#climbs-and-falls">The map and its cycles</a> describes climbs and falls as the research uses them.</p></div>
