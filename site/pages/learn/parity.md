---
title: Odd and even steps
section: Tutorial
lesson: true
order: 2
description: A shortcut that halves after every odd step, the record of which steps were odd, and why the first few steps depend only on the last few binary digits.
highlight: n
---

## A shortcut

The last exercise showed that an odd step is always followed by a halving. So we lose nothing by doing both at once. The **shortcut map** ${T}$ does exactly that:

- if ${n}$ is even, ${T}({n}) = {n}/2$;
- if ${n}$ is odd, ${T}({n}) = (3{n} + 1)/2$.

Under ${T}$, 7 goes

<p class="chain">7 → 11 → 17 → 26 → 13 → 20 → 10 → 5 → 8 → 4 → 2 → 1</p>

in 11 steps instead of 16. It visits the same numbers as before, except the even numbers that come straight after an odd step. So it reaches 1 exactly when the original rule does, and it has the same cycles, minus those even numbers. Under ${T}$ the loop at the bottom is $1 → 2 → 1$.

Almost all the research on cycles uses ${T}$, and so does the rest of this tutorial. From now on, a **step** means a step of ${T}$.

## Bigger or smaller

Each step changes the size of the number by a fairly predictable factor.

- An even step multiplies by exactly 1/2.
- An odd step gives $(3{n} + 1)/2 = (3/2){n} + 1/2$, so it multiplies by a little more than 3/2.

Suppose that odd and even steps came in equal numbers, like heads and tails. Then each pair of steps would multiply the number by about $(3/2) × (1/2) = 3/4$, so on average the number would shrink. That is the simplest reason to believe the conjecture. It is not a proof, because nothing forces the steps to behave like coin tosses. But [lesson 10](../density/) shows that, in a precise sense, they almost always do.

## Parity vectors

Write 1 for each odd step and 0 for each even one. The resulting string is the trajectory's **parity vector**. For 7 it is

$$1 1 1 0 1 0 0 1 0 0 0$$

because 7, 11 and 17 are odd, 26 is even, 13 is odd, and so on. The box shows the parity vector of any start you choose.

{{widget: shortcut}}

## The last digits decide

Here is a surprise. Take the first three steps of every number from 8 to 23, and write down only their parities.

<table class="parities">
<tbody>
<tr><th scope="row">start</th><th>8</th><th>9</th><th>10</th><th>11</th><th>12</th><th>13</th><th>14</th><th>15</th></tr>
<tr><th scope="row">first three parities</th><td>000</td><td>101</td><td>010</td><td>110</td><td>001</td><td>100</td><td>011</td><td>111</td></tr>
<tr><th scope="row">start</th><th>16</th><th>17</th><th>18</th><th>19</th><th>20</th><th>21</th><th>22</th><th>23</th></tr>
<tr><th scope="row">first three parities</th><td>000</td><td>101</td><td>010</td><td>110</td><td>001</td><td>100</td><td>011</td><td>111</td></tr>
</tbody>
</table>

The two rows agree. Starts that differ by 8 have the same first three parities. And each of the eight possible patterns turns up exactly once in each row.

That is true in general. **The first ${k}$ parities of ${n}$ depend only on the remainder when ${n}$ is divided by $2^({k})$**, and each of the $2^({k})$ possible patterns belongs to exactly one remainder. Riho Terras and C. J. Everett found this in the 1970s.

Here is why the first part holds. Compare ${n}$ with ${n} + 2^({k}){m}$. Since $2^({k}){m}$ is even, both numbers have the same parity, so they take the same kind of step. After an even step the difference between them is halved, to $2^({k} − 1){m}$. After an odd step it is multiplied by 3/2, to $3 · 2^({k} − 1){m}$. Either way the difference is still a multiple of $2^({k} − 1)$, which is even if ${k} ≥ 2$, so the next step has the same parity again. The difference keeps one factor of 2 fewer at each step, which is enough for ${k}$ steps.

So the numbers behave like coin tosses after all, at least for a while. Among the remainders modulo $2^({k})$, every pattern of ${k}$ heads and tails occurs exactly once.

<details class="try"><summary>Try it: three odd steps</summary><p class="q">Without working out any trajectories, which of 40, 41 and 47 starts with three odd steps?</p><p><span class="label">Answer</span>47, because 47 leaves remainder 7 when divided by 8, and 15 and 23 in the table show that remainder 7 gives 111. Indeed $47 → 71 → 107 → 161$: 47, 71 and 107 are all odd.</p></details>

<details class="try"><summary>Try it: four odd steps</summary><p class="q">What is the smallest start whose first four steps are all odd?</p><p><span class="label">Answer</span>15: $15 → 23 → 35 → 53 → 80$. In general the smallest start with ${k}$ odd steps first is $2^({k}) − 1$, whose binary digits are ${k}$ ones. [Lesson 8](../climbs/) explains why.</p></details>

<details class="try"><summary>Try it: an unusual start</summary><p class="q">Use the box to find the parity vector of 27. What fraction of its steps are odd?</p><p><span class="label">Answer</span>41 of its 70 steps, about 59%. That is far more than half, which is why 27 climbs so high before it comes down.</p></details>

<div class="deeper"><span class="label">Going deeper</span><p><a href="../../map/">The map and its cycles</a> sets out the shortcut map and parity vectors as the research uses them. The fact about remainders is the starting point of <a href="../../terras/#parity-vectors">Terras's theorem in Lean</a>.</p></div>
