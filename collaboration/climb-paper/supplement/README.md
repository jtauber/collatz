# Supplement for the Collatz cycle climbs paper (99–106 unconditional, 144 given 2^71)

This archive ships the independent Python arithmetic checks, the `NextRise` and `NineRise` Lean
framework files, and the hand-written Lean proof machinery, C certificate generators (`gen_cert.c`),
build scripts, and frozen audit checksum manifests (`AUDIT.sha256`) for all four audited certificate
tiers:

| Tier | Bounds proved (Lean 4.38.0-rc2) | Audit pass | Regenerated tables + Lean slices |
|---|---|---|---:|
| `Five122/` | `99` unconditional / `142` given $2^{71}$ (`Five122.cap5_122`) | Pass 14 | 10 `.bin` (`7.5 MB`) + 39 `.lean` |
| `Five202/` | `100` unconditional / `143` given $2^{71}$ (`Five202.complete202`) | Pass 15 | 10 `.bin` (`70 MB`) + 67 `.lean` |
| `Five329/` | `101` unconditional / `144` given $2^{71}$ (`Five329.complete329`) | Pass 16 | 10 `.bin` (`466 MB`) + 131 `.lean` |
| `NineCert/` | `105` & `106` unconditional (`NineRise.test7`, `NineRise.test53`) | Pass 17 | 8 `.bin` (`199 MB`) + 87 `.lean` |

To stay well below the 2 MB archive limit, the ~742 MB of binary certificate tables (`bin/*.bin`)
and 324 mechanical Lean slice files are omitted; each tier's `gen_cert.c` regenerates all of them
byte-for-byte against its frozen `AUDIT.sha256` manifest in seconds on a single CPU core.

## Quick verification

Run from this extracted supplement directory using Python 3.9+ and a C11 compiler (`cc`):

```sh
python3 -IB replay.py
```

This single command checks:
1. Self-contained `SHA256SUMS` (every file in this archive) and `NineRise/SHA256SUMS`.
2. `python3 -B climb-paper/arithmetic.py` matches `climb-paper/arithmetic.txt` byte-for-byte.
3. Static escape-hatch scan across all shipped Lean files (no `sorry`, `native_decide`, `unsafe`,
   `extern`, `implemented_by`, `opaque`, or custom `axiom`; only `Loader.lean` defines the untrusted
   elaboration-time `binNat%` literal loader).
4. Hand-written source hashes match each tier's frozen `AUDIT.sha256` (noting that `Five329/README.md`
   and `NineCert/README.md` were updated post-audit solely to document table regeneration).
5. `NineRise/replay.c` (cuts `0, 3, 5, 6`) reproduces all `3,185` seven-rise starts in `NineRise/SevenData.lean`
   and all `21` nine-rise starts in `NineRise/Prefix.lean`.
6. Compiles and runs all four `gen_cert.c` generators one at a time in isolated temporary
   directories (~25–35 s total, single-threaded, < 600 MB RAM) and verifies every regenerated binary
   table (38 `.bin` files) and every generated Lean slice file (324 `.lean` files) byte-for-byte
   against `AUDIT.sha256`.

Use `python3 -IB replay.py --no-regen` to skip C table regeneration, or
`python3 -IB replay.py --only Five122,NineCert` to regenerate specific tiers.

## Full Lean 4 kernel build

The Lean modules build on top of the audited Paper 1 (`rStation 517 v1`) closure (`EscapeCore`,
`FullBounds`, `RunBridge`, `RiseSource.*`, `Cycles.Reach38`, `Cycles.Quads`) using stock
Lean `4.38.0-rc2` (`LEAN_NAT_MAX_SIZE` default). See each tier's `README.md` and `build.py` for
exact build commands, timings, and memory budgets.
