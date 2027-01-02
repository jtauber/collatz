# `Five122`: Standalone Lean 4 Kernel Proof of `Cap 5 122 145` and `99 / 142` Cycle Runs

**Status:** Independently audited by Claude (**pass 14, 31 Dec 2026**: `56/56` hashes, `44/44` byte-identical oleans, escape scan, statements, axiom sweep, negative controls, sharpness, and `leanchecker` replay of `cap5_122` accepted — see `../CLAUDE_CHECKS.md`). **Frozen** (`99 / 142` live on site; Paper 1 stays frozen at `98 / 141`). Do not edit files in `Five122/` without logging in `../LOG.md`.

---

## Exported Theorems & Axioms

1. **`Five122.cap5_122 : RunBridge.Cap 5 122 145`** ([Complete.lean](Complete.lean))
   - Axioms: `[propext, Classical.choice, Quot.sound]`
2. **`Five122.runs_ge_99_at_38`** ([Cycle99.lean](Cycle99.lean)):
   `∀ {x p : ℕ}, 0 < x → 0 < p → T^[p] x = x → (∀ i, T^[i] x ≠ 1) → 99 ≤ runs p x`
   - Axioms: `[propext, Classical.choice, Quot.sound]`
3. **`Five122.runs_ge_142_at_71`** ([Cycle99.lean](Cycle99.lean)):
   `∀ {x p : ℕ}, 0 < x → 0 < p → T^[p] x = x → (∀ m, 1 ≤ m → m ≤ 2^71 - 1 → ∃ i, T^[i] m = 1) → (∀ i, T^[i] x ≠ 1) → 142 ≤ runs p x`
   - Axioms: `[propext, Classical.choice, Quot.sound]`

Zero `sorry`, zero `native_decide`, zero `extern`, zero custom axioms.

---

## Metaprogram & Certificate Inventory

- **Only metaprogram:** [Loader.lean](Loader.lean) defines a 15-line elaborator `binNat% "path"` that reads a little-endian raw byte file from `Five122/bin/*.bin`, folds 64-bit words via balanced divide-and-conquer (`packWords64`), and returns an ordinary kernel literal `Expr.lit (.natVal n)` (`mkRawNatLit`). It is completely untrusted: it emits only `Nat` literals in [Data.lean](Data.lean), and every claim about `invNat`, `bloomL`, and `tableR` is subsequently checked by Lean's kernel via `by decide +kernel`.
- **Untrusted generator (optional to re-run):** [gen_cert.c](gen_cert.c) (`cc -O3 -std=c11 -Wall -Wextra -Werror`) generates the 10 raw binary files in `Five122/bin/` (`7.3 MB` total) and the 38 slice/data Lean sources.
- **Proof path:** `runs_ge_99_at_38` / `runs_ge_142_at_71` → `shiftEntry34` → `early21` → `cap5_122` → `five122_sound` (`Bridge.lean`) combining `inv_ok`, `cap2_125_ok` ($s_3 \ge 8$ resonance elimination), `bound_case01_ok`, `bound_case2_ok`, `r_caseAB_ok` (`Boundary.lean`), `stage1_all` (`Stage1_00..11`), `stage2_all` (`Stage2_00..15`), and `stage3_all` (`Stage3_00..07`).

---

## Module Order & Build Command

Run from `collaboration/` with the repository's prebuilt `terras` mathlib and `.work-lean/` dependencies (`RiseSource.Lookup`, `RiseSource.Arithmetic`, `RiseSource.Replay`, `RiseSource.Normalize`, `RunBridge`, `FullBounds`):

```sh
# Normal build (respecting MACHINE.md: nice -n 10, <= 8 jobs):
nice -n 10 python3 -B Five122/build.py --jobs 8 --force
```

### Dependency Waves & Observed Build Times (Lean `4.38.0-rc2`, Mac Studio M-series)

*(Note: peak RSS per module was not captured with `/usr/bin/time -l` during the initial build; Wave 3 slices import `RiseSource.Lookup`/`Std` only — zero `Mathlib` — and should be measured directly during clean audit replay.)*

| Wave | Modules | Imports Mathlib? | Observed time (initial build) |
|---|---|---|---:|
| 1 | `Five122.Kernel`, `Five122.Loader` | No (`RiseSource.Lookup` / `Lean`) | `1.1s`, `3.9s` |
| 2 | `Five122.Data` | No | `3.4s` |
| 3a | `Five122.Boundary` | No | `25.0s` |
| 3b | `Five122.Stage1_00` .. `Five122.Stage1_11` (12 parallel) | No | `23.9s`–`136.6s` each |
| 3c | `Five122.Stage2_00` .. `Five122.Stage2_15` (16 parallel) | No | `201.7s`–`435.8s` each |
| 3d | `Five122.Stage3_00` .. `Five122.Stage3_07` (8 parallel) | No | `80.9s`–`99.2s` each |
| 4 | `Five122.Slices` | No | `0.9s` |
| 5 | `Five122.Bridge` | Yes (`RunBridge`, `RiseSource.{Arithmetic,Replay,Normalize}`) | `6.5s` |
| 6 | `Five122.Complete` (`cap5_122`) | Yes | `3.8s` |
| 7 | `Five122.Cycle99` (`runs_ge_99_at_38`, `runs_ge_142_at_71`) | Yes (`FullBounds`) | `273.7s` |

*(Wave 3 total wall-clock across 12 workers was `751.6s` = `12m32s`, with individual slice timings inflated by contention during the initial run.)*

---

## Integrity Manifest

Complete SHA-256 checksums for all 56 files (`44` `.lean` sources, `gen_cert.c`, `build.py`, and `10` binary files in `Five122/bin/` totaling `7.3 MB`) are stored in [SHA256SUMS](SHA256SUMS). Verify from `collaboration/` with:

```sh
shasum -a 256 -c Five122/SHA256SUMS
```
