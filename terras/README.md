# Terras's theorem in Lean 4

A complete, `sorry`-free Lean 4 + Mathlib proof of **Terras's theorem (1976)**:
almost every positive integer has finite stopping time under the shortcut
Collatz map T(n) = n/2 (n even), (3n+1)/2 (n odd).

```lean
/-- `n` has finite stopping time: some later iterate is smaller than `n`. -/
def Drops (n : ℕ) : Prop := ∃ j, 0 < j ∧ T^[j] n < n

/-- The number of `n < N` with finite stopping time. -/
noncomputable def dropCount (N : ℕ) : ℕ := #{n ∈ range N | Drops n}

theorem terras : Tendsto (fun N : ℕ => (dropCount N : ℝ) / N) atTop (𝓝 1)
```

`#print axioms Terras.terras` reports only `propext`, `Classical.choice` and
`Quot.sound`.

## Route

| file | result |
|---|---|
| `Terras/Basic.lean` | `iterate_shift`: T^[k] (r + 2^k m) = T^[k] r + 3^(oddCount k r) m, and r + 2^k m has the same first k parities as r (Terras, Everett) |
| `Terras/Counting.lean` | `sum_pow_oddCount`: ∑_{r<2^k} x^(oddCount k r) = (1+x)^k; `card_oddCount_eq`: exactly C(k, j) residues mod 2^k have j odd steps (Terras's parity-vector count) |
| `Terras/Tail.lean` | `badCount_div_le`: the fraction of residues r < 2^k with 3^(oddCount k r) ≥ 2^k is ≤ ρ^k, ρ = (1+√3)/(2√2) ≈ 0.966 |
| `Terras/Density.lean` | `terras`: in every other residue class, all large members drop within k steps; let k → ∞ |

The tail bound skips binomial coefficients: weighting residues by
(√3)^(oddCount k r), which is ≥ (√2)^k on the bad ones, the generating function
gives #bad ≤ ((1+√3)/√2)^k.

## Building

```bash
lake exe cache get   # Mathlib build cache
lake build
```

Lean `v4.38.0-rc2`, Mathlib `v4.38.0-rc2` (see `lean-toolchain`, `lake-manifest.json`).
