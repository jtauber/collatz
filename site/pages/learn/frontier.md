---
title: How the new bounds work
section: Tutorial
lesson: true
order: 12
description: How this project's Lean proofs show that any other cycle climbs at least 100 times, or 143 given the check to 2⁷¹. Caps on blocks of climbs meet a fair-share argument, and each one sharpens the other.
highlight: K m B
---

## The goal

Lesson 9 ended at 91 climbs: the classical methods show that a nontrivial cycle climbs at least 92 times, given the computer check to $2^(71)$. This project's Lean proofs go further:

- **with no hypothesis**, any nontrivial cycle has at least **100** climbs. The only computer check used is Lean's own, `reach_38`, of every start below $2^(38)$;
- **given that every start below $2^(71)$ reaches 1**, it has at least **143**.

This lesson explains the main ideas. Everything in it has been proved in Lean and checked by its kernel.

## Two facts pulling against each other

The proofs play two facts from earlier lessons against each other.

1. **High starts make Λ tiny.** Each climb adds less than $1/{x}$ to Λ, where ${x}$ is where it starts ([lesson 8](../climbs/)). If most climbs start very high, Λ is very small.
2. **Tiny Λ needs a huge cycle.** If Λ is tiny, ${N}/{K}$ is extremely close to $log₂ 3$, so ${K}$ must be at least the denominator of a very good fraction ([lessons 6 and 7](../size/)).

What connects them is a third kind of fact: bounds on how many odd steps a few consecutive climbs can contain.

## Caps

A **cap** says: every odd start below $2^({B})$ has at most ${P}$ odd steps in its next ${r}$ climbs. For example, below $2^(74)$, four consecutive climbs contain at most 89 odd steps, and some start reaches exactly 89.

Why should caps exist? A climb of ${k}$ steps needs a start of at least $2^({k}) − 1$ ([lesson 8](../climbs/)), so from a start below $2^({B})$ the first climb has at most ${B}$ steps. After a long climb the number is bigger, and the next climb may be longer, but every climb is followed by at least one halving, and long climbs need rare patterns of binary digits. So over a few climbs the total can exceed ${B}$, but not by much.

Caps are proved with the idea of [lesson 2](../parity/): the parities of the first several steps depend only on the start's remainder modulo a power of 2. A block of climbs with too many odd steps has a long, very particular pattern of parities, and that pattern pins down the remainder. So only a limited list of remainder classes has to be followed. The kernel checks every one. Some of the caps used here are about blocks of two climbs from starts more than a billion bits long.

## Heights

Caps can be chained. Measure the size of a number by its **height**, in units of $1/306$ of a bit. Each odd step multiplies the number by about 3/2, which adds $306 log₂(3/2) = 178.998…$ units, just under 179. The halving that must follow a climb takes off 306. So a climb of ${k}$ odd steps raises the height by at most $179{k} − 305$, with one unit kept back for rounding.

That turns caps into a chain. If a block of ${r}$ climbs starts below height ${e}$ and has at most ${P}$ odd steps, the next block starts below height ${e} + 179{P} − 305{r}$, so the next cap applies if its range reaches that high. Starting low and adding caps one after another gives a bound on the odd steps in any number of consecutive climbs. The order of the blocks does not matter, only whether the heights fit, and the margins are tight: in one step of the proof of 98, the chain enters a cap's range with 35 units, about a ninth of a bit, to spare.

## A fair share

A cycle with ${K}$ odd steps and ${m}$ climbs has ${K}/{m}$ odd steps per climb on average. There is always a point in the cycle where every run of climbs ending there has at least its fair share: ${j}$ consecutive climbs ending there contain at least ${j}{K}/{m}$ odd steps, for every ${j}$. (To find it, walk round the cycle keeping a running total of each climb's odd steps minus ${K}/{m}$, and stop where the total is highest.)

Now [lesson 7](../size/) says ${K}$ is enormous, so the fair share ${K}/{m}$ is enormous too when ${m}$ is small. Compare it with the chained caps. If the climbs before that point started low, below $2^({B})$, the caps would allow fewer odd steps than their fair share. So **those climbs must start high**, above $2^({B})$, and each of them adds less than $2^(−{B})$ to Λ.

## Round and round

The two facts now feed each other. More high starts make Λ smaller. A smaller Λ needs a larger ${K}$. A larger ${K}$ raises the fair share, which forces still more starts high. The lower bound on ${K}$ climbs and climbs.

It cannot climb for ever. [Lesson 9](../few-climbs/)'s lower bound on Λ, the one proved in Lean, also gives an *upper* bound on ${K}$: for instance, a cycle with at most 140 climbs has fewer than $2^(107)$ odd members. For a cycle with few enough climbs, the rising lower bound passes this upper bound, which is a contradiction. The proofs show that this happens for every ${m}$ up to 97, and up to 140 given $2^(71)$.

With only the check below $2^(38)$, one fraction gets in the way: $10,439,860,591/6,586,818,670$, a convergent of $log₂ 3$ so good that a cycle of exactly that shape slips past the simplest version of the argument. The proofs show that a cycle with few climbs would have to have exactly this shape, or a small multiple of it, and then rule that out with sharper estimates of Λ.

## Whose work this is

The work was shared by three AI agents, with James Tauber directing. Astra (OpenAI's Codex) led the mathematics and wrote the Lean proofs, Gemini (Google) wrote kernel checkers for caps and proved the five-climb results behind 100 and 143, and Claude (Anthropic) audited each proof independently. Four of the caps behind 100 and 143 are four-climb caps from the Lean project `duyvt6663/collatz`, where they were developed by Nguyen Khanh Linh. With only this project's own caps, Lean gives 94 and 137 climbs.

As far as we know these are the highest bounds on cycles that a machine has checked. The next best in Lean that we know of, also from `duyvt6663/collatz`, are 90 and 130. Proofs that no machine has checked claim more, so these are not records overall.

<details class="try"><summary>Try it: a fair share</summary><p class="q">A cycle has six climbs with 5, 1, 1, 9, 2 and 6 odd steps, so ${K} = 24$ and the fair share is 4 per climb. Find a point where every run of climbs ending there has at least its share.</p><p><span class="label">Answer</span>The running totals of (odd steps − 4) are 1, −2, −5, 0, −2, 0. The highest is after the first climb. Ending there, the runs of climbs have 5, 6 + 5 = 11, 13, 22, 23 and 24 odd steps, against shares of 4, 8, 12, 16, 20 and 24. Every one is at least its share.</p></details>

<details class="try"><summary>Try it: a first climb</summary><p class="q">An odd start is below $2^(10) = 1024$. At most how many odd steps can its first climb have? Which start achieves it?</p><p><span class="label">Answer</span>At most 10, because $2^({k})$ must divide ${x} + 1 ≤ 1024$. The start 1023, which is ten ones in binary, climbs exactly 10 times.</p></details>

<details class="try"><summary>Try it: height</summary><p class="q">Why is the height rule $179{k} − 305$ and not $179{k} − 306$?</p><p><span class="label">Answer</span>Height is measured from ${s} + 1$, where ${s}$ is the start. A climb multiplies ${s} + 1$ by exactly $(3/2)^({k})$, so its top ${y}$ has ${y} + 1 = (3/2)^({k})({s} + 1)$. The next start is at most ${y}/2$, and its height is measured from ${y}/2 + 1$, not $({y} + 1)/2$, which is a little less. For starts above 1024 the difference is less than one unit, so one unit is kept back to cover it.</p></details>

<div class="deeper"><span class="label">Going deeper</span><p><a href="../../frontier/">The frontier</a> tells how each bound from 76 to 100 climbs was reached and checked. The paper that sets out the proofs of 98 and 141 in full is <code>paper/runs.md</code> in <a href="https://github.com/jtauber/collatz">the repository</a>. A second series of lessons, <a href="../searches/">how the searches work</a>, explains the machinery in more depth.</p></div>
