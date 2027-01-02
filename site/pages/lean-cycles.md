---
title: The cycle bound in Lean
description: The case-tree checker, rewritten with exact integers, proved sound in Lean 4 and run by Lean's kernel. It proves K ≥ 72,057,431,991 with every step checked by machine, and shows how far the kernel can take the search. The same library proves that no nontrivial cycle climbs 91 times or fewer, and, from the kernel's own check of every number below 2³⁶, 40 times or fewer with no hypothesis at all.
nav: The cycle bound in Lean
section: Results
order: 2
highlight: K
---

<p class="gentle">New to this? <a href="../learn/lean/">Lesson 11</a> of the tutorial explains the main ideas of this page from the beginning.</p>

[The case-tree prover](../prover/) works in floating point. Its trust rests on two programs that agree and on margins far larger than the rounding error ([certainty](../certainty/#floating-point-with-margins)). This page is about a third version, in Lean 4. The checker is rewritten with exact integers, Lean proves that whenever it accepts the cycle window follows, and Lean's kernel runs it. The proof is in `terras/Cycles/`, beside [Terras's theorem](../terras/).

> If every ${n} ≤ 2^(71) − 1$ reaches 1, then every nontrivial cycle has at least **72,057,431,991** odd members and at least **114,208,327,604** members.

```lean
theorem cycle_bound {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, T^[i] m = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    72057431991 ≤ oddCount p x ∧ 114208327604 ≤ p
```

Here `T` is the shortcut map, `x` is a member of the cycle, `p` is its length ${N}$ and `oddCount p x` is its number of odd members ${K}$. Barina's verification enters as the hypothesis `hreach`. It is a computation from 2025 that Lean does not repeat. `#print axioms Cycles.cycle_bound` lists only Lean's three standard axioms.

This is [Eliahou's bound](../eliahou/) at $2^(71)$, and it was already in Lean, in [solve-collatz](https://github.com/bohemian-miser/solve-collatz). What is new is the route. It goes through the case-tree checker, so the same proof with a bigger computation would give the prover's ${K} ≥ 137,528,045,312$. [A later section](#the-step-out-of-reach) explains why that computation is out of reach for now. The next two prove a second bound, on how often a cycle climbs: [no ${m}$-cycles with ${m} ≤ 82$](#few-climbs-no-m-cycles-with-m-82), then [with ${m} ≤ 91$](#more-climbs-no-m-cycles-with-m-91). The last does without the hypothesis: Lean's kernel [checks a range itself](#with-no-hypothesis).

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

The other side of the window is exact. In a cycle $2^({N}) {x} = 3^({K}) {x} + {g}$ with ${g} ≥ {K} ≥ 1$, so $3^({K}) < 2^({N})$. With Barina's bound and ${c} = 3/4$, the two sides put ${N}/{K}$ strictly between two neighbouring fractions of the [Stern–Brocot tree](../fractions/#the-sternbrocot-tree):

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

`runs p x` counts the steps round the cycle from an even member to an odd one, where the climbs start. This is Simons and de Weger's own method at Barina's $2^(71)$. [The next section](#more-climbs-no-m-cycles-with-m-91) takes it to Hercher's ${m} ≤ 91$. `#print axioms Cycles.mcycle_bound` again lists only the three standard axioms.

The proof follows [the lattice search](../m-cycles/#the-lattice-search), with four changes that turn it into a finite check of whole numbers:

- **Corollary 5 as a product.** If every member is at least ${X}$, the climbs give ${X}^({m}) 2^({N}) ≤ ({X} + 1)^({m}) 3^({K})$ (`cor5`). Logarithms are left to the end.
- **Lemma 7 with a fraction.** Lemma 7 compares the start of each climb with the start of the next through $log₂ 3$. Any ${ρ} ≥ log₂ 3$ will do, and ${ρ} = 65/41$ keeps it in whole numbers. For the least member ${x}$, $2^({K} · 41^({m}−1)) ≤ ({x} + 1)^({E}ₘ)$, where $24 {E}ₘ = 65^({m}) − 41^({m})$ (`lemma7_65_41`).
- **A measure in place of Rhin's bound.** The bound $2^({N}) ≤ 2^(172) {K}^(58) (2^({N}) − 3^({K}))$ (`gap_all59`) puts the least member below $2^(173) {m} {K}^(58)$. With Lemma 7 that gives ${K} < 183,897,420,366,515,572,281$, about $1.8 · 10^(20)$, for every ${m} ≤ 82$ (`oddCount_lt`). A short certificate covers every larger ${K}$ at once, by doubling.
- **One strip for every ${m}$.** Corollary 5's strip widens as ${m}$ grows, and Lemma 7's demand on ${x}$ grows as ${m}$ shrinks. So the strip for ${m} = 82$ holds every point a smaller ${m}$ could use, and a point ruled out there is ruled out for every smaller ${m}$ too (`A_mono`).

With ${X} = 2^(71)$, Corollary 5 puts every cycle in the strip $0 < {Λ} ≤ 82/2^(71)$, about $3.5 · 10^(−20)$ wide. With log 2 and log 3 to 45 places, `linarith` and `interval_cases` prove that the strip holds only 10 lattice points below ${K}₁$. At each of them ${Λ}$ exceeds $82/2^({s})$, with ${s}$ from 72 to 75. Corollary 5 with the least member as the floor then puts that member below $2^({s})$, while Lemma 7 needs it far larger (`kill`). The kernel checks the 10 kills with `decide`. The list is written by `cycles/lean_mcert.py` (`MCert82.lean`). At ${m} = 83$ the strip holds 16 points and one survives, which is where Simons and de Weger's tests stop.

The measure comes from [`mmusson/collatz`](https://github.com/mmusson/collatz), whose Lean proofs follow the papers on Collatz cycles one by one. `gap_all59` has two halves. Below ${K} ≈ 3.15 · 10^(50)$ it follows the continued fraction of $log₂ 3$ for 102 steps with certified brackets. From ${K} = 2^(167)$ on, it uses Padé approximants of the kind Hata and Rhin use, which give $|log₂ 3 − {p}/{q}| ≥ {q}^(−59)$. Those files, about 4,500 lines under the Apache License, are copied into `terras/Musson/`, with their results about cycles cut away. Porting them to our Mathlib took two small edits.

## More climbs: no m-cycles with m ≤ 91

Hercher's [Theorem 21](../m-cycles/) takes the bound to 91, and it is in Lean too.

> If every ${n} ≤ 2^(71) − 1$ reaches 1, then every nontrivial cycle climbs and falls at least **92** times.

```lean
theorem mcycle_bound_91 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ n, 1 ≤ n → n ≤ 2 ^ 71 - 1 → ∃ i, T^[i] n = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    92 ≤ runs p x
```

Simons and de Weger's tests use one number from the cycle, its least member. Hercher's use the start of every climb. The proof here takes his Theorem 21 with the window from its corrigendum, which repairs an error in the original proof found by Xinjun Wang. It skips the rest of his route, his Theorem 14, his Corollary 17 and the bootstrap.

- **Corollary 5, climb by climb.** With each climb's own start ${s}ⱼ$ in place of the least member, ${Λ} ≤ ∑ 1/{s}ⱼ$ (`lam_le_sum_inv`). The climb starts form a sequence that repeats round the cycle (`start_period`).
- **Lemma 20.** With ${x}ⱼ = log({s}ⱼ + 1)$, ${x}ⱼ₊₁ ≤ {ρ} {x}ⱼ$ for any ${ρ} ≥ log₂ 3$, and $∑ {x}ⱼ ≥ {K} log 2$ (`start_log`, `sum_log_start`).
- **The window.** Of the stretches of ${m}₂$ climbs in a row, the one with the largest $∑ {x}$ carries at least ${m}₂/{m}$ of the total. The climb just before it is no larger than its last, so the chain closes up round the window (`max_window`).
- **Two floors.** In a chain that closes up, if $∑ {y}ⱼ ≥ {v} (1 + {ρ} + ⋯ + {ρ}^({r}−1))$, then every ${y}ⱼ ≥ {v}$ and all but one ${y}ⱼ ≥ (1 + {ρ}) {v}/2$ (`two_floors`). This takes the place of the corrigendum's convexity argument. Outside the window, every climb start is at least $2^(71)$.

With ${ρ} = 485/306$ (as $3^(306) < 2^(485)$) this gives ${Λ} ≤ (91 − {m}₂)/2^(71) + 1/(2^({a}₁) − 1) + ({m}₂ − 1)/(2^({a}₂) − 1)$, with whole numbers ${a}₁$ and ${a}₂$ below the two floors (`thm21`). The 45-place logs bound ${Λ}$ from below. As before, one strip, at ${m} = 91$ with ${K} < 1.26 · 10^(22)$, serves every ${m} ≤ 91$. It holds 707 points in 13 rows. For each point, the kernel tries window sizes from 91 down until one rules the point out (`hsearch`, proved sound once). 697 points fall to the whole cycle as the window, and the other 10 to window sizes from 82 to 90. The tightest has one bit to spare. Each row is one `decide`, written by `cycles/lean_hcert.py` (`HCert91.lean`), and the 13 take about 2 seconds. At ${m} = 92$ the same check leaves one point, ${K} = 205,632,218,873,398,596,256$, the [candidate](../m-cycles/) that Hercher's own tests leave there too.

### From the authors' own hypotheses
Each paper assumed the verification known when it was written, all of it below Barina's $2^(71)$. The same proofs run from those smaller floors, so Lean proves each paper's theorem from the paper's own hypothesis (`Classic.lean`, and `mcycle_bound_91_hercher` in `Hercher.lean`):

| paper | assumed: every ${n}$ below | its result | Lean, from the same hypothesis |
|---|---|---|---|
| [Eliahou](../eliahou/) 1993 | $2^(40)$ | length ≥ 17,087,915, of the form $301994{a} + 17087915{b} + 85137581{c}$ | ${K} ≥ 10,781,274$ and length ≥ 17,087,915, of that form |
| Simons and de Weger, revised 2010 | $5 · 2^(60)$ | no ${m}$-cycles with ${m} ≤ 75$ | at least 78 climbs |
| Hercher 2023 | $695 · 2^(60)$ | ${K} > 7.20 · 10^(10)$; no ${m}$-cycles with ${m} ≤ 91$ | ${K} ≥ 72,057,431,991$; at least 92 climbs |

The ${K}$ bounds take the three-quarters window at the lower floor and the Farey step; Eliahou's needs the neighbours $16785921/10590737$ and $301994/190537$. His form of the lengths, with ${b} ≥ 1$ and ${a}{c} = 0$, comes from the same window: it puts the pair (length, ${K}$) strictly between the rays through $(85137581, 53715833)$ and $(301994, 190537)$, and the ray through $(17087915, 10781274)$ cuts that wedge into two wedges whose corner vectors have determinant 1, so the coordinates are whole numbers (`eliahou_lengths`). The climb bounds take the Theorem 21 route above. Hercher's floor, about $2^(69.44)$, is just above the $2^(69.41)$ that the route needs for 92 climbs, and the strip there holds 2,071 points. From Simons and de Weger's floor the route goes two climbs past their own tests, which give at least 76 there (their 2005 version proved 69, from a smaller verification): the strip for at most 77 climbs holds 334 points, and at 78 one point survives.

### Ready for 2⁷⁷

The kill takes the floor $2^({e})$ and the precision of the logs as parameters, so the same proof runs at any verification bound. Nobody has checked the conjecture up to $2^(77)$ yet, but [Angeltveit](../m-cycles/#what-271-does-and-doesnt-change) estimates that it is within reach. Lean already proves what it would give:

> If every ${n} ≤ 2^(77) − 1$ reaches 1, then every nontrivial cycle climbs and falls at least **102** times.

```lean
theorem mcycle_bound_101_at_77 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ n, 1 ≤ n → n ≤ 2 ^ 77 - 1 → ∃ i, T^[i] n = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    102 ≤ runs p x
```

The strip at ${m} = 101$, with ${K} < 1.38 · 10^(24)$, holds 1,329 points in 31 rows, checked in about 4 seconds (`HCert101At77.lean`). The logs need 55 places here, not 45: at ${K}$ near the convergent denominator ${q}₄₅ ≈ 3.1 · 10^(22)$, ${Λ}$ is about $4 · 10^(−25)$, below what 45 places can resolve. At ${m} = 102$ the check leaves ${q}₄₅$ itself, as Hercher's tests do.

Nothing here needs the verification bound to be a power of 2: `hkill` and `no_mcycles_of` take any floor ${N}$. A verification to $2^(74.3)$, for instance, would give ${m} ≤ 92$ by this route, and one to $2^(73.84)$ with [two climbs at a time](#two-climbs-at-a-time). A trial certificate at that floor, 118 points, checks in a few seconds.

The bound on ${K}$ moves too, and much more cheaply. At $2^(77)$ the window at ${c} = 3/4$, a few nodes in the kernel again, already reaches the [next step](../prover/#the-next-step-is-far-away) of the staircase (`cycle_bound_at_77`):

> If every ${n} ≤ 2^(77) − 1$ reaches 1, then every nontrivial cycle has at least 890,638,885,193 odd members and length at least 1,411,629,234,715.

### Two climbs at a time

Outside the window, each climb is charged $1/{N}$, the bound Corollary 5 gives for its start. Kept whole, Corollary 5 is exact: a climb of ${k}$ odd steps from ${s}$ adds $log(1 + (1 − (2/3)^({k}))/{s})$ to ${Λ}$ (`lam_le_sum_g` in `Pairs.lean`). Two climbs in a row then cost at most $3/(2{N})$ when every number below ${N}$ is verified (`pair_le`):

- If the fall after the first climb halves twice or more, the climb started at $2{N} + 1$ or above. By Hercher's Lemma 9, $({s} − 1)/2$ joins the cycle one step sooner, so it is not verified either.
- If the fall halves once, the next start ${s}′$ has $2{s}′ + 1 = (3/2)^({k})({s} + 1)$. For ${k} = 1$ the first climb costs $1/(3{s}) ≤ 1/(2{N})$. For ${k} ≥ 2$ the next start is at least ${s}/(2 (2/3)^({k}))$, and the two cost at most $(13/9)/{N}$.

So ${R}$ climbs in a row cost at most $(3⌊{R}/2⌋ + 2 ({R} mod 2))/(2{N})$ (`arc_le`, `thm21_pairs`). Hercher's Theorem 14 charges $(97{R} + 73)/(162{N})$: less from three climbs on, more for two. With this charge the route needs 0.31 bits less verification on average, and for ten values of ${m}$ less than Hercher's full method, for instance $2^(73.84)$ against $2^(73.87)$ for ${m} ≤ 92$. At the kernel's own floors pairs gain a climb, at $2^(28)$ and at $2^(38)$.

Four climbs in a row cost at most $11/(4{N})$ (`quad_le` in `Quads.lean`), less than two pairs and less than Theorem 14's $2.85/{N}$. Write ${a} = 1/{s}$ and ${u} = (2/3)^({k})$. The proof uses only that each climb's fall halves twice or more, so ${a} ≤ 1/(2{N})$, or once, so the next start has ${a}′ ≤ 2{u}{a}$. Two climbs then cost at most $3/(2{N})$, or $5/(4{N})$ if the second starts at $2{N}$ or above, and three after a single halving at most ${a} + 5/(4{N})$; four cost at most $11/(4{N})$ however the second one falls. The worst four come close, at about $2.698/{N}$. In general Theorem 14 is nearly tight: a search over climb patterns puts the worst ${R}$ climbs at $(97{R} + 65)/(162{N})$ or $(97{R} + 49)/(162{N})$ for odd or even ${R}$, against its $(97{R} + 73)/(162{N})$. Four at a time save another 0.06 bits on average, and at $2^(38)$ they give one more climb than the full method. A sharper charge saves another 0.1 bits on average, but no charge gains a climb. The candidate cycles that block 32 climbs at $2^(28)$ and 45 at $2^(38)$ come closest with a window that has five climbs outside it, with $3.245/{N}$ and $2.783/{N}$ to spare, where the worst five climbs cost about $3.395/{N}$. Beyond 44 climbs, this route needs a longer check.

## With no hypothesis

Everything above assumes a verification that Lean does not check. The kernel can do a smaller one itself. `reach_28` says that every ${n} < 2^(28)$ reaches 1. By strong induction it is enough that every ${n} ≥ 2$ below $2^(28)$ drops below itself. Even numbers drop in one step and ${n} = 4{k} + 1$ in two. The rest, ${n} = 4{k} + 3$, are sorted into a tree of residue classes.

A class ${r}$ mod $2^({j})$ goes into the tree with the first ${j}$ steps of its members, which are affine by the [shift lemma](../terras/#parity-vectors): $T^({j})({r} + 2^({j}){m}) = {v} + 3^({o}){m}$, where ${o}$ counts the odd steps. If ${v} < {r}$ and $3^({o}) ≤ 2^({j})$, every member of the class drops at step ${j}$, and the class is done. Otherwise it splits into two classes mod $2^({j} + 1)$, each one step further:

{{derivation: class-drop}}

Lean proves the tree sound once, so the kernel only has to run it. Below $2^(28)$, only 3,524,586 of the $2^(26)$ classes get down to single numbers. Each of those runs on until it drops, at most 367 more steps, eight steps at a time: $T^(8)({a} + 256{m}) = T^(8)({a}) + 3^({o}){m}$, so a table of 256 entries, which the kernel checks, gives each jump.

The tree is written for the kernel, with its own operations on natural numbers in place of Lean's decidability machinery. Below $2^(20)$ it takes under a second, where running every number takes 50 seconds. The check below $2^(28)$ is split into 16 files of about equal work, which `lake build` checks in parallel: about 290 seconds of computing, or half a minute on 18 cores.

With `reach_28` in place of Barina's verification, the proofs above go through, with [two climbs at a time](#two-climbs-at-a-time) for the climb bound (`Uncond.lean`):

> Every nontrivial cycle climbs and falls at least **31** times, has at least 47,468 odd members, and has length at least 75,235. No hypothesis.

The first is the frame of the ${m} ≤ 91$ proof with a strip of 583 points at ${m} = 30$. The second is the 3/4 window at $2^(28) − 1$. Both rest only on Lean's three standard axioms. For 32 climbs the check would have to reach about $2^(28.2)$.

Longer checks are not in the default build. They give more:

| check below | computing | on 18 cores | climbs at least | odd members at least |
|---|---|---|---|---|
| $2^(28)$ | 5 minutes | half a minute | 31 | 47,468 |
| $2^(31)$ | half an hour | 2 minutes | 35 | 79,335 |
| $2^(33)$ | an hour and a half | 6 minutes | 35 | 190,537 |
| $2^(36)$ | about 12 hours | 41 minutes | 41 | 190,537 |
| $2^(38)$ | about 38 hours | 2 hours 14 minutes | 44 | 190,537 |

With the longest, `lake build Cycles.Uncond38`:

> Every nontrivial cycle climbs and falls at least **44** times, has at least 190,537 odd members, and has length at least 301,994. No hypothesis.

The work grows by about 1.8 with each doubling of the range. Below $2^(38)$ the tree has about 4.2 billion nodes, and 1,934,757,182 numbers run on to the end. For 45 climbs the check would have to reach about $2^(38.4)$; a check to $2^(39)$, about 70 hours of computing, would give 47. The bound on ${K}$ next rises at $2^(39.4)$, to 10,781,274.

Each further climb costs more verification. By the route proved in Lean, and by Hercher's full method run in Python, from the kernel's own checks up to Barina's $2^(71)$ (92 climbs) and $2^(77)$ (102):

{{diagram: climbs}}

`mmusson/collatz` checks every ${n} < 293,601,280$ in the kernel, a little beyond $2^(28)$, with a residue sieve of its own. From that it proves the same ${K} ≥ 47,468$ with no hypothesis, so here that bound is an independent check; the longer checks go beyond it. For climbs it proves that at most two is trivial, and, at $2^(24)$, that the lap from the least member has at least 18 runs or at least 225,644,606 odd steps. As far as we know, `mcycle_bound_uncond` is the first bound in Lean with no hypothesis on the climbs of every cycle beyond two.

Since then, climbs charged two and three at a time have taken the same check to $2^(38)$ much further: Lean now proves at least 106 climbs with no hypothesis, and 144 given $2^(71)$, using four four-climb caps from `duyvt6663/collatz`, three five-climb results by Gemini and Gemini's checks of two search tables. That work is on [the frontier](../frontier/).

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
| `Cycles/Logs.lean` | 80 | log 2 and log 3 to 30, 45 and 55 decimal places |
| `Cycles/Bound.lean` | 124 | `farey`, `bound_of_window`, `cycle_bound`; `cycle_bound_at_77` |
| `Cycles/C066.lean`, `Cycles/C066/` | generated | `Cycles.C066.window`, from the split check at ${c} = 0.66$ |
| `Cycles/Runs.lean` | 411 | `runs`; Corollary 5 (`cor5`) and Lemma 7 (`lemma7_65_41`) of Simons and de Weger |
| `Cycles/KBound.lean` | 206 | `oddCount_lt`: ${K} < {K}₁$, from the measure |
| `Cycles/MStrip.lean` | 187 | `strip_ineqs` (`strip_ineqs_gen` for any floor), `A_mono` and `kill` |
| `Cycles/MCert82.lean` | generated | the 10 points of the strip at ${m} = 82$, and their kills |
| `Cycles/MCycles.lean` | 81 | `no_small_mcycles`, with the measure as a hypothesis |
| `Cycles/Measure.lean` | 29 | `mcycle_bound` |
| `Cycles/Climbs.lean` | 328 | the climb starts as a sequence; Corollary 5 climb by climb (`lam_le_sum_inv`) |
| `Cycles/Block.lean` | 271 | `max_window` and `two_floors`, on real sequences |
| `Cycles/Thm21.lean` | 376 | `thm21`, Hercher's Theorem 21 in our form; `hkill` and `hsearch`, for any floor |
| `Cycles/HCert91.lean` | generated | the 707 points of the strip at ${m} = 91$, a row at a time |
| `Cycles/HCert101At77.lean` | generated | the 1,329 points of the strip at ${m} = 101$, at $2^(77)$ |
| `Cycles/HCert91Floor.lean` | generated | the 2,071 points of the strip at ${m} = 91$, at $695 · 2^(60)$ |
| `Cycles/Hercher.lean` | 141 | `no_mcycles_of`, the frame for any verification bound; `mcycle_bound_91`; `mcycle_bound_91_hercher`; `mcycle_bound_101_at_77` |
| `Cycles/HCert77Floor.lean` | generated | the 334 points of the strip at ${m} = 77$, at $5 · 2^(60)$ |
| `Cycles/Classic.lean` | 144 | `cycle_bound_eliahou`, `eliahou_lengths`, `cycle_bound_hercher` and `mcycle_bound_sdw`: the classic bounds from their own hypotheses |
| `Cycles/Reach.lean` | 323 | the residue tree, the jump table and their soundness (`treeK_sound`, `treeK_of_subK`) |
| `Cycles/Sieve28/` | generated | 16 files, each checking a range of the tree's 256 subtrees at depth 8 |
| `Cycles/Reach28.lean` | generated | `reach_28`: every ${n} < 2^(28)$ reaches 1, by the kernel |
| `Cycles/Pairs.lean` | 574 | `lam_le_sum_g`, Corollary 5 exactly; `pair_le` and `arc_le`, two climbs at a time; `thm21_pairs`, `hsearchP` and `no_mcycles_of_pairs` |
| `Cycles/Quads.lean` | 455 | `quad_le` and `arc4_le`, four climbs at a time; `thm21_quads` and `hsearchQ` |
| `Cycles/PCert30At28.lean` | generated | the 583 points of the strip at ${m} = 30$, at $2^(28)$, checked with pairs |
| `Cycles/Uncond.lean` | 56 | `cycle_bound_uncond` and `mcycle_bound_uncond`, with no hypothesis |
| `Cycles/Uncond31.lean` | 52 | the same from the check to $2^(31)$ (`Sieve31/`, `Reach31.lean`, `HCert34At31.lean`), not in the default build |
| `Cycles/Uncond33.lean` | 37 | ${K} ≥ 190,537$ from the check to $2^(33)$ (`Sieve33/`, `Reach33.lean`), not in the default build |
| `Cycles/Uncond38.lean` | 53 | 44 climbs and ${K} ≥ 190,537$ from the check to $2^(38)$ (`Sieve38/`, `Reach38.lean`, `QCert43At38.lean`), not in the default build |
| `Cycles/Uncond36.lean` | 51 | 41 climbs and ${K} ≥ 190,537$ from the check to $2^(36)$ (`Sieve36/`, `Reach36.lean`, `HCert40At36.lean`), not in the default build |
| `Musson/` | about 4,500 | `gap_all59`, copied from `mmusson/collatz` |

`lake build` in `terras/` builds this library, the copied measure and Terras's theorem. The split check at 0.66 and the checks to $2^(31)$, $2^(33)$, $2^(36)$ and $2^(38)$ are not in the default build. They need `lake build Cycles.C066`, `Cycles.Uncond31`, `Cycles.Uncond33`, `Cycles.Uncond36` and `Cycles.Uncond38`. The cut points come from `terras/split/`, a compiled copy of the checker that plans the cuts, and a script that writes the modules. Neither is trusted. A wrong cut could only make a check fail or take longer.
