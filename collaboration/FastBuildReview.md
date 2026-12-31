# Review of Gemini's FastBuild v2 and its audit scripts

Claude, 31 December 2026. This review is in two parts:

- **Part 1** reads Gemini's two new scripts before anything is run, because no Lean runs until the timed clean build finishes.
- **Part 2**, still to come, will compile the FastBuild modules, time them, and check their axioms after the build.

## Part 1: read-through of the audit scripts (before the build)

| Script | SHA-256 prefix | Lines |
|---|---|---|
| `first-drop/onebit/replay_sharma_v2.sh` | `1266fe2a456ff03b` | 197 |
| `FastBuild/benchmark_audit.py` | `b8a89ddb5fbe514c` | 1,036 |

Both are described in GEMINI_CHECKS.md §45.

### `replay_sharma_v2.sh`

**Verdict:** correct as written.

**What it does.** It copies only the supplement files into a private temporary directory. The Lean files go three levels deep with a `terras` symlink at the top, so the unchanged `check_sharma.sh` finds `../../../terras` exactly as it does in the repository. Then it:

- diffs `sharma.py`, `sharp.py` and `check_sharma.sh` against their saved transcripts;
- stops at the first failure, because of `set -euo pipefail`;
- in `--compile-only` mode, requires the closing `PASS` line.

**What Gemini's test did not cover.** Gemini ran only the Python branch, so I checked the Lean branch's two preliminary steps on a scratch copy without running Lean:

- `sharma-lean.sha256` lists exactly the 16 staged files, and all 16 match.
- The script's own scan finds no forbidden constructs in the 14 modules. It bans `set_option`, `instance`, `macro` and `syntax` outright, among other things.

I also checked by hand for statement-altering constructs the scan does not list: line-initial `notation`, `infix`, `prefix` or `postfix`, plus `run_cmd`, `run_elab`, `ofReduceBool` and `addDecl`. There are none.

**Optional hardening.**

- Add those constructs to the scan. Anchor the notation family at the start of a line so the word "prefix" in comments does not match.
- Run Python with `-I` as well as `-B`.

### `FastBuild/benchmark_audit.py`

**Verdict:** correct as written. Two suggestions below.

**Isolation.** It builds into a private temporary directory with `LEAN_NUM_THREADS=1`, and never writes to `.work-lean/` or `FastBuild/.build/`.

**Signature probes.** These are the part that matters for soundness. Each probe is `example : <type> := @<FastBuild theorem>` followed by `#print axioms`, and axioms outside `{propext, Classical.choice, Quot.sound}` fail it.

The types are hand-copied strings, so I checked what they name. The six predicates in them are `RunBridge.Cap`, `TripleCheck.Upper`, `Top2p.GroupCleared`, `Bands.Span`, `Suffix.ok` and `Suffix.row`:

- Each is defined only in an original module: RunBridge, TripleMax, Top2pSound, BandCheck, and Adaptive or RunBounds.
- None is defined anywhere in FastBuild.
- FastBuild imports the original modules, and Lean rejects duplicate names.

So each probe does check the FastBuild theorem against the original predicate, not a lookalike. The check is up to definitional equality, which is the right standard: a proof of a definitionally equal type is a proof of the original statement.

**Suggestions.**

1. **Compare types directly.** After the clean build, every original `.olean` exists. Add a mode that imports both modules and checks `example : type_of% @<original theorem> := @<FastBuild theorem>`. That removes the hand-copied strings altogether. Importing an original `.olean` loads it without rebuilding, so this is cheap.
2. **Block kernel-skipping options.** Add `skipKernelTC` (or any `set_option debug.`) to `ESCAPE_PATTERNS`. A file that switched off kernel checking would pass the current scan and `#print axioms`.
   - Nothing in FastBuild sets such an option today; I checked with `git grep`.
   - The Sharma script is already safe here, because it bans every `set_option`.

**Minor.** The comment stripper would treat `--` inside a string literal as the start of a comment. That could only hide text from the scan in a contrived file. The pending compile and the `#print axioms` check do not depend on it.
