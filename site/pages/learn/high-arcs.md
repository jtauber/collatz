---
title: Pigeonholes and high arcs
section: Searches
lesson: true
order: 7
description: Every cycle has a point where each stretch of climbs before it carries at least its fair share of odd steps. From there, envelopes show that most starts are high, and two cuts show that the low ones must sit close together.
highlight: n
---

## Where are the low starts?

[Lesson 5](../cost/) showed that low starts are expensive and high starts nearly free. To finish a bill like the one in that lesson, we need to know how many starts of a cycle can be low, and where they can be. This lesson gives two tools for that. Both are counting arguments of the pigeonhole kind: they say that something must happen somewhere, without saying where.

## A fair share

A cycle has ${m}$ climbs with ${K}$ odd steps in all, so the average climb has ${K}/{m}$ odd steps. Unless all climbs are equal, some are longer than average and some shorter. **There is always a point in the cycle where every stretch of climbs ending there has at least its fair share**: for each ${j}$ from 1 to ${m}$, the last ${j}$ climbs before that point have at least ${j}{K}/{m}$ odd steps.

To find the point, walk round the cycle keeping a running score. Each climb adds its number of odd steps and subtracts the average ${K}/{m}$. After a full circle the score is back where it started, because the climbs add up to exactly ${K}$. Stop where the score is highest. Any stretch of climbs ending there raised the score from its value at the start of the stretch to the highest value, so it carried at least the average.

For example, take five climbs with 1, 4, 1, 1 and 3 odd steps. Then ${K} = 10$ and the average is 2. The running score is 0, −1, 1, 0, −1 and back to 0, and it is highest after the second climb. Going back from there, the last 1, 2, 3, 4 and 5 climbs have 4, 5, 8, 9 and 10 odd steps. Each is at least 2, 4, 6, 8 and 10.

## Starts before the point are high

Combine this with an envelope from [lesson 4](../envelopes/). Suppose ${j}$ climbs from any start below $2^({B})$ contain at most ${E}({j})$ odd steps, and suppose ${E}({j}) < {j}{K}/{m}$. Then the start ${j}$ climbs before the point cannot be below $2^({B})$, because the ${j}$ climbs from it have too many odd steps.

Astra's newest argument shows how this goes. Lean has checked it, including the two searches it relies on. It considers a cycle of at most 105 climbs with, from the floor and the charge, at least 397,573,379 odd steps. A fair share is then over 3.78 million odd steps per climb. The envelope ${D}$ of lesson 4 allows at most 2,972,568 odd steps in any stretch of up to 62 climbs from below $2^(46)$. So the 62 starts before the point are all above $2^(46)$, and each costs at most 1/256. The rest form one arc, which costs at most ${C}({m} − 62)$. That brings the bound on Λ below 10 times $λ({A}, {B})$, the gap of the resisting shape, which is enough for [lesson 6](../small-gap/) to make its first jump. (Paper 1's route reaches 9 times at this point.)

## Two cuts

The second tool shows that the low starts must sit close together. Suppose ${d}$ is less than ${m}$, every ${d}$ consecutive starts include at least one below $2^({B})$, and $3{d} ≥ 2{m}$. Then we can choose two low starts that split the cycle into two arcs, each of at most ${d}$ climbs. One of the two arcs has at most ${h}$ climbs, where ${h}$ is ${m}/2$ rounded down. Each arc begins at a low start, so the envelope bounds its odd steps. Therefore

$${K} ≤ {E}({d}) + {E}({h})$$

If the envelope makes that impossible, the assumption was wrong: **some ${d}$ consecutive starts are all at least $2^({B})$.** Then the low starts all fit in the other ${m} − {d}$ positions. (When ${d}$ is ${m}$ or more, a single low start would give ${K} ≤ {E}({d})$, so the same inequality shows that every start is high.) Lean's version is `high_arc` in `TwoCuts.lean`. It needs no assumption that the envelope grows steadily, because a shorter arc can always be counted as a longer one.

For the resisting shape of lesson 5, Astra uses this at three thresholds. At most 6 starts are below $2^(46)$, at most 10 below $2^(49)$ and at most 13 below $2^(64)$. A further cut, using the nine-climb search of [lesson 3](../meet-in-the-middle/), shows that the starts below $2^(43)$ fit in four consecutive positions, so the charge ${C}(4)$ covers them. Those are the counts in lesson 5's bill. One detail is left for [lesson 8](../backwards/): each cut is made just before a climb that lands at a low start, and that climb is bounded backwards, not forwards.

<details class="try"><summary>Try it: find the point</summary><p class="q">Six climbs have 3, 1, 1, 2, 1 and 4 odd steps. Where is the point, and what are the stretches before it?</p><p><span class="label">Answer</span>${K} = 12$ and the average is 2. The running score is 0, 1, 0, −1, −1, −2, 0, highest after the first climb. Going back, the last 1 to 6 climbs have 3, 7, 8, 10, 11 and 12 odd steps, at least 2, 4, 6, 8, 10 and 12.</p></details>

<details class="try"><summary>Try it: two cuts by hand</summary><p class="q">A cycle has 7 climbs, and every 5 consecutive starts include a low one. Why can the cycle be split at two low starts into arcs of at most 5 climbs?</p><p><span class="label">Answer</span>Number the positions 0 to 6 from a low start. Positions 2 to 6 include a low start; take the first, at ${h}$. If ${h}$ is 5 or less, cutting at 0 and ${h}$ gives arcs of ${h}$ and $7 − {h}$ climbs, both from 2 to 5. If ${h} = 6$, positions 2 to 5 are all high, so the low start among positions 1 to 5 is at 1. Cutting at 1 and 6 gives arcs of 5 and 2. Lean's proof of the general case follows the same two steps.</p></details>

<details class="try"><summary>Try it: a smaller share</summary><p class="q">In Astra's argument, why does it help to know that ${K}$ is large?</p><p><span class="label">Answer</span>A larger ${K}$ means a larger fair share per climb, so the envelope falls below it for more values of ${j}$. More starts before the point are then known to be high, the bill shrinks, and the next jump of lesson 6 follows.</p></details>

<div class="deeper"><span class="label">Going deeper</span><p>Paper 1, Section 6.1, uses the same point, which it calls a profile endpoint (<code>paper/runs.md</code> in <a href="https://github.com/jtauber/collatz">the repository</a>). Astra's Lean proof that two table checks give 105 climbs is in <a href="https://github.com/jtauber/collatz/tree/main/collaboration/NineRise"><code>collaboration/NineRise/</code></a>, Gemini's Lean proof of those checks is in <a href="https://github.com/jtauber/collatz/tree/main/collaboration/NineCert"><code>collaboration/NineCert/</code></a>, and <a href="../../frontier/#from-101-to-106">the frontier</a> tells the story.</p></div>
