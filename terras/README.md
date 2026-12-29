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
printf 'import Terras\nimport Cycles\n#print axioms Terras.terras\n#print axioms Cycles.window_three_quarters\n#print axioms Cycles.cycle_bound\n#print axioms Cycles.mcycle_bound\n#print axioms Cycles.mcycle_bound_91\n#print axioms Cycles.mcycle_bound_91_hercher\n#print axioms Cycles.cycle_bound_eliahou\n#print axioms Cycles.eliahou_lengths\n#print axioms Cycles.cycle_bound_hercher\n#print axioms Cycles.mcycle_bound_sdw\n#print axioms Cycles.cycle_bound_at_77\n#print axioms Cycles.mcycle_bound_101_at_77\n#print axioms Cycles.cycle_bound_uncond\n#print axioms Cycles.mcycle_bound_uncond\n' | lake env lean --stdin
# the longer checks, not in the default build (see below)
lake build Cycles.Uncond31 Cycles.Uncond33 Cycles.Uncond36 Cycles.Uncond38
printf 'import Cycles.Uncond31\nimport Cycles.Uncond33\nimport Cycles.Uncond36\nimport Cycles.Uncond38\n#print axioms Cycles.cycle_bound_uncond_31\n#print axioms Cycles.mcycle_bound_uncond_31\n#print axioms Cycles.cycle_bound_uncond_33\n#print axioms Cycles.cycle_bound_uncond_36\n#print axioms Cycles.mcycle_bound_uncond_36\n#print axioms Cycles.cycle_bound_uncond_38\n#print axioms Cycles.mcycle_bound_uncond_38\n' | lake env lean --stdin
```

`lake build` includes the kernel's own check of every n < 2²⁸ (`Cycles/Sieve28/`, about 290 CPU
seconds in 16 files that build in parallel, so half a minute to a few minutes depending on the
cores). The longer checks are not in the default build: `lake build Cycles.Uncond31` (36 files,
about 28 CPU minutes, two minutes on 18 cores), `Cycles.Uncond33` (72 files, 97 CPU minutes,
six minutes), `Cycles.Uncond36` (144 files, 11.6 CPU hours, 41 minutes) and
`Cycles.Uncond38` (576 files, 37.5 CPU hours, 2.2 h). Each file being built at once needs up to
about 6 GB of memory.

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
| `Cycles/Logs.lean` | log 2 and log 3 to 30 decimals (and to 45 and 55, `log_two_three_45`, `log_two_three_55`), from `log 2 = -log(8/9) - 2 log(3/4)`, `log 3 = -2 log(8/9) - 3 log(3/4)` and Mathlib's bound on the Taylor series of `log(1 - x)` |
| `Cycles/Bound.lean` | `farey`, `bound_of_window` and `cycle_bound`; `cycle_bound_at_77`, if every n < 2⁷⁷ reaches 1 |
| `Cycles/Runs.lean` | `runs`, the number of runs of a cycle; Simons and de Weger's Corollary 5 (`cor5`) and Lemma 7 (`lemma7`, `lemma7_65_41`) |
| `Cycles/KBound.lean` | `MeasureHyp` (mmusson/collatz's `gap_all59`, as a hypothesis); `least_lt` and `oddCount_lt`: the bound on K for a cycle with m runs |
| `Cycles/MStrip.lean` | `strip_ineqs`: the strip that (K, p) lies in, as two integer inequalities (`strip_ineqs_gen`: for any floor and log brackets); `kill`: a point of the strip ruled out for every cycle with at most n runs |
| `Cycles/MCert82.lean` | generated by `python3 -m cycles.lean_mcert --n 82`: the 10 points of the strip for m ≤ 82, and `no_point` |
| `Cycles/MCycles.lean` | `no_small_mcycles`: with Barina's verification and the measure, every nontrivial cycle has at least 83 runs |
| `Cycles/Measure.lean` | `measureHyp`, from `Musson/`; `mcycle_bound`: with Barina's verification alone, every nontrivial cycle has at least 83 runs |
| `Cycles/Block.lean` | pure lemmas on real sequences: the window with the largest sum (`max_window`) and the two floors (`two_floors`, `window_two_floors`) |
| `Cycles/Thm21.lean` | Hercher's Theorem 21 in our form (`thm21`), its integer form (`hkill`), and the kill as a computation (`hok`, `hsearch`, `hsearch_sound`), for any floor N > 0 and log brackets |
| `Cycles/HCert91.lean` | generated by `python3 -m cycles.lean_hcert --n 91`: the 707 points of the strip for m ≤ 91, in 13 rows checked by `decide +kernel`, and `no_point` |
| `Cycles/HCert101At77.lean` | generated by `python3 -m cycles.lean_hcert --n 101 --e 77 --digits 55`: the 1,329 points of the strip for m ≤ 101 at 2⁷⁷, in 31 rows |
| `Cycles/HCert91Floor.lean` | generated by `python3 -m cycles.lean_hcert --n 91 --floor 801280445701758648320`: the 2,071 points of the strip for m ≤ 91 with every member at least 695·2⁶⁰, in 35 rows |
| `Cycles/Hercher.lean` | `no_mcycles_of`: the frame, for any verification bound N and certificate; `mcycle_bound_91`: with Barina's verification alone, every nontrivial cycle has at least 92 runs; `mcycle_bound_91_hercher`: the same from Hercher's own hypothesis, every n < 695·2⁶⁰; `mcycle_bound_101_at_77`: if every n < 2⁷⁷ reaches 1, at least 102 |
| `Cycles/HCert77Floor.lean` | generated by `python3 -m cycles.lean_hcert --n 77 --floor 5764607523034234880`: the 334 points of the strip for m ≤ 77 with every member at least 5·2⁶⁰, in 11 rows |
| `Cycles/Classic.lean` | the classic bounds from their authors' own hypotheses: `cycle_bound_eliahou` (every n < 2⁴⁰: K ≥ 10,781,274, length ≥ 17,087,915) and `eliahou_lengths` (the length is 301994a + 17087915b + 85137581c with b ≥ 1 and ac = 0), `cycle_bound_hercher` (every n < 695·2⁶⁰: K ≥ 72,057,431,991), `mcycle_bound_sdw` (every n < 5·2⁶⁰: at least 78 runs) |
| `Cycles/Reach.lean` | the residue tree (`treeK`), its subtrees (`subK`, `allSubK`), the jump table (`tab8`, `entK_spec`, `jump`) and their soundness: if the kernel's check passes, every n below the bound reaches 1 (`reaches_of_treeK`, `treeK_of_subK`) |
| `Cycles/Sieve28/Part00.lean` … `Part15.lean` | generated by `python3 -m cycles.lean_sieve --e 28`: 16 ranges of the 256 subtrees at depth 8, each checked by `decide +kernel` in about 20 seconds |
| `Cycles/Reach28.lean` | generated: the ranges joined, and `reach_28`, every n < 2²⁸ reaches 1 |
| `Cycles/Pairs.lean` | pairs of runs: Corollary 5 exactly, one run at a time (`lam_le_sum_g`: Λ ≤ Σ (1 − (2/3)^k)/s), two consecutive runs cost at most 3/(2N) (`pair_le`, from F2), R of them (3⌊R/2⌋ + 2 (R mod 2))/(2N) (`arc_le`); `thm21_pairs`, `hkillP`, `hokP`, `hsearchP` and `no_mcycles_of_pairs`, Theorem 21 with that charge outside the window |
| `Cycles/Quads.lean` | four runs at a time: each run starts at 2N or above or within 2(2/3)^k of the next start (`run_alt`), so four consecutive runs cost at most 11/(4N) (`quad_real`, `quad_le`), R of them (11⌊R/4⌋ + 2 pairCharge (R mod 4))/(4N) (`arc4_le`); `thm21_quads`, `hkillQ`, `hokQ`, `hsearchQ`, with that charge outside the window |
| `Cycles/PCert30At28.lean` | generated by `python3 -m cycles.lean_hcert --n 30 --e 28 --pairs`: the 583 points of the strip for m ≤ 30 at 2²⁸, in 26 rows, checked with pairs |
| `Cycles/Uncond.lean` | with no hypothesis: `cycle_bound_uncond` (K ≥ 47,468, length ≥ 75,235) and `mcycle_bound_uncond` (at least 31 runs) |
| `Cycles/Sieve31/`, `Reach31.lean`, `HCert34At31.lean`, `Uncond31.lean` | not in the default build: the check to 2³¹ (`python3 -m cycles.lean_sieve --e 31 --s 13 --files 36 --chunk 40`), the 565 points for m ≤ 34, and `cycle_bound_uncond_31` (K ≥ 79,335, length ≥ 125,743) and `mcycle_bound_uncond_31` (at least 35 runs) |
| `Cycles/Sieve33/`, `Reach33.lean`, `Uncond33.lean` | not in the default build: the check to 2³³ (`--e 33 --s 15 --files 72 --chunk 10`) and `cycle_bound_uncond_33` (K ≥ 190,537, length ≥ 301,994) |
| `Cycles/Sieve36/`, `Reach36.lean`, `HCert40At36.lean`, `Uncond36.lean` | not in the default build: the check to 2³⁶ (`--e 36 --s 17 --files 144 --est 25 --chunk 100`), the 365 points for m ≤ 40, `cycle_bound_uncond_36` (K ≥ 190,537, length ≥ 301,994) and `mcycle_bound_uncond_36` (at least 41 runs) |
| `Cycles/Sieve38/`, `Reach38.lean`, `QCert43At38.lean`, `Uncond38.lean` | not in the default build: the check to 2³⁸ (`--e 38 --s 19 --files 576 --est 27 --chunk 100`), the 408 points for m ≤ 43 (`--n 43 --e 38 --quads`), `cycle_bound_uncond_38` (the same K) and `mcycle_bound_uncond_38` (at least 44 runs) |
| `Cycles/Climbs.lean` | the run starts of a cycle as a periodic sequence (`start`, `start_period`, `sum_klen`); Lemmas 8 and 20 and the floor for every run; Corollary 5 one run at a time (`lam_le_sum_inv`) |
| `Musson/` | mmusson/collatz's proof of the measure `gap_all59`, vendored and ported (Apache-2.0; see `Musson/README.md`) |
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

**At 2⁷⁷.** The Farey step is now a lemma of its own (`bound_of_window`), and
`cycle_bound_at_77` uses it with the window at `c = 3/4` and `X0 = 2⁷⁷ − 1`
(`check_three_quarters_77`, again a few nodes in the kernel): if every n ≤ 2⁷⁷ − 1 reaches 1,
every nontrivial cycle has K ≥ 890,638,885,193 and p ≥ 1,411,629,234,715, between the Farey
neighbours 1193652440098/753110839881 and 217976794617/137528045312. That is the next step of
the staircase, which at 2⁷¹ would need `c ≈ 0.046`; at c = 3/4 it needs a verification up to
2^75.02, and with c = 1 up to 2^75.43. Nobody has verified that far yet.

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

`Cycles/KBound.lean` is stage B: the bound on K. `MeasureHyp` is mmusson/collatz's `gap_all59`
word for word, 2^L ≤ 2^172 k^58 (2^L − 3^k) whenever 3^k < 2^L, taken for now as a hypothesis.
With it, the least member satisfies x < 2^173 m K^58 (`least_lt`, from `cor5` with N = x), and
Lemma 7 then bounds K:

```lean
theorem oddCount_lt (hM : MeasureHyp) {x p m a b K1 : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hper : T^[p] x = x) (hmin : ∀ i, x ≤ T^[i] x) (hm : runs p x = m) (h2m : 2 * m ≤ x)
    (ha : m ≤ 2 ^ a) (hb : K1 < 2 ^ b)
    (hcert : (65 ^ m - 41 ^ m) * (231 + a + 58 * b) ≤ 24 * K1 * 41 ^ (m - 1)) :
    oddCount p x < K1
```

The certificate is one inequality between integers of about 150 digits, checked by the kernel;
it holds at every K ≥ K₁ once it holds at K₁ (`doubling`). For m = 82 the least K₁ is
183,897,420,366,515,572,281 ≈ 1.84·10²⁰.

Stage C is the strip and the kills. Write Λ = p log 2 − K log 3. Corollary 5 with N = 2⁷¹ gives
0 < Λ ≤ m/2⁷¹, and with log 2 and log 3 to 45 places (`log_two_three_45`) that becomes two
inequalities between integers (`strip_ineqs`). For m ≤ 82 and K < K₁ the strip holds 10 lattice
points; the generated `Cycles/MCert82.lean` lists them (`strip`, in the basis of two consecutive
convergents of log₂ 3, by `linarith` and `interval_cases`). Each is ruled out by `kill`: a number
s with Λ > 82/2^s, so Corollary 5 with N = x puts the least member below 2^s, and then Lemma 7
fails (s = 72–75, one `decide +kernel` for all ten). One list serves every m ≤ 82, since the
strip widens with m and a kill at 82 covers each smaller m.

Stage D joins them:

```lean
theorem no_small_mcycles (hM : MeasureHyp) {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hcyc : T^[p] x = x)
    (hreach : ∀ n, 1 ≤ n → n ≤ 2 ^ 71 - 1 → ∃ i, T^[i] n = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    83 ≤ runs p x
```

That is Simons and de Weger's m ≥ 83 at Barina's 2⁷¹, with `MeasureHyp`
(mmusson/collatz's `gap_all59`) still a hypothesis. `#print axioms Cycles.no_small_mcycles`
reports only `propext`, `Classical.choice` and `Quot.sound`.

Stage E removes the hypothesis. `Musson/` is mmusson/collatz's proof of `gap_all59` (Apache
License 2.0), copied from commit `f4f7e3d` with its results about cycles cut away, and ported
from Mathlib v4.34 to v4.38 with two small edits ([Musson/README.md](Musson/README.md)). About
4,500 lines in 21 files: the continued fraction of log₂ 3 followed for 102 steps with certified
brackets (for k < 3.15·10⁵⁰), and Padé approximants with a Chebyshev-type bound on
lcm(1, …, N) (for k ≥ 2¹⁶⁷). Then `Cycles/Measure.lean` proves `MeasureHyp` and

```lean
theorem mcycle_bound {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ n, 1 ≤ n → n ≤ 2 ^ 71 - 1 → ∃ i, T^[i] n = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    83 ≤ runs p x
```

with Barina's verification as its only hypothesis. `#print axioms Cycles.mcycle_bound` reports
only `propext`, `Classical.choice` and `Quot.sound`.

### Hercher: no m-cycles with m ≤ 91

`Cycles/Climbs.lean` is stage A of [HERCHER91_PLAN.md](HERCHER91_PLAN.md), a plan to prove
Hercher's bound, at least 92 runs, by a simpler route than his. From a run start `y` of a
cycle of length `p` with `m = runs p y` runs, `start y j` is the j-th run start and `klen y j`
the number of odd steps in its run. The run starts repeat with period m, the k_j add up to K
(`sum_klen`), and every run satisfies Lemma 8 (`klen_log`: k_j log 2 ≤ log(s_j + 1)), Lemma 20
(`start_log`: log(s_(j+1) + 1) ≤ ρ log(s_j + 1) for ρ ≥ log₂ 3) and the floor (`start_floor`).
Corollary 5, applied one run at a time with each run's own start in place of the least member:

```lean
theorem lam_le_sum_inv {y p : ℕ} (hy : y % 2 = 1) (hp : 0 < p) (hper : T^[p] y = y)
    (hpred : T^[p - 1] y % 2 = 0) :
    (p : ℝ) * log 2 - (oddCount p y : ℝ) * log 3 ≤
      ∑ j ∈ Finset.range (runs p y), 1 / (start y j : ℝ)
```

`#print axioms` reports only `propext`, `Classical.choice` and `Quot.sound` for every result
in the file.

`Cycles/Block.lean` is stage B: two lemmas about real sequences, with no Collatz in them.
`max_window` is the corrigendum's window: for x with period m, the m₂ consecutive terms with
the largest sum carry at least m₂/m of the total, and the term just before them is at most
their last, so a chain x_(j+1) ≤ ρ x_j closes up around the window. `two_floors` replaces the
corrigendum's convexity argument: if y₀, …, y_(r−1) is such a closed chain with ρ ≥ 1 and
Σ y_j ≥ v(1 + ρ + ⋯ + ρ^(r−1)), then every y_j ≥ v, and all but at most one are at least
(1 + ρ)v/2. Of two members d apart, a split of the cycle gives
Σ y ≤ y_a G(d) + y_(a+d) G(r − d) with c(G(d) + G(r − d)) ≤ G(r), so they are not both below
cv. Again only the standard axioms.

Stages C–E finish the proof:

```lean
theorem mcycle_bound_91 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ n, 1 ≤ n → n ≤ 2 ^ 71 - 1 → ∃ i, T^[i] n = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    92 ≤ runs p x
```

`Cycles/Thm21.lean` proves Hercher's Theorem 21 in our form. For a cycle with m ≤ n runs,
every member at least N, and a window size m₂ ≤ n:

  Λ ≤ (n − m₂)/N + 1/(2^(a₁) − 1) + (m₂ − 1)/(2^(a₂) − 1),

where a₁ and a₂ are whole numbers below the two floors v = m₂K/(n G(m₂)) and (1 + ρ)v/2. The
window of min(m₂, m) runs with the largest sum gets the two floors; the runs outside it get
the floor N; and one window size serves every m ≤ n. With ρ = 485/306 and N = 2⁷¹, the kill is
an integer inequality, which `hok` checks for one window size and `hsearch` for m₂ = n, n − 1,
…, 1. `hsearch_sound` proves once that a point that passes is not a cycle.
`Cycles/HCert91.lean` (generated by `cycles/lean_hcert.py`) shows that every point of the
strip passes, one row at a time, and `Cycles/Hercher.lean` puts it together as
`Cycles/MCycles.lean` did for m ≤ 82.

This follows Hercher's Theorem 21 and the corrigendum's window (the corrigendum repairs an error
in the proof found by Xinjun Wang), but not his Theorem 14 or his bootstrap: Corollary 5 bounds
the runs outside the window, and the two-floor lemma replaces the corrigendum's convexity
argument. At n = 92 the same check leaves exactly one point, K = q₄₃ =
205,632,218,873,398,596,256. From the verification Hercher himself assumed, every n < 695·2⁶⁰ ≈
2^69.44, the route still works (it needs 2^69.41): `mcycle_bound_91_hercher`, with a strip of
2,071 points in 35 rows (`Cycles/HCert91Floor.lean`). `Cycles/Classic.lean` does the same for
the other classic bounds: Eliahou's K ≥ 10,781,274 and length ≥ 17,087,915 from every n < 2⁴⁰
(`cycle_bound_eliahou`), and his form of the lengths, 301994a + 17087915b + 85137581c with b ≥ 1
and ac = 0 (`eliahou_lengths`), Hercher's K ≥ 72,057,431,991 from every n < 695·2⁶⁰
(`cycle_bound_hercher`), and from Simons and de Weger's every n < 5·2⁶⁰ at least 78 runs
(`mcycle_bound_sdw`), two more than their own tests gave (m ≤ 75). `Cycles/Pairs.lean` sharpens
the charge outside the window: Corollary 5 kept exact, Λ = Σ log(1 + (1 − (2/3)^k)/s) over the
runs, and Hercher's Lemma 9 make two consecutive runs cost at most 3/(2N) in place of 2/N. That
lowers the verification each m needs by 0.31 bits on average, and gains a climb at 2²⁸
(`mcycle_bound_uncond`). `Cycles/Quads.lean` goes on to four consecutive runs, at most 11/(4N)
(`quad_le`, from a′ ≤ 2u·a after one halving and a ≤ 1/(2N) after two or more, with a = 1/s and
u = (2/3)^k): another 0.06 bits on average, and two climbs at 2³⁸ where pairs give one.

**At 2⁷⁷.** The kill takes the floor (any N > 0, not only a power of 2) and the log brackets as
parameters, and `no_mcycles_of` is the rest of the proof for any verification bound, so a new
bound needs only a certificate (`cycles/lean_hcert.py --e …` or `--floor …`, and `--digits …`)
and a three-line theorem.
`Cycles/Hercher.lean` also proves, with the logs to 55 places (45 are too coarse once K
reaches q₄₅ ≈ 3.1·10²²):

```lean
theorem mcycle_bound_101_at_77 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ n, 1 ≤ n → n ≤ 2 ^ 77 - 1 → ∃ i, T^[i] n = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    102 ≤ runs p x
```

The verification up to 2⁷⁷ is a hypothesis that nobody has established yet; Angeltveit (2026)
estimates it is within reach. The strip at m = 101 (K < 1,377,295,911,446,394,663,468,310)
holds 1,329 points in 31 rows (`Cycles/HCert101At77.lean`), checked in about 4 seconds. At
m = 102 the check leaves q₄₅ = 31,150,961,018,190,238,869,556. By the same check, with logs as
precise as needed, m ≤ 92 needs a verification up to 2^74.26, m ≤ 101 up to 2^76.71 and
m ≤ 102 up to 2^81.06: 0.4 to 0.65 bits more than the full search of `RESULTS.md` up to 101,
and the same for 102. With pairs (`Cycles/Pairs.lean`) the same check needs 2^73.84 for m ≤ 92
and 2^76.34 for m ≤ 101: 0.03 bits less than the full search to 0.27 more. Four runs at a time
(`Cycles/Quads.lean`) bring m ≤ 101 to 2^76.26.

### With no hypothesis

Every theorem above assumes a verification that Lean does not check. `Cycles/Reach.lean` lets
the kernel do one itself. By strong induction it is enough that every n ≥ 2 below the bound
drops below itself (`reaches_of_drops`); even n drop in one step and n = 4k + 1 in two. The
classes n ≡ 3 (mod 4) are refined into a binary tree of residue classes. A node is a class
r mod pw with `v` and `P` such that T^[j] (r + pw m) = v + P m for every m (`P` is 3 to the
number of odd steps); if v < r and P ≤ pw, every member drops at step j and the node is done.
Otherwise the class splits into r and r + pw mod 2 pw, each one step further
(`Terras.T_add_two_mul`). When the classes are single numbers, each remaining r runs on from v
until it drops, eight steps a jump: `Terras.iterate_shift` gives
T^[8] v = T^[8] (v % 256) + 3^o (v / 256), and a table of the 256 pairs, one numeral of 2,004
digits that the kernel checks (`entK_spec`), gives each jump in a few operations. `treeK_sound`
proves all this sound, so the kernel only has to evaluate it.

Below 2²⁸ only 3,524,586 of the 2²⁶ classes reach single numbers, and the longest of those needs
367 more steps (the fuel is 200 jumps of eight steps). The functions are written for the kernel:
`Nat.rec`, `Bool.rec` and `Nat.ble`, `Nat.beq`, `Nat.mod`, `Nat.div` in place of `if` and
`Decidable` instances. Below 2²⁰ the tree takes under a second, where running every n ≡ 3 (mod
4) until it drops took 50 seconds (and 173 written the obvious way); the jumps alone save a
factor of 2.4.
`subK` and `treeK_of_subK` split the tree into its 256 subtrees at depth 8, and
`python3 -m cycles.lean_sieve --e 28` spreads them over 16 files of about equal work
(`Cycles/Sieve28/`, joined with `allSubK_add` in `Cycles/Reach28.lean`). `lake build` checks
them in parallel: about 290 CPU seconds, half a minute on 18 cores. That gives
`reach_28 : ∀ n, 1 ≤ n → n ≤ 2 ^ 28 - 1 → ∃ i, T^[i] n = 1`.

With `reach_28` in place of Barina's verification, the same proofs give (`Cycles/Uncond.lean`):

```lean
theorem cycle_bound_uncond {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ a, T^[a] x ≠ 1) : 47468 ≤ oddCount p x ∧ 75235 ≤ p

theorem mcycle_bound_uncond {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ a, T^[a] x ≠ 1) : 31 ≤ runs p x
```

The first is the 3/4 window at 2²⁸ − 1 (`check_three_quarters_28`) and the Farey neighbours
50508/31867 and 24727/15601. The second is the frame `no_mcycles_of_pairs` with a certificate
of 583 points (`Cycles/PCert30At28.lean`), whose check charges the runs outside the window in
pairs (`Cycles/Pairs.lean`), and the measure `measureHyp`. Both rest only on `propext`,
`Classical.choice` and `Quot.sound`. Thirty-one runs is where 2²⁸ stops: at most 31 runs needs a
verification to 2^28.31 (and at most 19 runs 2^24.3, 25 runs 2^26.5, 30 runs 2^27.88). Without
pairs the same check stops at 30 runs.

Longer checks are outside the default build. They split the tree deeper, and each file proves
its range as a dozen or more theorems of a few seconds each (about 9 at 2³⁶), joined with
`allSubK_add` (the generator's `--chunk`). The kernel keeps what it computes until the end of a
declaration, so one theorem per file would need about 8.5 GB at 2³¹; this way each file stays
under 6 GB.

| check | files | depth of the split | kernel time | on 18 cores | gives |
|---|---|---|---|---|---|
| `reach_31` | 36 | 13 | 28 min | 2 min | `cycle_bound_uncond_31`: K ≥ 79,335, length ≥ 125,743 (Farey neighbours 50508/31867 and 75235/47468); `mcycle_bound_uncond_31`: at least 35 runs (565 points, `HCert34At31.lean`) |
| `reach_33` | 72 | 15 | 97 min | 6 min | `cycle_bound_uncond_33`: K ≥ 190,537, length ≥ 301,994 (176251/111202 and 125743/79335) |
| `reach_36` | 144 | 17 | 11.6 h | 41 min | `cycle_bound_uncond_36`: the same K; `mcycle_bound_uncond_36`: at least 41 runs (365 points, `HCert40At36.lean`) |
| `reach_38` | 576 | 19 | 37.5 h | 2.2 h | `cycle_bound_uncond_38`: the same K; `mcycle_bound_uncond_38`: at least 44 runs (408 points with quads, `QCert43At38.lean`) |

The work grows about 1.8 times with each doubling of the range. Below 2³⁸ the tree has
4,170,426,979 nodes and 1,934,757,182 leaves that run on, at most 64 jumps against the fuel
of 200 (`tsum-rs/src/bin/tree.rs` walks the same tree natively and counts them). At most 44
runs would need 2^38.44 with quads, and the K bound next rises at 2^39.43, to 10,781,274.

How this compares with mmusson/collatz, which also works with no hypothesis. Its kernel check
(`papers-lean/verified-range/`, a residue sieve in 80 certificate files) reaches
2²⁰·280 = 293,601,280, a little beyond 2²⁸, and from it the project proves K ≥ 47,468 and
length ≥ 75,235 (`Crandall.lean`): `cycle_bound_uncond` is the same bound, reached
independently. For runs it proves that at most two is trivial (`FewRunsUncond.lean`), and, at
2²⁴, that the least member's lap has at least 18 runs or at least 225,644,606 odd steps
(`MRuns.lean`, whose docstring notes that nothing there bounds the runs of a general cycle).
`mcycle_bound_uncond` is a bound on the runs of every cycle, with no alternative. Its range
would give the same 31 runs as 2²⁸. The longer checks go past it: K ≥ 190,537 from 2³³, 41 runs
at 2³⁶ and 44 at 2³⁸.
