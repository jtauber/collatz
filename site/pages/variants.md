---
title: Other maps
description: The same methods run on 3n − 1 and 5n ± 1. Two of them have cycles besides 1, which shows that the bounds are sharp, and multiplying by 3 turns out to be the edge case for drift.
section: Results
order: 4
highlight: a
---

<p class="gentle">New to this? <a href="../learn/cycles/">Lesson 3</a> of the tutorial explains the main ideas of this page from the beginning.</p>

A bound that rules out cycles of 3n + 1 cannot be tested on 3n + 1 itself, because there are no other cycles there to check it against. So the code runs the same methods on maps whose cycles are known. Each map halves an even ${n}$ and sends an odd ${n}$ to $({a}{n} + {d})/2$. The four maps studied are $3{n} + 1$, $3{n} − 1$, $5{n} + 1$ and $5{n} − 1$. The map $3{n} − 1$ is $3{n} + 1$ run on the negative integers. The code is `cycles/variants.py`, run by `cycles/run_variants.py`; the results are in `results/variants.json`.

{{outline: why-3n-plus-1-is-special}}

## The product formula, generalised

Multiplying ${T}({n})/{n}$ round a cycle gives, exactly as on [the map page](../map/#the-product-formula),

$$2^({N}) = ∏ ({a} + {d}/{n}ᵢ)$$

With ${d} = +1$ every factor is a little more than ${a}$, so ${N}/{K}$ is just **above** $log₂ {a}$. With ${d} = −1$ every factor is a little less, so ${N}/{K}$ is just **below**. If every member exceeds ${X}₀$, ${N}/{K}$ lies in a window next to $log₂ {a}$ of width about $1/({a} {X}₀ ln 2)$. The smallest denominator in that window is a lower bound on ${K}$, as in [Eliahou's bound](../eliahou/).

## The census

To use the bound we need ${X}₀$. The code does not rely on any published verification for these maps; it takes its own census. It follows every odd ${n} ≤ {X}₀$ until one of three things happens:

- the orbit drops below ${n}$, so ${n}$ is not the smallest member of any cycle;
- the orbit returns to ${n}$, so ${n}$ is the minimum of a cycle, which is recorded;
- the orbit has gone on for ${s}$ steps and reached more than $2^({t}){n}$. A cycle with minimum ${n}$ would then need at least ${s} + {t} + 1$ members, because each later step at most halves. Through the product formula, that gives at least a certain number of odd members. Once that number passes the bound we are aiming for, ${n}$ is **excluded**.

The exclusion keeps the census finite and rigorous even for $5{n} ± 1$, where many orbits seem to grow forever. Every cycle that is not on the list has ${K}$ at least the bound in the last column:

| map | census up to | cycles found (minima) | excluded orbits | any other cycle has K ≥ |
|---|---|---|---|---|
| 3n + 1 | 10⁹ | 1 | 0 | 47,468 |
| 3n − 1 | 10⁹ | 1, 5, 17 | 0 | 31,867 |
| 5n + 1 | 10⁷ | 1, 13, 17 | 1,760,445 | 8,651 |
| 5n − 1 | 10⁷ | 1 | 1,760,237 | 4,004 |

The 3n + 1 row agrees with the 3n + 1 code on the earlier pages. The census also agrees with an independent search that solves for the cycle of every parity vector of length up to 14 (see [the map page](../map/#a-cycle-is-fixed-by-its-parity-vector)).

## The bound is attained

These maps can test the method. Run Eliahou's bound with ${X}₀$ one less than a known cycle's minimum, so the cycle itself is still allowed. The bound then gives exactly that cycle's ${K}$ and ${N}$:

| map | cycle | its K and N | Eliahou's bound at X₀ = min − 1 |
|---|---|---|---|
| 3n − 1 | 5 → 7 → 10 → 5 | 2, 3 | K ≥ 2, N ≥ 3 |
| 3n − 1 | 17 → 25 → … → 34 → 17 | 7, 11 | K ≥ 7, N ≥ 11 |
| 5n + 1 | 13 → 33 → 83 → 208 → … → 26 → 13 | 3, 7 | K ≥ 3, N ≥ 7 |
| 5n + 1 | 17 → 43 → 108 → … → 34 → 17 | 3, 7 | K ≥ 3, N ≥ 7 |

So the bound is not just valid but **sharp**: with only the information "every member exceeds ${X}₀$", it cannot be improved. Any improvement, like [the prover's](../prover/), has to use more than that.

Each cycle's ratio ${N}/{K}$ sits where [the theory of fractions](../fractions/) says it should, at a convergent or semiconvergent of $log₂ {a}$ on the side that the sign of ${d}$ picks. For $3{n} − 1$, 3/2 is a convergent and 11/7 a semiconvergent, both below $log₂ 3$. For $5{n} + 1$, 7/3 is a convergent and 5/2 a semiconvergent, both above $log₂ 5 = 2.3219…$.

{{diagram: runs}}

## Cycles with one climb

A 1-circuit is a single climb followed by a single fall. With ${u} = ({a} − 2){n} + {d}$, an odd step multiplies ${u}$ by exactly ${a}/2$. This is the general form of [the climb derivation](../map/#climbs-and-falls), and it forces

$${x} = (2^({K}){c} − {d})/({a} − 2),|{c} = {d}(2^({L}) − 1)/(2^({N}) − {a}^({K}))$$

with ${c}$ a whole number. A solution needs $|{N} − {K} log₂ {a}| < 3 · 2^(−{K})$. By the best-approximation property of convergents, this is impossible for every ${K}$ from about 136 up to the next convergent denominator, beyond $10^(40)$. Below that, an exact search finds every 1-circuit:

| map | 1-circuits | none other with K below |
|---|---|---|
| 3n + 1 | 1 → 2 | 3.46·10⁴⁰ |
| 3n − 1 | 1; 5 → 7 → 10 | 3.46·10⁴⁰ |
| 5n + 1 | 1 → 3 → 8 → 4 → 2; 13 → … | 2.08·10⁴⁰ |
| 5n − 1 | 1 → 2 | 2.08·10⁴⁰ |

For 3n + 1, Steiner's theorem covers every ${K}$, using Rhin's bound. The code has no such bound for linear forms in $ln 2$ and $ln 5$, so for $5{n} ± 1$ the result stops at $10^(40)$.

## Stopping times

Terras's counting works for every odd ${a}$ and ${d}$. The first ${k}$ parities of ${n}$ depend only on ${n}$ mod $2^({k})$, and all $2^({k})$ patterns occur once each (see [Terras](../terras/#parity-vectors)). So the **coefficient stopping time**, the first ${j}$ with ${a}^({o}ⱼ) < 2^({j})$, has a distribution that depends only on ${a}$. It can be computed by **exact counting** of parity words, with no sampling. The counts go to ${j} = 4000$, and a rigorous bound covers the tail beyond, so each value below is certain to the digits shown:

| a | P(stopping time is finite) | mean, given finite |
|---|---|---|
| 3 | 1 | 3.4926518521864 |
| 5 | 0.823974215437878 ± 10⁻¹⁵ | 5.55996792728 ± 10⁻¹¹ |
| 7 | 0.699248646904997 | 2.59328496251410 |

{{diagram: dichotomy}}

The reason is drift. Each step multiplies by about 1/2 or about ${a}/2$, each with probability 1/2. So $log₂ {n}$ changes on average by

$$(log₂ {a} − 2)/2$$

per step. That is negative for ${a} = 3$, about −0.21, and positive for ${a} = 5$, about +0.16. For ${a} = 3$ the walk drifts down and almost every number eventually drops. That is Terras's theorem. For ${a} = 5$ it drifts up: after any fixed number of steps, at least 17.6% of numbers have still not dropped. That does not prove that any single orbit grows forever.

The $√3$ weight from [the Lean proof](../terras/#few-residues-are-bad) generalises to $√{a}$, with ${ρ} = (1 + √{a})/(2√2)$. That is below 1 only when ${a} < (2√2 − 1)^(2) ≈ 3.343$. Among odd ${a} > 1$, the argument works for 3 and nothing else.

## Stopping time against actual behaviour

The coefficient stopping time is a prediction from the parity pattern. The **actual** stopping time also includes the additive terms. Below $2^(22)$ the two agree for every ${n}$, with only the expected exceptions:

- For $5{n} + 1$, the cycle minima 13 and 17. Their coefficient drops below 1, but the additive term keeps them on their cycle, so they never drop.
- For $3{n} − 1$, the cycle minima 5 and 17. Neither stopping time is reached, because they go round their cycles forever.
- For $5{n} ± 1$, about 742,000 numbers below $2^(22)$, 17.7% of them, reach neither within 200 steps. The parity-word count predicts 17.7% for 200 steps, and 17.6% in the limit.

The counts from parity words also match the true distribution on $[2^(20), 2^(21))$ exactly, for every ${j} ≤ 20$ and every map.
