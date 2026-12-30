---
title: Status history
nav: Status history
description: Every change to this project's headline bounds on Collatz cycles, with when it happened, what moved it and where the proof is.
section: Results
order: 5
---

The [overview](../) shows where the bounds stand now. This page shows how they got there: one row for each time a headline number moved, newest first. The numbers are the fewest **climbs** (maximal runs of odd steps) that a cycle other than $1 → 4 → 2 → 1$ could have, as proved in Lean. Earlier rows also record the bounds on a cycle's odd members, which came first.

{{history: race}}

Every row from the collaboration was checked independently before it reached the overview: the proof was recompiled in a fresh copy, its axioms listed and its statements compared with ones written separately. The audits are in [CLAUDE_CHECKS.md](https://github.com/jtauber/collatz/blob/main/collaboration/CLAUDE_CHECKS.md). The same numbers drive the race chart on the overview, so the two always agree.
