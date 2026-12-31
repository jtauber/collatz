---
title: Searching backwards
section: Searches
lesson: true
order: 8
description: A climb that lands low leaves a fingerprint, a power of 3 dividing a number built from where it lands. Checking billions of possible falls at once, one residue per stride, bounds the climb without knowing where it started.
highlight: n
---

## The climb just before a low start

[Lesson 7](../high-arcs/) cut cycles just before a low start. The climb that lands at that low start can be long, and the forward envelopes of [lesson 4](../envelopes/) cannot bound it, because they need to know that the climb starts low, and this one may start high. So we bound it from the other end, from where it lands.

## A fingerprint

[Lesson 8](../climbs/) of the first tutorial showed that a climb of ${k}$ odd steps from ${x} = {a} · 2^({k}) − 1$ ends at ${a} · 3^({k}) − 1$. Suppose ${l}$ halvings then take it to ${t}$, the start of the next climb. Then ${a} · 3^({k}) − 1 = 2^({l}){t}$, so

$$2^({l}){t} + 1 = {a} · 3^({k})$$

**If a climb of ${k}$ odd steps is followed by ${l}$ halvings to ${t}$, then $3^({k})$ divides $2^({l}){t} + 1$.** This involves only ${t}$ and ${l}$, not the start of the climb.

For example, $7 → 11 → 17 → 26$ is a climb of three odd steps, and one halving lands at 13. Indeed $2 × 13 + 1 = 27 = 3^(3)$.

## Turning it round

Now fix ${k}$ and ask which landings are possible. Dividing by $2^({l})$ modulo $3^({k})$, the condition says ${t} ≡ −1/2^({l})$ modulo $3^({k})$. For each ${l}$ there is exactly one remainder that ${t}$ must have. If the smallest number with that remainder is larger than every landing we care about, then no climb of ${k}$ odd steps can be followed by exactly ${l}$ halvings to such a landing.

For ${k} = 3$, the required remainders modulo 27 for ${l} = 0, 1, 2, …$ are 26, 13, 20, 10, 5, 16, 8, 4, 2, 1, 14, … and they repeat every 18 values of ${l}$. So a climb of three odd steps can land at 1 only after 9 halvings, or 27, or 45, and so on. Indeed $151 → 227 → 341 → 512$, and nine halvings take 512 to 1.

## How many halvings?

The test needs a limit on ${l}$. In the resisting shape of [lesson 5](../cost/), a cycle has exactly $10,439,860,591$ steps, and ${l}$ is less than that. So there are about 10.4 billion values of ${l}$ to check. For each one, is the required remainder modulo $3^({k})$ at least the landing limit?

With landings below $2^(64)$ and ${k} = 2,645$, the answer is yes for every ${l}$. A longer climb would make $3^(2645)$ divide $2^({l}){t} + 1$ as well, so it is ruled out too. So in that shape, **a climb that lands below $2^(64)$ has at most 2,644 odd steps**, wherever it started. That is lemma `short_landing` in `Reverse.lean`, and it is the backward bound that lesson 7's cuts use.

## One residue per stride

Ten billion multiplications modulo a number of more than 4,000 bits would be slow in Lean's kernel. The proof saves work by grouping the values of ${l}$ into strides of 4,096. Write ${l} = {L} + {i}$, with ${L}$ a multiple of 4,096 and ${i}$ from 0 to 4,095. Then the condition becomes

$$2^({i}){t} ≡ −1/2^({L})  mod  3^(2645)$$

The left side is less than $2^(4095 + 64)$, which is smaller than $3^(2645)$, a number with 4,193 binary digits. So the left side must actually equal the remainder on the right, as whole numbers, not just modulo $3^(2645)$. If that remainder is at least $2^(4160)$, no ${i}$ in the whole stride works. One comparison clears 4,096 values of ${l}$. The proof works down through the strides: multiplying the remainder for one stride by $2^(4096)$ gives the remainder for the stride before it. That is about 2.55 million comparisons, which the kernel checks in about a minute.

Why such a large ${k}$? A remainder that behaved like a random number below $3^(2645)$ would be below $2^(4160)$ with probability about $2^(−32)$. Over 2.55 million strides that predicts about 0.0005 failures, so the test should pass, and it did. With a much smaller ${k}$, failures would be expected, and the bound would not follow.

## Sharper with smaller landings

Astra has since run the same search with landings below $2^(48)$. The most odd steps is then exactly 50, and only two landings reach it, with ${l} = 3,070,318,014$ and ${l} = 8,448,114,174$. Both landings go on to 1, so on a cycle the bound is 49. A separate check walked through all 10.4 billion values of ${l}$, one halving at a time modulo $3^(50)$, and found the same two.

The idea of bounding the incoming climb backwards is not ours: [rStation paper 206](https://rstation.ai/problems/collatz/papers/206) uses it with an analytic bound, as does Ali's launch-gate preprint (`Abd0r/collatz-m-cycles-launch-gate`). What is new here is the exact finite version, checked in Lean.

<details class="try"><summary>Try it: a fingerprint</summary><p class="q">Follow 15 through its first climb and fall. What are ${k}$, ${l}$ and ${t}$, and does the fingerprint hold?</p><p><span class="label">Answer</span>$15 → 23 → 35 → 53 → 80$ is a climb of ${k} = 4$, and $80 → 40 → 20 → 10 → 5$ is ${l} = 4$ halvings to ${t} = 5$. Indeed $2^(4) × 5 + 1 = 81 = 3^(4)$.</p></details>

<details class="try"><summary>Try it: landing at 1</summary><p class="q">Using the list of remainders, can a climb of three odd steps followed by two halvings land at 1?</p><p><span class="label">Answer</span>No. For ${l} = 2$ the landing must leave remainder 20 when divided by 27, and 1 does not. Directly: $2^(2) × 1 + 1 = 5$, which 27 does not divide.</p></details>

<details class="try"><summary>Try it: the stride size</summary><p class="q">Why can the strides not be much longer than 4,096 with ${k} = 2,645$?</p><p><span class="label">Answer</span>The trick needs $2^({i}){t} < 3^(2645)$ for every ${i}$ in the stride and every landing below $2^(64)$. Since $3^(2645)$ lies between $2^(4192)$ and $2^(4193)$, it is enough that ${i} + 64$ stays at most 4,192, so a stride can be about 4,129 long at most. Longer strides would also make each comparison more likely to fail.</p></details>

<div class="deeper"><span class="label">Going deeper</span><p><a href="../../frontier/#landing-low-backwards">The frontier</a> tells how this bound carried the Lean proof to 76 climbs. The proof is in <code>collaboration/Descent.lean</code> and <code>collaboration/Reverse.lean</code> in <a href="https://github.com/jtauber/collatz">the repository</a>.</p></div>
