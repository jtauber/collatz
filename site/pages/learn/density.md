---
title: Almost every number drops
section: Tutorial
lesson: true
order: 10
description: Terras's theorem of 1976 comes at the problem from the other direction. Counting patterns of parities proves that almost every start eventually falls below itself.
highlight: k o
---

## Stopping time

The cycle bounds say that a counterexample would have to be enormous. Riho Terras's theorem, from 1976, says something about *typical* numbers instead.

The **stopping time** of ${n}$ is the first step at which its trajectory falls below ${n}$. For example, 7 goes $7 → 11 → 17 → 26 → 13 → 20 → 10 → 5$, so its stopping time is 7.

If every number above 1 had a stopping time, the conjecture would follow. Every number would fall to a smaller one, that one to a smaller one still, and so on down to 1. Terras proved the next best thing: **almost every number has a stopping time.** Precisely, among the numbers below ${X}$, the fraction that have one tends to 1 as ${X}$ grows. Mathematicians say these numbers have **density** 1.

## Good remainders

[Lesson 2](../parity/) showed that the first ${k}$ steps of ${n}$ depend only on its remainder when divided by $2^({k})$. In fact more is true. If ${n} = {r} + 2^({k}){m}$, with ${r}$ the remainder, then after ${k}$ steps

$${T}^({k})({r} + 2^({k}){m}) = {T}^({k})({r}) + 3^({o}){m}$$

where ${o}$ is the number of odd steps among the first ${k}$. This is the **shift lemma**:

{{derivation: shift}}

Over those ${k}$ steps, ${n}$ was multiplied by 3/2 (roughly) ${o}$ times and by 1/2 the other ${k} − {o}$ times: roughly by $3^({o})/2^({k})$ in all. Call the remainder **good** if $3^({o}) < 2^({k})$, so that the steps shrink numbers overall. The shift lemma makes this exact. When ${r}$ is good,

$${T}^({k})({n}) = {T}^({k})({r}) + 3^({o}){m} < {r} + 2^({k}){m} = {n}$$

as soon as ${m}$ is bigger than ${T}^({k})({r})$. So in a good class, every number except the first few falls below itself within ${k}$ steps.

## Counting the bad ones

A remainder is bad when $3^({o}) ≥ 2^({k})$, which means ${o}$ is at least $0.631{k}$. How many remainders is that?

Lesson 2 showed that each pattern of ${k}$ parities belongs to exactly one remainder. So counting remainders with ${o}$ odd steps is the same as counting patterns of ${k}$ coin tosses with ${o}$ heads. A typical pattern has about ${k}/2$ heads, and patterns with more than 63% heads become rare as ${k}$ grows.

| steps ${k}$ | 10 | 20 | 50 | 100 | 200 | 1000 |
|---|---|---|---|---|---|---|
| bad remainders | 17.2% | 13.2% | 3.2% | 0.33% | 0.008% | $5 × 10^(−15)$ % |

For ${k} = 10$, for instance, a remainder is bad when $3^({o}) ≥ 1024$, which needs ${o} ≥ 7$. The number of patterns of 10 tosses with at least 7 heads is $120 + 45 + 10 + 1 = 176$, out of 1,024.

The bad fraction tends to 0. So the good classes cover almost everything, and almost every number drops. The proof in Lean bounds the bad fraction by $0.966^({k})$, using one well-chosen weight instead of estimates of binomial coefficients.

The same argument run on other maps shows where things change. For $3{n} ± 1$ the chance of dropping tends to 1. For $5{n} ± 1$ and $7{n} ± 1$, where an average step grows the number, it does not:

{{diagram: dichotomy}}

## What it does not say

"Almost every" is not "every". A cycle has only finitely many members, and any finite set of numbers has density 0, so Terras's theorem cannot rule one out. Nor can it rule out a single trajectory that climbs for ever. The two directions, typical numbers and cycles, need different tools, which is why this site has both.

{{outline: why-almost-all-drop}}

<details class="try"><summary>Try it: good remainders</summary><p class="q">Using the table in lesson 2, which remainders modulo 8 are good for ${k} = 3$?</p><p><span class="label">Answer</span>Good means $3^({o}) < 8$, so at most one odd step in three. The patterns 000, 010, 001 and 100 belong to the remainders 0, 2, 4 and 5. That is half of them.</p></details>

<details class="try"><summary>Try it: the shift lemma</summary><p class="q">5 goes $5 → 8 → 4 → 2$ in three steps, with one odd step. Use the shift lemma to find ${T}^(3)(13)$ and ${T}^(3)(21)$, and check them.</p><p><span class="label">Answer</span>$13 = 5 + 8 × 1$, so ${T}^(3)(13) = 2 + 3 × 1 = 5$: indeed $13 → 20 → 10 → 5$. And $21 = 5 + 8 × 2$, so ${T}^(3)(21) = 2 + 3 × 2 = 8$: indeed $21 → 32 → 16 → 8$. Both dropped below their start.</p></details>

<details class="try"><summary>Try it: why not cycles?</summary><p class="q">Why can't Terras's theorem rule out a nontrivial cycle?</p><p><span class="label">Answer</span>A cycle has finitely many members. Among the numbers below ${X}$, a fixed finite set is a fraction that tends to 0, so it fits inside the "almost" of "almost every".</p></details>

<div class="deeper"><span class="label">Going deeper</span><p><a href="../../terras/">Terras's theorem in Lean</a> gives the whole proof, including the weight that avoids binomial estimates, and how it was checked by machine.</p></div>
