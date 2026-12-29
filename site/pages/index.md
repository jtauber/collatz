---
title: Collatz cycles, theory and results
nav: Overview
description: What this repository computed and proved about the 3n + 1 problem, and the mathematics that makes each result work.
order: 0
highlight: K
---

Take a positive integer. If it is even, halve it; if it is odd, multiply by 3 and add 1. The Collatz conjecture says that, wherever you start, you eventually reach 1. It has been checked for every starting number below $2^(71)$, and it is still unproved.

There are only two ways it could fail. Some number could climb forever, or some numbers could form a **cycle** other than $1 → 4 → 2 → 1$. This repository works on both, by computation and by proof, and these pages explain the mathematics behind every result: what is computed, why it proves what it claims, and how sure we are.

## What was done

<ul class="facts">
<li><b>Every other cycle is enormous</b>Any nontrivial cycle has at least 137,528,045,312 odd members and 217,976,794,617 steps of the shortcut map. This is an independent proof of Hercher's computer-assisted bound, at today's verification limit of $2^(71)$.</li>
<li><b>No cycle with few climbs</b>No nontrivial cycle climbs and falls 91 times or fewer. The lattice search and Hercher's bootstrap were reproduced exactly, and one candidate survives for 92 climbs.</li>
<li><b>Almost every number drops</b>Terras's 1976 theorem, that almost every number eventually goes below itself, is proved in Lean 4 with no gaps.</li>
<li><b>The cycle bound, checked by Lean</b>The case-tree checker, rewritten with exact integers, is proved sound in Lean 4 and run by Lean's kernel. With Barina's verification as a hypothesis, it proves that any nontrivial cycle has at least 72,057,431,991 odd members, and that it climbs and falls at least 92 times. Eliahou's, Simons and de Weger's and Hercher's theorems are each proved from the smaller verification their authors assumed.</li>
<li><b>With no hypothesis at all</b>Lean's kernel checks every number below $2^(28)$ itself. From that alone, Lean proves that a nontrivial cycle climbs and falls at least 31 times, and 44 times with a longer check, to $2^(38)$. That assumes nothing, not even a published verification.</li>
<li><b>Ready for the next verification</b>If the conjecture is ever checked up to $2^(77)$, Lean already proves what follows: a nontrivial cycle would have at least 890,638,885,193 odd members and climb and fall at least 102 times.</li>
<li><b>The bounds are sharp</b>On the maps $3{n} − 1$ and $5{n} + 1$, which have nontrivial cycles, the same bound is exactly attained by the cycles that exist.</li>
</ul>

{{diagram: overview}}

## How to read these pages

The pages follow the diagram from the top. Each one explains an idea and then says what the code computed with it. Where an argument is a short chain of algebra, it is drawn as a **derivation** that you can step through. Press *Next* to see each move.

{{derivation: product}}

Four **outlines** tell the main stories as nested sentences. Each sentence opens into the reasons for it, so you can stop at whatever depth suits you.

{{outline: why-cycles-are-long}}

{{outline: why-cycles-climb-often}}

{{outline: why-almost-all-drop}}

{{outline: why-3n-plus-1-is-special}}

## The pages

1. [The map and its cycles](map/): the shortcut map, climbs and falls, and the product formula that every cycle obeys.
2. [Fractions near log₂ 3](fractions/): continued fractions, the Stern–Brocot tree, and how to find the simplest fraction in a window.
3. [Eliahou's bound](eliahou/): from the product formula to ${K} ≥ 72,057,431,991$.
4. [Cycles with few climbs](m-cycles/): Steiner's theorem, the Simons–de Weger lattice search, Hercher's bootstrap, and ${m} ≤ 91$.
5. [The case-tree prover](prover/): Hercher's sum bound, proved at $2^(71)$ by a search through a tree of 61.8 billion patterns.
6. [Certainty](certainty/): interval arithmetic, floating-point margins, what is proved here and what is taken from the literature.
7. [Terras's theorem in Lean](terras/): parity vectors, the shift lemma, and why almost every number drops.
8. [The cycle bound in Lean](lean-cycles/): the checker proved sound, run by Lean's kernel, and the Farey step to ${K} ≥ 72,057,431,991$; then no ${m}$-cycles with ${m} ≤ 91$.
9. [Other maps](variants/): $3{n} − 1$ and $5{n} ± 1$, where the bounds meet real cycles, and where numbers drift upward.
10. [Running it, and references](references/).
