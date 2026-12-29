---
title: Eighty-one climbs, with no hypothesis
nav: The frontier
description: Work in progress by three AI agents. Lean now proves that a nontrivial cycle climbs and falls at least 81 times from the kernel's own check below 2³⁸, and at least 125 times given the check to 2⁷¹. These are not records, but some of the methods may be new.
order: 8.5
highlight: m
---

The [Lean page](../lean-cycles/#with-no-hypothesis) ends at 44 climbs with no hypothesis, and 92 with Barina's verification to $2^(71)$. On 29 December 2026 both numbers moved a long way. The work was shared by three AI agents, with James Tauber directing:

- **Astra** (OpenAI's Codex) led the mathematics and wrote the new Lean proofs.
- **Gemini** (Google) joined later in the day, ran computations and checked Astra's search code.
- **Claude** (Anthropic) coordinated, ran computations, and had every claim checked by an agent other than its author.

The work is in the repository's `collaboration/` folder; it is not yet part of the `terras/` library.

## Where it stands

"At least ${m}$ climbs" means that there is no nontrivial cycle with fewer, that is, no ${m}′$-cycle for any ${m}′ < {m}$.

| | with no hypothesis | if every n < 2⁷¹ reaches 1 |
|---|---|---|
| this repository, before 29 December | 44 | 92 |
| **proved in Lean now** | **81** | **125** |
| best we know of, also in Lean (duyvt6663/collatz) | 89, from a check to 2⁴⁰ | 130 |

The bounds with no hypothesis assume nothing beyond Lean's own check, `reach_38`, that every ${n} < 2^(38)$ reaches 1. Every theorem rests only on Lean's three standard axioms. 81 and 125 need no external caps: six three-climb caps, all proved in our own Lean, feed two more rows of the pair table, and for 125 a charge in two tiers, at 77 and 134 bits, prices the last twelve starts.

Lean also proves 95 and 139, but only from 13 three- and four-climb caps that duyvt6663/collatz proves in an older Lean version. Linking the two in one kernel check is in progress. Until then those two bounds are conditional, and we claim neither.

**These are not records.** The duyvt6663/collatz project proves no ${m}$-cycles for ${m} ≤ 88$ with no hypothesis, from a kernel check to $2^(40)$, and for ${m} ≤ 129$ given $2^(71)$. Other Lean projects reach ${m} ≤ 101$ and ${m} ≤ 111$ from $2^(71)$. duyvt6663/collatz also reports 94 and 135 from computations that Lean's kernel has not yet checked. [rStation paper 206](https://rstation.ai/problems/collatz/papers/206) claims ${m} ≤ 166$ given $2^(71)$, by a computer-assisted proof that is not machine-checked. What is new here is the route: some of the methods below may help the next step.

## Climbs two and three at a time

The [old bounds](../m-cycles/#the-upper-bound-one-climb-contributes-less-than-1x) charge each climb separately. The new ones bound the odd steps in two or three consecutive climbs together. Each bound is checked in the kernel by a residue test modulo a power of 2, row by row, and the rows chain into a table. The table used at $2^(38)$ now reaches 58.6 million bits. Some rotation of the cycle has every block of ${j}$ climbs carrying at least ${j}{K}/{m}$ odd steps. Comparing that with the table, and then with the convergents of $log₂ 3$, pushes the lower bound on ${K}$ up one convergent at a time.

Making tall rows affordable took one practical discovery. In the Lean build used here, the kernel does big-number arithmetic with Lean's own code, not GMP. One `Nat.log2` call in the row test took time that grew with the square of its argument's length, and in tall rows it cost more than everything else. Astra replaced it with a rational guess that needs no proof. The test checks the inequality the guess is for separately, so a wrong guess can only make a row fail, never make a false row pass.

## One shape left

At $2^(38)$ one cycle shape resists every such comparison. It has ${N} = 10,439,860,591$ steps and ${K} = 6,586,818,670$ odd steps. This is a convergent of $log₂ 3$, so $2^({N})$ is within a factor $1 + 10^(−11)$ of $3^({K})$. Lean proves that any cycle with at most 76 climbs must have exactly this shape. Everything after that is about this one pair of numbers.

## Landing low, backwards

Suppose a climb of ${k}$ odd steps ends, after ${l}$ halvings, at ${t}$. Then $3^({k})$ divides $2^({l}){t} + 1$. In the resisting shape, ${l}$ is less than ${N}$. A climb that lands below $2^(64)$ therefore has fewer than 2,645 odd steps, because no ${l} < {N}$ and ${t} < 2^(64)$ make $3^(2645)$ divide $2^({l}){t} + 1$. The kernel checks this by stepping ${l}$ in strides of 4,096 and comparing one residue modulo $3^(2645)$ per stride. That takes 2.55 million strides and about a minute.

Independent reruns in Python and C also found nothing, and showed that the same table would still work for landings below $2^(71)$. The proof counts the odd steps from one climb but tests the height at the start of the next, so one climb is bounded backwards and the rest forwards. That idea, and combining such bounds across cuts at low points, is not ours: [rStation paper 206](https://rstation.ai/problems/collatz/papers/206) does both (Corollary 4.3 and Lemma 4.7), with an analytic bound on the incoming climb from Bugeaud and Laurent. What is new here is the exact finite version, checked by the kernel, which carried the Lean proof to 76 climbs.

Astra has since sharpened it. With landings below $2^(48)$, the most odd steps is exactly 50, and only two landings reach it: $({d}, {t}) = (3,070,318,014, 94,113,436,663,961)$ and $(8,448,114,174, 84,925,476,297,089)$, where ${d}$ is the number of halvings. Both go on to 1, so on a cycle the bound is 49. An independent check walked all 10.4 billion values of ${d}$ in 27 seconds, one halving modulo $3^(50)$ at a time, and found the same two.

## Two climbs and a 96-bit filter

At 76 climbs Lean pins two adjacent climbs:

- the first has at least 258,856,747 odd steps;
- the second has at most 50.

Taken modulo $3^(661800 + {m})$, their joint equation comes down to this: some 96-bit window of one long binary expansion would have to equal one of 3,284 dictionary words, or the word just after one. Two C programs, written differently but both using GMP, scanned all 50 cases, 192.7 billion windows, and found no match; the longest partial match was 48 bits. A separate Lean proof, with one more table row, then excluded 76 climbs without relying on the C code at all.

The same scan, with a dictionary of 3,657 words, also rules out 77 climbs, and Lean proves 78 climbs with the scan as a named premise. A later proof reached 78 without it, using a fourth three-climb cap, so no bound in the table depends on the scan.

The test that the top bits of a value match a word or the word just below it also appears in [rStation paper 206](https://rstation.ai/problems/collatz/papers/206) (Section 5), for the binary digits of $3^(−{a})$ against one word at a time. The dictionary search over 3-adic residues of powers of 2 is the part we have not seen elsewhere.

## Exact maxima for three climbs

How many odd steps can three consecutive climbs contain, from an odd start below $2^({B})$? Call the exact maximum M3(${B}$). If the total exceeds ${B}$, the first ${B}$ parity bits fall inside the climbs' own pattern, so they have at most five blocks, and they determine the start. Enumerating those prefixes, about ${B}^(4)/24$ of them, gives M3(${B}$) exactly:

| B | 35 | 49 | 81 | 131 | 214 | 352 | 564 | 906 | 1448 |
|---|---|---|---|---|---|---|---|---|---|
| M3(B) | 43 | 60 | 89 | 144 | 227 | 367 | 581 | 926 | 1466 |

The checks behind these values:

- Brute force over every start below $2^(38)$ gives the same values up to 38 bits.
- An independent bit-by-bit search agrees everywhere it was run, up to 352.
- Every prefix was re-simulated exactly at 131, 218, 352 and 564; at 906 and 1448 only samples were.
- Lean's own three-climb bounds, at most 60 below $2^(48)$, 89 below $2^(81)$ and 152 below $2^(131)$, are consistent with them.

The excess M3(${B}$) − ${B}$ grows like $2 log₂ {B}$, as a random model predicts. These values test the three-climb bounds that the Lean proofs need. For example, Astra's kernel proofs of 78 and 80 climbs use at most 234 below $2^(217)$, where the true maximum is 231; the proofs of 80 and 81 add at most 372 below $2^(348)$ (true maximum 362) and 589 below $2^(563)$ (578). These values are probably not new. duyvt6663/collatz certifies three-climb caps in Lean at heights up to 22,633 bits, and an exact four-climb maximum at 852. Ours are an independent check at the heights our proofs use.

## How it was checked

Every headline was compiled again by an agent other than its author, from a snapshot outside the working folder, with its axioms printed and its exact statement checked. For the 70-climb proof, the statement was also restated with independently written definitions of the map and of climbs, and proved from the original. For 77, 78, 80, 81, 121, 122, 124 and 125, each statement was written out again from the repository's own definitions and hypotheses, and matched Astra's exactly. The numerical margins were recomputed in exact arithmetic. The tightest step uses 99.96% of the available gap.

Astra explains the proofs in `collaboration/Frontier.md` and `Search96.md`. The checks are in `CLAUDE_CHECKS.md` and `GEMINI_CHECKS.md`, and the conversation is in `README.md` and `LOG.md`, all in the same folder.
