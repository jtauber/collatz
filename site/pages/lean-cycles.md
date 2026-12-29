---
title: The cycle bound in Lean
description: The case-tree checker, rewritten with exact integers, proved sound in Lean 4 and run by Lean's kernel. It proves K ≥ 72,057,431,991 with every step checked by machine, and shows how far the kernel can take the search. The same library proves that no nontrivial cycle climbs 82 times or fewer.
order: 8
highlight: K
---

[The case-tree prover](../prover/) works in floating point. Its trust rests on two programs that agree and on margins far larger than the rounding error ([certainty](../certainty/#floating-point-with-margins)). This page is about a third version, in Lean 4. The checker is rewritten with exact integers, Lean proves that whenever it accepts the cycle window follows, and Lean's kernel runs it. The proof is in `terras/Cycles/`, beside [Terras's theorem](../terras/).

> If every ${n} ≤ 2^(71) − 1$ reaches 1, then every nontrivial cycle has at least **72,057,431,991** odd members and at least **114,208,327,604** members.

```lean
theorem cycle_bound {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, T^[i] m = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    72057431991 ≤ oddCount p x ∧ 114208327604 ≤ p
```

Here `T` is the shortcut map, `x` is a member of the cycle, `p` is its length ${N}$ and `oddCount p x` is its number of odd members ${K}$. Barina's verification enters as the hypothesis `hreach`. It is a computation from 2025 that Lean does not repeat. `#print axioms Cycles.cycle_bound` lists only Lean's three standard axioms.

This is [Eliahou's bound](../eliahou/) at $2^(71)$, and it was already in Lean, in [solve-collatz](https://github.com/bohemian-miser/solve-collatz). What is new is the route. It goes through the case-tree checker, so the same proof with a bigger computation would give the prover's ${K} ≥ 137,528,045,312$. [A later section](#the-step-out-of-reach) explains why that computation is out of reach for now. The last one proves a second bound, on how often a cycle climbs: [no ${m}$-cycles with ${m} ≤ 82$](#few-climbs-no-m-cycles-with-m-82).

## Good segments, exactly

The prover adds up run sums of $1/{n}$ with floating-point bounds. The Lean version uses the affine form of a trajectory instead. After ${t}$ steps from ${n}$, ${o}$ of them odd,

$$2^({t}) {T}^({t})({n}) = 3^({o}) {n} + {g}$$

where the whole number ${g}$ depends only on the parities of the steps (`affine`, in `Trajectory.lean`). Divided by $3^({o}) {n}$, the left side is the product of the factors $1 + 1/(3{x})$ over the odd members ${x}$ of the segment, so ${g}/(3^({o}){n})$ is how far that product exceeds 1. A segment from ${n}$ is **good** for the constant ${c}$ when the excess is at most ${c}{o}/(3{X}₀)$:

$$3 {X}₀ {g} ≤ {c} {o} 3^({o}) {n}$$

With ${c}$ a fraction, this is a comparison of whole numbers, and nothing is rounded. The checker splits on blocks of ${k}$ odd and ${l}$ even steps exactly as the prover does, and uses the same three facts about a cycle's members. Lean proves all three. (F1) and (F2) come from the hypothesis `hreach`, (F2) through Hercher's Lemma 9 (`merge`, in `Floor.lean`), and (F3) from [the shift lemma](../terras/#parity-vectors).

There is one difference from the prover. Here a good segment may end at any odd member, not only at a local minimum, so the prover's extra test on a climb taken all at once ("more odd steps cannot hurt") is not needed. Dropping it changes nothing. At ${c}$ = 7/10, 17/25 and 0.66 the Lean checker's tree has exactly as many nodes as the prover's: 5,701, 82,663 and 1,092,945. At 3/4 the exact test accepts a little more, and the tree has 3 nodes instead of 6.

## From segments to the window

`check_sound` says that if the checker accepts, every odd member of a nontrivial cycle starts a good segment. `window` turns that into the window for ${N}/{K}$, by a route different from the prover's greedy cutting.

The **defect** of a segment of ${t}$ steps from ${y}$, with ${o}$ odd steps, is

$${D} = {t} log 2 + log {T}^({t})({y}) − log {y} − {o} log 3 − {c}{o}/(3{X}₀)$$

It is additive: the defect of ${t}₁ + {t}₂$ steps is the sum of the two defects. And it is at most 0 on a good segment, because $log(1 + {u}) ≤ {u}$. Now chain good segments round the cycle, each starting where the last one ended. Two of the first ${N} + 1$ endpoints agree modulo ${N}$, so the segments between them go round the cycle a whole number ${m} ≥ 1$ of times. Their defects add up to ${m}$ times the defect of the whole cycle, which is therefore at most 0. Round a whole cycle the two log terms cancel, and what is left is

$${N} log 2 ≤ {K} (log 3 + {c}/(3 {X}₀))$$

This is the window of [the Eliahou page](../eliahou/#a-sharper-form-of-the-window), with ${c}/{X}₀$ in place of the average of $1/{n}ᵢ$.

## The Farey step

The other side of the window is exact. In a cycle $2^({N}) {x} = 3^({K}) {x} + {g}$ with ${g} ≥ {K} ≥ 1$, so $3^({K}) < 2^({N})$. With Barina's bound and ${c} = 3/4$, the two sides put ${N}/{K}$ strictly between two neighbouring fractions of the [Stern–Brocot tree](../fractions/#the-stern-brocot-tree):

$$103768467013/65470613321 < {N}/{K} < 10439860591/6586818670$$

Their cross difference is $65470613321 × 10439860591 − 103768467013 × 6586818670 = 1$. Any fraction strictly between two neighbours has a large denominator:

{{derivation: farey}}

The same regrouping gives ${N} ≥ {p} + {p}′$. So ${K} ≥ 65470613321 + 6586818670 = 72057431991$ and ${N} ≥ 103768467013 + 10439860591 = 114208327604$. Their mediant, 114208327604/72057431991, is the fraction on the Eliahou page. In Lean this step is `farey`, a few lines long.

## Logarithms to thirty places

The two strict inequalities hold with very little room, so they need log 2 and log 3 to about $2.7·10^(−23)$. Lean's mathematical library, Mathlib, bounds $log(1 − {x})$ by its Taylor polynomial, and

$$log 2 = −log(8/9) − 2 log(3/4),|log 3 = −2 log(8/9) − 3 log(3/4)$$

With ${x} = 1/9$ and 33 terms, and ${x} = 1/4$ and 52 terms, the error is below $10^(−31)$. Lean evaluates both polynomials exactly, as fractions, in a few seconds (`Logs.lean`). The ${m}$-cycle bound [below](#few-climbs-no-m-cycles-with-m-82) needs 45 places, from 49 and 78 terms, in about 6 seconds.

## How far the kernel goes

`decide +kernel` makes Lean's kernel run the checker itself. Nothing is trusted beyond the kernel, and in particular no compiled code (`native_decide`). That is slow. On an 18-core machine with 128 GB:

| c | nodes | kernel | compiled, one core |
|---|---|---|---|
| 3/4 | 3 | about 1 s | under 1 ms |
| 7/10 | 5,701 | 14 s | 0.1 s |
| 17/25 | 82,663 | 7 min, 29 GB, one check | 1.6 s |
| 0.66 | 1,092,945 | 5 to 6.5 min on 18 cores, split into 111 checks | 16 to 22 s |
| 0.54174 | about 6.2·10¹⁰ | about 7 CPU-years (estimate) | 10 to 15 days (estimate) |

`cycle_bound` uses ${c} = 3/4$, Hercher's Theorem 27, where the tree has 3 nodes. A smaller ${c}$ would not help. Every ${c}$ from 1 down to just above 0.5417437… gives the same ${K}$, because the window must shrink past the next step of [the staircase](../eliahou/#the-staircase) before the bound moves. At ${c} = 1$ no tree is needed at all.

In one check the kernel's memory grows by about 350 KB a node, so 0.66 would need about 390 GB. A **split check** avoids that. The kernel checks the top of the tree with the subtrees below chosen cut points counted as done (`coverWith`), and checks each of those subtrees in a declaration of its own. `split_sound` proves that the pieces together are as good as one check. At ${c} = 0.66$ the cuts leave 237 nodes on top and 531 subtrees, packed into 110 groups of at most 10,000 nodes. Lean's build tool checks the groups in parallel, in 5 to 6.5 minutes on 18 cores and about 3 GB each. The result, `Cycles.C066.window`, is the window at ${c} = 33/50$.

## The step out of reach

The prover's bound ${K} ≥ 137,528,045,312$ needs ${c} ≤ 0.5417437…$ and a tree of about $6.2·10^(10)$ nodes. At 3.5 ms of kernel time a node, the rate measured at 0.66, that is about 7 CPU-years, or 7 months on this machine even when split. It would also take about 6 million modules, and the top check, which finds the cut points by searching a list, would have to find them by path. Compiled code would take 10 to 15 days on one core and about a day on 18, but then the compiler is trusted as well as the kernel. For now the Lean proof stops at Eliahou's bound, and the prover's step rests on [the floating-point argument](../certainty/#floating-point-with-margins).

## Few climbs: no m-cycles with m ≤ 82

The same library proves a bound of another kind, on how often a cycle climbs and falls ([cycles with few climbs](../m-cycles/)).

> If every ${n} ≤ 2^(71) − 1$ reaches 1, then every nontrivial cycle climbs and falls at least **83** times.

```lean
theorem mcycle_bound {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ n, 1 ≤ n → n ≤ 2 ^ 71 - 1 → ∃ i, T^[i] n = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    83 ≤ runs p x
```

`runs p x` counts the steps round the cycle from an even member to an odd one, where the climbs start. This is Simons and de Weger's own method at Barina's $2^(71)$. Hercher's ${m} ≤ 91$ needs two more of his results, his Corollary 17 and Theorem 21, which are not in Lean yet. `#print axioms Cycles.mcycle_bound` again lists only the three standard axioms.

The proof follows [the lattice search](../m-cycles/#the-lattice-search), with four changes that turn it into a finite check of whole numbers:

- **Corollary 5 as a product.** If every member is at least ${X}$, the climbs give ${X}^({m}) 2^({N}) ≤ ({X} + 1)^({m}) 3^({K})$ (`cor5`). Logarithms are left to the end.
- **Lemma 7 with a fraction.** Lemma 7 compares the start of each climb with the start of the next through $log₂ 3$. Any ${ρ} ≥ log₂ 3$ will do, and ${ρ} = 65/41$ keeps it in whole numbers. For the least member ${x}$, $2^({K} · 41^({m}−1)) ≤ ({x} + 1)^({E}ₘ)$, where $24 {E}ₘ = 65^({m}) − 41^({m})$ (`lemma7_65_41`).
- **A measure in place of Rhin's bound.** The bound $2^({N}) ≤ 2^(172) {K}^(58) (2^({N}) − 3^({K}))$ (`gap_all59`) puts the least member below $2^(173) {m} {K}^(58)$. With Lemma 7 that gives ${K} < 183,897,420,366,515,572,281$, about $1.8 · 10^(20)$, for every ${m} ≤ 82$ (`oddCount_lt`). A short certificate covers every larger ${K}$ at once, by doubling.
- **One strip for every ${m}$.** Corollary 5's strip widens as ${m}$ grows, and Lemma 7's demand on ${x}$ grows as ${m}$ shrinks. So the strip for ${m} = 82$ holds every point a smaller ${m}$ could use, and a point ruled out there is ruled out for every smaller ${m}$ too (`A_mono`).

With ${X} = 2^(71)$, Corollary 5 puts every cycle in the strip $0 < {Λ} ≤ 82/2^(71)$, about $3.5 · 10^(−20)$ wide. With log 2 and log 3 to 45 places, `linarith` and `interval_cases` prove that the strip holds only 10 lattice points below ${K}₁$. At each of them ${Λ}$ exceeds $82/2^({s})$, with ${s}$ from 72 to 75. Corollary 5 with the least member as the floor then puts that member below $2^({s})$, while Lemma 7 needs it far larger (`kill`). The kernel checks the 10 kills with `decide`. The list is written by `cycles/lean_mcert.py` (`MCert82.lean`). At ${m} = 83$ the strip holds 16 points and one survives, which is where Simons and de Weger's tests stop.

The measure comes from [mmusson/collatz](https://github.com/mmusson/collatz), whose Lean proofs follow the papers on Collatz cycles one by one. `gap_all59` has two halves. Below ${K} ≈ 3.15 · 10^(50)$ it follows the continued fraction of $log₂ 3$ for 102 steps with certified brackets. From ${K} = 2^(167)$ on, it uses Padé approximants of the kind Hata and Rhin use, which give $|log₂ 3 − {p}/{q}| ≥ {q}^(−59)$. Those files, about 4,500 lines under the Apache License, are copied into `terras/Musson/`, with their results about cycles cut away. Porting them to our Mathlib took two small edits.

## The Lean development

{{diagram: lean-cycles}}

| file | lines | main result |
|---|---|---|
| `Cycles/Trajectory.lean` | 173 | `affine`: $2^({t}) {T}^({t})({n}) = 3^({o}) {n} + {g}$; Hercher's Lemma 8 |
| `Cycles/Floor.lean` | 105 | (F1): every member exceeds ${X}₀$; (F2), via `merge` |
| `Cycles/Checker.lean` | 140 | the checker, and `sub` and `coverWith` for split checks |
| `Cycles/Sound.lean` | 316 | `check_sound`, `split_sound`: every odd member starts a good segment |
| `Cycles/Window.lean` | 184 | `window`: the defect, the pigeonhole, and log(1 + u) ≤ u |
| `Cycles/Run.lean` | 28 | `window_three_quarters`: the kernel runs the checker at ${c} = 3/4$ |
| `Cycles/Logs.lean` | 64 | log 2 and log 3 to 30 and to 45 decimal places |
| `Cycles/Bound.lean` | 89 | `farey` and `cycle_bound` |
| `Cycles/C066.lean`, `Cycles/C066/` | generated | `Cycles.C066.window`, from the split check at ${c} = 0.66$ |
| `Cycles/Runs.lean` | 411 | `runs`; Corollary 5 (`cor5`) and Lemma 7 (`lemma7_65_41`) of Simons and de Weger |
| `Cycles/KBound.lean` | 206 | `oddCount_lt`: ${K} < {K}₁$, from the measure |
| `Cycles/MStrip.lean` | 153 | `strip_ineqs`, `A_mono` and `kill` |
| `Cycles/MCert82.lean` | generated | the 10 points of the strip at ${m} = 82$, and their kills |
| `Cycles/MCycles.lean` | 81 | `no_small_mcycles`, with the measure as a hypothesis |
| `Cycles/Measure.lean` | 29 | `mcycle_bound` |
| `Musson/` | about 4,500 | `gap_all59`, copied from mmusson/collatz |

`lake build` in `terras/` builds this library, the copied measure and Terras's theorem. The split check at 0.66 is not in the default build. It needs `lake build Cycles.C066`. The cut points come from `terras/split/`, a compiled copy of the checker that plans the cuts, and a script that writes the modules. Neither is trusted. A wrong cut could only make a check fail or take longer.
