---
title: From a small gap to a big cycle
section: Searches
lesson: true
order: 6
description: Two neighbouring fractions with a cross product of 1 turn an upper bound on the gap into a lower bound on the number of odd steps, one convergent at a time.
highlight: n
---

## Two facts to play against each other

As in [lesson 9](../few-climbs/) of the first tutorial, a cycle with ${N}$ steps, ${K}$ of them odd, has a gap

$$Λ = {N} ln 2 − {K} ln 3$$

which is positive and adds up what its odd members cost, as in [lesson 5](../cost/). That lesson's methods bound Λ from above: if the starts are high, Λ is tiny. This lesson turns a small Λ into a large ${K}$. Then a large ${K}$ forces more of the starts to be high, which makes the bound on Λ smaller still. Repeating this pushes ${K}$ up in jumps.

## Two neighbouring fractions

Write $λ({a}, {b}) = {a} ln 2 − {b} ln 3$ for any pair of whole numbers. Take two pairs $({A}, {B})$ and $({C}, {D})$ with these properties:

- they are on opposite sides of the line: $λ({A}, {B}) > 0$ and $λ({C}, {D}) < 0$;
- their cross product is 1: ${A}{D} − {B}{C} = 1$.

Neighbouring convergents of $log₂ 3$ always have both properties, as in [lesson 6](../fractions/) of the first tutorial. For example $({A}, {B}) = (8, 5)$ and $({C}, {D}) = (19, 12)$: $8 × 12 − 5 × 19 = 1$, $λ(8, 5) ≈ 0.0521$ and $λ(19, 12) ≈ −0.0136$.

Because the cross product is 1, every pair $({N}, {K})$ can be written in exactly one way as

$$({N}, {K}) = {u}({A}, {B}) + {v}({C}, {D})$$

with integers ${u} = {N}{D} − {K}{C}$ and ${v} = {A}{K} − {B}{N}$, which may be negative. And λ is additive, so

$$Λ = {u} λ({A}, {B}) + {v} λ({C}, {D})$$

## The jump

Now suppose that $Λ < λ({A}, {B})$. Which ${u}$ and ${v}$ are possible?

- If ${v} ≤ 0$, the second term is not negative. Since ${N} = {u}{A} + {v}{C}$ is positive, ${u}$ must be at least 1, so $Λ ≥ λ({A}, {B})$. That is ruled out.
- So ${v} ≥ 1$. The second term is then negative, and Λ is positive, so ${u}$ is at least 1 as well.

Then ${K} = {u}{B} + {v}{D} ≥ {B} + {D}$. **A gap smaller than $λ({A}, {B})$ forces at least ${B} + {D}$ odd steps.** Here ${B} + {D}$ is the denominator of the fraction $({A} + {C})/({B} + {D})$, which lies between the two. With neighbouring convergents of $log₂ 3$, each use of the argument moves ${K}$ past the next fraction in a sequence that closes in on $log₂ 3$, roughly one convergent at a time.

The convergents grow very unevenly. Their denominators run 1, 1, 2, 5, 12, 41, 53, 306, 665, 15,601, …, and much later 397,573,379, then 6,189,245,291 and 6,586,818,670, then 65,470,613,321 and 137,528,045,312. A single step can multiply ${K}$ by almost ten.

## Allowing for multiples

Sometimes the bound on Λ is not quite below $λ({A}, {B})$, but below a small multiple ${R} λ({A}, {B})$. Suppose also that ${D}$ is at least $({R} − 1){B}$. A negative ${v}$ is still impossible: then ${u}{B} = {K} − {v}{D}$ is more than ${D}$, which is at least $({R} − 1){B}$, so ${u} ≥ {R}$ and Λ would be at least ${R} λ({A}, {B})$. So either ${v} ≥ 1$, and ${K} ≥ {B} + {D}$ as before, or ${v} = 0$ and ${u} < {R}$. In the second case $({N}, {K})$ is exactly ${u}$ times $({A}, {B})$. That fixes the numbers of steps and odd steps; it does not mean the cycle repeats a shorter one. If ${u} ≥ 2$, the cycle has at least $2{B}$ odd steps, and that larger ${K}$ gives a smaller bound on Λ, which finishes it off. Lean's version of this is `jump_or_multiple` in `Shapes.lean`.

## The one shape left

In Paper 1 the jumps run like this. The floor at $2^(38)$ and the charge of lesson 5 give ${K} ≥ 397,573,379$. With that, the methods of [lesson 7](../high-arcs/) bring the bound on Λ below $9λ({A}, {B})$, where

$$({A}, {B}) = (10,439,860,591, 6,586,818,670)$$

is a convergent of $log₂ 3$. Its neighbour is $({C}, {D}) = (103,768,467,013, 65,470,613,321)$. That leaves three cases.

- $({N}, {K})$ is $2({A}, {B})$, $3({A}, {B})$, and so on up to $8({A}, {B})$. These have at least $2{B}$ odd steps, and a second test with that larger ${K}$ rules them out.
- ${K} ≥ {B} + {D} = 6,586,818,670 + 65,470,613,321 = 72,057,431,991$. From there the jumps continue until ${K}$ would have to exceed the upper bound from Baker's method, in [lesson 9](../few-climbs/) of the first tutorial. So no such cycle exists.
- $({N}, {K})$ is exactly $({A}, {B})$. Then Λ is exactly $λ({A}, {B})$, and there is nothing to jump over.

The last case is the resisting shape of lesson 5. It is why that lesson's bill had to come in below $2^(38)λ({A}, {B}) = 2.78262…$.

<details class="try"><summary>Try it: splitting a pair</summary><p class="q">Write $(27, 17)$ as ${u}(8, 5) + {v}(19, 12)$.</p><p><span class="label">Answer</span>${u} = 27 × 12 − 17 × 19 = 1$ and ${v} = 8 × 17 − 5 × 27 = 1$. So $(27, 17) = (8, 5) + (19, 12)$, and indeed $λ(27, 17) = λ(8, 5) + λ(19, 12) ≈ 0.0386$.</p></details>

<details class="try"><summary>Try it: the trivial cycle</summary><p class="q">The cycle $1 → 2 → 1$ of the shortcut map has ${N} = 2$ and ${K} = 1$. What is Λ, and is it below $λ(8, 5)$?</p><p><span class="label">Answer</span>$Λ = 2 ln 2 − ln 3 = ln(4/3) ≈ 0.288$, which is the cost $ln(1 + 1/3)$ of its one odd member. It is far above $λ(8, 5) ≈ 0.052$, so the jump says nothing. Low members make Λ large, which is why the floor matters.</p></details>

<details class="try"><summary>Try it: the first jump</summary><p class="q">What is the smallest ${K}$ for which some ${N}$ gives $0 < Λ < λ(8, 5)$?</p><p><span class="label">Answer</span>The jump says ${K} ≥ 5 + 12 = 17$, and 17 is attained: $λ(27, 17) ≈ 0.0386$. For each smaller ${K}$, the best ${N}$ is the smallest one that makes Λ positive, and in every case that Λ is at least $λ(8, 5)$.</p></details>

<div class="deeper"><span class="label">Going deeper</span><p>Paper 1, Section 5.1, gives every jump with its bound on Λ (<code>paper/runs.md</code> in <a href="https://github.com/jtauber/collatz">the repository</a>). <a href="../../frontier/#one-shape-left">The frontier</a> tells how the resisting shape was found.</p></div>
