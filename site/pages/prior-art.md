---
title: What came before
nav: What came before
description: For each result this project calls new, the closest earlier work we found, what is ours, and how we searched.
section: Results
order: 4.5
---

The [overview](../) lists seven things that may be new here. On 31 December 2026 we searched for earlier work on each of them. There were seven separate searches covering arXiv, Google Scholar, zbMATH, MathOverflow, OEIS, GitHub, the [rStation](https://rstation.ai/problems/collatz) archive and the Collatz Open Research Map. Afterwards we read the key sources ourselves. This page records what turned up.

The search was not exhaustive. Some databases refused automated queries, and we read most of rStation's 520 or so Collatz papers only by title. If you know of earlier work we have missed, please [open an issue](https://github.com/jtauber/collatz/issues).

## The highest machine-checked bounds on cycles

**Ours.** Lean proves that any nontrivial cycle has at least 106 climbs, using nothing but Lean's three standard axioms and its own check of every start below $2^(38)$. Adding Barina's check below $2^(71)$ as the only hypothesis, it proves at least 144. See [the frontier](../frontier/).

**Elsewhere.** Here "at least ${m}$ climbs" is the same as "no ${m}′$-cycle for ${m}′ < {m}$".

- `duyvt6663/collatz` (Lean):
  - 90 climbs with no hypothesis, from a kernel check to $2^(40)$, merged on 30 December;
  - 130 given $2^(71)$;
  - a pull request for 94, with a kernel check to $2^(43)$, was still open on 31 December.
- `Polik9000/Collatz-conjecture` (Lean): 119 climbs, with Barina's check as the only hypothesis, merged on 26 December.
- `LeeMarshall1113/collatz-m-cycles` (Lean): 112 given $2^(71)$.
- `justinalick/collatz-m-cycles-101-lean` (Lean): 102, given $2^(71)$ and Rhin's bound as a further hypothesis.
- **Lean theorems that assume outside results.** Some Lean statements claim more but take the output of outside programs as hypotheses, so they are not checked end to end. One example is `waydelyle/collatz-nontrivial-cycle-bounds-m196`, whose README describes its Lean theorems as conditional reductions to records computed in C++.
- **Proofs no machine has checked.** These claim more still:
  - Hercher (2023): 92;
  - [rStation papers 206](https://rstation.ai/problems/collatz/papers/206) and [247](https://rstation.ai/problems/collatz/papers/247): 167 and 169 given $2^(71)$;
  - Gu's Zenodo preprint of 15 December: 170.

**So** 106 and 144 are the highest bounds we found that a machine has checked from the standard axioms. They are not records overall.

## An exact cap for a climb that lands low

**Ours.** In the one cycle shape left at 76 climbs, a climb that lands below $2^(48)$ has at most 50 odd steps. Exactly two landings reach 50, and both go on to 1. Lean's kernel proves it ([more](../frontier/#landing-low-backwards)).

**Elsewhere.** Two sources bound such a climb analytically, using the identity that $3^({k})$ divides $2^({l}){t} + 1$ and Bugeaud and Laurent's estimate:
- [rStation paper 206](https://rstation.ai/problems/collatz/papers/206), Corollary 4.3 and Lemma 4.7, which also combines such bounds across cuts at low points;
- Ali's preprint in `Abd0r/collatz-m-cycles-launch-gate` (28 November), Proposition 3.

Exact maxima for climbs running *forward* from a low start are older. Examples are Marshall's ${B}_({r})({N})$ in `LeeMarshall1113/collatz-m-cycles` and Alick's two-climb bound. That is a different quantity. We found no earlier exact value for a landing cap. The two landings appear nowhere we searched, including OEIS.

## A 96-bit dictionary filter

**Ours.** A cycle with 76 or 77 climbs would make one of 192.7 billion 96-bit windows match one of a few thousand dictionary words, and none does ([more](../frontier/#two-climbs-and-a-96-bit-filter)). No bound on the overview depends on it.

**Elsewhere.**
- [rStation paper 206](https://rstation.ai/problems/collatz/papers/206), Section 5, tests the top bits of a value against one word, or the word just below it, at a time.
- `LeeMarshall1113/collatz-m-cycles` has matched many windows at once since October, to exclude cycles (`METHOD.md` and `b3join.py`). It joins two sorted lists, with every carry checked exactly. Its windows are 2-adic, on powers of 2/3, with no modulus $3^({n})$.
- Saye (2022) searched the trailing ternary digits of powers of 2, which are 3-adic residues, against a single digit condition.

What we have not seen elsewhere is a many-word dictionary run over windows of the 3-adic residues of powers of 2.

## Explicit constants for starts that have not yet dropped

**Ours.** [Paper 2](../papers/#paper-2) proves constants that are explicit at every scale. The setting is starts in any $2^({n})$ consecutive integers that pass a survival barrier, and the bounds cover the next parity bits and the number of distinct states reached after about ${n}$ log₂ ${n}$ steps. It also gives an exact certified computation of the five-bit case at ${n} = 512$.

**Elsewhere.**
- [rStation paper 28](https://rstation.ai/problems/collatz/papers/28/v3), version 3, Theorem 1, already gives an explicit compression bound at every scale, at a clock of about ${n}^(2)$ steps. Paper 2 shortens the clock and reduces the constant by a factor of $2^(23)$.
- Stronger rates exist in rStation papers 117, 436, 448, 484 and 498. As Paper 2 says, their constants are ineffective, only effective in principle, or not stated numerically.

**Limits.** Paper 2's own scope note sets these out:
- The survival barrier allows a logarithmic slack and is checked at chunk endpoints, so it is not the strict stopping-time test.
- The all-scale bound on the next bits becomes informative only at astronomically large ${n}$. At ${n} = 512$, only the certified computation is.

## An exact answer for one more parity

**Ours.** [Paper 3](../papers/#paper-3): among starts that have not fallen below themselves in 512 steps, the order of the last 178 parities gives exactly no improvement in forecasting a fall by step 528. A 179th can help, but only in one history.

**Elsewhere.** Earlier work compares such observations with a fair coin model, on average and in the limit:
- rStation papers 87 and 89–91 (Weaver and Wren);
- 436, 473 and 477 (Avitia).

None gives an exact decision at a fixed size. The agreement of the two stopping times that Paper 3 uses goes back to Terras, and Rozier and Terracol check it much further. We found nothing earlier on the 178/179 threshold.

## A proof of Sharma's Hypothesis 6.2

**Ours.** The [Sharma paper](../papers/#paper-4) gives a direct proof with an explicit rate. It shows that the first ${j}$ of ${r}$ halving counts lie within a constant multiple of ${j}/{r}$ of their limit, and no closer, uniformly down to ${j} = 2$. A Lean proof of the hypothesis itself is in [`collaboration/Sharma/`](https://github.com/jtauber/collatz/tree/main/collaboration/Sharma).

**Elsewhere.**
- Sharma ([arXiv:2612.47507](https://arxiv.org/abs/2612.47507)) noted that the hypothesis should follow from local limit theory for walks killed below zero.
- Grama and Xiao ([arXiv:2509.14009](https://arxiv.org/abs/2509.14009), 2025, Theorem 3.1) prove a local limit theorem of that kind for walks on a shifted lattice, from any starting point. It gives the hypothesis. Used with growing prefixes it also gives a total variation bound of order ${j}/{r} + {r}^(−1/32) log {r}$. That second term is still about 9 at ${r} = 10^(6)$.
- Diaconis and Freedman's ${k}/{n}$ bound for finite exchangeable sequences (1980) is the classical analogue of the ${j}/{r}$ scale.

Version 2 of our paper credits all three. We found no earlier statement of the sharp ${j}/{r}$ scale.

## Small corrections to Simons and de Weger

**Ours.** We reproduced the tables of Simons and de Weger's *Theoretical and computational bounds for m-cycles of the 3n + 1 problem* in its revised version 1.44 (2010), not the 2005 journal version. It turned up three minor discrepancies ([more](../certainty/#discrepancies-found-in-the-literature)).

**Elsewhere.** We found none of them noted anywhere. We looked at:
- de Weger's list of errata, which covers other papers;
- Hercher (2023) and its corrigendum;
- Lagarias's annotated bibliography;
- the zbMATH review.

Hercher's later bounds make all three moot.
