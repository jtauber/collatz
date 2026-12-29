# Terras's theorem in Lean 4

This Lake package holds two libraries: `Terras`, below, and `Cycles`, a verified version of the
cycle prover that ends in the bound K ≥ 72,057,431,991 on the odd members of any nontrivial
cycle (see [the second half](#cycles-the-cycle-prover-verified)).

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
# the main theorems should rest only on propext, Classical.choice and Quot.sound
printf 'import Terras\nimport Cycles\n#print axioms Terras.terras\n#print axioms Cycles.window_three_quarters\n#print axioms Cycles.cycle_bound\n' | lake env lean --stdin
```

Lean `v4.38.0-rc2`, Mathlib `v4.38.0-rc2` (see `lean-toolchain`, `lake-manifest.json`).

## Related Lean work

This proof was written without knowing of two earlier ones, found in a search afterwards. Both
are on GitHub, and their files were first committed about a month before this one:

- [bohemian-miser/solve-collatz](https://github.com/bohemian-miser/solve-collatz), `Collatz/Known/TerrasDensity.lean` (27 November
  2026): `terras_natural_density_one`, in Lean 4 core without Mathlib. It bounds the bad
  residues with integer Chernoff-style inequalities, such as
  `badCount (5 * m) * 108 ^ m ≤ 3125 ^ m`.
- [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool), `LeanPool/Collatz/Terras.lean` (1 December 2026), by Vis
  Virial: `almost_all_descend`, with the bad residues bounded through a `(121/128)^j` weight
  argument. The same project's `Korec.lean` proves Korec's strengthening (1994): for every
  c > log 3 / log 4, almost every n reaches a value below n^c.

The proof here differs mainly in the tail bound: the single weight √3, giving
ρ = (1+√3)/(2√2). It states the result as a limit of densities with Mathlib's `Tendsto`. We have
not built those projects; these descriptions come from their source files.

## Cycles: the cycle prover, verified

`Cycles` re-implements the case-tree prover of `cycles/tsum.py` with exact integers. It proves
that, if the checker accepts, every nontrivial cycle lies in the window that the Farey argument
turns into a bound on its number of odd members:

```lean
theorem window {depth : ℕ} (hX : 0 < X0) (hcd : 0 < cd)
    (hcheck : check X0 cn cd depth = true)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ X0 → ∃ i, T^[i] m = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    (p : ℝ) * log 2 ≤ oddCount p x * (log 3 + (cn / cd : ℝ) / (3 * X0))
```

Here `p` is the cycle's length, `oddCount p x` its number `K` of odd members, `c = cn / cd`,
and `hreach` is Barina's verification (`X0 = 2^71 - 1`). In `Cycles/Run.lean` the kernel runs the
checker at `c = 3/4`, with `decide +kernel` (no `native_decide`), and `window_three_quarters`
is the result. `#print axioms Cycles.window_three_quarters` reports only `propext`,
`Classical.choice` and `Quot.sound`.

| file | result |
|---|---|
| `Cycles/Trajectory.lean` | `affine`: 2^t T^[t] n = 3^o n + g, with o odd steps and an offset g fixed by the parities; `odd_run`: Hercher's Lemma 8 and its converse |
| `Cycles/Floor.lean` | from `hreach`: F1, every member exceeds X0; F2 (Hercher's Lemma 9), via `merge`: if n starts with k ≥ 1 odd steps and then two even ones, (n − 1)/2 reaches T^[k+2] n in k + 1 steps |
| `Cycles/Checker.lean` | the checker: blocks of k odd and l even steps, lower bounds on n0 from F1, F2 and its residue modulo 2^M |
| `Cycles/Sound.lean` | `check_sound`: every odd member starts a good segment, one whose product of (1 + 1/(3x)) over its odd members x is at most 1 + c·o/(3 X0) |
| `Cycles/Window.lean` | `window`: chained good segments cover the cycle a whole number of times (pigeonhole), and log x ≤ x − 1 |
| `Cycles/Run.lean` | `window_three_quarters` |
| `Cycles/Logs.lean` | log 2 and log 3 to 30 decimals, from `log 2 = -log(8/9) - 2 log(3/4)`, `log 3 = -2 log(8/9) - 3 log(3/4)` and Mathlib's bound on the Taylor series of `log(1 - x)` |
| `Cycles/Bound.lean` | `farey` and `cycle_bound` |

It differs from the Python prover in two ways. It uses no floating point: a segment of `t` steps
with `o` odd ones is good when `3 X0 cd g ≤ cn o 3^o n0`. And a segment may end at any odd
member, not only at a local minimum, so the extra test on a lumped run ("more odd steps cannot
hurt") is not needed. Dropping it changes no node count below; the counts match the Python
prover's at c = 7/10, 17/25 and 0.66.

### How far the kernel goes

Measured on one core of an 18-core, 128 GB machine. "Compiled" is the same Lean code built as a
native executable.

| c | nodes | kernel (`decide +kernel`) | compiled |
|---|---|---|---|
| 3/4 | 3 | about 1 s | under 1 ms |
| 7/10 | 5,701 | 14 s | 0.1 s |
| 17/25 | 82,663 | 7 min, 29 GB | 1.6 s |
| 0.66 | 1,092,945 | not run: about 390 GB in one check | 22 s |
| 0.54174 | about 6.2·10¹⁰ | about 7 CPU-years (estimate) | about 15 days (estimate) |

Every `c` from 1 down to just above 0.541743… gives the same bound at 2^71,
K ≥ 72,057,431,991 (below). Only `c ≤ 0.541743…` gives K ≥ 137,528,045,312. That run needs the
tree cut into subtrees checked separately, both to bound the kernel's memory and to use every
core. Run as compiled code, it would also trust the compiler (`native_decide`).

### The bound on K

```lean
theorem cycle_bound {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, T^[i] m = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    72057431991 ≤ oddCount p x ∧ 114208327604 ≤ p
```

A nontrivial cycle has `2^p x = 3^K x + g` with `g ≥ K ≥ 1`, so `K log 3 < p log 2`;
`window_three_quarters` gives `p log 2 ≤ K (log 3 + 1/(4 X0))`. So `p/K` lies strictly between
the Farey neighbours

  a/b = 103768467013/65470613321 < log₂ 3  and  c/d = 10439860591/6586818670,

with `bc − ad = 1`. The two strict inequalities need log 2 and log 3 to about 2.7·10⁻²³;
`Cycles/Logs.lean` proves them to 10⁻³⁰. Any fraction strictly between Farey neighbours has
denominator at least `b + d` and numerator at least `a + c`, since
`K = b(cK − dp) + d(bp − aK)` and `p = a(cK − dp) + c(bp − aK)`. That gives
K ≥ 72,057,431,991 odd members and length p ≥ 114,208,327,604 steps of `T`
(186,265,759,595 steps of the unshortened map, which spends two steps on each odd member).

`#print axioms Cycles.cycle_bound` reports only `propext`, `Classical.choice` and `Quot.sound`.
The kernel check at `c = 3/4` is not what makes this bound: `c = 1` needs no
case tree (every odd member above X0 starts a good segment: its odd step and the even steps
after it) and gives the same K. This is the bound Eliahou's method gives at 2^71, and it is
already in Lean in [solve-collatz](https://github.com/bohemian-miser/solve-collatz)
(`BarinaCycleBounds.lean`).
What is new here is the route: through a verified case-tree checker that, run at
`c ≤ 0.541743…`, would give K ≥ 137,528,045,312.
