---
title: The 3n + 1 game
nav: The 3n + 1 game
section: Tutorial
lesson: true
order: 1
description: The rule, what it does to a few numbers, and the two ways the conjecture could fail.
highlight: n
---

## The rule

Pick a whole number. If it is even, halve it. If it is odd, triple it and add 1. Then do the same to the answer, and keep going.

Start at 6:

<p class="chain">6 → 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1</p>

Once you reach 1 you go round $1 → 4 → 2 → 1$ for ever, so we stop there. Start at 7 and it takes longer:

<p class="chain">7 → 22 → 11 → 34 → 17 → 52 → 26 → 13 → 40 → 20 → 10 → 5 → 16 → 8 → 4 → 2 → 1</p>

That is 16 steps, and on the way the number rises as high as 52. The sequence of numbers is called the **trajectory** of the start.

Some starts wander much further. 27 takes 111 steps and climbs as high as 9,232 before it comes down. Try it, or try any other number. The box follows the rule and draws what happens.

{{widget: trajectory}}

## The conjecture

The **Collatz conjecture** says that every start, however large, eventually reaches 1. Lothar Collatz posed the problem in the 1930s, and it has gone under many names since: the 3n + 1 problem, the Syracuse problem, the hailstone problem.

Nobody has proved it. Here is roughly what is known.

- **It holds for every start below $2^(71)$**, about $2.4 × 10^(21)$. David Barina's computers finished checking this in 2025.
- **Almost every start falls below itself**, in a precise sense proved by Riho Terras in 1976. [Lesson 10](../density/) explains it.
- **Almost every trajectory gets almost as low as you like**, a much stronger statement proved by Terence Tao in 2019 and published in 2022.

"Almost every" leaves room for exceptions, though, and computers cannot check every number. The problem is still open.

## Two ways to fail

Suppose some start never reaches 1. What could its trajectory do? There are only two possibilities.

1. **It climbs for ever.** The numbers grow without limit.
2. **It falls into a different loop.** Some number comes back a second time, and from then on the trajectory goes round and round. A loop like this is called a **cycle**.

Why only these two? If the trajectory does not grow without limit, all its numbers stay below some ceiling. There are only finitely many whole numbers below the ceiling, so sooner or later one of them comes round again. Each step depends only on the current number, so once a number repeats, everything after it repeats too.

This tutorial is about the second possibility. No cycle other than $1 → 4 → 2 → 1$ has ever been found, and nobody has proved that none exists. But a great deal is known about how a cycle would have to look. In particular, it would have to be enormous. The rest of this tutorial explains how we know.

The site also studies a question that covers both possibilities: when does a trajectory first fall below the number it started from? If every trajectory does, the conjecture is true. [Lesson 10](../density/) introduces that question, and the [stopping times](../../stopping/) page has the results.

<details class="try"><summary>Try it: a short trajectory</summary><p class="q">Follow 9 to 1. How many steps does it take, and how high does it go?</p><p><span class="label">Answer</span>$9 → 28 → 14 → 7$, and then it follows 7's trajectory above. So it takes 3 + 16 = 19 steps, and the highest number on the way is 52.</p></details>

<details class="try"><summary>Try it: the same peak</summary><p class="q">Use the box to follow 27 and 97. Both reach 9,232 as their highest number. Why?</p><p><span class="label">Answer</span>Both trajectories pass through 94: 27 reaches it after 6 steps, and 97 after 13. From 94 on, the two trajectories are the same, and 9,232 comes after 94. So 97 takes 13 + 105 = 118 steps, where 27 takes 6 + 105 = 111.</p></details>

<details class="try"><summary>Try it: after an odd step</summary><p class="q">Show that if ${n}$ is odd, then $3{n} + 1$ is even. What does that tell you about the step after an odd step?</p><p><span class="label">Answer</span>3 times an odd number is odd, and an odd number plus 1 is even. So every odd step is followed by a halving. The next lesson takes advantage of that.</p></details>

<div class="deeper"><span class="label">Going deeper</span><p>The <a href="../../">overview</a> shows where this project stands now. How this project's own proofs replace the verification below $2^(71)$ by a smaller one that Lean checks itself is on <a href="../../lean-cycles/#how-far-the-kernel-goes">the cycle bound in Lean</a>.</p></div>
