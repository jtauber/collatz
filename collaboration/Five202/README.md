# `Five202`: Standalone Lean 4 Kernel Proof Machinery for `NextRise.complete202` and `100 / 143` Cycle Runs

**Status:** **Lean 4.38.0-rc2 kernel-verified (`73/73` modules OK, clean `--force --jobs 8` build in `4224.9s` = `1h 10m 25s` wall / `8.93 CPU-h`, peak single-worker `fp = 13.88 GiB` / `rss = 14.03 GiB`).** All three target theorems (`Five202.complete202`, `Five202.runs_ge_100_at_38`, `Five202.runs_ge_143_at_71`) depend ONLY on `[propext, Classical.choice, Quot.sound]`, with `0` escape hatches in code across all `72` Lean files (`Loader.lean` defines the untrusted `binNat%` literal loader only). **Ready for independent audit by Claude/Astra** (frozen files untouched; no external or site claims until independently audited).

---

## Exported Theorems & Verified Axioms

1. **`Five202.complete202 : NextRise.complete202`** ([Complete.lean](Complete.lean)):
   `∀ x : ℕ, x % 2 = 1 → x < 2^202 → 225 < RunBridge.count 5 x → x ∈ NextRise.exceptions202`
   - Axioms: `[propext, Classical.choice, Quot.sound]`
2. **`Five202.runs_ge_100_at_38`** ([Cycle100.lean](Cycle100.lean)):
   `∀ {x p : ℕ}, 0 < x → 0 < p → T^[p] x = x → (∀ i, T^[i] x ≠ 1) → 100 ≤ runs p x`
   - Axioms: `[propext, Classical.choice, Quot.sound]`
3. **`Five202.runs_ge_143_at_71`** ([Cycle100.lean](Cycle100.lean)):
   `∀ {x p : ℕ}, 0 < x → 0 < p → T^[p] x = x → (∀ m, 1 ≤ m → m ≤ 2^71 - 1 → ∃ i, T^[i] m = 1) → (∀ i, T^[i] x ≠ 1) → 143 ≤ runs p x`
   - Axioms: `[propext, Classical.choice, Quot.sound]`

---

## Certificate Architecture & Kernel Optimizations

Balanced 2-adic `2+3` Ping-Pong Bloom MITM (same zero-Mathlib kernel architecture as audited `Five122/` and `FastBuild/FastFive74/`), upgraded with **4-level radix-16 WHNF-cached bitsets & slabs** (`bit8M`: `page4M → page256K → page16K → page1K`; `slab32M`: `ov2M → ov128K → ov8K → ov1K`), eliminating Lean 4's quadratic $O(M^2/S)$ kernel WHNF cache blowup on multi-megabyte `Nat` literals (`Stage1_00` dropped from `160.72 GiB / 545.3s` with flat 8192-bit slabs to `4.50 GiB / 111.8s` — a `35.7×` memory reduction and `4.9×` speedup; `27 MB` `tr_values.bin` dropped from `~364 GiB` theoretical flat cache to `< 0.8 GiB`). `sweepWordR` uses pure `Bool` short-circuiting (zero `@ite`/`Decidable` overhead), and `Stage2` uses `SUB2 = 16` balanced sub-theorems per slice (`7.1–8.2 GiB` peak footprint per worker).

| Parameter | Value | Role |
|---|---:|---|
| `(N, B, K)` | `(202, 225, 226)` | `x < 2^202`, `steps 5 x > 225` |
| Shift `(T, G, ΔN)` | `(3, 4, 2)` | Optimal `K2' - N' = 21` balance (`3^3 = 27 ≤ 4·2^3`); `s1' ≡ 1 (mod 4)` |
| `(N', K', K2', P)` | `(204, 223, 225, 428)` | Shifted bounds and inverse table precision `P = N' + K2' - 1` |
| `s3_min` (`s3_min'`) | `12` (`9`) | `three_blocks_lt_206` + `Cap 2 206 214` (exact max `211`, zero exceptions) |
| `s4_min` (`s4_min'`) | `18` (`15`) | `four_blocks_rise_lt_208` (`Cap 1`, pure arithmetic, zero table lookups) |
| `(w, r, w4, r4, span)` | `(31, 194, 35, 190, 27)` | 31-bit key, 4 guard bits, 62-bit unboxed multiplicative hashes & sweep chunks |
| `B_L` (`Bloom5`) | `5 × 8 MB` (`2^26` bits) | `L_count = 17,685,100`, `key_ins = 22,805,475`, fill `0.272` (`1.37` probes/step) |
| `T_R` (`TableR`) | `1,003,279` entries (`26.9 MB`) | `R_main = 87,867,780`, `2^21` buckets (`drop = 2`), `max_slot_cnt = 11` (`8191+11·225 = 10666 ≤ 16384`), independent `1 MB` `presR` (`91.7%` Stage 3 skip) |
| Exceptions | `4` (`isExc202`) | Exact unrolled whitelist matching `NextRise.exceptions202`, checked under `restore5 3` |
| Slices | `1 + 16 + 32 + 16 = 65` | Zero-Mathlib Wave 3 modules (`Boundary`, `Stage1_00..15` `8`-sub, `Stage2_00..31` `16`-sub, `Stage3_00..15` `8`-sub; `Elab.async false`) |

---

## Observed Clean End-to-End Build (`--force --jobs 8`, Lean `4.38.0-rc2`, `nice -n 10`)

| Wave | Modules | Mathlib? | Wall / per-mod | CPU (`u+s`) | Max `fp` | Max `rss` |
|---|---|---|---:|---:|---:|---:|
| 1 | `Kernel`, `Loader` (2) | No | `0.7s` (`0.5s`, `0.7s`) | `1.1s` | `0.17 GiB` | `0.86 GiB` |
| 2 | `Data` (1) | No | `18.7s` | `18.5s` | `0.50 GiB` | `1.15 GiB` |
| 3 | `Stage2_00..31` (32) | No | `535.1s`–`568.1s` ea | `17,279.9s` | `8.23 GiB` | `8.97 GiB` |
| 3 | `Stage3_00..15` (16) | No | `203.6s`–`326.2s` ea | `4,784.7s` | `7.85 GiB` | `8.58 GiB` |
| 3 | `Stage1_00..15` (16) | No | `138.5s`–`702.8s` ea | `9,909.7s` | `13.88 GiB` | `14.03 GiB` |
| 3 | `Boundary` (1) | No | `103.8s` | `102.1s` | `5.98 GiB` | `6.69 GiB` |
| 4 | `Slices` (1) | No | `0.6s` | `0.4s` | `0.17 GiB` | `0.75 GiB` |
| 5 | `NextRise`, `Bridge` (2) | Yes | `28.9s` (`24.5s`, `4.4s`) | `19.9s` | `0.91 GiB` | `3.94 GiB` |
| 6 | `Complete` (`complete202`) | Yes | `3.0s` | `2.2s` | `0.61 GiB` | `3.16 GiB` |
| 7 | `Cycle100` (`100` / `143`) | Yes | `15.2s` | `13.5s` | `0.83 GiB` | `4.46 GiB` |
| **Total** | **73 modules (73/73 OK)** | — | **`4224.9s` (`1h 10m 25s`)** | **`32,132.0s` (`8.93 CPU-h`)** | **`13.88 GiB`** | **`14.03 GiB`** |

---

## Build & Verification

```sh
# 1. Verify source/binary manifest (85 files) and dry-run module graph:
(cd collaboration/Five202 && shasum -a 256 -c SHA256SUMS)
python3 -B collaboration/Five202/build.py --dry-run

# 2. Optional: regenerate binary tables & Lean slices from scratch (~3.9s, 1 core):
cc -O3 -std=c11 -Wall -Wextra -Werror collaboration/Five202/gen_cert.c -o /tmp/gen_cert_202
/tmp/gen_cert_202 --emit collaboration/Five202

# 3. Clean end-to-end Lean 4 kernel build (log in MACHINE.md first; <= 8 workers, nice -n 10):
python3 -B collaboration/Five202/build.py --force --jobs 8
```
