---
title: Glossary
section: Reference
order: 1
description: Every technical term used on this site, in plain words, with the lesson that explains it.
highlight: K L N m
---

**Axiom.** A basic assumption that a proof starts from. Lean lists the axioms each theorem uses; the theorems here use only Lean's three standard ones. [Lesson 11](../lean/).

**Cap.** A bound of the form "every odd start below $2^({B})$ has at most ${P}$ odd steps in its next ${r}$ climbs". [Lesson 12](../frontier/).

**Case-tree prover.** The program here that shows a cycle's odd members cannot all crowd down near the verification bound, which raises Eliahou's bound to 137,528,045,312 odd members. [Lesson 7](../size/); [in depth](../../prover/).

**Certificate.** A record of why the answer to a search is right, which Lean's kernel can check far faster than it could repeat the search. [Lesson 11](../lean/).

**Climb.** A maximal run of odd steps of the shortcut map. Each climb starts at a low point of the trajectory and ends at a high point. Also called a run. [Lesson 3](../cycles/).

**Continued fraction.** A way of writing a number as a whole number plus one over a whole number plus one over…; for $log₂ 3$ the whole numbers are 1, 1, 1, 2, 2, 3, 1, 5, 2, 23, …. [Lesson 6](../fractions/).

**Convergent.** A fraction obtained by stopping a continued fraction early. The convergents of $log₂ 3$ are its best approximations. [Lesson 6](../fractions/).

**Cycle.** A start whose trajectory comes back to it. $1 → 2 → 1$ is the **trivial cycle**; any other is a **nontrivial cycle**. [Lesson 3](../cycles/).

**Density.** The long-run fraction of whole numbers with some property. "Almost every number" means a set of density 1. [Lesson 10](../density/).

**Fall.** A maximal run of halvings, between two climbs. [Lesson 3](../cycles/).

**Height.** The size of a number measured in units of $1/306$ of a bit, which lets bounds on blocks of climbs be chained with whole-number arithmetic. [Lesson 12](../frontier/).

**Kernel.** The small program at the core of Lean that checks every proof. [Lesson 11](../lean/).

**${K}$, ${L}$, ${N}$.** The number of odd members, even members and all members of a cycle of the shortcut map, so ${N} = {K} + {L}$. [Lesson 3](../cycles/).

**Λ (lambda).** ${N} ln 2 − {K} ln 3$, the logarithm of $2^({N})/3^({K})$. It measures how close a power of 2 is to a power of 3, and it is positive for every cycle. [Lesson 9](../few-climbs/).

**Lean.** The proof assistant used here: a programming language in which definitions, theorems and proofs are written and checked. [Lesson 11](../lean/).

**Logarithm.** $log₂ {x}$ is the power of 2 that gives ${x}$; ln ${x}$ is the power of ${e} = 2.718…$ that gives ${x}$. [Lesson 4](../product/).

**$log₂ 3$.** About 1.5849625. It is irrational, and every cycle gives a fraction ${N}/{K}$ just above it. [Lesson 4](../product/), [lesson 5](../powers/).

**${m}$-cycle.** A cycle with ${m}$ climbs. The headline results here say that a nontrivial cycle has at least 100 climbs, or 143 given the check to $2^(71)$. [Lesson 3](../cycles/).

**Mediant.** The fraction $({a} + {c})/({b} + {d})$ made from ${a}/{b}$ and ${c}/{d}$. It always lies between them. [Lesson 6](../fractions/).

**Parity vector.** The record of which steps of a trajectory are odd (1) and which are even (0). [Lesson 2](../parity/).

**Product formula.** $2^({N}) = 3^({K}) ∏ (1 + 1/(3{n}ᵢ))$, the exact equation that every cycle of the shortcut map satisfies. [Lesson 4](../product/).

**Remainder, residue.** What is left when one whole number is divided by another. "${n}$ modulo 8" is the remainder when ${n}$ is divided by 8. [Lesson 2](../parity/).

**Semiconvergent.** One of the fractions $({p}ₙ₋₂ + {j}{p}ₙ₋₁)/({q}ₙ₋₂ + {j}{q}ₙ₋₁)$, for $1 ≤ {j} < {a}ₙ$, which lie between two consecutive convergents ${p}ₙ₋₂/{q}ₙ₋₂$ and ${p}ₙ/{q}ₙ$ on the same side of a number; ${a}ₙ$ is the ${n}$th term of the continued fraction. For windows on one side of $log₂ 3$, the semiconvergents on that side are the answers. [Lesson 6](../fractions/).

**Shift lemma.** ${T}^({k})({r} + 2^({k}){m}) = {T}^({k})({r}) + 3^({o}){m}$, where ${o}$ is the number of odd steps among the first ${k}$ steps of ${r}$. [Lesson 10](../density/).

**Shortcut map.** ${T}({n}) = {n}/2$ for even ${n}$, and $(3{n} + 1)/2$ for odd ${n}$. It does an odd step and the halving after it at once. [Lesson 2](../parity/).

**Stern–Brocot tree.** The tree of all positive fractions, built by taking mediants. Walking down it finds the simplest fraction in any window. [Lesson 6](../fractions/).

**Stopping time.** The first step at which a trajectory falls below its start. [Lesson 10](../density/).

**Trajectory.** The sequence of numbers a start goes through. [Lesson 1](../game/).

**Verification bound.** A number ${X}₀$ such that every start below it is known to reach 1. Computers have checked $2^(71)$; Lean's kernel has checked $2^(38)$ itself. [Lesson 7](../size/).
