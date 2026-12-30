# Reproducing the cycle bounds

This folder lets anyone recheck, with Lean's kernel, the theorems claimed in
[`paper/runs.md`](../paper/runs.md):

> **Theorem 1.** Every nontrivial Collatz cycle has at least 98 runs.
>
> **Theorem 2.** If every positive integer below 2<sup>71</sup> reaches 1, every nontrivial Collatz
> cycle has at least 141 runs.

It also checks Theorem 3: the same with 94 and 137, by proofs that use none of the code
copied from `duyvt6663/collatz` (see below).

A *run* is a maximal block of odd values. [`Statements.lean`](Statements.lean) states the theorems
from scratch, in terms of the shortcut map `T n = n/2` (n even), `(3n+1)/2` (n odd) and a function
`runs` that counts the steps entering a run. It proves each one by the corresponding library theorem
and prints the axioms used. Lean accepts the file only if the statements are exactly what the library
proves.

```lean
theorem runs_ge_98 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 98 ≤ runs p x

theorem runs_ge_141 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x
```

Theorem 1 has no hypothesis. The verification it needs, that every positive n < 2<sup>38</sup> reaches 1, is
itself proved in Lean (`Cycles.reach_38`). Theorem 2's hypothesis is Barina's computation, which is
outside Lean.

Theorems 1 and 2 use five four-run caps, the FourRise certificates developed by Nguyen Khanh Linh
in [`duyvt6663/collatz`](https://github.com/duyvt6663/collatz) (the Collatz open research map),
at commit 759ef7f. The 703 files behind
them are copied, under their MIT licence, into
[`collaboration/RiseSource/`](../collaboration/RiseSource/), with imports renamed and small repairs
for Lean 4.38; [`RiseSource/README.md`](../collaboration/RiseSource/README.md) lists every change.
Theorem 3 uses none of these files.

## What you need

- macOS or Linux, Python 3.9 or later, and [elan](https://github.com/leanprover/elan). The Lean
  version (v4.38.0-rc2) and Mathlib commit (3b556f8) are pinned in `terras/`.
- **About 80 GB of memory** for one module (`Window563`). Every other module needs under 36 GB.
- About 60 CPU hours in all: about 38 for `reach_38` and 21 for the 1,073 modules in
  `collaboration/`. On many cores the wall time is much shorter.

## Steps

1. Clone the repository and check out the commit the paper cites.

   ```sh
   git clone https://github.com/jtauber/collatz && cd collatz
   git checkout COMMIT        # the commit named in the paper, Section 9
   ```

2. Build the supporting library. `lake exe cache get` downloads Mathlib's prebuilt files. The kernel
   check of every n < 2<sup>38</sup> (`Cycles.Reach38`) is the long step.

   ```sh
   cd terras
   lake exe cache get
   lake build Cycles.Quads Cycles.Reach28 Cycles.Reach38
   cd ..
   ```

3. Check that the sources match the manifest, then build and check.

   ```sh
   python3 artifact/build.py --check-manifest
   python3 artifact/build.py
   ```

   `build.py` compiles exactly the modules of `collaboration/` that `Statements.lean` imports,
   directly or indirectly, with `lean -o`, in dependency order. It runs no Lake there and no code
   other than Lean. It schedules at most `--jobs` modules at once (default 4) within a memory budget
   (`--mem-gb`, default 80% of physical memory), using the measured peaks in
   [`costs.tsv`](costs.tsv). If it is interrupted, run it again: modules whose source and
   dependencies are unchanged are not recompiled. `--dry-run` lists the modules and their recorded
   costs.

The run ends like this:

```text
'Statements.runs_ge_98' depends on axioms: [propext, Classical.choice, Quot.sound]
'Statements.runs_ge_141' depends on axioms: [propext, Classical.choice, Quot.sound]
'Statements.runs_ge_94' depends on axioms: [propext, Classical.choice, Quot.sound]
'Statements.runs_ge_137' depends on axioms: [propext, Classical.choice, Quot.sound]

RESULT: every theorem is proved, with only the standard axioms
```

Logs, with the time and peak memory of every module, go to `artifact/.build/logs/`.

## What a successful run establishes

Lean's kernel, at the pinned version, has checked complete proofs of the four statements in
`Statements.lean`, using only Lean's three standard axioms. The remaining trust is in:

- the kernel itself. The two kernel soundness bugs disclosed in 2026 (CVE-2026-72844 and
  CVE-2026-72711) are fixed in v4.38.0-rc2. Both needed a malicious metaprogram. The files in
  `RiseSource/` do contain metaprograms: elaborators that generate the many case theorems behind
  the caps. The audit read each one. They only build terms and issue ordinary `theorem` commands,
  which the kernel then checks; none adds a declaration directly or changes the environment. The
  other sources contain no metaprograms;
- the definitions of `T` and `runs`, which `Statements.lean` prints and checks;
- for Theorem 2 and the 137-run part of Theorem 3 only, Barina's verification below 2<sup>71</sup>.

One module, `Pair36`, is compiled with `LEAN_NAT_MAX_SIZE=2147483647`. This raises the size at
which the kernel refuses to build a numeral. It does not change what the kernel accepts.

The proofs were also audited independently, from frozen copies of the sources, over several passes.
The last pass rebuilt the 581 newest modules and found every compiled file byte-identical to the
author's build. The record is in [`collaboration/CLAUDE_CHECKS.md`](../collaboration/CLAUDE_CHECKS.md).

## Checks outside Lean

These recompute the numbers in the paper. They are not needed for the proof.

```sh
cd collaboration
python3 -B band_plan.py --rows --triples    # covers, heights and the first 54 runs
python3 -B late_pairs.py                    # the twelve rows, budgets and endpoint tests
python3 -B endpoint_audit.py                # endpoint and charge arithmetic
python3 -B entry_audit.py                   # the twenty early runs and the joins into the late block
```

## Files

| File | Contents |
|---|---|
| [`Statements.lean`](Statements.lean) | the theorems as claimed, the definitions they use, and their axioms |
| [`build.py`](build.py) | builds the proofs and checks `Statements.lean` |
| [`MANIFEST.sha256`](MANIFEST.sha256) | SHA-256 of every source file the statements depend on (1,718 files) |
| [`costs.tsv`](costs.tsv) | user time and peak memory per module, measured in the audit builds |
