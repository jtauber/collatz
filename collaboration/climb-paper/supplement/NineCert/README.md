# `NineCert` — Lean `4.38.0-rc2` Kernel Proofs of `NineRise.test7`, `NineRise.test53`, and Unconditional `105` & `106` Cycle Runs

**Status: PASS-17 AUDITED & LIVE (`105` & `106` climbs with no hypothesis, 2027-01-02; [CLAUDE_CHECKS.md](../CLAUDE_CHECKS.md#audit-of-105106-with-geminis-ninecert-pass-17-clean-2027-01-02-1227-utc)).** All **92/92** Lean `4.38.0-rc2` kernel modules compiled cleanly under stock default settings (zero env vars, zero warnings, zero `sorry`/`native_decide`/escape hatches, zero swaps), and Claude's independent 4-shard differential replay (`DiffReplay` / `sharded-checker` using Lean's kernel) accepted all `48,811/48,811` fresh theorems (`617,974` joint coverage with pass 16, acyclic, standard axioms `[propext, Classical.choice, Quot.sound]` only). Committed (`1257d1e1`) without `bin/` (`199 MB` total across 8 binary tables, git-ignored like `Five329/bin/`) — run Step 1 below to regenerate `bin/` byte-exact in `~6s` before verifying `SHA256SUMS` or building.

This directory contains self-contained, stock-kernel (`LEAN_NAT_MAX_SIZE` default, zero environment overrides) Lean `4.38.0-rc2` proofs discharging both finite table obligations of [`NineRise.Frontier`](../NineRise/Frontier.lean) (`NineRise.test7` and `NineRise.test53`) via `decide +kernel`, yielding unconditional proofs that every nontrivial positive Collatz cycle has at least **105** runs (`NineCert.runs_ge_105_at_38`) and, together with [`Five329.complete329`](../Five329/Complete.lean), at least **106** runs (`NineCert.runs_ge_106_at_38`).

## Headline Theorems & Axioms

All headline theorems depend **strictly on Lean's three standard axioms** (verified verbatim in `.work-lean/NineCert/{Bridge,Complete,Cycle106}.log`, zero `sorry`, zero `native_decide`, zero extra axioms, zero warnings across all `92` modules):

| Theorem | Module | Axioms (`#print axioms`) |
|---|---|---|
| `NineCert.sevenSorted_eq` | `NineCert.Complete` | `[propext, Classical.choice]` |
| `NineCert.test7_sound` | `NineCert.Bridge` | `[propext, Classical.choice, Quot.sound]` |
| `NineCert.test53_sound` | `NineCert.Bridge` | `[propext, Classical.choice, Quot.sound]` |
| `NineCert.test7_proved` (`NineRise.test7`) | `NineCert.Complete` | `[propext, Classical.choice, Quot.sound]` |
| `NineCert.test53_proved` (`NineRise.test53`) | `NineCert.Complete` | `[propext, Classical.choice, Quot.sound]` |
| `NineCert.runs_ge_105_at_38` | `NineCert.Complete` | `[propext, Classical.choice, Quot.sound]` |
| `NineCert.runs_ge_106_at_38` | `NineCert.Cycle106` | `[propext, Classical.choice, Quot.sound]` |

```lean
theorem runs_ge_105_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 105 ≤ runs p x

theorem runs_ge_106_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 106 ≤ runs p x
```

## Certificate Architecture

Both `NineRise.test7` (`46`-bit split, `7` early rises, `≤ 59` shortcut steps / `3,185` sorted exception starts in `NineRise.sevenStarts`) and `NineRise.test53` (`43`-bit split, `53` early steps, `≤ 59` shortcut steps) are discharged by two-sided 2-adic meet-in-the-middle (`SplitTable` + `R8_32K` bitset tables generated once by `gen_cert.c` into `bin/*.bin`, loaded as plain `Nat` literals at elaboration time by `Loader.lean`, and checked **purely inside the Lean kernel** via `decide +kernel`):

- **Direct small-prefix / boundary checks:** `Direct7_00..03` (`4` slices) and `Direct53_00..07` (`8` slices).
- **`test53` meet-in-the-middle:** `Right53_00..07` (`8` slices, populating/certifying `presR53` + `tr53`) and `Left53_00..15` (`16` slices, scanning left halves against `presR53` / `tr53`).
- **`test7` three-stage meet-in-the-middle:** `Stage1_7_00..07` (`8` slices, `presL7`), `Stage2_7_00..31` (`32` slices, `presR7` + `tr7` filtered by `presL7`), and `Stage3_7_00..07` (`8` slices, full `join7Leaf` against `presR7`, `tr7`, and `sevenSorted`).
- **Soundness bridge:** `Bridge.lean` proves `test7_sound` and `test53_sound` from `Kernel.lean`'s pure `Bool` checkers to `NineRise.test7` and `NineRise.test53` directly, reusing `NineRise.*` (`9` read-only modules) without modifying any `NineRise` file.
- **Note on `Loader.lean`:** `packWords64` is an untrusted compile-time `private partial def` elaborator helper (`binNat%`) that expands binary files into ordinary `Nat` literals before kernel typechecking. The kernel only ever sees the resulting `Nat` constants in `Data.lean`; `Loader.lean` is not part of the trusted kernel proof term.

## Build Measurements (Apple Silicon Mac, Lean `4.38.0-rc2`, 6 P-cores, `nice -n 10`)

- **Command:** `python3 -B collaboration/NineCert/build.py --with-106 --jobs 6`
- **Total wall time (main 6-core run):** `7,302.5s` (`2h 01m 43s`)
- **Total CPU time (all `92` `NineCert.*` modules):** `37,485.5s` (**`10.41 CPU-h`**)
- **Peak single-worker memory:** `fp = 16.94 GiB`, `rss = 17.36 GiB` (`Direct53_04`); **`0` swaps**, **`0` warnings**, **`0` errors**.

| Module Group | Modules | Sum Wall (s) | Sum CPU (s) | CPU-h | Max `fp` (GiB) | Max `rss` (GiB) |
|---|---:|---:|---:|---:|---:|---:|
| `Kernel`, `Loader`, `Data`, `Heads` | 4 | 24.3 | 24.2 | 0.01 | 2.06 | 2.87 |
| `Left53_00..15` | 16 | 7,508.1 | 7,476.9 | 2.08 | 10.57 | 11.40 |
| `Right53_00..07` | 8 | 1,331.3 | 1,324.5 | 0.37 | 5.51 | 6.36 |
| `Stage1_7_00..07` | 8 | 1,465.0 | 1,457.6 | 0.40 | 2.88 | 3.47 |
| `Stage2_7_00..31` | 32 | 5,331.7 | 5,328.0 | 1.48 | 6.40 | 7.20 |
| `Stage3_7_00..07` | 8 | 5,990.8 | 5,957.7 | 1.65 | 10.37 | 11.40 |
| `Direct7_00..03` | 4 | 776.0 | 770.7 | 0.21 | 3.10 | 3.83 |
| `Direct53_00..07` | 8 | 15,206.3 | 15,119.1 | 4.20 | 16.94 | 17.36 |
| `Slices`, `Bridge`, `Complete`, `Cycle106` | 4 | 39.9 | 26.6 | 0.01 | 1.01 | 4.68 |
| **Total (`NineCert.*`)** | **92** | **37,673.4** | **37,485.5** | **10.41** | **16.94** | **17.36** |

## Reproduction & Verification

The 8 binary certificate tables in `bin/` (`199,017,593` bytes total) are intentionally omitted from git; regenerate them first with `gen_cert.c` from the repository root (reproduces all 8 tables and all 87 generated Lean files byte-for-byte in `~6s` on 1 core):

```sh
# 1. Regenerate all 8 binary tables (bin/) and all 87 generated Lean files (~6s, 1 core, run from repo root):
cc -O3 -std=c11 -Wall -Wextra -Werror collaboration/NineCert/gen_cert.c -o /tmp/ninecert_gen
/tmp/ninecert_gen --emit

# 2. Verify the frozen pass-17 manifest (all 102 code, generated Lean, and bin/*.bin digests match byte-for-byte;
#    README.md was updated post-audit solely to add Step 1 above):
(cd collaboration/NineCert && grep -v '  README\.md$' SHA256SUMS | shasum -a 256 -c -)

# 3. Rebuild from scratch (with existing NineRise.* and Five329.* .oleans built; log in MACHINE.md first):
python3 -B collaboration/NineCert/build.py --with-106 --jobs 6
```
