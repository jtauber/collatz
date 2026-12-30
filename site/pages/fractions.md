---
title: Fractions near log₂ 3
description: Why the cycle question becomes a question about fractions, and how continued fractions and the Stern–Brocot tree answer it exactly.
section: Methods
order: 2
highlight: q
---

<p class="gentle">New to this? <a href="../learn/powers/">Lessons 5 and 6</a> of the tutorial explain the main ideas of this page from the beginning.</p>

The product formula on [the previous page](../map/) shows that a cycle with ${K}$ odd members and ${N}$ members in all has ${N}/{K}$ a little above $log₂ 3$. If we know a window $(log₂ 3, log₂ 3 + {ε})$ that ${N}/{K}$ must lie in, the question "how small can ${K}$ be?" becomes a question about fractions: **what is the smallest denominator of a fraction in that window?**

This page is about answering that question exactly. The code is in `cycles/cf.py`.

## log₂ 3 is irrational

If $log₂ 3$ were a fraction ${p}/{q}$, then $2^({p}) = 3^({q})$. That is impossible, because the left side is even and the right side is odd. So no fraction equals $log₂ 3$, and the closer a fraction gets, the larger its denominator has to be. The question is how fast the denominators grow.

## Continued fractions

Write $log₂ 3 = 1.5849625007…$ as its whole part plus a remainder, invert the remainder, and repeat. The whole parts are the **continued fraction**:

$$log₂ 3 = [1; 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, 1, 4, 3, 1, 1, …]$$

Cutting it off after each term gives the **convergents** ${p}ₙ/{q}ₙ$. They obey the recurrence ${p}ₙ = {a}ₙ {p}ₙ₋₁ + {p}ₙ₋₂$, and the same for ${q}ₙ$:

| n | convergent | convergent − log₂ 3 |
|---|---|---|
| 0 | 1/1 | −0.585 |
| 1 | 2/1 | +0.415 |
| 2 | 3/2 | −0.085 |
| 3 | 8/5 | +0.015 |
| 4 | 19/12 | −1.6·10⁻³ |
| 5 | 65/41 | +4.0·10⁻⁴ |
| 6 | 84/53 | −5.7·10⁻⁵ |
| 7 | 485/306 | +4.8·10⁻⁶ |
| 8 | 1054/665 | −9.5·10⁻⁸ |
| 9 | 24727/15601 | +1.7·10⁻⁹ |
| 10 | 50508/31867 | −3.3·10⁻¹⁰ |
| 15 | 17087915/10781274 | +1.6·10⁻¹⁵ |

The convergents take turns on either side of $log₂ 3$. Each one is a **best approximation**: no fraction with a smaller denominator comes as close. A large term, such as 23 or 55, means the convergent before it is unusually good. That is why some cycle bounds jump so far at once.

Between consecutive convergents on the same side lie the **semiconvergents** $({p}ₙ₋₂ + {j}{p}ₙ₋₁)/({q}ₙ₋₂ + {j}{q}ₙ₋₁)$ for $1 ≤ {j} < {a}ₙ$. They are the best approximations **from one side**. A one-sided window like ours is exactly what they answer.

## The Stern–Brocot tree

There is a picture that holds all of this. Start with $0/1$ and $1/0$. Between any two neighbouring fractions ${p}/{q}$ and ${p}′/{q}′$, put their **mediant** $({p} + {p}′)/({q} + {q}′)$. Every positive fraction appears exactly once in the resulting tree, in lowest terms. To find a number, start at $1/1$ and go right when the number is bigger and left when it is smaller:

{{diagram: stern-brocot}}

The path for $log₂ 3$ goes right once, left once, right once, left twice, right twice, left three times, and so on. The lengths of these runs are the continued fraction. The convergents are the last fraction on each side before the path crosses to the other side. Every other fraction on the path is a semiconvergent.

## The simplest fraction in a window

The tree answers our question directly. Every fraction in a subtree has numerator and denominator at least as large as the fraction at its root. So the fraction with the smallest denominator in an interval is the **first fraction on the path that lands inside the interval**. It also has the smallest numerator.

For a window $(log₂ 3, log₂ 3 + {ε})$ that sits just above $log₂ 3$, the first fraction to land in it is one of the semiconvergents or convergents **above** $log₂ 3$: the ones on the right-hand side of the diagram. As ${ε}$ shrinks, the answer steps down this list:

$$2/1, 5/3, 8/5, 27/17, 46/29, 65/41, 149/94, 233/147, 317/200, 401/253, 485/306, 1539/971, …$$

That is why lower bounds on cycle length move in jumps, and why every bound in this repository is a denominator of $log₂ 3$'s upper approximations.

There is one subtlety. ${N}/{K}$ might not be in lowest terms. Its reduced form ${N}′/{K}′$ lies in the same window, so ${K} ≥ {K}′ ≥$ the smallest denominator, and the bound still holds.

## Doing it rigorously

`simplest_between(lo, hi)` walks the Stern–Brocot path with exact rational arithmetic, one continued-fraction term at a time (Hercher's Lemma 22). $log₂ 3$ is irrational, so the code never has it exactly. Instead it has rational numbers ${δ}₁ < log₂ 3 < {δ}₂$, and an interval for ${ε}$ too, all certified (see [certainty](../certainty/)). `min_denominator_above_delta` walks the **enlarged** window from ${δ}₁$ to ${δ}₂ + {ε}$, which certainly contains the true one. So its answer is a rigorous lower bound. It then walks the **shrunken** window from ${δ}₂$ to ${δ}₁ + {ε}$. If both walks give the same fraction, the bound is exactly the smallest denominator, not just a lower bound. The bounds quoted on these pages are all exact in this sense.

The same machinery enumerates **all** lattice points $({K}, {N})$ with $0 < {N} − {K}log₂ 3 < {η}$ and ${K}$ below some limit (`strip_points`). That is the search space for the [m-cycle](../m-cycles/) results.
