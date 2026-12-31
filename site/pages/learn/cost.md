---
title: What a cycle costs
section: Searches
lesson: true
order: 5
description: Every climb uses up a little of the gap between a power of 2 and a power of 3. High starts cost almost nothing, low ones cost up to one unit, and a careful budget can show that a cycle cannot pay.
highlight: n
---

## The gap as a budget

[Lesson 9](../few-climbs/) of the first tutorial measured how close $2^({N})$ is to $3^({K})$ for a cycle with ${N}$ steps, ${K}$ of them odd:

$$Λ = {N} ln 2 − {K} ln 3$$

[Lesson 4](../product/) showed where Λ comes from. Going round the cycle, each odd member ${n}$ contributes $ln(1 + 1/(3{n}))$, and these contributions add up to exactly Λ. Think of Λ as a budget that the cycle's odd members spend.

Group the odd members by climb, as [lesson 8](../climbs/) did. A climb of ${k}$ odd steps from the start ${x}$ passes through numbers that grow by about 3/2 each time. So its odd members contribute at most

$$(1 − (2/3)^({k}))/{x}$$

which is always less than $1/{x}$. A short climb is cheap: one odd step from ${x}$ costs about $1/(3{x})$. A long climb costs almost $1/{x}$.

## Scaling by the floor

Lean has checked that every start below $2^(38)$ reaches 1, so every member of a nontrivial cycle is at least $2^(38)$. It is convenient to measure costs in units of $2^(−38)$, so define the **scaled gap** $2^(38)Λ$. In these units:

- every climb costs less than 1, since its start is at least $2^(38)$;
- a climb from a start above $2^({b})$ costs less than $2^(38 − {b})$. That is 1/32 above $2^(43)$, 1/256 above $2^(46)$, and $2^(−26)$, about 0.000000015, above $2^(64)$.

So **low starts are expensive and high starts are nearly free.** Lessons 4 and 7 are about forcing starts to be high. This lesson is about adding up the bill.

## Low starts cannot crowd together

If every climb could cost nearly 1, a cycle of ${m}$ climbs could spend almost ${m}$ units. In fact it cannot. A climb is expensive only if it is long and starts near $2^(38)$. If the fall after a long climb has only one halving, the next start is higher by a factor of about $(3/2)^({k})/2$, so the next climb is cheap. Expensive climbs therefore cannot follow one another for long.

Paper 1 makes this exact, covering the other cases too, with a running balance carried from climb to climb in Lean's `Charge.lean`. The result is that ${q}$ consecutive climbs cost at most

$${C}({q}) = (97{q} + 49 + 16({q} mod 2))/162$$

That is 1 for one climb, 1.5 for two, about 2.198 for three and about 2.698 for four. In the long run the average is $97/162 ≈ 0.6$ per climb rather than 1.

## The shape that nearly slips through

Lesson 12 mentioned one shape that resists the simplest argument. It is a cycle with ${N} = 10,439,860,591$ steps, of which ${K} = 6,586,818,670$ are odd. The ratio ${N}/{K}$ agrees with $log₂ 3$ to about 20 decimal places. Its scaled gap is

$$2^(38)Λ = 2.78262…$$

To exclude it, we show that the climbs of such a cycle must spend less than that. Here is the bill from Astra's newest argument, for a cycle of at most 105 climbs. Lean has checked it, given that two searches missed nothing, which Lean has not yet checked ([the frontier](../../frontier/#toward-105) says more). It uses facts about where the starts are, which lessons 7 and 8 provide. Those facts are limits on how many starts lie below each level: at most 4 below $2^(43)$, and those within four consecutive climbs, at most 6 below $2^(46)$, at most 10 below $2^(49)$ and at most 13 below $2^(64)$. The bill fills those limits in the most expensive way:

| where the starts are | worst case | cost each | total at most |
|---|---|---|---|
| below $2^(43)$, within four consecutive climbs | 4 | together ${C}(4)$ | ≈ 2.69753 |
| from $2^(43)$ to $2^(46)$ | 2 | 1/32 | 0.0625 |
| from $2^(46)$ to $2^(49)$ | 4 | 1/256 | 0.015625 |
| from $2^(49)$ to $2^(64)$ | 3 | 1/2048 | ≈ 0.00146 |
| above $2^(64)$ | 92 | $2^(−26)$ | ≈ 0.0000014 |
| **all climbs** | | | **less than 2.777123** |

The total is less than 2.78262, so the cycle cannot pay its own gap. The margin is about 0.0055, less than a fifth of what a single start between $2^(43)$ and $2^(46)$ costs.

Why is this the worst case? Charge each start in layers. Every start costs at most $2^(−26)$. A start below $2^(64)$ costs at most $1/2048 − 2^(−26)$ more, one below $2^(49)$ at most $1/256 − 1/2048$ more, and one below $2^(46)$ at most $1/32 − 1/256$ more. The starts below $2^(43)$, at most four in a row, cost at most ${C}(4)$ between them. Adding up the layers with the limits above gives the same total, however the starts are actually arranged.

<details class="try"><summary>Try it: one odd step</summary><p class="q">A climb of one odd step on a cycle starts above $2^(38)$. In scaled units, at most what can it cost? What about a climb of ten odd steps?</p><p><span class="label">Answer</span>Less than $1 − 2/3 = 1/3$ for one step. For ten steps, less than $1 − (2/3)^(10) ≈ 0.983$. Long climbs that start near the floor are the expensive ones.</p></details>

<details class="try"><summary>Try it: the average charge</summary><p class="q">Using ${C}({q})$, what do ten consecutive climbs cost at most, and what is that per climb?</p><p><span class="label">Answer</span>${C}(10) = (970 + 49)/162 = 1,019/162 ≈ 6.29$, about 0.63 per climb.</p></details>

<details class="try"><summary>Try it: the price of a start</summary><p class="q">Why does a climb from a start above $2^(46)$ cost at most 1/256 in scaled units?</p><p><span class="label">Answer</span>It costs less than $1/{x}$, and ${x} > 2^(46)$. Scaling by $2^(38)$ gives less than $2^(38 − 46) = 2^(−8) = 1/256$.</p></details>

<div class="deeper"><span class="label">Going deeper</span><p>Paper 1, Section 5.4, gives the running balance behind ${C}({q})$ (<code>paper/runs.md</code> in <a href="https://github.com/jtauber/collatz">the repository</a>). <a href="../../frontier/">The frontier</a> tells how each proof dealt with the resisting shape.</p></div>
