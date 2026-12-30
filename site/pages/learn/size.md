---
title: Why a cycle would be enormous
section: Tutorial
lesson: true
order: 7
description: Put the last three lessons together with a computer check of every start below 2⁷¹, and any other cycle needs at least 72 billion odd members. A cleverer search raises that to 137 billion.
highlight: K N X
---

## What a computer check gives

Computers have checked that every start below $2^(71)$ reaches 1. That number, about $2.4 × 10^(21)$, is called the **verification bound**, ${X}₀$.

A member of a nontrivial cycle cannot be below ${X}₀$. If it were, its trajectory would reach 1, and from 1 it only goes round $1 → 2 → 1$. It could never come back to itself. So **every member of a nontrivial cycle is at least $2^(71)$.**

## A very narrow window

Now use the product formula. Each factor $1 + 1/(3{n}ᵢ)$ is between 1 and $1 + 1/(3{X}₀)$. Multiplying ${K}$ of them and taking logarithms traps ${N}/{K}$ in a window:

{{derivation: interval}}

$$log₂ 3 < {N}/{K} < log₂(3 + 1/{X}₀)$$

With ${X}₀ = 2^(71)$, the window is only about $2 × 10^(−22)$ wide. Lesson 6 found the tool for this: the fraction with the smallest denominator in the window. Walking down the Stern–Brocot tree, with exact arithmetic, finds it:

$$114,208,327,604/72,057,431,991$$

So **any nontrivial cycle has at least 72,057,431,991 odd members**, and at least 114,208,327,604 members in all.

This method is due to Shalom Eliahou, who published it in 1993. With the verification of his day, every start below $2^(40)$, it gave at least 10,781,274 odd members.

## The staircase

As the verification bound grows, the window narrows and the bound on ${K}$ grows. But it grows in jumps, not smoothly, because it is always the denominator of one of the fractions from lesson 6. It stays put while the window shrinks, and jumps when the window shrinks past the fraction that is the current answer:

{{diagram: staircase}}

The current step is long: $114,208,327,604/72,057,431,991$ is the answer for every verification bound from about $2^(67.56)$ to $2^(71.88)$. Checking more numbers, up to $2^(71.88)$, would not by itself move the bound at all.

## Doing better than "every member is big"

The window used only one fact: every member is bigger than ${X}₀$. But most members of a cycle are much bigger than that. Within a climb, each odd step multiplies the number by about 3/2, so only the first few members of each climb can be anywhere near ${X}₀$. The average of the factors is then much closer to 1 than the worst case, and the window is narrower.

A computer search over patterns of climbs and falls, called the **case-tree prover**, makes this precise. It shows that the sum of $1/{n}ᵢ$ over the odd members is at most 0.542 times its worst case, which narrows the window just enough to pass the next fraction. So in fact **any nontrivial cycle has at least 137,528,045,312 odd members**, and at least 217,976,794,617 members in all. This is a computer-assisted result of Christian Hercher's, from 2023; his program was never published, and the prover here was written again from his description.

<details class="try"><summary>Try it: a small member</summary><p class="q">Why can't 1,000 be a member of a nontrivial cycle?</p><p><span class="label">Answer</span>1,000 is below $2^(71)$, so its trajectory reaches 1, and then it only goes round $1 → 2 → 1$. It never comes back to 1,000.</p></details>

<details class="try"><summary>Try it: the original rule</summary><p class="q">The shortcut map skips the even number after each odd step. Using the bounds above, how many members would a nontrivial cycle have under the original $3{n} + 1$ rule?</p><p><span class="label">Answer</span>Each odd member adds one extra step, so the cycle would have ${N} + {K}$ members: at least $114,208,327,604 + 72,057,431,991 = 186,265,759,595$. With the case-tree bounds it is at least $217,976,794,617 + 137,528,045,312 = 355,504,839,929$.</p></details>

<details class="try"><summary>Try it: Eliahou's own numbers</summary><p class="q">Eliahou's bound at $2^(40)$ comes from the fraction $17,087,915/10,781,274$. Is it above or below $log₂ 3$, and by roughly how much?</p><p><span class="label">Answer</span>Above, by about $1.6 × 10^(−15)$. It is a convergent of $log₂ 3$.</p></details>

<div class="deeper"><span class="label">Going deeper</span><p><a href="../../eliahou/">Eliahou's bound</a> has the full table and the sharper form of the window. <a href="../../prover/">The case-tree prover</a> explains the search, and <a href="../../lean-cycles/">the cycle bound in Lean</a> how a version of it was proved correct by machine.</p></div>
