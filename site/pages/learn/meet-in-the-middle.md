---
title: Meet in the middle
section: Searches
lesson: true
order: 3
description: Splitting the formula of lesson 2 into two halves, sorting one half, and looking the other up, so that hundreds of trillions of pairs never have to be tried.
highlight: n
---

## A search too big to do directly

Here is a real question from this project. Which odd starts below $2^(46)$ have at least 60 odd steps in their first seven climbs? One of Astra's newest arguments needs to know that every such start reaches 1. Then on a cycle, which never reaches 1, seven climbs from below $2^(46)$ contain at most 59 odd steps. [Lesson 4](../envelopes/) shows how bounds like that are used. (Lean has checked Astra's argument, given that this search and one other missed nothing. Proving that in Lean is the step still to come, so the site counts the result only as conditional: see [the frontier](../../frontier/#toward-105).)

There are about 35 trillion odd starts below $2^(46)$. Following each one for seven climbs would take days of computing. Listing the patterns instead is no better. A qualifying pattern has up to thirteen switches, spread over a hundred or so steps, and there are far too many ways to place them. The way out is to split each pattern in two and handle the halves separately.

## Splitting the sum

Lesson 2 wrote ${x} + 1$ as a sum with one term for each switch. Cut it after the first three climbs and falls:

$${x} + 1 = {L} + 2^({f}){R}$$

- The **left half** ${L}$ is the sum of the six terms from the first three climbs and falls. Here ${f} = {l}₁ + {l}₂ + {l}₃$ is the number of halvings in those three falls.
- The **right half** ${R}$ is the sum of the later terms, divided by $2^({f})$. Every later switch is at position ${s}ᵢ + {f}ᵢ₋₁$ or ${s}ᵢ + {f}ᵢ$, which is ${f}$ plus a number that does not depend on the first three falls. So ${R}$ depends only on the later climbs and falls, measured from where the third fall ends.

The two halves can be listed separately. Every left half has its six switches below position 46. There are 8,145,060 ways to place them. Every right half is a choice of up to six more switch positions, and there are 68,543,140 of those. That list is a little larger than it needs to be, which is safe: it can only add candidates. Trying every pair would mean $5.6 × 10^(14)$ combinations, nearly a week of computing even at a billion a second. The method below takes 11 seconds.

## What a match looks like

Which pairs fit together? Every start we want has ${s}₇ ≥ 60$, and each of the falls 4, 5 and 6 has at least one halving. So the formula is exact modulo $2^(63 + {f})$, and after dividing by $2^({f})$ the right half matters only modulo $2^(63)$.

Now use the size of the start. A start on this branch has ${x} + 1 < 2^(46)$: the only odd start with ${x} + 1 = 2^(46)$ is odd for its first 46 steps, has no switches there, and is checked directly. So the digits of ${x} + 1$ above the last ${f}$ form a number below $2^(46 − {f})$. Those digits are the left half's digits above the last ${f}$, plus ${R}$. Call the left half's part ${L}′$. Then a match needs

$$({L}′ + {R}) mod 2^(63) < 2^(46 − {f})$$

So for each left half, the right halves that fit lie in **one interval** of width $2^(46 − {f})$ among the $2^(63)$ possible values, which may wrap round from the top to 0. Most intervals are empty.

## Sort once, look up many times

Finding the right halves in an interval is like finding words in a dictionary between two given words. Sort the 68.5 million right halves once. Then, for each left half, a binary search finds the start of its interval in about 26 comparisons, and we read off the entries until the interval ends. The work is roughly the size of each list, not their product.

In today's run that produced 4,858,179 candidate pairs. Each was turned back into a start and followed forward, step by step, for seven climbs, and 2,900 different starts passed. The direct checks of the next section found 336, and 51 of those were also among the 2,900. Together that is exactly $2,900 + 336 − 51 = 3,185$ starts, and every one of them reaches 1.

## Why the answer can be trusted

A search like this has two ways to go wrong. It can report a start that does not qualify, or it can miss one that does.

- **Nothing false gets through.** Every candidate is checked by following the real map forward, so a mistake in the halves can only add candidates that are then thrown away.
- **Nothing is missed** if two things hold. First, every qualifying start must fall into one of the cases. A start whose first 46 steps have fewer than six switches has no full left half, but then those few switches fix the start completely, as lesson 2 showed, so those patterns are checked directly. Second, no right half that a qualifying start could have may be left out of the list. The program lists every choice of positions, with no shortcuts. A right half can also rebuild a start whose real switches are not the chosen ones. That is how the join found 51 starts that the direct checks also found, and it does no harm, since every candidate is followed forward.

As further checks, the program is compared with brute force at small sizes, where every start can be followed. And two programs written separately agree: Astra's in Python, which joins by buckets, and Claude's in C, which joins by sorting. Both find exactly the same 3,185 starts.

The same idea gives Astra's nine-climb test, which adds conditions on where the climbs go: exactly 21 starts below $2^(43)$ qualify, and all reach 1. It also gives the five-climb results behind 99 and 100 climbs, which Gemini built. The project `LeeMarshall1113/collatz-m-cycles` uses a sorted join of two lists in its own cycle searches.

<details class="try"><summary>Try it: a small join</summary><p class="q">One list has 3, 17 and 40, and another has 90, 5, 64 and 31. Which pairs, one from each list, add up to a number from 70 to 79?</p><p><span class="label">Answer</span>Sort the second list: 5, 31, 64, 90. For 3 we need 67 to 76, and there is nothing there. For 17 we need 53 to 62, and there is nothing there either. For 40 we need 30 to 39, which gives 31. So the only pair is $40 + 31 = 71$. Three lookups did the work of twelve additions.</p></details>

<details class="try"><summary>Try it: how wide?</summary><p class="q">A left half has ${f} = 10$. How wide is its interval, and how many of the 68.5 million right halves would you expect in it if they were spread evenly?</p><p><span class="label">Answer</span>The width is $2^(36)$ out of $2^(63)$, a fraction $2^(−27)$. So we expect $68.5 × 10^(6)/2^(27)$, which is about 0.5. Most left halves find nothing at all.</p></details>

<details class="try"><summary>Try it: the modulus</summary><p class="q">Why is the formula exact modulo $2^(63 + {f})$ for every start we want?</p><p><span class="label">Answer</span>Lesson 2's formula through six climbs and falls is exact to the position of the next switch, which is where climb 7 ends: step ${s}₇ + {f}₆$. That is at least $60 + {f} + 3$, because ${s}₇ ≥ 60$ and falls 4, 5 and 6 add at least one halving each to the ${f}$ from the first three.</p></details>

<div class="deeper"><span class="label">Going deeper</span><p>Claude's programs for this search, with their results and a script that rechecks every number in this series, are in <a href="https://github.com/jtauber/collatz/tree/main/collaboration/ClaudeRiseCheck"><code>collaboration/ClaudeRiseCheck/</code></a>. <a href="../../frontier/">The frontier</a> describes the five-climb searches.</p></div>
