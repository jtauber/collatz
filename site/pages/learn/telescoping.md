---
title: Rebuilding a start from its climbs and falls
section: Searches
lesson: true
order: 2
description: One formula gives the last digits of a start from the places where its steps switch between odd and even, with one power of 2 and one power of 3 for each switch.
highlight: n
---

## From a pattern to a number

[Lesson 1](../two-adic/) showed that every pattern of odd and even steps belongs to exactly one 2-adic number. This lesson finds that number. The answer is a single formula, and every search in this series is built on it.

Describe an odd start ${x}$ by its climbs and falls, as in [lesson 8](../climbs/) of the first tutorial. The first climb has ${k}₁$ odd steps and the first fall has ${l}₁$ halvings. Then come ${k}₂$ and ${l}₂$, and so on. Keep running totals as well: ${s}ᵢ$ is the number of odd steps in the first ${i}$ climbs, and ${f}ᵢ$ is the number of halvings in the first ${i}$ falls, with ${f}₀ = 0$. So climb ${i}$ ends at step ${s}ᵢ + {f}ᵢ₋₁$, and fall ${i}$ ends at step ${s}ᵢ + {f}ᵢ$.

## One climb and one fall, backwards

Lesson 8 showed that an odd step multiplies ${x} + 1$ by exactly 3/2. So a climb of ${k}₁$ steps from ${x}$ ends at ${y}$ with ${y} + 1 = (3/2)^({k}₁)({x} + 1)$. Then ${l}₁$ halvings take ${y}$ to the next start ${x}₁ = {y}/2^({l}₁)$.

Run this backwards. Since ${y} = 2^({l}₁){x}₁$,

$${x} + 1 = (2/3)^({k}₁)(2^({l}₁){x}₁ + 1)$$

Now write ${x}₁$ as $({x}₁ + 1) − 1$ and multiply out:

$${x} + 1 = (2^({k}₁) − 2^({k}₁ + {l}₁))/3^({k}₁) + (2^({k}₁ + {l}₁)/3^({k}₁))({x}₁ + 1)$$

The first part depends only on ${k}₁$ and ${l}₁$. The second part has ${x}₁ + 1$ in it, so we can do the same thing again, with the second climb and fall. Each time, a new term appears and the leftover part moves one climb further on. After ${r}$ climbs and falls,

$${x} + 1 = ∑ (2^({s}ᵢ + {f}ᵢ₋₁) − 2^({s}ᵢ + {f}ᵢ))/3^({s}ᵢ) + (2^({s}ᵣ + {f}ᵣ)/3^({s}ᵣ))({x}ᵣ + 1)$$

where the sum runs over ${i} = 1$ to ${r}$. Pairs of terms cancel in a long chain as the leftover moves along, so formulas like this are called **telescoping**.

## Reading the formula

The powers of 2 in the formula are exactly the places where the pattern switches.

- At step ${s}ᵢ + {f}ᵢ₋₁$ the steps switch from odd to even, because climb ${i}$ has just ended. A switch of this kind at step ${p}$ contributes $+2^({p})$.
- At step ${s}ᵢ + {f}ᵢ$ they switch back from even to odd, because fall ${i}$ has just ended. A switch of this kind at step ${p}$ contributes $−2^({p})$.
- Each contribution is divided by 3 to the power of the number of odd steps so far. A fall has no odd steps, so both switches of the same climb-and-fall pair share the same power of 3.

The leftover part is a multiple of $2^({s}ᵣ + {f}ᵣ)$ times ${x}ᵣ + 1$. Since ${x}ᵣ + 1$ is divisible by 2 to the length of the next climb, the leftover is divisible by 2 to the position of the next switch. So in the 2-adic arithmetic of lesson 1, **${x} + 1$ is the signed sum over the switches, correct to as many binary digits as the position of the first switch left out.** That is lesson 1's "every pattern has a start", made into something we can compute.

## An example

Take ${x} = 7$. Its parities are 1 1 1 0 1 0 0 1 0 0 0 1, counting from step 0:

<p class="chain">7 → 11 → 17 → 26 → 13 → 20 → 10 → 5 → 8 → 4 → 2 → 1</p>

It switches at steps 3, 4, 5, 7, 8 and 11. Use the first two climbs and falls. Their switches are at 3 and 4, with three odd steps before them, and at 5 and 7, with four. The next switch is at 8, so dropping the leftover part leaves a congruence modulo $2^(8) = 256$:

$${x} + 1 ≡ (2^(3) − 2^(4))/3^(3) + (2^(5) − 2^(7))/3^(4) mod 256$$

Modulo 256 the reciprocal of 27 is 19 and the reciprocal of 81 is 177, which lesson 1's methods find. So the sum is $19 × (−8) + 177 × (−96) = −17,144$. Adding 67 × 256 gives 8, which is indeed $7 + 1$.

## Why this is what a search needs

A search usually knows how many odd steps it wants but not where the switches fall. The formula turns each choice of switch positions into the last few digits of a start, with nothing more than additions and multiplications by stored reciprocals. Two features matter later.

- **Only the switches below the bit size count.** If we only want starts below $2^({B})$, only switches at positions below ${B}$ affect ${x} + 1$ modulo $2^({B})$. A pattern whose first ${B}$ steps have few switches therefore fixes the start completely, and it can be checked directly.
- **The sum splits.** The terms from the first few climbs and falls can be computed on their own. The later terms all share a factor of 2 to the total length of the earlier falls. That split is the subject of [lesson 3](../meet-in-the-middle/).

<details class="try"><summary>Try it: one climb</summary><p class="q">What does the formula say when the pattern is a single climb of ${k}$ odd steps, with no switch visible?</p><p><span class="label">Answer</span>The sum is empty, so ${x} + 1$ is 0 modulo $2^({k})$. In other words ${x} + 1$ is a multiple of $2^({k})$, just as lesson 8 found.</p></details>

<details class="try"><summary>Try it: a start from its pattern</summary><p class="q">Find the start below 128 whose first seven parities are 1 1 0 1 0 0 1.</p><p><span class="label">Answer</span>The switches are at 2 and 3, after two odd steps, and at 4 and 6, after three. The next switch is at 7 or later, so work modulo 128: ${x} + 1 ≡ (2^(2) − 2^(3))/3^(2) + (2^(4) − 2^(6))/3^(3)$. Modulo 128 the reciprocals of 9 and 27 are 57 and 19. That gives $57 × (−4) + 19 × (−48) = −1,140$, which is 12 modulo 128. So ${x} = 11$, and indeed $11 → 17 → 26 → 13 → 20 → 10 → 5$.</p></details>

<details class="try"><summary>Try it: the shared power of 3</summary><p class="q">In the formula, why does the even-to-odd switch at the end of fall ${i}$ use $3^({s}ᵢ)$ and not $3^({s}ᵢ₊₁)$?</p><p><span class="label">Answer</span>Each switch is divided by 3 to the number of odd steps before it. All the odd steps before the end of fall ${i}$ are in the first ${i}$ climbs, and there are ${s}ᵢ$ of them. The next climb has not started yet.</p></details>

<div class="deeper"><span class="label">Going deeper</span><p>Gemini wrote the identity in this form for the five-climb searches behind 99 and 100 climbs, described on <a href="../../frontier/#from-99-to-100">the frontier</a>. <a href="../../map/">The map and its cycles</a> writes a cycle as a list of climbs and falls.</p></div>
