# Plan: no m-cycles with m ≤ 82, in Lean

Status: all stages (A–F) are done. `Cycles.mcycle_bound` (`Cycles/Measure.lean`) proves the goal below
with Barina's verification as its only hypothesis and only the standard axioms;
`Cycles.no_small_mcycles` is the same with the measure as a hypothesis. Stage by stage: `Cycles/Runs.lean` S1–S3; `Cycles/KBound.lean` S4 as a hypothesis,
S5; `Cycles/Logs.lean`, `Cycles/MStrip.lean`, `Cycles/MCert82.lean` S6–S8. The numbers below come from
`python3 -m cycles.lean_mcycle_sizes --mmax 83` (repository root) and from reading the source of
mmusson/collatz at commit f4f7e3d (not built here).

## Goal

A nontrivial cycle of the shortcut map `T` has at least 83 *runs* (maximal blocks of consecutive
odd steps; Simons and de Weger's m, the number of local minima), assuming Barina's verification:

    hreach : ∀ n, 1 ≤ n → n ≤ 2^71 - 1 → ∃ i, T^[i] n = 1        -- as in cycle_bound
    hcyc   : T^[p] x = x,  0 < x,  0 < p,  hnt : ∀ a, T^[a] x ≠ 1
    ⊢ 83 ≤ runs p x

with `runs p x` the number of `i < p` such that `T^[i] x` is even and `T^[i+1] x` is odd: the
steps that enter a run (`Cycles.runs`). The final theorem should have Barina's verification as its only hypothesis and only
Lean's standard axioms. The closest result in Lean now is mmusson/collatz's `MRuns.lean`: from a
verified range of 2²⁴, at least 18 runs or at least 225,644,606 odd steps.

## Why this route

`run_mcycles --measure` (RESULTS.md §2) showed that Rhin's bound can be replaced by bounds that are
already proved in Lean. Three further simplifications hold for m ≤ 82 at X₀ = 2⁷¹ − 1:

- **No Lemma 16.** The first bound K₁′(m), from Lemma 7 and the Lean measure, can be used
  directly; the continued-fraction reduction to K₂ is not needed. K₁′(82) ≈ 1.8·10²⁰, against
  SdW's K₂(82) ≈ 3.1·10¹⁸, and it adds only a few candidates.
- **No Hercher.** Simons and de Weger's Corollary 5 and Lemma 7 suffice up to 82. Going on to
  91 would need Hercher's Corollary 17 (83 ≤ m ≤ 86) and Theorem 21 (87 ≤ m ≤ 91).
- **No real exponents in Lemma 7.** δ = log₂ 3 can be replaced by the rational ρ = 65/41 > δ
  (3⁴¹ < 2⁶⁵). Against a ρ within 10⁻¹⁵ of δ, that costs a factor of about 4 in the closest
  kill, which has about 10¹⁰ to spare.

With these ingredients the boundary is exactly m ≤ 82: m = 83 has a candidate that survives by
5.4 bits.

## Statements

Notation: a cycle of period p (N in Simons–de Weger) with K odd members, m runs. Rotate it so
that it starts at its least member x₀. That member is odd and starts a run: its predecessor
cannot be odd, and it cannot be even. The run starts in order are x₀, x₁, …, x_{m−1}. Run j
has k_j odd steps and top y_j = T^{k_j}(x_j). Every member is > X₀ (`Unreachable.floor`).

**S1. Runs.**
- x_j + 1 = a_j·2^{k_j} and y_j + 1 = a_j·3^{k_j} (`odd_run`, `two_pow_dvd_of_odd_run`).
- x_{j+1} ≤ y_j (only even steps in between: `even_run`, `next_odd`).
- Σ k_j = K (`oddCount_add`).

Needs a definition of `runs` and a way to list the run starts of a cycle. This is the main new
bookkeeping.

**S2. Corollary 5, product form.** x₀^m · 2^p ≤ (x₀ + 1)^m · 3^K.

Per run, 2^{k}·y < 3^{k}·(x + 1), and the product over runs telescopes. This is exactly
lean-pool's `mcycle_size` (`LeanPool/Collatz/MCycle.lean`: `N^m 2^K ≤ (N+1)^m 3^k` for
`m = oddBlocks`), so reprove it in our setting or port it.
- With x₀ > X₀ it gives the strip 0 < Λ = p ln 2 − K ln 3 ≤ m ln(1 + 1/X₀) < m/X₀.
- With a lower bound Λ ≥ Λ_lo it gives x₀ ≤ m/Λ_lo.

**S3. Lemma 7′, integer form.** With (P, Q) = (65, 41):
- (x_{j+1} + 1)^41 ≤ (y_j + 1)^41 ≤ (x_j + 1)^65, using 2^{41k}(y+1)^41 = 3^{41k}(x+1)^41 < 2^{65k}(x+1)^41 and 2^k ≤ x + 1;
- hence 2^{K·41^{m−1}} ≤ (x₀ + 1)^{E_m}, with E_m = Σ_{j<m} 65^j·41^{m−1−j}.

That is, x₀ + 1 ≥ 2^{K/D′} with D′ = E_m/41^{m−1} = 1 + ρ + … + ρ^{m−1}. E_82 has about 150
digits, which is no problem for the kernel. This is Simons and de Weger's Lemma 7, with ρ in
place of δ and without their constant c_m.

**S4. Measure** (mmusson/collatz `gap_all59`, word for word):
∀ k L, 0 < k → 3^k < 2^L → 2^L ≤ 2^172·k^58·(2^L − 3^k).

Taken first as a hypothesis `MeasureHyp`, and discharged in stage E.

**S5. K bound.** S2 and S4 give x₀ < 2^173·m·K^58 when 2m ≤ x₀ (`least_lt`), using
(x + 1)^m (x − m) ≤ x^{m+1}. With m ≤ 2^a and K < 2^b, x₀ + 1 < 2^{173 + a + 58b}, and S3 then
gives K·41^{m−1} < (173 + a + 58b)·E_m. So K < K₁ once a certificate holds at K₁, checked by
the kernel with 58 bits to spare (`oddCount_lt`):

    K₁ < 2^b  and  (65^m − 41^m)(231 + a + 58b) ≤ 24·K₁·41^{m−1}      (24·E_m = 65^m − 41^m)

It covers every K ≥ K₁ by doubling (`doubling`): if it holds at K with b, it holds at 2K and
2K + 1 with b + 1. K₁′(m) below is the least K₁ that passes; K₁′(82) =
183,897,420,366,515,572,281 (a = 7, b = 68).

**S6. Logarithms to 45 places.** Extend `Logs.lean` (now 30 places from 33 + 52 series terms) to
about 48 + 76 terms. Built: `log_two_three_45`, 49 + 78 terms, about 6 s. The checks need ln 2 and ln 3 within 3.6·10⁻⁴²: Λ of the smallest candidate
(3.4·10⁻²¹ at K ≈ 7.8·10¹⁹) to within half. The strip needs δ to well within
η/K₁′(82) ≈ 2.8·10⁻⁴⁰.

**S7. Candidate lists, one per m.** Every lattice point (K, p) with 1 ≤ K < K₁′(m) and
0 < p ln 2 − K ln 3 < m/X₀ is in an explicit list C_m. Proof:
- write (K, p) = a·(q_n, p_n) + b·(q_{n+1}, p_{n+1}) in the basis of two consecutive convergents
  of δ (determinant ±1, as `cf.strip_points` does);
- bound |a| ≤ A_m from |θ_{n+1}| and the strip width;
- for each a, b lies in an interval of a few integers; check every (a, b) by `decide`.

**S8. Kills.** For each candidate:
- Λ ≥ Λ_lo from S6, so x₀ + 1 ≤ 2^s with s = ⌈log₂(m/Λ_lo + 1)⌉ (S2);
- S3 then needs K ≤ s·D′, which is false;
- the tightest case is m = 82 at K = q₃₇ = 4,640,282,259,296,926,456, with s = 72 against
  K/D′ ≈ 105.5, i.e. 33.5 bits to spare.

**Main theorem.** For each m ≤ 82, a cycle with m runs gives K < K₁′(m) (S5), then a candidate in
C_m (S2, S7), which is killed (S8). So m ≥ 83.

**As built (stage C): one list, not 82.** The strip only widens with m (η ∝ m, and K₁′ grows),
and a kill at n covers every m ≤ n: x₀ ≤ m/Λ ≤ n/Λ, and D′ grows with m (`A_mono`). So one
strip, for m ≤ 82 and K < K₁′(82), replaces the per-m lists:
- `strip_ineqs` (`Cycles/MStrip.lean`): Corollary 5 with N = 2⁷¹ and the 45-place logs put
  (K, p) in K·ℓ₃⁻ < p·ℓ₂⁺ and p·ℓ₂⁻·2⁷¹ ≤ K·ℓ₃⁺·2⁷¹ + m·10⁴⁵ (ℓ = the log bounds × 10⁴⁵);
- `MCert82.strip` (generated by `python3 -m cycles.lean_mcert --n 82`): in the basis of
  convergents 38 and 39, a ∈ [−1, 2], and the 10 cases (a, b) give the 10 points of the list C;
- `kill` (generic) with certificates s = 72–75, checked for all of C by one `decide +kernel`
  (`MCert82.C_kills`), and `MCert82.no_point` joins them;
- the generated file is about 100 lines and checks in about 6 s. At n = 83 the generator finds
  16 points, one of which survives.

## Certificate sizes (X₀ = 2⁷¹ − 1, ρ = 65/41)

| m | K₁′(m) | basis n | A_m | candidates | tightest slack |
|---|---|---|---|---|---|
| 1–74 | 811 … 4.2·10¹⁸ | 23–36 | 1 | 0 | — |
| 75 | 6.8·10¹⁸ | 36 | 1 | 1 | 2584 bits |
| 76 | 1.1·10¹⁹ | 36 | 1 | 1 | 1603 |
| 77 | 1.7·10¹⁹ | 36 | 1 | 1 | 985 |
| 78 | 2.8·10¹⁹ | 36 | 2 | 2 | 595 |
| 79 | 4.5·10¹⁹ | 36 | 2 | 2 | 349 |
| 80 | 7.1·10¹⁹ | 38 | 3 | 3 | 193 |
| 81 | 1.1·10²⁰ | 38 | 4 | 6 | 95 |
| 82 | 1.8·10²⁰ | 39 | 5 | 10 | 33.5 |
| 83 | 2.9·10²⁰ | 40 | 6 | 16 | **−5.4: one survivor** |

For m ≤ 82 that is 26 candidates in all and 268 coefficient values a to check. All the
certificates together are small, far from the size of the c = 0.66 split check. K₁′ is the
exact value from the certificate of S5, about 2.4% above the real-number bound
D′(log₂ m + 172 + 58 log₂ K), which gave 24 candidates.

## Getting mmusson's measure

mmusson/collatz is Apache-2.0, on Lean v4.34.0-rc2 with Mathlib v4.34.0-rc2. We are on
v4.38.0-rc2, and Lake needs a single Mathlib, so it cannot simply be a dependency. The plan is to
**vendor and port**: copy the needed files into a separate library here, keep their license
headers, add a NOTICE crediting mmusson/collatz, and fix whatever Mathlib has changed since. Two
parts are needed:

| part | gives | files | lines |
|---|---|---|---|
| Padé measure | `irrMeasHyp_59`, `linFormHyp_58`: 2^L ≤ 4k^58(2^L − 3^k) for k ≥ 2^167 | PadeArith, PadeBounds, PadeArithQ, PadeSign, LcmBound, LcmCheb, PadeAssembly, PadeBox, PadeSup, PadeLower, SignSplit, SignSplitR, TypeIITransfer, FareyBigCond, IrrMeasure, PadeCheb, and the `LinFormHyp` definition | ≈ 3,300 |
| continued fraction to 3.15·10⁵⁰ | `gapBelow_K1big`: 2^L ≤ 2^170(2^L − 3^k) for k < K1big | Farey (part), FareyStretch (part), FareyBigCore, FareyBigChain (generated, about 100 `decide +kernel` steps), FareyBig | ≈ 1,900 |
| join | `gap_all59` | CycleLenPoly59 (part) | ≈ 50 |

Their files also import cycle results (`RunsWindow`, `RunsBridge`, `FewRunsUncond`,
`Collatz.StateOfArt`, …), which pull the import closure up to 55 modules and about 12,500 lines.
None of that is needed for the measure, so cut those imports when copying.

If porting `FareyBigChain` turns out hard, there is a fallback for k < 2^167: our own Farey step
there, as in `Bound.lean`, with logarithms to about 105 places.

## Stages

1. **A. Runs (new mathematics):** the `runs` definition, S1, S2 and S3, in `Cycles/Runs.lean`.
   **Done**, in about 400 lines:
   - `cor5` (S2) for any lower bound N on the members, not only x₀. It needs no list of run
     starts: one inequality per step (`cor5_step`), multiplied around the cycle.
   - `lemma7` (S3, in real logarithms, for any ρ with log 3 ≤ ρ log 2); `lemma7_nat` in ℕ for
     ρ = P/Q; `lemma7_65_41`. S1 is used inside `run_log` and `run_segment`, which peel off one
     run at a time by strong induction, so the run starts are never listed either.
   - `runs_rotate`, `exists_least`, `least_odd`, `one_le_runs`.
2. **B. K bound:** `MeasureHyp` and S5. **Done**, in `Cycles/KBound.lean` (about 200 lines):
   `MeasureHyp` (word for word `gap_all59`), `least_lt`, `doubling`, `oddCount_lt`, and an
   `m = 82` instance checked by `decide`. `cycles/lean_mcycle_sizes.py` now computes K₁′ from the
   same certificate.
3. **C. Certificates:**
   - S6 (logs to 45 places) and the generic strip lemma for S7;
   - a generator (Python, from `cycles/`, like `split/gen.py`) for the per-m lists C_m and the
     S8 kills.

   **Done**, with one list for all m ≤ 82 in place of per-m lists ("As built", above):
   `log_two_three_45`, `Cycles/MStrip.lean` (`lam_le`, `strip_ineqs`, `A_mono`, `kill`),
   `cycles/lean_mcert.py` and the generated `Cycles/MCert82.lean`.
   What stage D still needs: the least member, the floor 2⁷¹ from Barina, K < K₁′(82) for every
   m ≤ 82 (from `oddCount_lt` at 82 and `A_mono`), and `strip_ineqs`, fed to `no_point`.
4. **D. Assemble:** `Cycles.no_small_mcycles`, with `MeasureHyp` as a hypothesis; axiom check.
   **Done**, in `Cycles/MCycles.lean` (about 90 lines): rotate to the least member, the floor 2⁷¹,
   K < K₁′(82) for every m ≤ 82 (`cert_of_le`, from `A_mono`), the strip widened to m = 82, and
   `MCert82.no_point`. `#print axioms` reports only `propext`, `Classical.choice` and
   `Quot.sound`; the whole `Cycles` library builds in about 15 s on top of the earlier modules.
5. **E. Port the measure** (separate files; can run alongside A–D):
   - prove `MeasureHyp`;
   - restate the theorem with Barina's verification as its only hypothesis.

   **Done.** `terras/Musson/` holds 21 files, about 4,500 lines, copied from mmusson/collatz at
   `f4f7e3d` by `Musson/vendor.py`, with a modification notice in each file and the license in
   `Musson/LICENSE` (upstream has no NOTICE file). Cutting the cycle material needed only import
   changes and four trimmed files (`Farey`, `FareyBig`, `IrrMeasure`, `LinForm`) plus two
   dropped sections (`TypeIITransfer`, `SignSplit`). Porting to Mathlib v4.38 needed two edits:
   `gcongr` now closes a side goal, and one `ContinuousOn.div` needed its functions named to
   avoid a `whnf` timeout. Deprecation warnings remain (`Finsupp.add_apply`,
   `irreducible_def`). `Cycles/Measure.lean` proves `measureHyp` and `mcycle_bound`.
6. **F. Docs:** `terras/README.md`, RESULTS.md, the site's Lean pages and the "papers in Lean"
   table.

   **Done.** README.md, RESULTS.md §2 and §4, and the site: a section on the Lean page (with the
   diagram and file table), and the m-cycles, certainty, references and overview pages.

## Risks

- ~~**The `runs` bookkeeping.**~~ Resolved in stage A: neither proof needs the run starts
  listed.
- ~~**Porting effort for the Padé files.**~~ Two edits (stage E). Integrals, `Polynomial` and `intervalIntegral` APIs may
  have moved between Mathlib v4.34 and v4.38. This is unmeasured until stage E starts.
- ~~**Kernel time**~~ `FareyBigChain` checks in about 3 s, the 45-place logs in about 6 s, and the
  slowest vendored file (`PadeSup`) in about 13 s.
- **The boundary.** m = 83 needs Hercher's Corollary 17, and is a natural next step after 82.
