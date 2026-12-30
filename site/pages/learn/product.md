---
title: Going round a cycle
section: Tutorial
lesson: true
order: 4
description: Multiplying the step-by-step growth round a cycle gives one exact equation, and logarithms turn it into a statement about the number log₂ 3.
highlight: K N
---

## Growth factors

Each step multiplies the current number by some factor: the next number divided by this one, ${T}({n})/{n}$.

- For an even ${n}$, the factor is exactly 1/2.
- For an odd ${n}$, the factor is $(3{n} + 1)/(2{n})$. That is 3/2 times $1 + 1/(3{n})$, a number a little bigger than 1.

Go once round a cycle, multiplying all the factors together. Every member is divided by itself once and multiplied by itself once, so everything cancels and the answer is exactly 1. For instance, round the $3{n} − 1$ cycle $5 → 7 → 10 → 5$,

$$7/5 × 10/7 × 5/10 = 1$$

## The equation every cycle satisfies

Now write each factor out. There are ${L}$ factors of 1/2, and ${K}$ factors of 3/2 times $1 + 1/(3{n})$, one for each odd member ${n}$. Multiply them all, set the result equal to 1, and tidy up:

{{derivation: product}}

$$2^({N}) = 3^({K}) ∏ (1 + 1/(3{n}ᵢ))$$

The symbol ∏ means "multiply together", here over all the odd members ${n}ᵢ$ of the cycle. This **product formula** is the starting point of almost everything that follows.

Check it on $1 → 2 → 1$. There ${K} = 1$, ${N} = 2$, and the odd member is 1. The right-hand side is $3 × (1 + 1/3) = 4$, which is $2^(2)$, as it should be.

## What it says

Every factor $1 + 1/(3{n})$ is a little more than 1. So $2^({N})$ is a little more than $3^({K})$. And the bigger the members, the closer each factor is to 1, so the closer $2^({N})$ must be to $3^({K})$. A cycle whose members are all huge needs a power of 2 that only just beats a power of 3.

The formula also shows again that a cycle needs both kinds of step. With no odd members the product is empty and $2^({N}) = 1$, so ${N} = 0$. With no even members ${N} = {K}$, and $2^({K})$ would have to be more than $3^({K})$, which is impossible.

## Logarithms

The **logarithm to base 2** of a number ${x}$, written $log₂ {x}$, is the power you must raise 2 to in order to get ${x}$. So $log₂ 8 = 3$, because $2^(3) = 8$, and $log₂ 3$ is about 1.585, because $2^(1.585)$ is about 3.

Logarithms turn multiplication into addition, and powers into multiples: $log₂ 3^({K}) = {K} log₂ 3$. Taking $log₂$ of both sides of the product formula gives

$${N} = {K} log₂ 3 + (something small and positive)$$

Divide by ${K}$:

$${N}/{K} = log₂ 3 + (something smaller still)$$

**So every cycle gives a fraction ${N}/{K}$ just above $log₂ 3 = 1.5849625…$**, and the bigger the cycle's members, the closer the fraction. That turns a question about cycles into a question about fractions. The next three lessons answer it.

<details class="try"><summary>Try it: a cycle of 3n − 1</summary><p class="q">For $3{n} − 1$ the factor of an odd step is 3/2 times $1 − 1/(3{n})$, so the product formula becomes $2^({N}) = 3^({K}) ∏ (1 − 1/(3{n}ᵢ))$. Check it on $5 → 7 → 10 → 5$.</p><p><span class="label">Answer</span>${K} = 2$, ${N} = 3$, and the odd members are 5 and 7. The right-hand side is $9 × 14/15 × 20/21 = 8 = 2^(3)$. For this map ${N}/{K}$ comes out just *below* $log₂ 3$: here it is 3/2.</p></details>

<details class="try"><summary>Try it: a cycle of 5n + 1</summary><p class="q">What does the product formula say for the $5{n} + 1$ map? Check it against the cycle from 13, which has ${K} = 3$ and ${N} = 7$.</p><p><span class="label">Answer</span>The odd factor is 5/2 times $1 + 1/(5{n})$, so $2^({N}) = 5^({K}) ∏ (1 + 1/(5{n}ᵢ))$, and ${N}/{K}$ is just above $log₂ 5 ≈ 2.3219$. Here $2^(7) = 128$ is just above $5^(3) = 125$, and $7/3 ≈ 2.333$.</p></details>

<details class="try"><summary>Try it: a logarithm</summary><p class="q">Between which two whole numbers does $log₂ 100$ lie?</p><p><span class="label">Answer</span>Between 6 and 7, because $2^(6) = 64$ and $2^(7) = 128$.</p></details>

<div class="deeper"><span class="label">Going deeper</span><p><a href="../../map/#the-product-formula">The product formula</a> on the research pages, and the sentence-by-sentence argument <a href="../../explore/why-cycles-are-long.html">why a Collatz cycle would have to be enormous</a>, which starts from it.</p></div>
