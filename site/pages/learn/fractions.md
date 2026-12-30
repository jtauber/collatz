---
title: Fractions that hug log₂ 3
section: Tutorial
lesson: true
order: 6
description: Continued fractions, mediants and the Stern–Brocot tree, and how to find the fraction with the smallest denominator in a narrow window. This is the tool behind every lower bound on the length of a cycle.
highlight: K N
---

## The question

Lesson 4 showed that a cycle gives a fraction ${N}/{K}$ just above $log₂ 3$, and lesson 5 that the fraction must be closer when the cycle's members are bigger. Suppose we know a narrow **window**, from $log₂ 3$ up to a little above it, that ${N}/{K}$ must lie in. Then ${K}$ is at least the smallest denominator of any fraction in the window. So the question becomes:

**Which fraction in a given window has the smallest denominator?**

Two old ideas answer it exactly.

## Continued fractions

Take $log₂ 3 = 1.5849625…$. Write down its whole part, 1. Take what is left, 0.5849625…, and turn it upside down: $1/0.5849625… = 1.7095112…$. Write down its whole part, 1, and repeat with what is left.

| number | whole part | left over |
|---|---|---|
| 1.5849625… | 1 | 0.5849625… |
| 1.7095112… | 1 | 0.7095112… |
| 1.4094208… | 1 | 0.4094208… |
| 2.4424745… | 2 | 0.4424745… |
| 2.2600167… | 2 | 0.2600167… |
| 3.8459060… | 3 | 0.8459060… |

The whole parts, $1, 1, 1, 2, 2, 3, 1, 5, 2, 23, …$, are the **continued fraction** of $log₂ 3$. They say how to build the number out of whole numbers and divisions:

$$log₂ 3 = 1 + 1/(1 + 1/(1 + 1/(2 + 1/(2 + …))))$$

Stopping after each term gives a fraction, called a **convergent**: $1/1$, $2/1$, $3/2$, $8/5$, $19/12$, $65/41$, $84/53$, $485/306$, and so on. Each comes from the two before it: multiply the last one's top and bottom by the next term, and add the top and bottom of the one before. So after $8/5$ and $19/12$, with next term 3, comes $(3 × 19 + 8)/(3 × 12 + 5) = 65/41$.

The convergents take turns above and below $log₂ 3$, and each is closer than any fraction with a smaller denominator. A large term, such as the 23 or the 55 that appears later, means that the convergent just before it is unusually good. In the last lesson's table a term shows up as a run of equal steps: the 5 after $84/53$ gives the five rows from $65/41$ to $485/306$, each adding 84 on top and 53 below.

## Mediants and the Stern–Brocot tree

There is a picture that holds all of this. The **mediant** of two fractions ${a}/{b}$ and ${c}/{d}$ is $({a} + {c})/({b} + {d})$: add the tops and add the bottoms. It always lies between the two.

Start with $1/1$ and $2/1$, which lie on either side of $log₂ 3$. Their mediant is $3/2 = 1.5$, which is below $log₂ 3$, so it replaces $1/1$ as the nearest fraction below. The next mediant, of $3/2$ and $2/1$, is $5/3 = 1.667$, which is above. Keep going, always taking the mediant of the nearest fraction found so far on each side:

{{diagram: stern-brocot}}

This path is part of the **Stern–Brocot tree**, which starts from $0/1$ and $1/0$ and puts the mediant between every pair of neighbours, over and over. Every positive fraction appears in it exactly once, in lowest terms. The fractions on the path to $log₂ 3$ are its convergents, which are filled in, and the fractions between them, which are not.

## The simplest fraction in a window

The tree answers the question. Every fraction below a point in the tree has a top and a bottom at least as big as those of the fraction at that point. So **the first fraction on the path that lands inside a window is the one with the smallest denominator in it.**

Take the window from $log₂ 3$ to 1.6. The path goes $2/1$ (too big), $3/2$ (too small), $5/3$ (too big), $8/5$ (exactly 1.6, so just outside), $11/7$ and $19/12$ (too small), then $27/17 = 1.588…$, which is inside. So no fraction with denominator less than 17 lies strictly between $log₂ 3$ and 1.6.

For windows just above $log₂ 3$, the answer is always one of the fractions on the right-hand side of the picture. As the window narrows, it steps through

$$2/1, 5/3, 8/5, 27/17, 46/29, 65/41, 149/94, 233/147, 317/200, 401/253, 485/306, …$$

This is why bounds on the size of a cycle move in jumps, and why every such bound on this site is the denominator of one of these fractions.

<details class="try"><summary>Try it: a mediant</summary><p class="q">Show that if ${a}/{b} < {c}/{d}$, with positive tops and bottoms, then the mediant $({a} + {c})/({b} + {d})$ lies between them.</p><p><span class="label">Answer</span>$({a} + {c})/({b} + {d}) − {a}/{b} = ({b}{c} − {a}{d})/({b}({b} + {d}))$, which is positive because ${a}/{b} < {c}/{d}$ means ${a}{d} < {b}{c}$. The other side works the same way.</p></details>

<details class="try"><summary>Try it: a narrower window</summary><p class="q">What is the fraction with the smallest denominator strictly between $log₂ 3$ and 1.586?</p><p><span class="label">Answer</span>$65/41 = 1.58537…$. The path continues past $27/17$ with $46/29 = 1.5862…$, which is just outside, and then $65/41$, which is inside.</p></details>

<details class="try"><summary>Try it: the next convergent</summary><p class="q">The term after the 3 in the continued fraction is 1. What is the convergent after $65/41$?</p><p><span class="label">Answer</span>$(1 × 65 + 19)/(1 × 41 + 12) = 84/53$, which is below $log₂ 3$.</p></details>

<div class="deeper"><span class="label">Going deeper</span><p><a href="../../fractions/">Fractions near log₂ 3</a> has the table of convergents, the one-sided approximations called semiconvergents, and how the programs walk the tree with exact arithmetic even though $log₂ 3$ is never known exactly.</p></div>
