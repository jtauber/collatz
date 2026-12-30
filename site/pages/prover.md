---
title: The case-tree prover
description: How a search over 61.8 billion patterns of climbs and falls proves that every nontrivial cycle has at least 137,528,045,312 odd members.
section: Methods
order: 5
highlight: c
---

<p class="gentle">New to this? <a href="../learn/size/#doing-better-than-every-member-is-big">Lesson 7</a> of the tutorial explains the main ideas of this page from the beginning.</p>

[Eliahou's bound](../eliahou/) at ${X}₀ = 2^(71) − 1$ gives ${K} ≥ 72,057,431,991$. It uses one fact about a cycle's members: each one is bigger than ${X}₀$. This page proves something stronger about them, enough to reach the next step of the staircase:

> Every nontrivial cycle has **${K} ≥ 137,528,045,312$** odd members and **${N} ≥ 217,976,794,617$** members in all, which is at least 355,504,839,929 steps of the original $3{n} + 1$ map.

This is Hercher's computer-assisted Corollary 29, proved again independently. Hercher's own program was never published. Ours is written from his description, in Python (`cycles/tsum.py`) and in Rust (`tsum-rs/`).

## What has to be proved

Theorem 16 of Hercher, from the [Eliahou page](../eliahou/#a-sharper-form-of-the-window), says

$${N}/{K} − log₂ 3 < (∑ 1/{n}ᵢ)/(3 {K} ln 2)$$

where the sum is over the odd members. So it is enough to show that the average of $1/{n}$ over the odd members is at most ${c}/{X}₀$ for some constant ${c} < 1$:

$$∑ 1/{n}ᵢ ≤ {c} {K}/{X}₀$$

The window for ${N}/{K}$ then has width ${c}/(3 {X}₀ ln 2)$. For the smallest denominator in it to pass 137,528,045,312, the constant must be below ${c} = 0.5417437…$. The proof uses ${c} = 0.54174 = 27087/50000$.

Hercher groups the sum by climbs. For a climb of ${k}$ odd steps from the minimum ${n}ᵢ$, the **run sum** is the sum of $1/{n}$ over its odd members:

$$T({n}ᵢ) = 1/{n}ᵢ + 1/C({n}ᵢ) + … + 1/C^({k}ᵢ − 1)({n}ᵢ)$$

Here $C$ is the shortcut map and $T$ is Hercher's name for the sum, not the map. The goal is $∑ T({n}ᵢ) ≤ {c}{K}/{X}₀$.

## Why it should be true

Each odd step multiplies a number by about 3/2, so along a climb the terms of the run sum shrink geometrically:

$$T({n}) ≤ A({k})/{n},|A({k}) = 1 + 2/3 + (2/3)^(2) + … < 3$$

Only the first few members of a long climb are near its bottom. The worst case would be many climbs of one step each, every one starting just above ${X}₀$. But a cycle cannot do that for long. A climb of 1 followed by a fall of 1 goes from ${n}$ to $(3{n} + 1)/4$, which is smaller than ${n}$. A run of such short climbs soon drops below ${X}₀$, and that contradicts the verification. Hercher's Theorem 27 makes this precise for ${c} = 3/4$ by hand. Getting down to 0.54174 needs a computer.

## Three facts about a cycle's minima

The search uses only these:

- **(F1)** Every local minimum is bigger than ${X}₀$, by verification. This includes the minimum after the last run considered.
- **(F2)** If a fall has at least two halvings, the minimum ${n}$ at the start of that run is at least $2{X}₀ + 3$. Hercher's Lemma 9 shows that $({n} − 1)/2$ then runs into the same cycle, so it too must exceed ${X}₀$.
- **(F3)** A pattern of climbs and falls of total length ${N}$ fixes the starting minimum modulo $2^({N})$, because the first ${N}$ parities of a number depend only on its residue mod $2^({N})$ (see [Terras](../terras/#parity-vectors)). So once a pattern is long, the starting minimum is the least number above ${X}₀$ in one residue class, which can be much bigger than ${X}₀$.

## Good blocks

Rather than bound a whole cycle at once, the search proves a local statement: **starting from any local minimum, some leading block of runs is good**. Good means

$$∑ T({n}ᵣ) ≤ {c} ∑ {k}ᵣ/{X}₀$$

over the runs ${r}$ of the block. If that holds, go round the cycle many times and cut the path greedily into good blocks, with a bounded remainder. Adding the blocks up gives the bound for the whole cycle (this is Hercher's argument for Corollary 17 and Theorem 27).

Each test is made **scale-free**. Inside a block, every minimum is at least a known multiple ${α}ᵣ$ of the first one, ${n}₀$. So the block is good as soon as

$${S}ⱼ/{K}ⱼ ≤ {c} {n}₀/{X}₀,|{S}ⱼ = ∑ A({k}ᵣ)/{α}ᵣ,|{K}ⱼ = ∑ {k}ᵣ$$

The right side grows with ${n}₀$, so it is enough to check the smallest ${n}₀$ that facts (F1)–(F3) allow.

## The case tree

`cover(prefix)` proves that every continuation of a given pattern of runs has a good leading block. It splits on the next run:

{{diagram: case-tree}}

- It tries ${k} = 1, 2, 3, …$ until "${k}$ or more odd steps" can be accepted all at once. That needs the block to be good and also every further odd step to add less than its share, so that more odd steps cannot hurt.
- For each exact ${k}$ it first tries "any ${l}$". If that fails, it tries ${l} = 1, 2, …$ until "${l}$ or more" is good.
- An exact $({k}, {l})$ that is not good yet becomes a longer prefix, and the search recurses.

Every test uses everything known so far: the residue of ${n}₀$, and the lower bounds from every minimum, including the one after the newest run. It also tests **every** leading block again whenever a deeper run fixes the residue more precisely. That is the pruning idea in Hercher's proof of Corollary 29.

Past 112 bits of residue the search changes method. It follows the actual trajectory of the residue's smallest representative ${r}$. A parity that differs from that trajectory forces ${n}₀ ≥ {r} + 2^({N})$. This is exact, and it is tested to make the same decisions as refining the residue further would.

## The run

At ${X}₀ = 2^(71) − 1$, on 18 threads of a loaded Mac:

| c | result | nodes | time |
|---|---|---|---|
| 0.75 (Hercher's Theorem 27) | proved | 6 | instant |
| 0.66 | proved | 1.09·10⁶ | 0.3 s |
| 0.62 | proved | 7.77·10⁷ | 2.3 s |
| 0.58 | proved | 2.90·10⁹ | 162 s |
| **0.54174** | **proved** | **6.18·10¹⁰** | **29 min** |

The tree grows very fast as ${c}$ approaches its limit. The final run made $4.78·10^(11)$ tests and accepted $2.08·10^(11)$ cases. Its deepest case has 48 runs. 80% of its nodes lie at 60 to 69 parity bits. These are long sequences of short climbs that keep the minima just above ${X}₀$, and only the residue argument at about $log₂({X}₀/{c}) ≈ 72$ bits closes them. The largest accepted ratio is 0.5417399995, just inside the margin.

## Two implementations that must agree

The Python module is the reference. The Rust port performs the same floating-point operations in the same order. The two are required to make **bit-identical decisions**: the same node count, the same evaluation count, and the same hash over every accepted case. They agreed for every ${c}$ compared, with and without the residue cap. The test suite repeats the comparison for ${c} = 7/10$ and $17/25$, the second also with a lowered cap, whenever the Rust binary has been built. The hash for the final run is `0x43a03603285829fb`, and any rerun must reproduce it. Only the Rust version is fast enough for the final run, so that run has no Python twin. Its trust rests on the agreement at smaller ${c}$ and on the floating-point argument. Why floating point is safe here is explained on [the certainty page](../certainty/#floating-point-with-margins).

A third version, in Lean, uses exact integers in place of floating point and builds the same tree: 5,701, 82,663 and 1,092,945 nodes at ${c}$ = 7/10, 17/25 and 0.66. Lean proves it sound, and Lean's kernel runs it at ${c} = 3/4$ and 0.66. The kernel is far too slow for the final run, so the Lean proof stops at Eliahou's bound (see [the cycle bound in Lean](../lean-cycles/)).

For comparison, Hercher needed five weeks on 8 cores for ${c} ≈ 0.406$ at ${X}₀ = 1536·2^(60)$. His smaller ${X}₀$ makes his tree much bigger.

## The next step is far away

The next denominator on the staircase is 890,638,885,193. Reaching it at $2^(71)$ would need ${c} ≈ 0.046$, about twelve times smaller than this proof achieves. Pushing ${c}$ down that far is out of reach. More verification would do it instead: at ${c} = 3/4$ the step needs ${X}₀ ≥ 2^(75.02)$, and at $2^(77)$ [Lean already proves it](../lean-cycles/#ready-for-277), conditionally on that verification.

Since the window is ${c}/(3{X}₀)$, halving ${c}$ is worth exactly one bit of verification. That makes the staircase cheap to climb from the other side:

| ${K}$ ≥ | ${c} = 1$ (Eliahou) | ${c} = 3/4$ (three nodes) | ${c} = 0.54174$ (this prover) |
|---|---|---|---|
| 72,057,431,991 | $2^(67.56)$ | $2^(67.14)$ | $2^(66.67)$ |
| 137,528,045,312 | $2^(71.88)$ | $2^(71.47)$ | $2^(71.00)$ |
| 890,638,885,193 | $2^(75.43)$ | $2^(75.02)$ | $2^(74.55)$ |
| 1,643,749,725,074 | $2^(78.33)$ | $2^(77.92)$ | $2^(77.45)$ |
| 2,396,860,564,955 | $2^(79.46)$ | $2^(79.04)$ | $2^(78.57)$ |

A verification only 0.47 bits beyond Barina's would make this prover's bound a three-node check.
