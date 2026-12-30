---
title: Terras's theorem in Lean
description: Why almost every positive integer eventually drops below itself, and how the proof was checked line by line in Lean 4.
section: Results
order: 3
highlight: k
---

<p class="gentle">New to this? <a href="../learn/density/">Lesson 10</a> of the tutorial explains the main ideas of this page from the beginning.</p>

The cycle bounds say that a counterexample would have to be enormous. Terras's theorem (1976) comes from the other direction. It says that, in a precise sense, **almost every** starting number behaves. This repository proves it in Lean 4, with every step checked by machine. The proof is in `terras/`.

## The statement

The **stopping time** of ${n}$ is the first ${j} ≥ 1$ with ${T}^({j})({n}) < {n}$, if there is one. If every ${n} > 1$ had a finite stopping time, the conjecture would follow by induction. Terras proved the next best thing: the numbers with a finite stopping time have **natural density 1**. That is, the fraction of ${n} < {N}$ that eventually drop below themselves tends to 1 as ${N}$ grows. In Lean:

```lean
def Drops (n : ℕ) : Prop := ∃ j, 0 < j ∧ T^[j] n < n

noncomputable def dropCount (N : ℕ) : ℕ := #{n ∈ range N | Drops n}

theorem terras : Tendsto (fun N : ℕ => (dropCount N : ℝ) / N) atTop (𝓝 1)
```

{{outline: why-almost-all-drop}}

## Parity vectors

The proof rests on one fact: **the first ${k}$ steps of ${n}$ depend only on ${n}$ modulo $2^({k})$**. Adding a multiple of $2^({k})$ changes neither the parities of the first ${k}$ steps nor how much the number grows along the way. It only adds a predictable amount at the end. This is the **shift lemma** (Terras 1976, Everett 1977):

{{derivation: shift}}

$${T}^({k})({r} + 2^({k}){m}) = {T}^({k})({r}) + 3^({o}){m}$$

where ${o}$ is the number of odd steps among the first ${k}$ steps of ${r}$. In Lean this is `iterate_shift`, in `Terras/Basic.lean`.

## Good residues drop

Call a residue ${r} < 2^({k})$ **good** if $3^({o}) < 2^({k})$: its first ${k}$ steps shrink numbers overall. Then for ${n} = {r} + 2^({k}){m}$,

$${T}^({k})({n}) = {T}^({k})({r}) + 3^({o}){m} < {r} + 2^({k}){m} = {n}$$

as soon as ${m} > {T}^({k})({r})$. So in a good residue class, every member except the first few drops within ${k}$ steps (`drops_of_good`). The only question left is how many residues are good.

## Counting parity vectors

The residues ${r}$ and ${r} + 2^({k})$ agree for ${k}$ steps, by the shift lemma. After those ${k}$ steps they differ by $3^({o})$, which is odd, so exactly one of them takes an odd step next. In terms of the number of odd steps, this pairing says

$$∑ {x}^({o}ₖ₊₁({r})) = (1 + {x}) ∑ {x}^({o}ₖ({r}))$$

where ${o}ₖ({r})$ is the number of odd steps among the first ${k}$ steps of ${r}$, and the sums are over residues below $2^({k} + 1)$ and $2^({k})$. Starting from 1 at ${k} = 0$,

$$∑ {x}^({o}ₖ({r})) = (1 + {x})^({k})$$

which is `sum_pow_oddCount`. Reading off coefficients, exactly $C({k}, {j})$ residues below $2^({k})$ take ${j}$ odd steps (`card_oddCount_eq`). The shift lemma gives even more, that every pattern of ${k}$ parities occurs exactly once, but the counts are all the proof needs. A random ${n}$'s steps behave exactly like fair coin flips, as far as ${k}$ steps go.

## Few residues are bad

A residue is bad when ${o} ≥ {k} log₃ 2 ≈ 0.631 {k}$, far above the typical ${k}/2$. The usual way to bound such a tail uses estimates of binomial coefficients. The Lean proof avoids them with one choice of weight. Weight each residue by $(√3)^({o})$ and evaluate the generating function at ${x} = √3$:

{{derivation: tail}}

So the fraction of bad residues is at most ${ρ}^({k})$, with ${ρ} = (1 + √3)/(2√2) ≈ 0.9659$ (`badCount_div_le`, in `Terras/Tail.lean`). The weight $√3$ is not arbitrary. It is the weight that makes each bad residue count exactly $(√2)^({k})$ at the threshold. The best possible weight, 1.7095, gives a decay rate of 0.034688 per step against 0.034668 for $√3$. That is within 0.06%, and $√3$ keeps the Lean proof short.

## Putting it together

Fix ${k}$. Let ${G}$ be the number of good residues below $2^({k})$, and ${M}$ a bound for ${T}^({k})({r})$ over all of them. Among the numbers below $2^({k}){Q}$, every good class contributes all but at most ${M}$ of its ${Q}$ members (`dropCount_lower`). So at least

$$({Q} − {M}) {G}$$

of them drop. Dividing by $2^({k}){Q}$ and letting ${Q} → ∞$, the lower density of dropping numbers is at least $1 − {ρ}^({k})$. This holds for every ${k}$, and ${ρ}^({k}) → 0$, so the density is 1. The Lean file also handles ${N}$ that are not multiples of $2^({k})$, using that `dropCount` is monotone.

## The Lean development

{{diagram: lean}}

| file | lines | main result |
|---|---|---|
| `Terras/Basic.lean` | 81 | `iterate_shift`: the shift lemma, and that ${r} + 2^({k}){m}$ has the same first ${k}$ parities as ${r}$ |
| `Terras/Counting.lean` | 54 | `sum_pow_oddCount`: the generating function is $(1 + {x})^({k})$; `card_oddCount_eq`: $C({k}, {j})$ residues have ${j}$ odd steps |
| `Terras/Tail.lean` | 59 | `badCount_div_le`: at most ${ρ}^({k})$ of residues are bad |
| `Terras/Density.lean` | 143 | `terras`: density 1 |

There is no `sorry`. `#print axioms Terras.terras` lists only `propext`, `Classical.choice` and `Quot.sound`, Lean's standard axioms. It builds with Lean `v4.38.0-rc2` and the matching Mathlib:

```bash
cd terras
lake exe cache get
lake build
```

## Other Lean proofs

This proof was written without knowing of two earlier ones, which turned up in a search afterwards. Both are on GitHub, and both predate it by about a month:

- [solve-collatz](https://github.com/bohemian-miser/solve-collatz) (`Collatz/Known/TerrasDensity.lean`, November 2026) proves the theorem in Lean's core language without Mathlib. It bounds the bad residues with integer inequalities in the style of Chernoff.
- [`lean-pool`](https://github.com/LeanPool/lean-pool) (`LeanPool/Collatz/Terras.lean`, December 2026) proves it with Mathlib and goes further. Its `Korec.lean` proves Korec's theorem (1994): for every ${c} > log 3/log 4 ≈ 0.79$, almost every ${n}$ eventually reaches a value below ${n}^({c})$.

The proof here differs mainly in the tail bound, with its single weight $√3$.

## How far this goes

Terras's theorem says nothing about any particular number, and it allows a set of density zero to misbehave, which is where every counterexample would have to live. Later work strengthened it a great deal. Tao (2022) showed that, for any function ${f}$ that tends to infinity however slowly, almost every orbit goes below ${f}({n})$, in the sense of logarithmic density. The same parity-vector counting is the starting point for the [stopping-time study of other maps](../variants/#stopping-times). There, changing 3 to 5 is enough to break the theorem.
