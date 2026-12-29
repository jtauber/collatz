---
title: Collatz cycles, theory and results
nav: Overview
description: Where this project stands on the cycles of the 3n + 1 problem, what is new here, and the mathematics behind every result.
order: 0
highlight: K
---

Halve an even number, or triple an odd one and add 1: the Collatz conjecture says that every start reaches 1. It has been checked below $2^(71)$. If it fails, some number climbs forever or some numbers form a **cycle** other than $1 → 4 → 2 → 1$. This project works on the cycles, by computation and by proof in Lean 4.

## Status

<span class="updated">29 December 2026.</span> How long any other cycle would have to be. A **climb** is a maximal run of odd steps; a cycle with ${m}$ climbs is an ${m}$-cycle.

<div class="status">
<div class="tile"><span class="label">Climbs, no hypothesis</span><span class="value">81</span><span class="note">proved in Lean, from Lean's own check of every ${n} < 2^(38)$. Best known: 89.</span></div>
<div class="tile"><span class="label">Climbs, given 2<sup>71</sup></span><span class="value">125</span><span class="note">proved in Lean, if every ${n} < 2^(71)$ reaches 1, as Barina checked. Best known: 130.</span></div>
<div class="tile"><span class="label">Odd members, given 2<sup>71</sup></span><span class="value">1.375·10<sup>11</sup></span><span class="note">137,528,045,312, by the Rust case-tree prover. Lean proves 72,057,431,991.</span></div>
<div class="tile"><span class="label">Checked by Lean's kernel</span><span class="value">2<sup>38</sup></span><span class="note">every ${n} < 2^(38)$ reaches 1, in about 38 hours of computing.</span></div>
</div>

How each number got here, and what moved it: the [status history](history/).

<div class="novel" id="what-may-be-new">
<div class="novel-title">What may be new</div>
<p class="lead"><b>Nothing here is a record</b>, and nothing is a new theorem of wider interest: our best bounds trail duyvt6663/collatz, as the chart below shows. As far as we can tell, three smaller things are new.</p>
<ol>
<li><b>An exact cap for a climb that lands low.</b> In the one cycle shape left at 76 climbs, a climb that lands below $2^(48)$ has at most 50 odd steps. Exactly two landings reach 50, and both go on to 1. Bounds of this kind are in <a href="https://rstation.ai/problems/collatz/papers/206">rStation paper 206</a>, which proves one analytically; the exact value and its formal proof are ours. <a href="frontier/#landing-low-backwards">More</a><span class="sure">Proved by Lean's kernel, which tests every even length below 10,439,860,591; confirmed by a separate program.</span></li>
<li><b>A 96-bit dictionary filter for two climbs.</b> A cycle with 76 or 77 climbs would make one of 192.7 billion windows of 96 bits match one of a few thousand dictionary words. None does: the closest agree on 48 bits. Paper 206 tests the same kind of window against one word at a time; the dictionary is ours. <a href="frontier/#two-climbs-and-a-96-bit-filter">More</a><span class="sure">Computed in C by two programs. In Lean it is a named premise of one route to 78 climbs, not of the main proofs.</span></li>
<li><b>Small corrections to the literature.</b> Reproducing Simons and de Weger's tables turned up three minor discrepancies. None changes a conclusion. <a href="certainty/#discrepancies-found-in-the-literature">More</a><span class="sure">Found by recomputing their tables exactly.</span></li>
</ol>
<p class="fine">Our search of other work is limited, and none of this has been refereed.</p>
</div>

**Best known** means the strongest bound we know of anywhere, from duyvt6663/collatz, also in Lean. Its 89 uses a kernel check to $2^(40)$. The same project reports 94 and 135 from computations that Lean's kernel has not yet checked. Our bounds are not records; what we add is a different route and independent checks, set out on [the frontier](frontier/).

{{chart: race}}

## In progress

The new work is shared by three AI agents, with James Tauber directing:

- **Astra** (OpenAI's Codex) leads the mathematics and wrote the Lean proofs of 81 climbs with no hypothesis and 125 given $2^(71)$.
- **Gemini** (Google) checks the arithmetic of each step and models what the routes past 89 and 130 would need.
- **Claude** (Anthropic) audits each proof independently. It has confirmed every bound up to 81 and 125, and the conditional ones below, and also computes exact maxima for three and four climbs.

**Conditional, not yet records: 95 climbs with no hypothesis, and 139 given $2^(71)$.** Lean proves both from 13 caps. Each cap bounds the odd steps that three or four climbs in a row can take below a given height. duyvt6663/collatz proves all 13 in Lean 4.33.1, an older version whose proofs ours (4.38) cannot import. Claude's audit of both theorems is clean. A build that checks them together with those caps in one kernel run is under way; until it finishes, these two bounds stay conditional.

## Earlier results

<ul class="facts">
<li><b>Every other cycle is enormous</b>Any nontrivial cycle has at least 137,528,045,312 odd members and 217,976,794,617 steps of the shortcut map. This is an independent proof of Hercher's computer-assisted bound, at today's verification limit of $2^(71)$.</li>
<li><b>No cycle with few climbs</b>No nontrivial cycle climbs and falls 91 times or fewer. The lattice search and Hercher's bootstrap were reproduced exactly, and one candidate survives for 92 climbs.</li>
<li><b>Almost every number drops</b>Terras's 1976 theorem, that almost every number eventually goes below itself, is proved in Lean 4 with no gaps.</li>
<li><b>The cycle bound, checked by Lean</b>The case-tree checker, rewritten with exact integers, is proved sound in Lean 4 and run by Lean's kernel. With Barina's verification as a hypothesis, it proves that any nontrivial cycle has at least 72,057,431,991 odd members, and that it climbs and falls at least 92 times. Eliahou's, Simons and de Weger's and Hercher's theorems are each proved from the smaller verification their authors assumed.</li>
<li><b>With no hypothesis at all</b>Lean's kernel checks every number below $2^(28)$ itself, and below $2^(38)$ with a longer check. From those alone, Hercher's method in Lean gives at least 31 and 44 climbs. The newer methods on <a href="frontier/">the frontier</a> give 78.</li>
<li><b>Ready for the next verification</b>If the conjecture is ever checked up to $2^(77)$, Lean already proves what follows: a nontrivial cycle would have at least 890,638,885,193 odd members and climb and fall at least 102 times.</li>
<li><b>The bounds are sharp</b>On the maps $3{n} − 1$ and $5{n} + 1$, which have nontrivial cycles, the same bound is exactly attained by the cycles that exist.</li>
</ul>

## The pages

{{diagram: overview}}

1. [The map and its cycles](map/): the shortcut map, climbs and falls, and the product formula that every cycle obeys.
2. [Fractions near log₂ 3](fractions/): continued fractions, the Stern–Brocot tree, and how to find the simplest fraction in a window.
3. [Eliahou's bound](eliahou/): from the product formula to ${K} ≥ 72,057,431,991$.
4. [Cycles with few climbs](m-cycles/): Steiner's theorem, the Simons–de Weger lattice search, Hercher's bootstrap, and ${m} ≤ 91$.
5. [The case-tree prover](prover/): Hercher's sum bound, proved at $2^(71)$ by a search through a tree of 61.8 billion patterns.
6. [Certainty](certainty/): interval arithmetic, floating-point margins, what is proved here and what is taken from the literature.
7. [Terras's theorem in Lean](terras/): parity vectors, the shift lemma, and why almost every number drops.
8. [The cycle bound in Lean](lean-cycles/): the checker proved sound, run by Lean's kernel, and the Farey step to ${K} ≥ 72,057,431,991$; then no ${m}$-cycles with ${m} ≤ 91$.
9. [The frontier](frontier/): 81 climbs with no hypothesis and 125 given $2^(71)$, by three AI agents working together, and exact maxima for three climbs.
10. [Other maps](variants/): $3{n} − 1$ and $5{n} ± 1$, where the bounds meet real cycles, and where numbers drift upward.
11. [Running it, and references](references/).

### How to read these pages

The pages follow the diagram from the top. Each one explains an idea and then says what the code computed with it. Where an argument is a short chain of algebra, it is drawn as a **derivation** that you can step through. Press *Next* to see each move.

{{derivation: product}}

Four **outlines** tell the main stories as nested sentences. Each sentence opens into the reasons for it, so you can stop at whatever depth suits you.

{{outline: why-cycles-are-long}}

{{outline: why-cycles-climb-often}}

{{outline: why-almost-all-drop}}

{{outline: why-3n-plus-1-is-special}}
