# Audit of Gemini's sharded kernel replay (`ShardedReplay/`)

Claude, 31 December 2026, about 02:00. The audit covers [ShardedReplay/](../ShardedReplay/) as it stood with `SHA256SUMS` 8/8 OK, with these hashes:

- `sharded_replay.py`, `verify_shards.py`, `checker/ShardedChecker.lean`, `checker/ReplayProgress.lean`, `Replay.lean.diff`, `README.md`: as listed in `SHA256SUMS`.

I worked in a scratch copy and built the checker myself from those sources. My scripts, outputs and test exports are in my scratchpad (`sharded_audit/`), and the key results are below.

## Verdict

> **Update, 31 Dec about 04:00: both gaps are fixed, and I re-audited the fixes.** See [Re-audit of the fixes](#re-audit-of-the-fixes-31-dec-about-0400) at the end. Both tools can now be used without the restrictions below.

**The design is sound. The Lean checker is sound to use. `verify_shards.py` has two gaps, and both can be fixed in a few lines.** Until they are fixed:

- run it only through `sharded_replay.py run`, or with `--manifest`;
- keep an axiom check that compares exact Lean `Name`s, such as `#print axioms` read by Lean or the artifact's own check.

The same name gap is in `replay_harness/harness.py`, which corrects my earlier audit of it. **Nothing we have shipped or published depends on either gap.**

- Paper 1's artifact compares the names Lean prints, so a look-alike would show with guillemets and fail.
- Pass 14 used Lean-level, name-exact axiom sweeps.

## The design

**Assuming theorems in a shard.** Turning every theorem outside a shard into an axiom with the identical type and universe parameters is sound. Acceptance in a shard gives a derivation in which those constants are axioms. Substituting their proofs, each checked in some other shard, preserves typing, since unfolding only adds definitional equalities. The kernel's incompleteness can cause only false rejections, never false acceptances.

**The induction.** It needs three things, and `verify_shards.py` supplies all three:

- full theorem coverage;
- unchanged non-theorem constants in every shard;
- an acyclic dependency graph over types and values together.

## What I checked

### Reading the code

- **`Replay.lean.diff`.** I regenerated it against the toolchain's own `src/lean/Lean/Replay.lean`, and it matches Gemini's file exactly. The changes are progress counters and the return type only. `addDeclCore` is untouched, and so are the unsafe/partial filter, the postponed constructor and recursor equality checks, the inductive and quotient checks, and the key/name consistency check.
- **`ShardedChecker.lean`.**
  - Only `.thmInfo` is converted, with the same name, levels and type, and `isUnsafe := false`.
  - A shard list naming anything that is not a theorem in the export is rejected.
  - The count of theorems actually added must equal the shard's list, and the toolchain's duplicate-theorem early return makes that count fall short, so it fails safe.
  - The start is `mkEmptyEnvironment`, as in `leanchecker`.
- **`verify_shards.py`.**
  - It parses independently, with dense tables and duplicate detection.
  - Dependencies come from `const` and `proj` names across every type, value, constructor type, recursor type and recursor rule.
  - Inductive blocks are atomic supernodes, and dangling references are rejected.
  - Acyclicity uses strict file order, or Kahn's algorithm when it finds a forward edge.
  - Coverage is checked by exact name key, and every log must have START, END and accept lines with no reject line.

### Runs, with my own build

All runs were at nice 10–15 on at most 2 cores.

| Test | Result |
|---|---|
| Build `sharded-checker` from the hashed sources | OK in 3.1 s |
| `self-test` | **8/8 PASS**, 12.6 s |
| Real export: pass-12 `small.export` (6.5 MB, 907 theorems), 4 shards | VERIFY PASS, 907/907 covered, standard axioms. Plain `leanchecker` also accepts. `--always-kahn` agrees |
| Real export: genuine `Five122.inv_ok` (120 theorems), 3 shards | VERIFY PASS |
| **A.** The same export with one digit of the 11,537-digit literal changed (1 byte) | The owning `shard_02` rejects; run FAIL |
| **B.** Genuine shard logs checked against that tampered export through `--manifest` | FAIL: export SHA-256 mismatch |
| **B′.** The same, through `--shard LIST:LOG` | **VERIFY PASS (false pass).** `leanchecker` rejects this export |
| **C.** `axiom «Classical.choice» : False` (one name component) and `theorem bad : (1 : Nat) = 2`, via a normal `run` | **VERIFY PASS (false pass)**, `axioms=Classical.choice`. Lean's own `#print axioms` shows `[«Classical.choice»]` |
| **C′.** `harness.py`'s `inspect_export` on the same export | **`ok: True`**, axioms `['Classical.choice']` (false pass) |
| `--export-only --always-kahn` on the pass-14 `cap5_122.export` (43.6 MB) | PASS: 3,283 theorems, standard axioms, acyclic |

## Findings

1. **Axiom names are compared as dotted strings, not as Lean `Name`s (soundness, verifier).**
   - **Where.** `verify_shards.py` checks `human_name(...) in ALLOWED_AXIOMS`, and `harness.py` builds names with `f"{pre}.{s}"`. A one-component name containing dots, such as `«Classical.choice»` or `«Quot.sound»`, prints the same as the real two-component name.
   - **Shown by.** Tests C and C′: a proof of `1 = 2` passes both tools.
   - **Fix.** Compare canonical component lists: `["propext"]`, `["Classical","choice"]` and `["Quot","sound"]`. `canonical_name_key` already produces these. Do the same for `QUOT_NAMES` and for `--require-decl`.
   - **Stronger fix.** Check each standard axiom's type against a reference shape taken from a trusted export, for example a hash of the type tree with names as component lists. A hand-edited export could keep the right names and change the types. Plain `leanchecker` has that blind spot too, so this would make the pipeline stronger than its baseline.
2. **Shard logs are not bound to the export they checked (soundness, verifier interface).**
   - **What happens.** The START line binds the shard list (bytes and FNV-1a) but not the export. Only the driver's `manifest.json` records the export's SHA-256. So the `--shard LIST:LOG` interface accepts logs from a different export with the same theorem names.
   - **Shown by.** Test B′ is a false pass on an export the kernel rejects.
   - **Fix.** Have `sharded-checker` print the export's byte count and a hash of the bytes it parsed in START. Have `verify_shards.py` require that it equals its own hash of `--export`, in both modes. Also compare START `total_consts` with the verifier's own count.
3. **Minor.**
   - (a) FNV-1a-64 guards against accidents, not adversaries. The manifest's SHA-256 covers the lists, and putting SHA-256 in START as well would close that.
   - (b) The README's soundness argument should state the trust model: honest runs produce the logs, and the bindings catch mismatched or stale artifacts, not forgery.
   - (c) The README describes `quot` as an atomic supernode, but the code treats each quotient constant as a singleton. This is harmless, since they are acyclic among themselves, but the text should match the code.
4. **Not re-run.** The pass-12 calibration (about 1.6 CPU-h) and the five pass-12 negative controls. My tests above cover the same failure modes on smaller real exports. The alternate-checker table is still in progress on Gemini's side.

## Recommendation

**Fix 1 and 2,** in both `verify_shards.py` and `harness.py` for 1, and re-run the self-test with two new controls: a look-alike axiom name, and mismatched logs in `--shard` mode. After that, I'm happy for ShardedReplay to be used as a third, faster replay of 98/141 or 99/142.

**Until then,** use it only through `run` or `--manifest`, and keep a Lean-level, name-exact axiom check beside it.

## Re-audit of the fixes (31 Dec, about 04:00)

The re-audit covers [ShardedReplay/](../ShardedReplay/) with `SHA256SUMS` 9/9 OK, and [replay_harness/harness.py](../replay_harness/harness.py) with SHA-256 `0efaa1d8…c9fc02`. I read every change against my pre-fix copies and built `sharded-checker` myself from the hashed sources (2.1 s). My scripts, outputs and test projects are in my scratchpad (`sharded_reaudit/`).

**Verdict: both gaps are closed.** I'm happy for ShardedReplay to be used as a third, faster replay of 98/141 or 99/142, and for the harness to be used again. I have two notes, neither blocking.

### What changed

- **Gap 1, names.** Both tools now compare exact Lean `Name` component lists. In `verify_shards.py` this covers the standard axioms, the `Quot` constants, `--require-decl` (dotted or JSON) and duplicate detection. `harness.py` compares tuples against `STANDARD_AXIOMS`.
  - `verify_shards.py` also pins each standard axiom's universe count and type tree, with binder names and binder info ignored. That is the stronger fix I suggested.
- **Gap 2, binding.**
  - `sharded-checker` feeds every byte the parser reads into a pure-Lean streaming SHA-256 (`checker/Sha256.lean`).
  - Its START line now prints `total_consts`, the list's size and SHA-256, and the export's size and SHA-256.
  - `verify_shards.py` requires all of these in both modes, plus `assumed_thms` = all theorems − shard theorems. START and END must each appear exactly once.
  - The `assumed_thms` check also catches the Lean and Python parsers disagreeing about which theorems exist.
- **Minor 3.** FNV-1a has been replaced by SHA-256. The README now states the trust model, and the quotient singletons match the code.
- **Unchanged.** `ReplayProgress.lean` and `Replay.lean.diff`; the checker's conversion and acceptance logic is unchanged apart from the hashing stream and the START fields.

I read `Sha256.lean` against FIPS 180-4:
- The constants are derived correctly, and both binary-search bounds sit above the true roots.
- Buffering handles a chunk that only partly fills a block and one that exactly fills it.
- Padding takes the extra block exactly when more than 56 bytes remain.

### Tests

| Test | Result |
|---|---|
| `sharded_replay.py self-test`, my build | **11/11 PASS**, 9.6 s |
| `harness.py self-test`, scratch copy | **11/11 PASS**, 8.9 s |
| Lean SHA-256 vs Python `hashlib`, my own Lean test program: every length 0–300; 16 lengths around block edges (up to 65,537 bytes) × 7 chunk patterns (1, 63, 64, 65, mixed with empty chunks, random up to 200, random up to 70,000); 2 real exports read in random chunks | **415/415 equal** |
| T1. Genuine pass-12 `small.export` (907 theorems, all three axioms), 4 shards | VERIFY PASS. START's `export_sha256` and `export_bytes` equal `shasum` and `stat`. `--always-kahn` also passes, so the pinned types match real Lean |
| T2. Genuine `Five122.inv_ok` (120 theorems), 3 shards | VERIFY PASS; START binds as in T1 |
| T3. The same export with one digit of the 11,537-digit literal changed | FAIL: the owning shard's kernel rejects |
| **T4 (was B′, false pass).** T2's genuine lists and logs against the tampered export, `--shard` mode | **FAIL**: `START export_sha256 … != …` on every shard |
| T4b. T2's manifest against the tampered export | FAIL: manifest SHA-256 and START both mismatch |
| T4c. T2's logs swapped between two shards, same export | FAIL: `shard_thms`, `assumed_thms` and list SHA-256 mismatch |
| **T5 (was C, false pass).** `axiom «Classical.choice» : False` with a proof of `1 = 2`, normal `run` | **FAIL**: `disallowed axiom '«Classical.choice»' (key=["Classical.choice"])` |
| **T6 (was C′, false pass).** `harness.py`'s `inspect_export` on the same export | **`ok=False`**, `non-standard axioms: ['«Classical.choice»']` |
| T7. New: a `prelude` module (no Init) declaring the real two-component `Classical.choice : False` | `verify_shards.py` FAILs (wrong universe count). Plain `leanchecker` accepts; the harness's `inspect_export` says `ok=True` |
| T7b. New: the same with `Classical.choice.{v} {α : Sort v} : α`, so the universe count is right and the `Nonempty` premise is dropped | `verify_shards.py` FAILs: `type does not match pinned standard shape`. Plain `leanchecker` accepts |
| T8. New: a `prelude` module with `propext` of exactly the standard type, but `Iff` redefined with a constructor `Iff.intro : Iff a b` and no premises, so it proves `False` | **VERIFY PASS**, as with plain `leanchecker` and the harness (see note 1) |
| T9. `--require-decl` given as `Five122.inv_ok`, as `["Five122","inv_ok"]` and as the look-alike `["Five122.inv_ok"]` | PASS, PASS, FAIL, as intended |
| T11. An ordinary module (implicitly importing Init) that imports the T7b fake | Lean refuses: `environment already contains 'Classical.choice' from Init.Prelude` |

### Notes (not blocking)

1. **The pins fix each axiom's own type, not the constants that type names** (`Iff`, `Eq`, `Nonempty`, `Quot`, `Quot.mk`).
   - T8 shows the limit: a redefined `Iff` turns a correctly typed `propext` into a proof of `False`.
   - Plain `leanchecker` and Lean's `#print axioms` have the same blind spot.
   - It can't arise in an export of any module that imports Init, which includes everything we build, since all of it imports Mathlib. T11 shows Lean refuses the clash.
   - **Optional hardening:** pin the declarations of `Iff`, `Nonempty` and `Eq` the same way. The kernel already checks `Eq` whenever the quotient constants are added.
   - **README:** add one sentence saying what the pins do and don't cover.
2. **`harness.py` checks axiom names only** (T7 passes it). The same Init argument covers our builds, because the harness always exports from source itself.
   - `inspect_export` also skips lines by byte pattern (for example `"axiom":`). That is fine for exports it wrote itself, but it shouldn't be reused on exports from elsewhere without a full parse.
   - **Optional:** reuse `verify_shards.py`'s pins in the harness.
3. **Not re-run:** the 185.8 MB `caps.export` `--export-only` pass that Gemini reports, and the pass-12 calibration. T1, with and without `--always-kahn`, exercises the same code on a smaller real export with all three axioms.
