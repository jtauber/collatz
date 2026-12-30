---
title: Cycles that climb only a few times
nav: Cycles with few climbs
section: Tutorial
lesson: true
order: 9
description: Few climbs force a power of 2 and a power of 3 extraordinarily close together. A deep theorem about logarithms says they cannot be that close, and a finite search does the rest.
highlight: K N m
---

## Measuring closeness

To compare $2^({N})$ with $3^({K})$, it is convenient to use the **natural logarithm**, ln, which is the logarithm with base ${e} = 2.71828…$. Define

$$Λ = {N} ln 2 − {K} ln 3$$

(Λ is the Greek capital lambda.) This is the logarithm of $2^({N})/3^({K})$, so it is positive, and it is small exactly when $2^({N})$ is just above $3^({K})$. For small Λ, the ratio is about $1 + Λ$.

## An upper bound from few climbs

The last lesson showed that each climb contributes less than $1/{x}$ to Λ, where ${x}$ is where the climb starts. With ${m}$ climbs, all starting above ${X}₀$,

$$Λ < {m}/{X}₀$$

There is a second, stronger bound. A cycle with ${K}$ odd steps and only ${m}$ climbs has some climb of at least ${K}/{m}$ steps, and that climb starts at $2^({K}/{m}) − 1$ or more. Following this round the cycle, Simons and de Weger showed in 2005 that **Λ must be exponentially small in ${K}$**: less than a constant times $2^(−{K}/{D})$, for a number ${D}$ that depends only on ${m}$.

## A lower bound from transcendence theory

How close can $2^({N})$ be to $3^({K})$? In the 1960s Alan Baker proved that expressions like Λ, built from logarithms of whole numbers, can never be extremely small unless ${N}$ and ${K}$ are large, and gave explicit bounds. It was one of the main reasons he received the Fields Medal in 1970. For our Λ, a sharp version by Georges Rhin (1987) says

$$Λ ≥ exp(−13.3 (0.46057 + ln {K}))$$

That is roughly ${K}^(−13.3)$. It shrinks as ${K}$ grows, but only like a power of ${K}$, not exponentially.

## The squeeze

An exponentially small upper bound and a power-sized lower bound cannot both hold once ${K}$ is large: $2^(−{K}/{D})$ eventually drops below ${K}^(−13.3)$ and stays below. So for each ${m}$, an ${m}$-cycle has ${K}$ below some limit. The limit is astronomically large, but finite. The continued fraction of $log₂ 3$, from lesson 6, then cuts it down a great deal.

For ${m} = 1$ the limit is ${K} ≤ 96$, and checking each case is easy: that is Steiner's theorem from the last lesson.

## The lattice search

For larger ${m}$, there are too many shapes of cycle to check one by one. Instead, every ${m}$-cycle gives a pair $({K}, {N})$ with ${N} − {K} log₂ 3$ positive but tiny, and ${K}$ below the limit. Continued fractions list **every** such pair, and there are very few. Each candidate pair is then tested against a list of published inequalities that a real cycle must satisfy. If every candidate fails a test, there is no ${m}$-cycle.

Simons and de Weger ruled out every ${m}$-cycle with ${m} ≤ 68$ this way, in 2005. Christian Hercher added a sharper test, which can be applied again and again, each time with a better bound on ${K}$, and reached ${m} ≤ 91$ in 2023. At ${m} = 92$ one candidate survives every test, so these methods stop there.

{{outline: why-cycles-climb-often}}

## How Lean fits in

Rhin's bound is the one input from transcendence theory, and it has not been proved in Lean. But it is only needed to make the limit on ${K}$ finite. A weaker lower bound does the same job, and two have been proved in Lean by another project. With one of them, this project proved in Lean that there are no ${m}$-cycles with ${m} ≤ 91$, given the verification to $2^(71)$. Lesson 12 explains the newer methods that go much further.

<details class="try"><summary>Try it: how close?</summary><p class="q">If Λ is $10^(−20)$, how close is $2^({N})/3^({K})$ to 1?</p><p><span class="label">Answer</span>Within about $10^(−20)$: the ratio is about $1 + 10^(−20)$. For the fraction of lesson 7, $114,208,327,604/72,057,431,991$, Λ is about $5.5 × 10^(−12)$.</p></details>

<details class="try"><summary>Try it: a long climb</summary><p class="q">A cycle with $10^(12)$ odd steps and 100 climbs has a climb of at least how many steps? How large must its start be?</p><p><span class="label">Answer</span>At least $10^(10)$ steps, so its start is at least $2^(10,000,000,000) − 1$, a number with about three billion decimal digits.</p></details>

<details class="try"><summary>Try it: exponential beats power</summary><p class="q">Compare $2^(−{K}/100)$ with ${K}^(−13.3)$ when ${K} = 100,000$. Which is smaller?</p><p><span class="label">Answer</span>$2^(−1000)$ is about $10^(−301)$, while $100,000^(−13.3) = 10^(−66.5)$. The exponential is far smaller, so a cycle like that is impossible.</p></details>

<div class="deeper"><span class="label">Going deeper</span><p><a href="../../m-cycles/">Cycles with few climbs</a> has the bounds, the lattice search and Hercher's bootstrap in full, and reproduces the published tables. <a href="../../lean-cycles/#more-climbs-no-m-cycles-with-m-91">The cycle bound in Lean</a> proves the same results by machine.</p></div>
