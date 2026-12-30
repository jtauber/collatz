---
title: Proofs a computer checks
section: Tutorial
lesson: true
order: 11
description: What a proof assistant is, what Lean's kernel checks, and how a long computation can become part of a proof that anyone can check again.
highlight: n
---

## Why check by computer?

The arguments in this tutorial lean on computation. Eliahou's bound needs a fraction found by walking a tree. The case-tree prover searches billions of patterns. The newer bounds need kernel computations over millions of cases, with numbers more than a billion bits long. Nobody can check work like that by reading it, and published computations do sometimes contain mistakes: reproducing one well-known paper's tables for this site turned up three small ones.

A **proof assistant** is a program that checks proofs. You write definitions and theorems in its language, and it accepts a theorem only if every step of its proof follows from the rules. This project uses **Lean 4**.

## A first taste

Here is the shortcut map in Lean, exactly as it is defined in this project:

```lean
def T (n : ℕ) : ℕ := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2
```

Read it as: ${T}$ takes a natural number ${n}$ and returns ${n}/2$ if ${n}$ leaves remainder 0 on division by 2, and $(3{n} + 1)/2$ otherwise. A statement about it can be checked by computation:

```lean
example : T 7 = 11 := by decide
```

Here `decide` asks Lean to evaluate both sides and confirm they agree. Statements about every number need real proofs, built from lemmas such as the shift lemma of lesson 10. Lean checks each one.

## The kernel

At the bottom of Lean is a small program called the **kernel**. Everything else, including the clever tools that help write proofs, only produces proofs for the kernel to check. So to trust a Lean theorem you need to trust the kernel, which is small and has been examined by many people, and not the thousands of lines of tools above it.

The kernel can also do arithmetic, and that lets a computation become part of a proof. This project's theorem `reach_38` says that every start from 1 to $2^(38) − 1$ reaches 1:

```lean
theorem reach_38 : ∀ n, 1 ≤ n → n ≤ 2 ^ 38 - 1 → ∃ i, T^[i] n = 1
```

The kernel checks it by doing the computation itself, which takes about 38 hours of computing. Once it has, the theorem can be used like any other.

## Certificates

A search is often far bigger than its answer. So a common pattern is to run the search outside Lean, write down a **certificate** that records why the answer is right, and have the kernel check the certificate. Checking is much cheaper than searching. For example, the bounds of lesson 12 are tables of claims like "every odd start below $2^(74)$ has at most 89 odd steps in its next four climbs". Each claim comes with a list of remainder classes, and the kernel checks that the list covers every case and that each class obeys the claim.

## What you have to trust

A Lean theorem is only as good as three things.

- **The statement.** It must say what we mean. A theorem about the wrong definition of a climb proves nothing about cycles. So the statements are written out again, independently, and compared.
- **The axioms.** Every proof starts from some basic assumptions. Lean lists the ones a theorem uses. This project's theorems use only Lean's three standard axioms, which ordinary mathematics takes for granted.
- **The hypotheses.** A theorem may assume something it does not prove. The bounds "given $2^(71)$" assume, as an explicit hypothesis, that every start below $2^(71)$ reaches 1. Computers have checked that, but not in Lean. The bounds "with no hypothesis" use `reach_38` instead, which the kernel did check.

Each of the newest headline bounds was also recompiled from a frozen snapshot by a different AI agent from the one that wrote it, with its statement and axioms checked again.

<details class="try"><summary>Try it: what decide does</summary><p class="q">What would Lean say to <code>example : T 6 = 3 := by decide</code>? And to <code>example : T 6 = 4 := by decide</code>?</p><p><span class="label">Answer</span>The first is accepted, since 6 is even and ${T}(6) = 3$. The second is rejected, with an error saying the statement is false.</p></details>

<details class="try"><summary>Try it: a program's word</summary><p class="q">Why is "a program searched every case and found nothing" weaker than a Lean proof of the same thing?</p><p><span class="label">Answer</span>The program might have a bug that makes it skip cases or misjudge them, and nobody can read every case it checked. In Lean, the claim and every step of its proof are checked by the kernel, so only the kernel and the statement need to be trusted.</p></details>

<div class="deeper"><span class="label">Going deeper</span><p><a href="../../certainty/">How sure we are</a> explains exact arithmetic, interval arithmetic and what is taken from the literature. <a href="../../lean-cycles/">The cycle bound in Lean</a> and <a href="../../terras/">Terras's theorem in Lean</a> describe the Lean developments themselves.</p></div>
