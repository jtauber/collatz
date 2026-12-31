---
title: Heights and envelopes
section: Searches
lesson: true
order: 4
description: How a search result about a few climbs becomes a bound on any number of climbs, by measuring numbers in 306ths of a bit and passing from one result to the next.
highlight: n
---

## Caps that allow exceptions

[Lesson 12](../frontier/) of the first tutorial introduced **caps**: from any odd start below $2^({B})$, the next ${r}$ climbs contain at most ${P}$ odd steps. Searches like the one in [lesson 3](../meet-in-the-middle/) prove caps. A cap is only used on a cycle that avoids 1. So a cap may have exceptions, as long as every exception reaches 1. Three caps of this kind are used in the newest arguments:

| starts below | next climbs | odd steps at most | exceptions |
|---|---|---|---|
| $2^(46)$ | 7 | 59 | 3,185 starts, all reaching 1 (lesson 3) |
| $2^(49)$ | 3 | 47 | starts listed by a search, all reaching 1 |
| $2^(74)$ | 5 | 90 | five starts, all reaching 1 |

Allowing exceptions makes caps much tighter. Without them, the first row would need a price of 74, the most odd steps any start below $2^(46)$ actually has.

## Heights, briefly

Lesson 12 measured numbers by **height**, in units of 1/306 of a bit. A start ${x}$ has height at most ${h}$ when ${x} + 1 ≤ 2^({h}/306)$. So every start below $2^({B})$ has height at most $306{B}$. One odd step adds at most 179 units, and the halving after a climb takes away at least 305 for any number of at least 1,024. On a cycle that avoids 1, every number is far larger than that, because every start below $2^(38)$ reaches 1. So after a block of ${r}$ climbs with at most ${P}$ odd steps, the next start has height at most

$${h} + 179{P} − 305{r}$$

Why 306? Each odd step multiplies ${x} + 1$ by exactly 3/2, and $log₂(3/2) = 0.5849625…$ bits. In 306ths of a bit that is $178.9985…$ units, just under 179, so rounding up costs almost nothing. The fraction 179/306 is a convergent of $log₂(3/2)$, in the sense of [lesson 6](../fractions/). That makes it the best rounding available with a denominator of that size. In whole numbers the claim is that $3^(306) < 2^(485)$, which a computer checks at once.

## Envelopes

A cap covers a few climbs. An argument about cycles needs a bound for any number of climbs. An **envelope** for $2^({B})$ is a list of numbers ${E}(1), {E}(2), {E}(3), …$ such that any ${j}$ consecutive climbs from a start below $2^({B})$ contain at most ${E}({j})$ odd steps, on any cycle that avoids 1.

Envelopes are built by passing from one result to the next. Suppose a cap says that ${r}$ climbs from below $2^({B})$ contain at most ${P}$ odd steps. Suppose also that the start after them has height at most $306{B}′$, and that ${E}′$ is an envelope for $2^({B}′)$. Then

$${E}({j}) = {P} + {E}′({j} − {r})$$

is an envelope for $2^({B})$. The first ${r}$ climbs cost at most ${P}$, and the rest start low enough for ${E}′$. If ${j}$ is less than ${r}$, the cap still covers the whole block, because fewer climbs never contain more odd steps. Read ${j} − {r}$ as 0 in that case, with ${E}′(0) = 0$.

## A chain from 46 bits to 122

Astra's newest arguments use the following chain, where ${W}$ is an envelope for $2^(122)$. ${W}$ is itself a long chain of caps from [Paper 1](../../papers/#paper-1), and it allows at most 2,972,419 odd steps in the first 50 climbs.

| envelope | for starts below | built from | exit height | room to spare |
|---|---|---|---|---|
| ${Z}({j}) = 90 + {W}({j} − 5)$ | $2^(74)$ | the five-climb cap | 37,229 | 103 units below $306 × 122$ |
| ${D}({j}) = 59 + {Z}({j} − 7)$ | $2^(46)$ | the seven-climb cap | 22,502 | 142 units below $306 × 74$ |
| ${A}({j}) = 47 + {Z}({j} − 3)$ | $2^(49)$ | the three-climb cap | 22,492 | 152 units below $306 × 74$ |

Each exit height is $306{B} + 179{P} − 305{r}$. For the seven-climb cap, for example, it is $306 × 46 + 179 × 59 − 305 × 7 = 22,502$. That is below $306 × 74 = 22,644$, so the next start is below $2^(74)$, where ${Z}$ applies.

The margins are small. With a price of 60 instead of 59, the seven-climb cap would exit 37 units too high, and the chain would break. The search of lesson 3 found exactly the price that fits.

## Lower is not always cheaper

The envelope for a lower threshold is not always smaller. For one to five climbs, with ${E}′(0) = 0$ as above, ${D}$ allows 59 odd steps and ${Z}$ allows 90. (Lean's own versions keep larger constants for very short blocks, which only makes them weaker there.) But ${W}$ allows the same 2,972,419 odd steps for anything up to 50 climbs, so from 13 to 55 climbs ${D}({j}) = 59 + {Z}({j} − 7)$ is exactly 59 more than ${Z}({j})$. When a start is below both thresholds, an argument may use whichever envelope is smaller for each ${j}$. Astra's notes write this as $min({D}, {Z})$ or $min({A}, {Z})$, since every start below $2^(46)$ is also below $2^(74)$.

<details class="try"><summary>Try it: six climbs</summary><p class="q">The six-climb version of the test says that six climbs from below $2^(45)$ contain at most 59 odd steps, apart from starts that reach 1. Does it also lead into ${Z}$?</p><p><span class="label">Answer</span>Yes: $306 × 45 + 179 × 59 − 305 × 6 = 22,501$, which is 143 units below $306 × 74$.</p></details>

<details class="try"><summary>Try it: the nine-climb entry</summary><p class="q">Astra's nine-climb test shows that, under its conditions, nine climbs from below $2^(43)$ contain at most 68 odd steps. Where does the next start land?</p><p><span class="label">Answer</span>At height at most $306 × 43 + 179 × 68 − 305 × 9 = 22,585$. That is 59 units below $306 × 74$, so ${J}({j}) = 68 + {Z}({j} − 9)$ is an envelope for those starts.</p></details>

<details class="try"><summary>Try it: the best price</summary><p class="q">What is the largest price ${P}$ for seven climbs from below $2^(46)$ that still lets the chain continue with ${Z}$?</p><p><span class="label">Answer</span>We need $14,076 + 179{P} − 2,135 ≤ 22,644$, so $179{P} ≤ 10,703$ and ${P} ≤ 59$. The test's price of 59 is exactly the largest that works.</p></details>

<div class="deeper"><span class="label">Going deeper</span><p>Paper 1 builds the envelope for $2^(122)$ in Sections 3.3 and 4, with the full height chain in its Appendix A (<code>paper/runs.md</code> in <a href="https://github.com/jtauber/collatz">the repository</a>). <a href="../../frontier/">The frontier</a> shows which caps each bound uses.</p></div>
