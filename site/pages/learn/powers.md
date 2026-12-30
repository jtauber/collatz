---
title: Powers of 2 and 3
section: Tutorial
lesson: true
order: 5
description: No power of 2 equals a power of 3, but some come close, and how close they can come decides how long a cycle must be. Musicians met the same near misses long ago.
highlight: K N
---

## They never meet

A power of 2 is even and a power of 3 is odd, so $2^({N}) = 3^({K})$ is impossible for any positive ${N}$ and ${K}$.

That has a consequence for $log₂ 3$. If it were a fraction ${p}/{q}$, then $2^({p}/{q}) = 3$, and raising both sides to the power ${q}$ would give $2^({p}) = 3^({q})$. So $log₂ 3$ is not a fraction: it is **irrational**. Its decimal digits, 1.5849625007…, go on for ever without repeating.

## Near misses

Powers of 2 and 3 can still come close. The product formula of the last lesson needs $2^({N})$ to be just *above* $3^({K})$, so here are the powers of 2 that come closest to a power of 3 from above, each the best for any ${K}$ up to that size.

| ${N}$ | ${K}$ | $2^({N})/3^({K})$ |
|---|---|---|
| 2 | 1 | 1.333 |
| 5 | 3 | 1.185 |
| 8 | 5 | 1.053 |
| 27 | 17 | 1.039 |
| 46 | 29 | 1.025 |
| 65 | 41 | 1.0115 |
| 149 | 94 | 1.0094 |
| 233 | 147 | 1.0073 |
| 317 | 200 | 1.0052 |
| 401 | 253 | 1.0031 |
| 485 | 306 | 1.0010 |

The ratios creep towards 1, but slowly and unevenly: sometimes they fall in a few big jumps, and sometimes in a run of small, even steps, as from 65 to 485. By $2^(485)$ they are within about a tenth of a percent of $3^(306)$. Exactly when those jumps happen is the subject of the next lesson.

## An old story from music

Musicians have known these near misses for more than two thousand years. Raising a note by an **octave** doubles its frequency. Raising it by a **perfect fifth** multiplies the frequency by 3/2. Go up twelve fifths and you almost, but not quite, arrive seven octaves up:

$$(3/2)^(12) ≈ 129.75, but 2^(7) = 128$$

Multiplying out, $3^(12) = 531,441$ is just above $2^(19) = 524,288$. The gap between them, a ratio of about 1.0136, is called the **Pythagorean comma**, and it is the reason a piano has twelve notes to the octave: $19/12 = 1.5833$ is very close to $log₂ 3$. Tuning systems with 41 and 53 notes to the octave have been proposed for the same reason, since $65/41$ and $84/53$ are closer still.

That near miss has 3 on top: $2^(19)$ is just *below* $3^(12)$. For a cycle, it is no use. A cycle needs ${N}/{K}$ above $log₂ 3$, and the best power of 2 above $3^(12)$ is $2^(20)$, nearly twice as big. Near misses from below and from above take turns, and only those from above matter here.

## Why this decides the size of a cycle

Put this together with the product formula. Suppose every odd member of a cycle is bigger than some number ${X}$. Then every factor $1 + 1/(3{n}ᵢ)$ is less than $1 + 1/(3{X})$, and the ratio $2^({N})/3^({K})$, which is their product, is squeezed between 1 and $(1 + 1/(3{X}))^({K})$.

If ${X}$ is huge, that is an incredibly narrow squeeze. The table shows that for small ${K}$, no power of 2 fits: the best ones miss by far too much. Only a power of 3 with a large exponent can have a power of 2 that close above it. So **a cycle whose members are all large must have many odd members.** [Lesson 7](../size/) puts in the numbers, after the next lesson finds the right tool.

<details class="try"><summary>Try it: never equal</summary><p class="q">Can $2^({N})$ ever equal $3^({K}) × 5$? What about $2^({N}) = 3^({K}) × 4$?</p><p><span class="label">Answer</span>The first is impossible for any ${N} ≥ 1$: the right side is odd. The second happens exactly when ${K} = 0$ and ${N} = 2$: the left side has no factor 3, so ${K}$ must be 0.</p></details>

<details class="try"><summary>Try it: which is bigger?</summary><p class="q">Which is bigger, $2^(8)$ or $3^(5)$? And by what ratio?</p><p><span class="label">Answer</span>$2^(8) = 256$ and $3^(5) = 243$, a ratio of about 1.053. That is the third row of the table. Musicians call it the Pythagorean limma.</p></details>

<div class="deeper"><span class="label">Going deeper</span><p><a href="../../fractions/#log2-3-is-irrational">Fractions near log₂ 3</a> starts from the same two facts: $log₂ 3$ is irrational, and its best approximations decide everything.</p></div>
