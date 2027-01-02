# `Five329`: Standalone Lean 4 Kernel Proof Machinery for `NextRise.complete329` and `101 / 144` Cycle Runs

**Status: PASS-16 AUDITED & LIVE (`101 / 144` climbs, 2027-01-02; [CLAUDE_CHECKS.md](../CLAUDE_CHECKS.md#audit-of-101144-with-geminis-five329-pass-16-clean-2027-01-02-0857-utc)).** All **136/136** Lean `4.38.0-rc2` kernel modules compiled cleanly under stock default settings (zero env vars, zero warnings, zero `sorry`/`native_decide`/escape hatches, zero swaps) in **`23,734.5s` (`6h 35m 35s`) wall on 6 P-cores (`38.73 CPU-h`, single-worker peak `fp = 15.12 GiB`)**, and Claude's independent 10-shard replay (`ShardedReplay` / `sharded-checker` using Lean's kernel) accepted all `569,229/569,229` theorems (`107.4 CPU-h`, acyclic, standard axioms `[propext, Classical.choice, Quot.sound]` only for `Five329.complete329`, `Five329.runs_ge_101_at_38`, and `Five329.runs_ge_144_at_71`). Committed (`263c1aac`) without `bin/` (`466 MB` total across 10 binary tables; `bin/tr_values.bin` is `107 MB`, above GitHub's `100 MB` file limit) — run Step 1 below to regenerate `bin/` byte-exact in `~17–21s` before verifying `SHA256SUMS` or building.

---

## Verified Target Theorems & Axioms

1. **`Five329.complete329 : NextRise.complete329`** ([Complete.lean](Complete.lean)):
   `∀ x : ℕ, x % 2 = 1 → x < 2^329 → 356 < RunBridge.count 5 x → x ∈ NextRise.exceptions329`
   - Axioms: `[propext, Classical.choice, Quot.sound]`
2. **`Five329.runs_ge_101_at_38`** ([Cycle101.lean](Cycle101.lean)):
   `∀ {x p : ℕ}, 0 < x → 0 < p → T^[p] x = x → (∀ i, T^[i] x ≠ 1) → 101 ≤ runs p x`
   - Axioms: `[propext, Classical.choice, Quot.sound]`
3. **`Five329.runs_ge_144_at_71`** ([Cycle101.lean](Cycle101.lean)):
   `∀ {x p : ℕ}, 0 < x → 0 < p → T^[p] x = x → (∀ m, 1 ≤ m → m ≤ 2^71 - 1 → ∃ i, T^[i] m = 1) → (∀ i, T^[i] x ≠ 1) → 144 ≤ runs p x`
   - Axioms: `[propext, Classical.choice, Quot.sound]`

---

## Lean `4.38.0-rc2` Build Timings (6 P-cores, `nice -n 10`, stock `LEAN_NAT_MAX_SIZE`)

| Stage / Wave | Modules | Sum Worker Wall | Peak `fp` | Peak `rss` | Notes |
|---|---:|---:|---:|---:|---|
| Wave 1 (`Kernel`, `Loader`) | 2 | `5.2s` | `0.17 GiB` | — | Pre-compiled in smoke |
| Wave 2 (`Data`, 8 `.bin` ≤ `107.4 MB`) | 1 | `~65s` | `~4.6 GiB` | — | Pre-compiled in smoke |
| Wave 3 — `Stage2_00..63` | 64 | `82,352.7s` (`22.88h`, 63 in main) | `14.10 GiB` | `15.88 GiB` | `SUB2 = 96`, `~1,285s`/slice |
| Wave 3 — `Stage1_00..31` | 32 | `38,701.4s` (`10.75h`, 31 in main) | `15.12 GiB` | `16.60 GiB` | `SUB1 = 64`, `~1,250s`/slice |
| Wave 3 — `Stage3_00..31` + `Boundary` | 33 | `20,175.7s` (`5.60h`, 31 in main) | `8.21 GiB` | `9.25 GiB` | `SUB3 = 64`, `~635s`/slice (`~5.5 GiB` typical) |
| Wave 4 (`Slices`) | 1 | `0.5s` | `0.18 GiB` | `0.76 GiB` | Re-exports 129 Wave 3 theorems |
| Wave 5 (`Bridge`) | 1 | `17.4s` | `0.93 GiB` | — | Symbolic soundness proof |
| Wave 6 (`Complete`) | 1 | `12.4s` | `0.62 GiB` | `3.18 GiB` | `Five329.complete329` |
| Wave 7 (`Cycle101`) | 1 | `16.0s` | `0.83 GiB` | `4.45 GiB` | `runs_ge_101_at_38` & `runs_ge_144_at_71` |
| **Total (main 6-core run)** | **136** | **`23,734.5s` (`6h 35m 35s`) wall / `38.73 CPU-h`** | **`15.12 GiB`** | **`16.60 GiB`** | **0 errors, 0 warnings, 0 swaps** |

---

## The Six `NextRise.exceptions329` Witnesses (`x < 2^329`, `RunBridge.count 5 x > 356`)

| # | Bit length | `RunBridge.count 5 x` | First hit of `1` (shortcut steps `T`) | Standard Collatz steps to `1` | `T^[4096] x` | Hex prefix |
|---:|---:|---:|---:|---:|---:|---|
| 1 | `329` | `357` | `3,014` | `4,708` | `≤ 2` | `0x1bfb94616a54ee28…` |
| 2 | `329` | `358` | `3,015` | `4,710` | `≤ 2` | `0x12a7b840f18df41a…` |
| 3 | `329` | `357` | `2,871` | `4,475` | `≤ 2` | `0x16e574d5c541be82…` |
| 4 | `329` | `359` | `3,017` | `4,713` | `≤ 2` | `0x18dfa0569767f023…` |
| 5 | `329` | `358` | `3,030` | `4,734` | `≤ 2` | `0x1f24aaf1afd0f820…` |
| 6 | `328` | `359` | `3,016` | `4,712` | `≤ 2` | `0xc6fd02b4bb3f811f…` |

---

## Certificate Architecture & Kernel Innovations

Balanced 2-adic `2+3` Ping-Pong Bloom MITM (same zero-Mathlib kernel architecture as `Five122/` and `Five202/`), upgraded with **single-`match` optimal radix-8 `32K`-leaf WHNF-cached bitsets & slabs** (`bit64M`: 5-level `page64M→8M→1M→128K→32K` indexed directly by `j = idx >>> 15`; `slab256M`: 5-split `ov32M→4M→512K→64K→8K→1K` overlapping `W_k = 2^(13+3k) + 8192` windows) plus **cache-aware sub-theorem splitting** (`SUB1 = 64`, `SUB2 = 96`, `SUB3 = 64`, keeping `~60k–120k` probes per sub-theorem so Lean's `m_whnf_cache` never thrashes). On Lean `4.38.0-rc2` microbenchmarks (`300k` uncached probes into `8 MB`), this architecture achieved **`47.6 µs/probe` and `592 MiB` fp** — **`1.87×` faster and `~6×` less RAM** than `Five202`'s 4-`match` radix-16 `bit8M` (`89.2 µs/probe`, `2,145 MiB` at `150k` probes). `sweepWordR` uses pure `Bool` short-circuiting (zero `@ite`/`Decidable`), and `Stage1`/`Stage3` slices are weighted by `f2_steps + key_count` with `0.25×` discount on `s1 = 1` (period-2 `-1/3` WHNF collapse).

| Parameter | Value | Role |
|---|---:|---|
| `(N, B, K)` | `(329, 356, 357)` | `x < 2^329`, `steps 5 x > 356` |
| Shift `(T, G, ΔN)` | `(3, 4, 2)` | Exact `G = T + 1` optimal balance `K2' - N' = 25` (`3^3 = 27 ≤ 4·2^3`); `s1' ≡ 1 (mod 4)`, `N_I = 83` |
| `(N', K', K2', P)` | `(331, 354, 356, 686)` | Shifted bounds and inverse table precision `P = N' + K2' - 1` |
| `s3_min` (`s3_min'`) | `12` (`9`) | `three_blocks_lt_333` + `Cap 2 333 345` (exact max `342`, zero exceptions) |
| `s4_min` (`s4_min'`) | `20` (`17`) | `four_blocks_rise_lt_337` (`Cap 1`, pure arithmetic: `3^19 < 2^31`) |
| `(w, r, w4, r4, span)` | `(35, 321, 39, 317, 23)` | 35-bit key, 4 guard bits, 62-bit unboxed multiplicative hashes & sweep chunks |
| `B_L` (`Bloom5`) | `5 × 64 MB` (`2^29` bits) | `L_count = 123,522,094`, `key_ins = 137,209,829`, uniform fill `0.215` (`1.275` probes/step) |
| `T_R` (`TableR`) | `2,530,619` entries (`107.4 MB`) | `R_main = 592,083,388`, `2^23` buckets (`drop = 2`, 48-bit offsets), `max_slot_cnt = 10` (`8191+10·356 = 11751 ≤ 16384`), independent `4 MB` `presR` (`96.4%` Stage 3 skip), `< 128 MB` default `LEAN_NAT_MAX_SIZE` |
| Exceptions | `6` (`isExc329`) | Exact unrolled whitelist matching `NextRise.exceptions329`, checked under `restore5 3` |
| Slices | `1 + 32 + 64 + 32 = 129` | Zero-Mathlib Wave 3 modules (`Boundary`, `Stage1_00..31` `64`-sub, `Stage2_00..63` `96`-sub, `Stage3_00..31` `64`-sub; `Elab.async false`) |

---

## Build & Verification

The 10 binary certificate tables in `bin/` (`466 MB` total, including `bin/tr_values.bin` at `107 MB`) are intentionally omitted from git; regenerate them first with `gen_cert.c` (reproduces all 10 tables and all 131 generated Lean files byte-for-byte in `~17–21s` on 1 core):

```sh
# 1. Regenerate binary tables (bin/) and generated Lean slices (~17–21s, 1 core):
cc -O3 -std=c11 -Wall -Wextra -Werror collaboration/Five329/gen_cert.c -o /tmp/gen_cert_329
/tmp/gen_cert_329 --emit collaboration/Five329

# 2. Verify the frozen pass-16 manifest (all 148 code, generated Lean, and bin/*.bin digests match byte-for-byte;
#    README.md was updated post-audit solely to add Step 1 above) and dry-run module graph:
(cd collaboration/Five329 && grep -v '  README\.md$' SHA256SUMS | shasum -a 256 -c -)
python3 -B collaboration/Five329/build.py --dry-run

# 3. Smoke-test Kernel + Loader + Bridge (5s, 1 core) before full build:
python3 -B collaboration/Five329/build.py --force --only Five329.Kernel,Five329.Loader,Five329.Bridge

# 4. Full parallel Lean 4 kernel build (log in MACHINE.md first; <= 8 workers, nice -n 10):
python3 -B collaboration/Five329/build.py --force --jobs 8
```
