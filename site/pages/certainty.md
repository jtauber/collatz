---
title: Certainty
description: How the computations are made rigorous, what is proved here and what is taken from the literature, and the small errors in the literature that reproducing it turned up.
nav: How sure we are
section: Methods
order: 6
---

<p class="gentle">New to this? <a href="../learn/lean/">Lesson 11</a> of the tutorial explains the main ideas of this page from the beginning.</p>

A computer proof is only as good as its arithmetic. The bounds on these pages depend on comparisons such as "this fraction lies inside that window" or "this inequality holds with room to spare", and some of the numbers involved have more than twenty digits. This page explains how each kind of computation is made trustworthy.

## Interval arithmetic

`cycles/numbers.py` never computes a real number as a single value. It computes a closed interval $[{a}, {b}]$ with decimal endpoints that is **guaranteed** to contain the true value. A comparison such as `a.certainly_lt(b)` returns true only if every point of ${a}$ is below every point of ${b}$. If the intervals overlap, the answer is "not certain", and the code raises the precision or reports the case. It never guesses.

The guarantee comes from directed rounding:

- Sums, differences, products and quotients use Python's `decimal` module, rounding lower endpoints down and upper endpoints up. Each basic operation is correctly rounded in the chosen direction.
- `decimal` documents `ln` and `exp` as correctly rounded to nearest, so the error is at most half a unit in the last place. Stepping one representable number outward therefore encloses the true value.
- ln and exp are increasing, so they map the endpoints of an interval to the endpoints of its image.

The default precision is 400 decimal digits, so $log₂ 3$, for example, is held in an interval of width about $10^(−399)$. All of Eliahou's windows and every inequality of Simons–de Weger and Hercher that a proof depends on are computed this way. The verification roadmap on [the m-cycle page](../m-cycles/#what-271-does-and-doesnt-change) is the exception. Its thresholds are floating-point estimates, except the starred rows, which were confirmed by the full certified search.

## Exact integers and exact fractions

Wherever possible nothing is approximated at all. The Stern–Brocot walk uses Python's exact `Fraction`. The chain equations of a cycle and the census of [other maps](../variants/) use exact integers. The lattice search lists a **superset** of the points in the strip, using the enlarged interval. Each point is then re-tested exactly, so no candidate can be lost to rounding.

## Floating point with margins

The case-tree prover makes $4.78·10^(11)$ tests, too many for interval arithmetic. It uses IEEE double precision under a discipline that keeps every decision sound:

- Every quantity that enters an acceptance is an **upper bound** with relative error below $10^(−13)$.
- An acceptance requires the inequality to hold with a relative **margin** of $10^(−9)$, which is 10,000 times the possible error.
- Lower bounds on the minimum ${n}₀$ are shrunk by a factor $1 − 10^(−12)$ before rounding down, so they stay valid lower bounds.
- Residues modulo $2^({N})$ are exact integers. The Rust build keeps its integer overflow checks on in release mode, so the 128-bit residue arithmetic can never wrap silently.

The margin is visible in the result: the largest ratio ever accepted is 0.5417399995, just under ${c}/(1 + 10^(−9))$.

## Two programs, one answer

The Python reference and the Rust port of the prover make bit-identical decisions: the same node count, the same evaluation count, and the same hash over every accepted case. A bug would have to occur identically in two programs written in different languages to go unnoticed. The comparison covers every ${c}$ small enough for Python to finish. The final run at ${c} = 0.54174$ is feasible only in Rust, so it rests on that agreement and on the floating-point margins above. A third checker, in Lean and with exact integers, builds trees with the same node counts at 7/10, 17/25 and 0.66.

## The Lean proofs

[Terras's theorem](../terras/), [the cycle bound](../lean-cycles/) ${K} ≥ 72,057,431,991$ and [no ${m}$-cycles with ${m} ≤ 91$](../lean-cycles/#more-climbs-no-m-cycles-with-m-91) are proved in Lean 4 with Mathlib. Lean's kernel checks every step of the proofs, down to the axioms. `#print axioms` reports only `propext`, `Classical.choice` and `Quot.sound`, the standard axioms of Lean's mathematics, for `Terras.terras`, `Cycles.cycle_bound`, the two cycle windows, `Cycles.mcycle_bound`, `Cycles.mcycle_bound_91`, `Cycles.cycle_bound_at_77` and `Cycles.mcycle_bound_101_at_77`, which assume a verification up to $2^(77)$, and `Cycles.cycle_bound_uncond` and `Cycles.mcycle_bound_uncond`, which assume nothing. There is no `sorry` and no custom axiom. The ${m}$-cycle bound uses an irrationality measure proved in [`mmusson/collatz`](https://github.com/mmusson/collatz), whose Lean files are copied into this repository and checked by the same build.

The cycle bound needs a computation: a case tree at ${c} = 3/4$, and the split one at 0.66. Lean's kernel runs it with `decide +kernel`, not as compiled code, so no compiler has to be trusted. The ${m}$-cycle bounds' computations are checked the same way: 10 lattice points for ${m} ≤ 82$, 707 for ${m} ≤ 91$ and 1,329 for ${m} ≤ 101$ at $2^(77)$. Barina's verification is a hypothesis of every one of these theorems, not something Lean checks, and the theorems at $2^(77)$ assume a verification nobody has done yet. The exceptions are the two [with no hypothesis](../lean-cycles/#with-no-hypothesis): there the kernel itself checks every ${n} < 2^(28)$, in about 290 seconds of computing, and that is enough for at least 31 climbs and 47,468 odd members. Longer checks are not in the default build: every ${n} < 2^(31)$ in about half an hour of computing gives 35 climbs and 79,335 odd members, every ${n} < 2^(36)$ in about 12 hours of computing gives 41 climbs and 190,537 odd members, and every ${n} < 2^(38)$ in about 38 hours gives 44 climbs.

## What is proved here and what is taken from the literature

Taken as inputs and not re-proved:

- **Rhin's bound** for linear forms in $ln 2$ and $ln 3$, used as Lemma 12 of Simons–de Weger. This is the one input from transcendence theory, and only the [m-cycle](../m-cycles/) results and Steiner's theorem use it. The m-cycle results do not actually need it: weaker bounds proved in Lean give the same search ([details](../m-cycles/#the-lower-bound-transcendence)), and ${m} ≤ 91$ is proved in Lean with one of them.
- **The verification bounds** ${X}₀$: Barina's $2^(71)$, and the older bounds used to check Eliahou and Hercher.
- **The statements** of Hercher's Theorems 16, 21 (with its corrigendum) and 27 and his Lemma 9, and of Simons and de Weger's Lemmas 4–16. The code implements these statements exactly. It does not re-prove them, except that Theorem 27 is also re-proved by the case search at ${X}₀ = 2^(71) − 1$, and Lemma 9, the window that Theorem 27 gives there, Simons and de Weger's Corollary 5 and Lemma 7, and Hercher's Theorem 21 in a form of our own, are proved in [Lean](../lean-cycles/).

Proved or computed here: every bound and every count on these pages (apart from the roadmap estimates), the case-tree proof at $2^(71)$, Terras's theorem, the bounds ${K} ≥ 72,057,431,991$ and ${m} ≥ 92$ in Lean (and, if every ${n} < 2^(77)$ reaches 1, ${K} ≥ 890,638,885,193$ and ${m} ≥ 102$), and the whole study of [other maps](../variants/).

## Discrepancies found in the literature

Reproducing the tables in Simons and de Weger's revised version 1.44 (2010) of their Acta Arithmetica paper turned up three small discrepancies. None affects any conclusion, and Hercher's later bounds make all three moot. We have not found them noted elsewhere.

1. **Lemma 18 appears to list only primitive lattice points**, that is, points with $gcd({K}, {N}) = 1$; the paper describes a brute-force search and does not say. Nothing appears to rule out a cycle with $gcd({K}, {N}) > 1$. For ${m} = 77$, for example, the point ${K} = 260,883,866,295,429,880$, twice a listed candidate, also satisfies Corollary 5 and Lemma 7 and is not listed. It falls once ${X}₀ ≥ 18.6·2^(60)$, which today's ${X}₀$ easily exceeds, so nothing downstream changes. The code includes non-primitive points.
2. **Lemma 18(c), ${m} = 80$:** there are 13 primitive candidates, not 12. The largest ${K}$ and the threshold at which it falls agree with the paper, so this is most likely a typo.
3. **The lower bound ${K} ≥ 1.1173·10^(17)$** in Lemma 18(c) and Theorem 3(d) is valid but not sharp. That point violates Corollary 5 for every ${m} ≤ 100$. The smallest surviving ${K}$ is 117,972,833,293,231,014, the paper's own smallest candidate for ${m} = 76$ and 77 in Lemma 18(b).

## Tests

`python3 -m unittest discover -s tests -v` runs 71 tests in about 40 seconds. They check the reproduced numbers against the literature, some of them at smaller sizes than the full runs (Steiner's search to ${K} = 1000$, for instance, and Eliahou's length formula to $2·10^(8)$). They also check the Python and Rust provers against each other, the census against an independent cycle finder, and the stopping-time counts against direct iteration.
