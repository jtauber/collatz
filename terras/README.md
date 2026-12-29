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
| `Cycles/Checker.lean` | the checker: blocks of k odd and l even steps, lower bounds on n0 from F1, F2 and its residue modulo 2^M; `sub` and `coverWith` for split checks |
| `Cycles/Sound.lean` | `check_sound`: every odd member starts a good segment, one whose product of (1 + 1/(3x)) over its odd members x is at most 1 + c·o/(3 X0); `split_sound`, the same for a split check |
| `Cycles/Window.lean` | `window_of_covered` and `window`: chained good segments cover the cycle a whole number of times (pigeonhole), and log x ≤ x − 1 |
| `Cycles/Run.lean` | `window_three_quarters` |
| `Cycles/Logs.lean` | log 2 and log 3 to 30 decimals, from `log 2 = -log(8/9) - 2 log(3/4)`, `log 3 = -2 log(8/9) - 3 log(3/4)` and Mathlib's bound on the Taylor series of `log(1 - x)` |
| `Cycles/Bound.lean` | `farey` and `cycle_bound` |
| `Cycles/Runs.lean` | `runs`, the number of runs of a cycle; Simons and de Weger's Corollary 5 (`cor5`) and Lemma 7 (`lemma7`, `lemma7_65_41`) |
| `Cycles/C066.lean`, `Cycles/C066/` | `Cycles.C066.window`, the window at c = 0.66 from a split check (generated; not in the default build) |
| `split/` | the planner and generator for split checks (not trusted) |

It differs from the Python prover in two ways. It uses no floating point: a segment of `t` steps
with `o` odd ones is good when `3 X0 cd g ≤ cn o 3^o n0`. And a segment may end at any odd
member, not only at a local minimum, so the extra test on a lumped run ("more odd steps cannot
hurt") is not needed. Dropping it changes no node count below; the counts match the Python
prover's at c = 7/10, 17/25 and 0.66.

### How far the kernel goes

Measured on an 18-core, 128 GB machine. "Compiled" is the same Lean code built as a native
executable, on one core.

| c | nodes | kernel (`decide +kernel`) | compiled |
|---|---|---|---|
| 3/4 | 3 | about 1 s | under 1 ms |
| 7/10 | 5,701 | 14 s | 0.1 s |
| 17/25 | 82,663 | 7 min, 29 GB, one check | 1.6 s |
| 0.66 | 1,092,945 | split: 111 checks, 5 to 6.5 min on 18 cores (about 65 CPU-minutes), about 3 GB each beyond the Mathlib import | 16 to 22 s |
| 0.54174 | about 6.2·10¹⁰ | about 7 CPU-years, 7 months on 18 cores (estimate) | 10 to 15 days (estimate) |

In one check, the kernel's memory grows with the tree, by about 350 KB a node: 0.66 would need
about 390 GB. Split, no check holds more than 10,000 nodes.

### Split checks

`coverWith S` is `cover` with the nodes in `S` counted as checked, and `sub path` is the node
reached from the root by the blocks `(k, l)` of `path`. `split_sound` turns one `coverWith`
check of the top of the tree, with `S` the nodes at a list of paths, plus one `cover` check for
each of those paths, into the same conclusion as `check_sound`. Each check is its own
declaration in its own module, so Lake runs them in parallel, and each kernel check holds only
its own subtrees.

At c = 0.66 (`Cycles/C066/`) the tree is cut at the shallowest nodes with at most 10,000 nodes
below them: 237 nodes above the cuts (`Top.lean`), and 531 subtrees packed into 110 groups
(`G001.lean` to `G110.lean`). `Cycles.C066.window` is the window at c = 33/50, and
`#print axioms` reports only the standard three. It is not in the default build:

```bash
lake build Cycles.C066
```

The cut points come from `split/`, a native copy of the checker's computable part that rebuilds
the tree and cuts it, and `split/gen.py`, which writes the modules. Neither is trusted: a wrong
cut only makes a check fail or take longer.

```bash
(cd split && lake build && .lake/build/bin/plan 33 50 10000 > /tmp/plan.txt)
python3 split/gen.py /tmp/plan.txt C066 33 50 10000 Cycles
```

Every `c` from 1 down to just above 0.541743… gives the same bound at 2^71,
K ≥ 72,057,431,991 (below). Only `c ≤ 0.541743…` gives K ≥ 137,528,045,312, and this route
does not reach it. At the rate measured at 0.66, about 3.5 ms of kernel time a node, the
6.2·10¹⁰ nodes would take about 7 CPU-years, or 7 months on this machine. They would also need
about 6 million modules, and `coverWith` finds a cut by searching the list `S`, so the top check
would have to locate cuts by path instead. Compiled code would take 10 to 15 days on one core,
about a day split over 18, but it trusts the compiler (`native_decide`).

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

### Runs: toward m ≤ 82

`Cycles/Runs.lean` is stage A of [MCYCLES_PLAN.md](MCYCLES_PLAN.md), a plan to prove in Lean
that a nontrivial cycle has at least 83 runs (maximal blocks of odd steps; Simons and de Weger's
m). `runs p x` counts the steps of the cycle that enter a run.

```lean
theorem cor5 {x p N : ℕ} (hx : 0 < x) (hper : T^[p] x = x) (hN : ∀ i, N ≤ T^[i] x) :
    N ^ runs p x * 2 ^ p ≤ (N + 1) ^ runs p x * 3 ^ oddCount p x

theorem lemma7_65_41 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hper : T^[p] x = x)
    (hmin : ∀ i, x ≤ T^[i] x) :
    2 ^ (oddCount p x * 41 ^ (runs p x - 1)) ≤ (x + 1) ^ E 65 41 (runs p x)
```

`cor5` is Simons and de Weger's Corollary 5 (Λ < m/X0) in product form: every step gives one
inequality, `2 a(T z) ≤ 3 a(z)` at an odd step and `2 a(T z) ≤ a(z)` at an even one, with
`a(z) = z + 1` for odd z and z for even z, and a factor (N + 1)/N at each step that enters a
run. `lemma7` is their Lemma 7 for the least member x and any ρ with log 3 ≤ ρ log 2:
K log 2 ≤ log(x + 1)(1 + ρ + ⋯ + ρ^(m−1)). A run of k odd steps from x_j has 2^k ∣ x_j + 1,
so its top (3/2)^k (x_j + 1) − 1 is at most (x_j + 1)^ρ − 1, and the next run starts below the
top. `lemma7_65_41` is the same in ℕ for ρ = 65/41 (3⁴¹ < 2⁶⁵), with
E 65 41 m = Σ_{j<m} 65^j 41^(m−1−j). Neither proof lists the run starts: `cor5` multiplies
around the cycle, and `run_segment` peels off one run at a time.
`#print axioms` reports only `propext`, `Classical.choice` and `Quot.sound` for both.
