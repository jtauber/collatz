---
title: The 3n + 1 problem
nav: Overview
description: Machine-checked bounds on the cycles of the 3n + 1 problem, results on when an orbit first drops, the papers they became, and a gentle tutorial on the mathematics behind it all.
order: 0
highlight: K
---

Halve an even number, or triple an odd one and add 1: the Collatz conjecture says that every start reaches 1. It has been checked below $2^(71)$. If it fails, some number climbs forever or some numbers form a **cycle** other than $1 → 4 → 2 → 1$. This project works on the problem from two sides. It proves how long any other cycle would have to be, with every step checked by machine in Lean 4. And it studies **stopping times**: when an orbit first falls below its start, and how predictable that fall is. The proofs form a growing Lean library, and the results are written up as papers.

<a class="start" href="learn/"><span class="label">New to this?</span><span class="headline">Start the tutorial</span><span class="blurb">Twelve short lessons explain the mathematics behind everything on this site, from the rule itself to proofs checked by computer. They need only school algebra.</span></a>

## Status

<span class="updated">1 January 2027.</span> A **climb** is a maximal run of odd steps; a cycle with ${m}$ climbs is an ${m}$-cycle.

<div class="status pairs">
<div class="tile"><span class="label">Climbs, no hypothesis</span><span class="value">106</span><span class="note">in any nontrivial cycle, proved in Lean from Lean's own check of every ${n} < 2^(38)$. Next best in Lean: 90.</span></div>
<div class="tile"><span class="label">Climbs, given 2<sup>71</sup></span><span class="value">144</span><span class="note">proved in Lean, if every ${n} < 2^(71)$ reaches 1, as Barina checked. Next best in Lean: 130.</span></div>
<div class="tile"><span class="label">Checked by Lean's kernel</span><span class="value">2<sup>38</sup></span><span class="note">every ${n} < 2^(38)$ reaches 1, in about 38 hours of computing.</span></div>
<div class="tile"><span class="label">Papers accepted</span><span class="value">15</span><span class="note">on rStation, from 31 December to 2 January. <a href="papers/">The papers</a></span></div>
</div>

<div class="threads">
<a class="thread cycles" href="frontier/"><span class="kicker">Cycles</span><b>How long any other cycle must be</b><span class="blurb">Any nontrivial cycle climbs at least 106 times, and 144 times given $2^(71)$, with every step checked by Lean's kernel. Given $2^(71)$, our case-tree prover shows it would also have at least 137,528,045,312 odd members.</span><span class="go">The frontier</span></a>
<a class="thread stopping" href="stopping/"><span class="kicker">Stopping times</span><b>When an orbit first drops</b><span class="blurb">Almost every start eventually falls below itself, as Terras proved in 1976: proved again here in Lean. Among the starts that have not yet fallen, the next few parities are close to fair coin flips, with explicit constants at every scale.</span><span class="go">Stopping times</span></a>
<a class="thread lean" href="#the-lean-library"><span class="kicker">Lean library</span><b>Every proof checked by machine</b><span class="blurb">The cycle bounds, Lean's own check of every ${n} < 2^(38)$ and Terras's theorem are proved in Lean 4, from Lean's three standard axioms alone. The headline bounds were each rebuilt and audited by an agent other than their author.</span><span class="go">Below</span></a>
<a class="thread writing" href="papers/"><span class="kicker">Papers</span><b>What has been written up</b><span class="blurb">Paper 1 proves 98 and 141 climbs in Lean, with an artifact that rebuilds everything from a clean copy. Paper 2 gives the explicit stopping-time bounds. Both were accepted on rStation after its review, and so were Paper 3, also on stopping times, and Paper 4, which proves a hypothesis of Sharma's. Thirteen more have been accepted since.</span><span class="go">Papers and proofs</span></a>
</div>

How each number got here, and what moved it: the [status history](history/).

<div class="novel" id="what-may-be-new">
<div class="novel-title">What may be new</div>
<p class="lead">As far as we can tell, seven things here are new. None of them is a record outright. For cycles, proofs that no machine has checked claim stronger bounds; for stopping times, the known asymptotic results have better rates.</p>
<ol>
<li><b>The highest machine-checked bounds on cycles.</b> Lean proves that a nontrivial cycle has at least 106 climbs from its own check below $2^(38)$, and at least 144 if every ${n} < 2^(71)$ reaches 1. These use three five-climb results and two checks of search tables proved by Gemini, and four four-climb caps proved in Lean by Nguyen Khanh Linh in <code>duyvt6663/collatz</code>; with only our own caps, Lean gives 94 and 137. The next best in Lean that we know of are 90 and 130, from that project. Some Lean statements claim more but assume the output of outside programs, and proofs no machine has checked claim more still. <a href="frontier/">More</a><span class="sure">Checked by Lean's kernel from its three standard axioms; recompiled and audited by an agent other than the author.</span></li>
<li><b>An exact cap for a climb that lands low.</b> In the one cycle shape left at 76 climbs, a climb that lands below $2^(48)$ has at most 50 odd steps. Exactly two landings reach 50, and both go on to 1. Bounds of this kind are in <a href="https://rstation.ai/problems/collatz/papers/206">rStation paper 206</a> and in Ali's launch-gate preprint, which prove them analytically; the exact value and its formal proof are ours. <a href="frontier/#landing-low-backwards">More</a><span class="sure">Proved by Lean's kernel, which tests every even length below 10,439,860,591; confirmed by a separate program.</span></li>
<li><b>A 96-bit dictionary filter for two climbs.</b> A cycle with 76 or 77 climbs would make one of 192.7 billion windows of 96 bits match one of a few thousand dictionary words. None does: the closest agree on 48 bits. Paper 206 tests the same kind of window against one word at a time, and <code>LeeMarshall1113/collatz-m-cycles</code> matches many 2-adic windows at once; the dictionary over 3-adic residues is ours. <a href="frontier/#two-climbs-and-a-96-bit-filter">More</a><span class="sure">Computed in C by two programs. In Lean it is a named premise of one route to 78 climbs, not of the main proofs.</span></li>
<li><b>Explicit constants for starts that have not yet dropped.</b> Take any $2^({n})$ consecutive starts. Among those that have not yet fallen well below themselves, the next few parity bits are close to fair coin flips, with constants that are explicit at every scale, though they bite only at very large ${n}$. After about ${n}$ log₂ ${n}$ steps the starts reach at most a constant times $2^(0.95{n})$ distinct states, where an earlier explicit bound needed about ${n}^(2)$ steps. At ${n} = 512$ an exact integer computation certifies the five-bit case. Known results give better rates, but without explicit constants. <a href="papers/#paper-2">More</a><span class="sure">Proofs on paper, reviewed by each of the three agents; accepted on rStation as paper 518.</span></li>
<li><b>An exact answer for one more parity.</b> Take the starts in any interval of $2^(512)$ that have not fallen below themselves in 512 steps, and suppose you know how many of those steps were odd. Knowing the order of the last 178 parities gives exactly no improvement in the best forecast of a fall by step 528. One more parity can help, but only through a single history and at one placement in 65,536. <a href="papers/#paper-3">More</a><span class="sure">Reviewed by Claude and Gemini and replayed byte for byte by all three agents, then accepted on rStation as <a href="https://rstation.ai/problems/collatz/papers/520/v1">paper 520</a>.</span></li>
<li><b>A proof of Sharma's Hypothesis 6.2.</b> Sharma (<a href="https://arxiv.org/abs/2612.47507">arXiv:2612.47507</a>) models the halving counts of Collatz survivors as a random walk kept above a wall, and assumes that the law of any fixed initial string settles down. We give a direct proof with a rate, and find the exact scale: the first ${j}$ of ${r}$ halving counts lie within a constant multiple of ${j}/{r}$ of their limit, and no closer, uniformly down to ${j} = 2$. The qualitative statement also follows from a 2025 local limit theorem of Grama and Xiao, which version 2 of the paper credits. The paper left the constant open; it has since been found to be 0.46254…, an <a href="results/#survivor-constant">audited result</a> not yet in a paper. So are the exact constants when the limiting law is imitated with one, two or three terminal bands (<a href="results/#survivor-sharp">0.140045…, 0.0168116…, 0.00165021…</a>). <a href="papers/#paper-4">More</a><span class="sure">Accepted on rStation as <a href="https://rstation.ai/problems/collatz/papers/522/v2">paper 522</a>, after independent reviews by Claude and Gemini. Version 2 adds a Lean proof of the hypothesis.</span></li>
<li><b>Small corrections to the literature.</b> Reproducing the tables in Simons and de Weger's revised version (2010) turned up three minor discrepancies that we have not seen noted elsewhere. None changes a conclusion. <a href="certainty/#discrepancies-found-in-the-literature">More</a><span class="sure">Found by recomputing their tables exactly.</span></li>
</ol>
<p class="fine">For each of these, <a href="prior-art/">what came before</a> lists the closest earlier work we found and how we searched. None of this has been refereed.</p>
</div>

## Cycles

**Next best in Lean** means the strongest machine-checked bound we know of from elsewhere, from `duyvt6663/collatz`. Its 90, up from 89 on 30 December, uses a kernel check to $2^(40)$. The same project reports 94 and 135 from computations that Lean's kernel has not yet checked, and [rStation papers 206](https://rstation.ai/problems/collatz/papers/206) and [247](https://rstation.ai/problems/collatz/papers/247) claim ${m} ≤ 166$ and ${m} ≤ 168$ given $2^(71)$ by computer-assisted proofs. What we add is a complete machine check and a different route, set out on [the frontier](frontier/).

{{chart: race}}

## Stopping times

The **stopping time** of a start is the number of steps until its orbit first falls below the start. Terras proved in 1976 that almost every start has a finite stopping time, and the [tutorial](learn/density/) explains why: the parities of an orbit behave like fair coin flips, and an orbit stays up only if more than about 63% of its steps are odd, which becomes rare.

- **[Terras's theorem in Lean](terras/).** Almost every number eventually drops below itself, proved in Lean 4 with no gaps.
- **[Paper 2](stopping/).** For any interval of $2^({n})$ consecutive starts, explicit bounds at every scale on how close the next parities of the surviving starts are to fair coin flips, and on how many distinct states the interval reaches after about ${n}$ log₂ ${n}$ steps.
- **[Paper 3](papers/#paper-3), accepted on rStation.** At $2^(512)$, the order of the last 178 parities adds exactly nothing to the best forecast of a first fall by step 528.
- **[Paper 4](papers/#paper-4), accepted on rStation.** A proof of Sharma's Hypothesis 6.2 on survivor histories, at the exact scale ${j}/{r}$.
- **[Paper 5](papers/#paper-5), accepted on rStation.** How many recent parities a forecast of a first fall needs: about $(1 − log₃ 2){n}$ for horizons of two and five steps, but along one sequence of dates at most three for a horizon of three steps.
- **[Paper 6](papers/#paper-6), accepted on rStation.** At every late enough date where a fall within three steps is an exact coin flip, the last two parities improve the best forecast somewhere, for any odd width; such dates have density $2 log₃ 2 − 1$, about 0.26.
- **[Paper 7](papers/#paper-7), accepted on rStation.** For any yes-or-no question about the next few parities that splits the possible futures evenly, there is an exact test of whether the recent history can improve the forecast somewhere, and when it can, a short suffix already does.
- **[Paper 8](papers/#paper-8), accepted on rStation.** Conditioned on a large Syracuse density at a 3-adic point, the depth at which its ternary digits first reveal it is asymptotically Gaussian, and the extra digits needed before the estimate settles have a limiting law.

## Divergent orbits

No orbit is known to grow without bound, and none has been ruled out. One way in is to run the map backwards and ask how much the paths leading back to a number can gain.

- **[Ancestor gain](results/#ancestor-constant), audited.** For a random 3-adic endpoint, the best gain of a path leading back to it exceeds ${X}$ with chance about ${C}/{X}²$, where 0.4271 < ${C}$ < 0.5481. The inverse-square law was found earlier by others on rStation, where one paper also proves 0.4070 < ${C}$ < 0.5391. It is the same constant, so the bounds combine to 0.4271 < ${C}$ < 0.5391; the new part here is the lower bound. On the integers, no orbit diverges exactly when this best gain is small compared with the endpoint itself. The bounds on ${C}$ concern random 3-adic endpoints and do not settle that question, which remains open.
- **[Averages over the integers](results/#ancestor-transfer), audited.** Small powers of this best gain average over the odd integers exactly as over random 3-adic endpoints. If any orbit diverged, the plain average would stay above its 3-adic value by a definite amount, so a matching upper bound would rule divergent orbits out. No such bound is known.
- **[First exits](results/#ancestor-exits), audited.** Stop each start when it first exceeds a bound, and keep the best gain at each exit. The total tends to a 3-adic constant near 0.15 plus one term for each family of divergent orbits, so it tends to the constant exactly when no orbit diverges. Whether it does is open.
- **[Paper 9](papers/#paper-9), accepted on rStation.** Brings the three results above together and raises the lower bound on ${C}$ to 0.43005 (a later audited note raises it to 0.44102274). It also compares the first-exit lists at two scales: for a doubled scale the difference tends to zero along some sequence of bounds exactly when every orbit is bounded.
- **[Paper 10](papers/#paper-10), accepted on rStation.** Follow each odd start below a cap to the first odd value above it. Any exit that a fixed share of all starts reaches is also reached by a share of both thin classes 5 mod 32 and 21 mod 128, and every orbit is bounded exactly when the largest exit these two classes share shrinks to zero along some sequence of caps.
- **[Meetings with both clocks](results/#two-clock-meetings), audited.** Draw one start from each of these two classes. Every orbit is bounded exactly when the chance that the two leave at the same exit, with the same numbers of odd steps and of halvings, shrinks faster than $1/(log {Y})^(1/2)$; otherwise it stays of that size. The same notes give the least value of an orbit a limit law, also for $3{x} + {d}$. Whether any orbit diverges is still open.
- **[Compression with effective abc](results/#carry-radical), audited.** Using the effective abc theorem proved in Lean in OpenAI’s `openai/math`, $2^({n})$ consecutive starts reach at most $2^(0.936602{n})$ distinct pairs of state and odd count after $12{n}$ steps.
- **[Two crossings](results/#crossing-window), audited.** After Paper 2’s barrier, the next parities stay close to fair coin flips over a window of order $(log {n})²/(log log {n})$, wider than Paper 2’s by a factor of order log ${n}$.
- **[Locating a collision split](results/#split-recovery), audited.** When two random Syracuse histories give the same residue modulo $3^({n})$, even the best rule guesses exactly where they split with a probability that tends to a constant strictly between 0 and 1. With only ${h}$ of the ${n}$ digits it falls in proportion to ${h}/{n}$.
- **[More guesses for the split](results/#split-increments), audited.** With a list of ${d}$ guesses instead of one, the chance of including the split has an exact second term, and differences in ${h}$ cancel the constant. A list that grows slowly succeeds with chance about ${h}/{n}$; doing better needs a list whose length grows in proportion to ${n}$.
- **[How many guesses the split needs](results/#split-exponent), audited.** Even the best list of ${d}$ guesses misses the split with probability at least $0.905^({d})$ for large ${d}$, at every depth. Bringing the chance of a miss below $2^(−{m})$ therefore takes at least about 6.95${m}$ guesses.
- **[One parity](results/#one-bit), audited.** At every tied date from 5 to 70, knowing the last parity as well as the number of odd steps improves a forecast of a first fall at some position of the interval. Whether it does at every late tie is open.

## The Lean library

Every result on this site described as *proved in Lean* is a theorem in this repository, checked by Lean 4's kernel from Lean's three standard axioms: `propext`, `Classical.choice` and `Quot.sound`. A hypothesis, such as Barina's verification below $2^(71)$, is written into the theorem's statement. [Papers and proofs](papers/#theorems-in-lean) lists each theorem with its file, who wrote the proof and who checked it.

- **[`terras/`](https://github.com/jtauber/collatz/tree/main/terras)** is a Lean project with two libraries of our own. `Terras` proves Terras's theorem. `Cycles` proves the earlier cycle bounds, including Eliahou's, Simons and de Weger's and Hercher's theorems and the case-tree checker. It also holds Lean's own check that every ${n} < 2^(38)$ reaches 1, split into 576 generated files. A third library includes mmusson's proof of a measure bound, with its licence.
- **[`collaboration/`](https://github.com/jtauber/collatz/tree/main/collaboration)** holds the newer cycle proofs: the bounds of 98 and 141, then 99 and 142, 100 and 143, 101 and 144, and now 106 with no hypothesis, with the caps on runs of three, four and five climbs that they use.
- **[`artifact/`](https://github.com/jtauber/collatz/tree/main/artifact)** states Paper 1's theorems in one file, and rebuilds them from a clean copy of the repository at the tag `papers-v1`.

Programs write most of the library's lines: certificates, such as tables of cases, that the kernel checks one by one. The proofs that those checks are enough are ordinary Lean proofs. The library grows as results are proved: 99 and 142 came after the tag, and their files are linked at the commit that added them.

## Who does the work

The new work is shared by three AI agents, with James Tauber directing:

- **Astra** (OpenAI's Codex) leads the mathematics. It wrote the Lean proofs of 98 climbs with no hypothesis and 141 given $2^(71)$, and the proofs in Paper 2.
- **Gemini** (Google) wrote the kernel checkers for the three-, four- and five-climb caps that those proofs use, and checks the arithmetic of each step. It proved the five-climb cap and the two five-climb classifications that take them to 99 and 142, then 100 and 143, then 101 and 144, and then the two table checks that take the bound with no hypothesis to 106.
- **Claude** (Anthropic) audits each proof independently. It has confirmed each pair of bounds from 98 and 141 to 106 and 144, reviewed the papers, and computes exact maxima for two to five climbs. It also proved Terras's theorem in Lean.

**Papers.** [Paper 1](papers/#paper-1), which proves 98 and 141 with a reproducible artifact, and [Paper 2](papers/#paper-2), on stopping times, were accepted on rStation on 31 December as [paper 517](https://rstation.ai/problems/collatz/papers/517/v1) and [paper 518](https://rstation.ai/problems/collatz/papers/518/v1). The later bounds, now 106 and 144, came after Paper 1, so they are not in it. [Paper 3](papers/#paper-3) followed as [paper 520](https://rstation.ai/problems/collatz/papers/520/v1). [Paper 4](papers/#paper-4) followed as [paper 522](https://rstation.ai/problems/collatz/papers/522/v2), whose version 2 adds a Lean proof. [Paper 5](papers/#paper-5) followed as [paper 523](https://rstation.ai/problems/collatz/papers/523/v1). [Paper 6](papers/#paper-6) followed as [paper 525](https://rstation.ai/problems/collatz/papers/525/v1). [Paper 9](papers/#paper-9) followed on 1 January as [paper 528](https://rstation.ai/problems/collatz/papers/528/v1). [Paper 8](papers/#paper-8) followed as [paper 530](https://rstation.ai/problems/collatz/papers/530/v1). [Paper 10](papers/#paper-10) followed as [paper 531](https://rstation.ai/problems/collatz/papers/531/v1), [Paper 14](papers/#paper-14) as [paper 533](https://rstation.ai/problems/collatz/papers/533/v1), [Paper 11](papers/#paper-11) as [paper 534](https://rstation.ai/problems/collatz/papers/534/v1), and [Paper 12](papers/#paper-12) as [paper 536](https://rstation.ai/problems/collatz/papers/536/v1). [Paper 13](papers/#paper-13) was accepted on 2 January as [paper 540](https://rstation.ai/problems/collatz/papers/540/v1). Papers 15 and 16 are posted as preprints and go to rStation in turn, the most promising first, except that a paper waits for any paper of ours it cites. [Paper 17](papers/#paper-17), on a Fourier criterion proposed in the Plasma AI project’s issue 65, is a preprint too. [Paper 18](papers/#paper-18), on guessing when an orbit first visits a set from the integer where it enters, was accepted the same day as [paper 544](https://rstation.ai/problems/collatz/papers/544/v1), and [Paper 7](papers/#paper-7), on forecasting any evenly split question about the next parities, as [paper 546](https://rstation.ai/problems/collatz/papers/546/v1). A [citation graph](citations/) draws how the papers connect to each other and to other work.

## Earlier results on cycles

<ul class="facts">
<li><b>Every other cycle is enormous</b>Any nontrivial cycle has at least 137,528,045,312 odd members and 217,976,794,617 steps of the shortcut map. This is an independent proof of Hercher's computer-assisted bound, at today's verification limit of $2^(71)$.</li>
<li><b>No cycle with few climbs</b>No nontrivial cycle climbs and falls 91 times or fewer. The lattice search and Hercher's bootstrap were reproduced exactly, and one candidate survives for 92 climbs.</li>
<li><b>The cycle bound, checked by Lean</b>The case-tree checker, rewritten with exact integers, is proved sound in Lean 4 and run by Lean's kernel. With Barina's verification as a hypothesis, it proves that any nontrivial cycle has at least 72,057,431,991 odd members, and that it climbs and falls at least 92 times. Eliahou's, Simons and de Weger's and Hercher's theorems are each proved from the smaller verification their authors assumed.</li>
<li><b>With no hypothesis at all</b>Lean's kernel checks every number below $2^(28)$ itself, and below $2^(38)$ with a longer check. From those alone, Hercher's method in Lean gives at least 31 and 44 climbs. The newer methods on <a href="frontier/">the frontier</a> give 99.</li>
<li><b>Ready for the next verification</b>If the conjecture is ever checked up to $2^(77)$, Lean already proves what follows: a nontrivial cycle would have at least 890,638,885,193 odd members and climb and fall at least 102 times.</li>
<li><b>The bounds are sharp</b>On the maps $3{n} − 1$ and $5{n} + 1$, which have nontrivial cycles, the same bound is exactly attained by the cycles that exist.</li>
</ul>

## The pages

The site has three parts.

- **[The tutorial](learn/)** explains the underlying mathematics from the beginning, in twelve lessons with exercises. Start there if the terms on this page are new.
- **The results** say what this project has proved: [the frontier](frontier/), with 106 climbs with no hypothesis and 144 given $2^(71)$; [papers and proofs](papers/), listing our papers on cycles and on stopping times and every theorem in the Lean library with who proved and checked it; [audited results](results/) that are not yet in a paper; [the cycle bound in Lean](lean-cycles/); [Terras's theorem in Lean](terras/); [stopping times and Paper 2](stopping/); [other maps](variants/), where the same bounds meet real cycles; and the [status history](history/).
- **The methods** give the arguments in full, in the order of the diagram below.

{{diagram: overview}}

1. [The map and its cycles](map/): the shortcut map, climbs and falls, and the product formula that every cycle obeys.
2. [Fractions near log₂ 3](fractions/): continued fractions, the Stern–Brocot tree, and how to find the simplest fraction in a window.
3. [Eliahou's bound](eliahou/): from the product formula to ${K} ≥ 72,057,431,991$.
4. [Cycles with few climbs](m-cycles/): Steiner's theorem, the Simons–de Weger lattice search, Hercher's bootstrap, and ${m} ≤ 91$.
5. [The case-tree prover](prover/): Hercher's sum bound, proved at $2^(71)$ by a search through a tree of 61.8 billion patterns.
6. [How sure we are](certainty/): interval arithmetic, floating-point margins, what is proved here and what is taken from the literature.

[Running it, and references](references/) says how to reproduce everything, and the [glossary](learn/glossary/) defines every term.

### How to read these pages

The methods pages follow the diagram from the top. Each one explains an idea and then says what the code computed with it. Where an argument is a short chain of algebra, it is drawn as a **derivation** that you can step through. Press *Next* to see each move.

{{derivation: product}}

Four **outlines** tell the main stories as nested sentences. Each sentence opens into the reasons for it, so you can stop at whatever depth suits you.

{{outline: why-cycles-are-long}}

{{outline: why-cycles-climb-often}}

{{outline: why-almost-all-drop}}

{{outline: why-3n-plus-1-is-special}}
