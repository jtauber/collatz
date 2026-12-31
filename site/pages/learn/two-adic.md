---
title: Numbers with infinitely many binary digits
section: Searches
lesson: true
order: 1
description: Keeping only the last few binary digits, dividing by 3 anyway, and the numbers that turn every pattern of odd and even steps into a start.
highlight: n
---

<p class="gentle">This series explains how the computer searches behind this site's bounds work. It assumes lessons <a href="../game/">1</a>, <a href="../parity/">2</a> and <a href="../climbs/">8</a> of the first tutorial.</p>

## Running the rule backwards

[Lesson 2](../parity/) showed that the first ${k}$ steps of a start depend only on its last ${k}$ binary digits. It also showed that every pattern of ${k}$ odd and even steps belongs to exactly one remainder modulo $2^({k})$. The searches on this site use that fact in reverse. They choose a pattern of odd and even steps, such as one whose first seven climbs contain 60 odd steps. Then they work out which remainder it belongs to and ask whether that remainder is a small number.

Going backwards means undoing steps. Undoing an even step is easy: double. Undoing an odd step means solving $(3{n} + 1)/2 = {m}$, so ${n} = (2{m} − 1)/3$. That needs a division by 3, which usually does not come out even. This lesson shows how to divide by 3 anyway, as long as we only care about the last few binary digits.

## Arithmetic on the last digits

The last ${k}$ binary digits of a number are its remainder modulo $2^({k})$. In a sum or a product, digits only ever carry to the left, never to the right. So the last ${k}$ digits of a sum or a product depend only on the last ${k}$ digits of the numbers going in. Modulo 8, for example, every number is one of 0 to 7, and we can add and multiply them like hours on an 8-hour clock. On that clock $5 + 6 = 11$ shows as 3, and $5 × 6 = 30$ shows as 6.

On this clock 3 has a reciprocal: $3 × 3 = 9$, which shows as 1. So "dividing by 3" modulo 8 is the same as multiplying by 3. Modulo 16 the reciprocal of 3 is 11, because $3 × 11 = 33 = 2 × 16 + 1$.

Every odd number has a reciprocal modulo $2^({k})$, and no even number does. Here is why. Suppose ${a}$ is odd, and ${a}{x}$ and ${a}{y}$ have the same last ${k}$ digits. Then $2^({k})$ divides ${a}({x} − {y})$. Since ${a}$ has no factor of 2, $2^({k})$ divides ${x} − {y}$. So multiplying by ${a}$ shuffles the $2^({k})$ remainders without any collisions, and exactly one of them lands on 1.

## A trick that doubles the digits

Trying numbers one at a time is slow. There is a faster way, borrowed from Newton's method for solving equations. Suppose ${y}$ is right in its last ${j}$ digits, so that $3{y} = 1 + 2^({j}){e}$ for some integer ${e}$, positive or negative. Then ${y}(2 − 3{y})$ is right in its last $2{j}$ digits, because

$$3{y}(2 − 3{y}) = (1 + 2^({j}){e})(1 − 2^({j}){e}) = 1 − 2^(2{j}){e}^(2).$$

Start from ${y} = 1$, which is right modulo 2. The trick turns it into −1, which is right modulo 4, then −5, right modulo 16, then −85, right modulo 256. Indeed $3 × (−85) = −255 = 1 − 256$. Seven rounds give the reciprocal of 3 modulo $2^(128)$, and that is how the programs behind this site compute it.

## Digits that never stop

Write −85 as a remainder modulo 256: $256 − 85 = 171$, which is 10101011 in binary. Modulo $2^(16)$ the reciprocal of 3 is 43,691, which is 1010101010101011. The digits settle down. Each time we ask for more, the old digits stay where they are and new ones appear on the left, in the pattern 10 repeated forever:

<p class="chain">1/3 = …1010101010101011</p>

This is a **2-adic number**: a list of remainders modulo 2, 4, 8, 16 and so on, each one agreeing with the one before. Ordinary whole numbers are 2-adic numbers whose digits are eventually all 0. Negative integers have digits that are eventually all 1. For example, −1 is …11111, since adding 1 to it carries forever and leaves …00000. And every fraction with an odd denominator, such as 1/3 or −5/7, is a 2-adic number too.

## Every pattern has a start

Lesson 2's fact now extends to patterns that go on forever. The first ${k}$ parities pick out one remainder modulo $2^({k})$. One more parity picks out one of the two remainders modulo $2^({k} + 1)$ that agree with it. So an endless pattern picks out an endless list of agreeing remainders, which is a single 2-adic number.

Two examples show how strange and how useful this is.

- The shortcut map takes −1 to $(3 × (−1) + 1)/2 = −1$. So −1 is a start whose every step is odd, forever. Its last ${k}$ digits are ${k}$ ones, which make $2^({k}) − 1$. That is the smallest positive start with ${k}$ odd steps in a row, just as lesson 2 found.
- The start −1/3 goes to $(3 × (−1/3) + 1)/2 = 0$, and 0 stays at 0. So its pattern is one odd step followed by even steps forever.

The simplest possible search works the same way with a finite pattern. To find every start below $2^(46)$ whose first seven climbs contain 60 odd steps, it could take each qualifying pattern, long enough to cover the seven climbs, and compute the remainder modulo $2^({k})$ that it belongs to, where ${k}$ is the pattern's length. Then it keeps the patterns whose remainder, as an ordinary number from 0 to $2^({k}) − 1$, is below $2^(46)$. There are far too many patterns to list one by one, and the rest of this series is about getting the same answer without listing them. [The next lesson](../telescoping/) gives a formula for the 2-adic number of a pattern, built from powers of 2 and reciprocals of powers of 3.

<details class="try"><summary>Try it: a reciprocal</summary><p class="q">What is the reciprocal of 5 modulo 16?</p><p><span class="label">Answer</span>13, because $5 × 13 = 65 = 4 × 16 + 1$.</p></details>

<details class="try"><summary>Try it: six chosen steps</summary><p class="q">Find the smallest positive start whose first six parities are 1 0 0 0 0 0.</p><p><span class="label">Answer</span>The endless pattern 1 0 0 0 … belongs to −1/3, so we need −1/3 modulo 64. The reciprocal of 3 modulo 64 is 43, since $3 × 43 = 129 = 2 × 64 + 1$, and $64 − 43 = 21$. Check: $21 → 32 → 16 → 8 → 4 → 2$. Only 21 is odd.</p></details>

<details class="try"><summary>Try it: patterns that repeat</summary><p class="q">Which 2-adic number has the pattern 1 0 repeated forever? Which has 1 1 0 repeated forever?</p><p><span class="label">Answer</span>For 1 0, solve $((3{n} + 1)/2)/2 = {n}$, which gives ${n} = 1$: the loop $1 → 2 → 1$. For 1 1 0, two odd steps and a halving give $(9{n} + 5)/8 = {n}$, so ${n} = −5$. That is a real loop among negative numbers: $−5 → −7 → −10 → −5$. A repeating pattern always belongs to a fraction, and it gives a cycle of positive whole numbers exactly when that fraction is one. [Lesson 4](../product/) turns this into the equation every cycle must satisfy.</p></details>

<div class="deeper"><span class="label">Going deeper</span><p><a href="../../map/">The map and its cycles</a> uses parity vectors and remainders as the research does. Every search on <a href="../../frontier/">the frontier</a> starts by computing reciprocals of powers of 3 modulo a power of 2, exactly as above.</p></div>
