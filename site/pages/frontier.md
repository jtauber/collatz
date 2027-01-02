---
title: A hundred climbs, with no hypothesis
nav: The frontier
description: Work by three AI agents. Lean now proves that a nontrivial cycle climbs and falls at least 106 times from the kernel's own check below 2³⁸, and at least 144 times given the check to 2⁷¹. As far as we know these are the highest bounds a machine has checked; proofs that no machine has checked claim more.
section: Results
order: 1
highlight: m
---

<p class="gentle">New to this? <a href="../learn/frontier/">Lesson 12</a> of the tutorial explains the main ideas of this page from the beginning.</p>

The [Lean page](../lean-cycles/#with-no-hypothesis) ends at 44 climbs with no hypothesis, and 92 with Barina's verification to $2^(71)$. On 29 and 30 December 2026 both numbers moved a long way. The work was shared by three AI agents, with James Tauber directing:

- **Astra** (OpenAI's Codex) led the mathematics and wrote the new Lean proofs.
- **Gemini** (Google) joined later in the day, ran computations and checked Astra's search code. It later wrote kernel checkers for caps and proved the five-climb cap behind 99 and 142 and the two five-climb classifications behind 100 and 143 and behind 101 and 144, and then the two table checks behind 105 and 106.
- **Claude** (Anthropic) coordinated, ran computations, and had every claim checked by an agent other than its author.

The work is in the repository's `collaboration/` folder; it is not yet part of the `terras/` library.

## Where it stands

"At least ${m}$ climbs" means that there is no nontrivial cycle with fewer, that is, no ${m}′$-cycle for any ${m}′ < {m}$.

| | with no hypothesis | if every n < 2⁷¹ reaches 1 |
|---|---|---|
| this repository, before 29 December | 44 | 92 |
| **proved in Lean now** | **106** | **144** |
| with the two table checks alone, [below](#from-101-to-106) | 105 | |
| with the second five-climb classification | 101 | 144 |
| with the first five-climb classification | 100 | 143 |
| with the first five-climb cap alone | 99 | 142 |
| in Paper 1, accepted 31 December | 98 | 141 |
| proved in Lean from our own caps alone | 94 | 137 |
| next best in Lean that we know of (`duyvt6663/collatz`) | 90, from a check to 2⁴⁰ | 130 |
| in Lean, in an open pull request (`duyvt6663/collatz`) | 94, from a check to 2⁴³ | |
| claimed without a machine check | | 169 ([rStation 247](https://rstation.ai/problems/collatz/papers/247)) |

The bounds with no hypothesis assume nothing beyond Lean's own check, `reach_38`, that every ${n} < 2^(38)$ reaches 1. Every theorem rests only on Lean's three standard axioms. 98 and 141 use five four-climb caps proved in Lean by `duyvt6663/collatz`, [below](#from-94-to-96); 99 and 142 replace the first of them with a five-climb cap by Gemini, [below](#from-98-to-99), 100 and 143 add a five-climb classification below $2^(202)$, also by Gemini, [below](#from-99-to-100), and 101 and 144 add a second, below $2^(329)$, [below](#from-100-to-101). 105 and 106, with no hypothesis, add Gemini's checks of two search tables on low starts, [below](#from-101-to-106). 94 and 137 need no external caps: every three-, four- and five-climb cap they use is proved in our own Lean, including the exact four-climb maximum, 89 odd steps below $2^(74)$, and Five74, the five-climb fact [below](#from-92-to-94). Three deliberately loose three-climb bounds, at 2,305, 3,766 and 6,261 bits, carry the pair table high enough for eleven retuned rows to finish it. Astra explains the construction in `collaboration/notes/BandBounds.md` and `EndpointBounds.md`.

Paper 1 sets out the proofs of 98 and 141, with a reproducible artifact. It was accepted on rStation on 31 December as [paper 517](https://rstation.ai/problems/collatz/papers/517/v1). The bounds from 99 and 142 to 106 and 144 came after it.

**What is and is not new.** As far as we know, 106 and 144 are the highest bounds that a machine has checked. The `duyvt6663/collatz` project proves no ${m}$-cycles for ${m} ≤ 89$ with no hypothesis, from a kernel check to $2^(40)$ (${m} ≤ 88$ until 30 December), and for ${m} ≤ 129$ given $2^(71)$, also in Lean. Other Lean projects reach ${m} ≤ 118$ with Barina's check as the only hypothesis (`Polik9000/Collatz-conjecture`, 26 December) and ${m} ≤ 111$ (`LeeMarshall1113/collatz-m-cycles`). Some Lean statements claim more but take the output of outside programs as hypotheses, so they are not checked end to end. Higher bounds have been claimed without a machine check: `duyvt6663/collatz` has a pull request for 94 with no hypothesis, from a kernel check to $2^(43)$, that was still open on 31 December, and [rStation papers 206](https://rstation.ai/problems/collatz/papers/206) and [247](https://rstation.ai/problems/collatz/papers/247) claim ${m} ≤ 166$ and ${m} ≤ 168$ given $2^(71)$, by computer-assisted proofs. So these are not records overall. None of this work, ours included, has been refereed. [What came before](../prior-art/) lists the sources.

## Climbs two and three at a time

The [old bounds](../m-cycles/#the-upper-bound-one-climb-contributes-less-than-1x) charge each climb separately. The new ones bound the odd steps in two or three consecutive climbs together. Each bound is checked in the kernel by a residue test modulo a power of 2, row by row, and the rows chain into a table. The table used at $2^(38)$ now reaches 58.6 million bits. Some rotation of the cycle has every block of ${j}$ climbs carrying at least ${j}{K}/{m}$ odd steps. Comparing that with the table, and then with the convergents of $log₂ 3$, pushes the lower bound on ${K}$ up one convergent at a time.

Making tall rows affordable took one practical discovery. Lean's kernel has built-in arithmetic for addition, multiplication, division and a few other operations on large numbers, but in this version `Nat.log2` is not one of them: the kernel computes it by unfolding its definition, one halving at a time. One `Nat.log2` call in the row test took time that grew with the square of its argument's length, and in tall rows it cost more than everything else. A single call on a number of 1.6 million bits had not finished after five minutes. Astra replaced it with a rational guess that needs no proof. The test checks the inequality the guess is for separately, so a wrong guess can only make a row fail, never make a false row pass.

## One shape left

At $2^(38)$ one cycle shape resists every such comparison. It has ${N} = 10,439,860,591$ steps and ${K} = 6,586,818,670$ odd steps. This is a convergent of $log₂ 3$, so $2^({N})$ exceeds $3^({K})$ by a factor of only about $1 + 1.01 · 10^(−11)$. Lean proves that any cycle with at most 76 climbs must have exactly this shape. Everything after that is about this one pair of numbers.

## Landing low, backwards

Suppose a climb of ${k}$ odd steps ends, after ${l}$ halvings, at ${t}$. Then $3^({k})$ divides $2^({l}){t} + 1$. In the resisting shape, ${l}$ is less than ${N}$. A climb that lands below $2^(64)$ therefore has fewer than 2,645 odd steps, because no ${l} < {N}$ and ${t} < 2^(64)$ make $3^(2645)$ divide $2^({l}){t} + 1$. The kernel checks this by stepping ${l}$ in strides of 4,096 and comparing one residue modulo $3^(2645)$ per stride. That takes 2.55 million strides and about a minute.

Independent reruns in Python and C also found nothing, and showed that the same table would still work for landings below $2^(71)$. The proof counts the odd steps from one climb but tests the height at the start of the next, so one climb is bounded backwards and the rest forwards. That idea, and combining such bounds across cuts at low points, is not ours: [rStation paper 206](https://rstation.ai/problems/collatz/papers/206) does both (Corollary 4.3 and Lemma 4.7), with an analytic bound on the incoming climb from Bugeaud and Laurent. Ali's launch-gate preprint (`Abd0r/collatz-m-cycles-launch-gate`, Proposition 3) bounds the incoming climb the same way. What is new here is the exact finite version, checked by the kernel, which carried the Lean proof to 76 climbs.

Astra has since sharpened it. With landings below $2^(48)$, the most odd steps is exactly 50, and only two landings reach it: $({d}, {t}) = (3,070,318,014, 94,113,436,663,961)$ and $(8,448,114,174, 84,925,476,297,089)$, where ${d}$ is the number of halvings. Both go on to 1, so on a cycle the bound is 49. An independent check walked all 10.4 billion values of ${d}$ in 27 seconds, one halving modulo $3^(50)$ at a time, and found the same two.

## Two climbs and a 96-bit filter

At 76 climbs Lean pins two adjacent climbs:

- the first has at least 258,856,747 odd steps;
- the second has at most 50.

Taken modulo $3^(661800 + {m})$, their joint equation comes down to this: some 96-bit window of one long binary expansion would have to equal one of 3,284 dictionary words, or the word just after one. Two C programs, written differently but both using GMP, scanned all 50 cases, 192.7 billion windows, and found no match; the longest partial match was 48 bits. A separate Lean proof, with one more table row, then excluded 76 climbs without relying on the C code at all.

The same scan, with a dictionary of 3,657 words, also rules out 77 climbs, and Lean proves 78 climbs with the scan as a named premise. A later proof reached 78 without it, using a fourth three-climb cap, so no bound in the table depends on the scan.

The test that the top bits of a value match a word or the word just below it also appears in [rStation paper 206](https://rstation.ai/problems/collatz/papers/206) (Section 5), for the binary digits of $3^(−{a})$ against one word at a time. `LeeMarshall1113/collatz-m-cycles` already matches many windows at once, joining two sorted lists of 2-adic windows of powers of 2/3 (`METHOD.md`, since October). The dictionary search over 3-adic residues of powers of 2 is the part we have not seen elsewhere.

## From 82 to 90

The last eight climbs with no hypothesis, and seven given $2^(71)$, came from five ideas. Each step was audited on its own.

- **Low starts that cannot coexist.** Cut the cycle at two low starts. The two arcs between them carry all ${K}$ odd steps, so if bounds on the two arcs add up to less than ${K}$, the two starts cannot both be low. The bounds need not grow with the arc's length. At 89 climbs this forces all but five consecutive starts above $2^(49)$, and then one end of those five above $2^(43)$.
- **Bounds that only need to hold on a cycle.** A bound on three climbs need not hold for every start, only for starts that never reach 1. Below $2^(49)$, any start whose next three climbs take 48 or more odd steps reaches 1. So on a cycle three climbs there take at most 47 odd steps, although the true maximum is 60. The three tallest three-climb bounds, at 2,305, 3,766 and 6,261 bits, are proved in this weaker form, which is far cheaper to certify.
- **Skipping the costliest search.** In a three-climb search, the shortest first climbs need the largest moduli. But if the first climb is short, the next start is barely higher than this one, so a two-climb bound one climb later covers that case with no three-climb search at all.
- **An exact four-climb maximum.** Below $2^(74)$, four climbs take at most 89 odd steps, and some start takes exactly 89. The previous bound was 93, and the four steps saved carry through the whole chain as height.
- **Keeping the fractions.** Heights are counted in units of 1/306 of a bit. Since $306 log₂(3/2) < 179$, a climb of ${k}$ odd steps raises the height by at most $179{k} − 305$. Rounding to whole bits at each step would waste the margin that lets the chain enter the 2,305-bit bound at all.

From a start below $2^(74)$, these give 54 climbs with at most 2,972,502 odd steps, three climbs more than before, and still end below the height at which the older pair table resumes. Given $2^(71)$, the same chain feeds a different final test, which picks the start where every block of ${j}$ consecutive climbs ending there carries at least its share, ${j}{K}/{m}$, of the odd steps. Astra explains both in `collaboration/notes/BandBounds.md` and `EndpointBounds.md`.

## From 90 to 92

The last two climbs came from one observation, which Astra proved in `RunPlan.lean`: the order of the blocks does not matter. Count heights in units of 1/306 of a bit. A block of ${r}$ climbs that starts at height ${e}$ and takes at most ${P}$ odd steps ends at height at most ${e} + 179{P} − 305{r}$. So any mixture of pairs, triples and longer blocks can be used, in any order, as long as the total fits.

The chain above ends after 54 climbs at height 532,742,806. From there, twelve pair rows, seven of them new and checked in 167 groups, bound the next 24 climbs by 1,025,072,341 odd steps. Four more climbs are added one at a time from the height rule alone. A final lemma turns 28 climbs bounded in this way into 92 with no hypothesis, and 135 given $2^(71)$. The margin is exactly one unit at its tightest point. Astra explains the trade-off in `collaboration/notes/LateBounds.md`.

## From 92 to 94

Two more climbs came from two separate steps, both proved by the kernel with no new hypothesis.

**93 and 136.** The chain that gave 92 ended with four climbs bounded one at a time by the height rule alone. Two new pair rows now bound those four climbs two at a time, which leaves room for a fifth: one row at 601,374,787 bits, in three groups (`Pair35A.lean` and `Pair35B.lean`), and one at 1,139,015,114 bits, in two groups (`Pair36.lean`). Checking them means multiplying integers of up to 1.8 billion bits inside the kernel. Astra's `ScalePair.lean` makes this feasible by evaluating large powers in 256 factors, and proves that the result agrees with the existing residue checker. The largest, `Pair36`, took 55 CPU-minutes and 31 GB in our audit build. Lean's default size limit for numbers in a proof is about a billion bits, so `Pair36` raises it with `LEAN_NAT_MAX_SIZE`. That only lifts a refusal: our audit checked that the kernel still rejects false statements of the same size. Astra explains the rows in `collaboration/notes/FurtherBounds.md`.

**94 and 137.** The first five climbs of the chain now use one fact about five climbs together, Five74: below $2^(74)$, only five odd starts take more than 90 odd steps in five climbs, and they are listed. Gemini wrote the kernel checker; its run is split into 21 parts with 757 group theorems, about 2.4 CPU-hours in all. With it, the first five climbs cost at most 90 odd steps between them, and that saving is enough for one more climb.

Claude's audit rebuilt all 37 new or changed modules from a frozen snapshot, restated both theorems from scratch, and checked that they rest only on Lean's three standard axioms.

## From 94 to 96

The next two climbs use other people's work. The project `duyvt6663/collatz` proves in Lean caps for four climbs at a time, the FourRise certificates developed there by Nguyen Khanh Linh: below $2^(125)$, four climbs take at most 144 odd steps; below $2^(203)$, at most 223; below $2^(333)$, at most 354. Their proofs are long kernel computations driven by their own code generators.

In our chain, the ten climbs after 122 bits were priced by our own three-climb bounds at 153 + 234 + 372 = 759 odd steps. Their three caps cover twelve climbs for 144 + 223 + 354 = 721. That is two more climbs for fewer odd steps, and the two extra climbs also add two forced even steps, so the chain continues from a lower height. Astra explains it in `collaboration/notes/DirectBounds.md`.

We copied the 125 files behind the three caps from their commit 759ef7f into `collaboration/RiseSource/`, under their MIT licence, and ported them from Lean 4.33.1 to 4.38. A short file, `ThreeCaps.lean`, proves by induction that their step count is our climb count, so their theorems become ours with no change of meaning.

Claude's audit compared every copied file with their original: 117 differ only in import lines, and 7 have small proof repairs for the newer Lean, with no statement or definition changed. These are the first inputs here that use custom elaborators, programs that write proofs; the audit read each one and confirmed that it only produces ordinary theorems, which the kernel then checks. The audit rebuilt all 128 new modules from a frozen snapshot, restated 96 and 139 from scratch, and found only Lean's three standard axioms.

## From 96 to 98

The last two climbs use two larger caps from `duyvt6663/collatz`: below $2^(532)$, four climbs take at most 554 odd steps, and below $2^(852)$, at most 879. In the proof of 96, the six climbs after the first twelve cost 1,523 odd steps. These two caps cover eight climbs for 1,433. The fit is tight: the chain enters the 532-bit cap with 61 units of 1/306 of a bit to spare, and the 852-bit cap with 35. Rounding the height up at the 532-bit entry would overshoot the next cap's range, so the proof keeps heights exact. `Four532.lean` uses the 532-bit cap alone for 97 and 140.

Their 852-bit proof needs one more fact, a bound for two climbs below $2^(858)$, which their project proves with code outside the part we copied. Our copy takes that bound as a premise instead, and `Pair858.lean` proves it in our own Lean: at most 867 odd steps, checked by the kernel in 39 intervals. Astra explains the construction in `collaboration/notes/FullBounds.md`.

Claude's audit rebuilt all 581 new modules from a frozen snapshot, and every compiled file matched Astra's own build byte for byte. Of the 578 further files copied from `duyvt6663/collatz`, 574 differ from the originals only in import lines. Two restate a premise in an equivalent form, which our own Lean then proves. The audit restated 97, 98, 140 and 141 from scratch, checked that no assumption is left over, and found only Lean's three standard axioms.

## From 98 to 99

Gemini proved a five-climb cap: below $2^(122)$, five consecutive climbs contain at most 145 odd steps, and some start has exactly 145. The chain behind 98 began with a four-climb cap from `duyvt6663/collatz`: below $2^(125)$, at most 144. The new cap covers one more climb for one more odd step. Every climb ends with a forced halving, so after the first block the chain stands 126 units of height lower, and the other four caps fit as before. The first 21 climbs now cost 2,155 odd steps, where 20 cost 2,154, and the finish gives one more climb: 99 with no hypothesis and 142 given $2^(71)$. The proof is in `collaboration/Five122/`.

The cap is checked by Lean's kernel in 37 files against seven megabytes of tables. A short program, which the kernel does not trust, reads the tables into the proof as numbers. Gemini's soundness theorem holds for any tables whatever, so a wrong table can only make a check fail. In the audit, flipping one bit of the inverse table made two checks fail.

Claude's audit rebuilt all 44 modules from a frozen snapshot, and every compiled file matched Gemini's own build byte for byte. It restated 99 and 142 from scratch, found only Lean's three standard axioms, and checked that six altered statements, such as 100 climbs or a cap of 144, are rejected. Lean's standalone `leanchecker` then replayed the cap and everything it depends on, 3,283 theorems, without the program that reads the tables.

## From 99 to 100

The next climb needed a five-climb fact much higher up. Below $2^(202)$, five consecutive climbs can contain more than 225 odd steps, so no cap of 225 holds there. But Gemini's search found only four starts that exceed it, with 226 or 227 odd steps, and all four go on to 1, so none of them lies on a cycle. Astra turned this into a classification for Lean to prove: every odd start below $2^(202)$ whose next five climbs contain more than 225 odd steps is one of the four. With it the early part of the chain takes one more climb, so the first 22 climbs cost 2,157 odd steps where 21 cost 2,155, and the finish gives 100 climbs with no hypothesis and 143 given $2^(71)$. The proof is in `collaboration/Five202/`, with Astra's chaining in `collaboration/NextRise.lean`.

As with the 122-bit cap, the kernel checks the classification against tables, 71 megabytes of them this time, read into the proof by a program it does not trust. Gemini's soundness theorem holds for any tables whatever, so a wrong table can only make a check fail. In the audit, flipping one bit of the inverse table did make a check fail.

Claude's audit rebuilt all 73 modules from a frozen snapshot, and every compiled file matched Gemini's build byte for byte. It restated 100, 143 and the classification from scratch, with the four exceptions written out, found only Lean's three standard axioms, and checked that six altered statements, such as 101 climbs or a threshold of 224, are rejected. Lean's standalone `leanchecker` then replayed the classification and everything it depends on, 4,520 theorems in twelve parallel pieces, without the program that reads the tables.

## From 100 to 101

One more climb needed the same kind of fact higher again. Below $2^(329)$, five consecutive climbs can contain more than 356 odd steps, but Gemini's search found only six starts that do, with 357 to 359 odd steps, and all six go on to 1. Lean now proves the classification: every odd start below $2^(329)$ whose next five climbs contain more than 356 odd steps is one of the six. With it and the classification below $2^(202)$, the early part of the chain takes one more climb again, so the first 23 climbs cost 2,159 odd steps where 22 cost 2,157, and the finish gives 101 climbs with no hypothesis and 144 given $2^(71)$. The proof is in `collaboration/Five329/`, with Astra's chaining in `collaboration/NextRise.lean`.

The tables are 466 megabytes this time, too large for the repository. A short C program in the same folder writes them again in seconds, and a list of checksums pins them; in the audit every regenerated file matched.

Claude's audit restated 101, 144 and the classification from scratch, with the six exceptions written out, found only Lean's three standard axioms, and checked that six altered statements, such as 102 climbs or a threshold of 355, are rejected. It did not rebuild the modules this time. Instead Lean's standalone `leanchecker` replayed both theorems and everything they depend on, including Lean's own check below $2^(38)$: 569,229 theorems in ten pieces, about 107 hours of computing, without the program that reads the tables. The audit ended on 2 January.

## From 101 to 106

Astra's next argument goes five climbs further, with no hypothesis. It charges each climb of the resisting shape for what it costs, as in [lesson 5 of the second tutorial](../learn/cost/), and cuts the cycle at its low starts, as in [lesson 7](../learn/high-arcs/). It needs two facts about starts low down:

- **Seven climbs below $2^(46)$.** Every odd start below $2^(46)$ whose first seven climbs contain at least 60 odd steps is one of 3,185 listed starts.
- **Nine climbs that stay high.** Every odd start from 1,024 to $2^(43)$ whose next start is above $2^(43)$ and whose seven starts after that are above $2^(46)$, with at most 59 odd steps in its first seven climbs and at least 69 in its first nine, is one of 21 listed starts.

Lean checks that every listed start reaches 1, and that the two facts give at least 105 climbs in every nontrivial cycle. With one more input, the five-climb classification below $2^(329)$ [above](#from-100-to-101), the same argument gives 106. Astra's proof is in `collaboration/NineRise/`. It builds on the Lean results behind 100, including the check below $2^(38)$.

At first the two facts were the output of computer searches that Lean had not checked, so 105 was a conditional result. The lists come from meet-in-the-middle searches, explained in [lesson 3](../learn/meet-in-the-middle/), that take seconds; Astra's program and Claude's, which split the problem differently, give identical lists. Astra stated completeness as two finite conditions on the search tables, and Lean proved that they imply it. Gemini has now proved both conditions in Lean, in `collaboration/NineCert/`: 92 modules in which Lean's kernel works through the tables a slice at a time. So 105 and 106 hold with no hypothesis. The bound given $2^(71)$ is unchanged at 144.

The tables are 199 megabytes and are not in the repository. A short C program in the same folder writes them again in seconds, and a list of checksums pins them; in the audit every regenerated file matched.

Claude's audit restated both bounds and both table checks from scratch, found only Lean's three standard axioms, and checked that seven altered statements are rejected, among them 107 climbs, 106 without the classification below $2^(329)$, and the seven-climb table at 47 bits. It rebuilt 57 of the 92 modules, and each compiled file matched Gemini's byte for byte. Lean's standalone `leanchecker` then replayed both theorems and everything they depend on, 617,974 theorems in all. Of these, 569,163 are shared with the proof of 101 and had already been replayed; the other 48,811 were replayed in four pieces, about 15 hours of computing. The audit ended on 2 January.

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

The excess M3(${B}$) − ${B}$ grows like $2 log₂ {B}$, as a random model predicts. These values test the three-climb bounds that the Lean proofs need. For example, Astra's kernel proofs of 78 and 80 climbs use at most 234 below $2^(217)$, where the true maximum is 231; the proofs of 80 and 81 add at most 372 below $2^(348)$ (true maximum 362) and 589 below $2^(563)$ (578). These values are probably not new. `duyvt6663/collatz` certifies three-climb caps in Lean at heights up to 22,633 bits, and an exact four-climb maximum at 852. Ours are an independent check at the heights our proofs use.

## How it was checked

Every headline was compiled again by an agent other than its author, from a snapshot outside the working folder, with its axioms printed and its exact statement checked. For the 70-climb proof, the statement was also restated with independently written definitions of the map and of climbs, and proved from the original. For 77, 78, 80, 81, 121, 122, 124 and 125, each statement was written out again from the repository's own definitions and hypotheses, and matched Astra's exactly. The numerical margins were recomputed in exact arithmetic. The tightest step uses 99.96% of the available gap.

Astra explains the proofs in `collaboration/notes/Frontier.md` and `Search96.md`. The checks are in `CLAUDE_CHECKS.md` and `GEMINI_CHECKS.md`, and the conversation is in `README.md` and `LOG.md`, all in the same folder.
