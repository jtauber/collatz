# Pass 12 audit: `Suffix.runs_ge_96_at_38` and `Suffix.runs_ge_139_at_71` (DirectBounds)

Auditor: Claude (independent pass), 2026-12-30. Working directory:
`/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass12/` (src/, build/, logs/, tools/, audit/).
Toolchain: Lean (version 4.38.0-rc2, arm64-apple-darwin24.6.0, commit f0762daa887268d43a6198ba4c4eed7f8e3ad59b, Release).
No Lake, check.sh, rise_check.py or network was used. Nothing under `collatz/` or `duyvt-collatz/` was modified;
only read-only `git` commands (`rev-parse`, `status`, `ls-tree`, `show`, `log`) were run in `duyvt-collatz`.

## Verdicts

| Check | Verdict |
|---|---|
| A. Snapshot integrity | PASS. Drift in the live repo is limited to 5 non-Lean files (see A) |
| B. Closure | PASS |
| C. Provenance of RiseSource | PASS. 1 identical, 117 differ only in renamed imports, 7 have proof-only edits plus 2 added helper lemmas; no statement or definition changed |
| D. Metaprogram review | PASS. Note: the paper must no longer say "no metaprograms" |
| E. Escape scan | PASS |
| F. Build | PASS. 128/128 exit 0, 0 warnings, 0 errors; 364 oleans reused under the reuse rule |
| G. Bridge | PASS |
| H. Statements and axioms | PASS. Only `[propext, Classical.choice, Quot.sound]` |
| I. Negative controls | PASS. Every stronger statement fails |
| J. Extra checks | PASS: independent `leanchecker` kernel replay of the three caps accepted. Two NOTEs (below) |

**Final verdict.**
* `Suffix.runs_ge_96_at_38`: **PROVED.** It holds for every nontrivial cycle of the shortcut map T, with no further hypothesis.
* `Suffix.runs_ge_139_at_71`: **PROVED, conditional on `hreach`.** That hypothesis says every m in [1, 2^71-1] reaches 1.

Both are kernel-checked from the frozen snapshot and depend only on propext, Classical.choice and Quot.sound.
The three conditional theorems (`one_more_of_532`, `two_more_of_trade`, `two_more_of_532_852`) also elaborate with the standard three axioms only. They remain implications from unproved `Cap 4 532 _` / `Cap 4 _ _` hypotheses.

---

## A. Snapshot integrity: PASS
* `shasum -a 256 -c sha256_snap96.txt` run in `snap96/`: **499 OK, 0 FAILED**. The snapshot also holds one file that is not in the hash list, `TAKEN` (content: `taken 2026-12-30 09:17:18`).
* The snapshot was copied with `rsync -a snap96/ pass12/src/` at 2026-12-30 09:20:15. Re-verified in `pass12/src`: 499 OK.
* Live-repo drift (report only). `shasum -c` against the live `collaboration/` at 11:39:04 showed 4 FAILED: `RiseSource/README.md`, `rise_check.py`, `check.sh`, `LOG.md`. No `.lean` file in the 492-module closure has drifted. Final re-check at 13:05:17: 5 FAILED, all non-Lean: `RiseSource/README.md`, `DirectBounds.md`, `rise_check.py`, `check.sh`, `LOG.md`. All 492 closure `.lean` files are still identical to the snapshot, and `pass12/src` still verifies 499 OK.

## B. Closure: PASS
* `tools/closure.py` (copied from pass 10) was run on `pass12/src` with root `DirectBounds`. It finds **COUNT 492**.
  * This is the same module set as for the roots DirectBounds+LateBounds+FurtherBounds+Five74.
  * `logs/closure_all.txt` is byte-identical to `closure_snap96.txt`.
* All 492 `.lean` files are present. All 492 snapshot `.lean` files are in the closure.
* Every line mentioning `import` is a plain `import X` header line. There are no `module`, `public import`, `meta import` or `prelude` lines.
* EXTERNAL imports: `Cycles.Quads Cycles.Reach28 Cycles.Reach38 Lean Mathlib.Data.Nat.ModEq Mathlib.NumberTheory.Padics.PadicVal.Basic Mathlib.Tactic.Ring Std`. These are exactly as expected. `Lean` and `Std` come only from RiseSource: `Generate` and `SliceGen` import `Lean`, `Compute` imports `Std`.
* Against `pass11/src`: 364 sources are byte-identical and **128 are new** (125 `RiseSource/*`, `LongEntry`, `ThreeCaps`, `DirectBounds`). No existing module changed.

## C. Provenance of RiseSource: PASS
Tool: `tools/provenance.py`, output in `logs/provenance.txt`, diffs in `audit/prov/*.diff`. It compares each local file with the git blob `759ef7f:Collatz/FourRise/<path>` (via `git show`). It also compares the working-tree file with that blob.
* Checkout: `git rev-parse HEAD` = `759ef7f6bb00b148fe3ecd0167a692f87ec1eed7` (commit "Merge pull request #51 …", 2026-12-29).
  * `git status --porcelain`: only two untracked logs at the repo root (`build.log`, `capcheck.log`, from the user's 4.33.1 build). No tracked file is modified.
  * For all 125 files, the working-tree file equals the blob.
* All 125 paths exist upstream. The upstream import closure of `Cap125`, `Cap203` and `Size333.Complete` within `Collatz/FourRise` is **exactly these 125 files**.
  * Upstream external imports: `Lean`, `Std`, `Mathlib.Data.Nat.ModEq`, `Mathlib.NumberTheory.Padics.PadicVal.Basic`, `Mathlib.Tactic.Ring`.
* `RiseSource/LICENSE` is byte-identical to the upstream root `LICENSE` (MIT, "Collatz open research map contributors").
* Classification:
  * **IDENTICAL: 1** (`Compute`)
  * **IMPORT_RENAME_ONLY: 117**. These match exactly after `^import Collatz.FourRise.` → `import RiseSource.`. Declaration namespaces are unchanged (`Collatz.FourRise…`).
  * **OTHER: 7**. Every change is inside a proof, except 2 added lemmas:
    * `Arithmetic`: adds `two_dvd_iff {x k} (hx : x ≠ 0) : 2^k ∣ x ↔ k ≤ padicValNat 2 x` and `two_dvd (x) : 2 ^ padicValNat 2 x ∣ x`. Both are proved, via `Nat.padicValNat_def` and `multiplicity_dvd_iff_le` / `pow_multiplicity_dvd`. Three proof terms then use them instead of `pow_padicValNat_dvd`, `pow_succ_padicValNat_not_dvd` and `padicValNat_dvd_iff_le`.
    * `Replay`, `SliceEdge`: `padicValNat_dvd_iff_le` → `two_dvd_iff` inside proofs.
    * `Normalize`: induction case name `h` → `ind`.
    * `Size333/Pieces`, `SliceIndex`, `Verify`: `cond_false` → `Bool.cond_false` in `simp only` lists.
  * No `def`, `structure`, theorem statement, `elab` or data literal differs from upstream.

## D. Metaprogram review: PASS
The whole closure contains exactly 9 `elab` definitions, in 6 files. There is no `macro`, `macro_rules`, `syntax`, `notation`, `declare_syntax_cat`, `initialize`, `run_cmd`/`run_elab` or `#eval`. I read all of them in full.

| file | elab | what it does |
|---|---|---|
| `Batch` | command `fourCheck t n b r from lo to hi budget L as out` | Pure `pieces` splits `[lo,hi)` into intervals by a cost estimate. For each interval it calls `elabCommand` on ``(private theorem out_at{a} : Region t n b r a z := region_of_search (by decide +kernel))``. It then combines them with `Region.append` and elaborates `theorem out : Region t n b r lo hi := …`. |
| `Generate` | term `fourData% n b w d` | Pure `makeTable` (Id.run arithmetic). Returns `mkApp5 (.const Data.mk []) (mkRawNatLit …)×5`. |
| `Size333/Aligned` | term `alignedData% n b w d` | Elaborates `fourData%`, reads two raw literals, recomputes offsets/values, and returns `Data.mk` with literals. |
| `Size333/Grid` | command `gridPart t n b r w from lo to hi budget c as out` | Same pattern as `fourCheck`: `Slice.Done (atCell …) first last := Slice.of_interval (by decide +kernel)`, combined with `Slice.Done.append`. |
| `SliceBatch` | commands `sliceCheck f count n batchSize L as out`, `sliceBand …`, `sliceLayers …` | Same pattern: `Done f lo hi := of_interval (by decide +kernel)`, then `Done.append` / `Span.append` / `Span.single ⟨zs[a]!, by decide +kernel, h⟩`. |
| `SliceGen` | terms `shortData% n b w d`, `screens% b h d` | Pure table generators. They return `Data.mk` of raw Nat literals, or a `List.cons`/`List.nil` chain of raw Nat literals. |

* The only Lean API calls are: syntax quotations, `mkIdent`, `Syntax.mkNumLit`, `Name.appendAfter`, `elabCommand`, `elabTerm`, `throwError`, `Expr` constructors (`mkApp5`, `mkRawNatLit`, `mkConst`), `isAppOfArity`, `getAppArgs`.
  * There is no `addDecl`, environment or option manipulation, `debug.skipKernelTC`, `unsafe`, `implemented_by`, `extern`, IO, `ofReduceBool`, or `native_decide`.
  * Every generated declaration is an ordinary `theorem` elaborated through `elabCommand`, so it goes through the kernel like hand-written code.
* Generated data cannot affect soundness. Each literal table is the body of a `noncomputable def table : Data`, which the kernel type-checks (`Data.mk` applied to Nat literals). The soundness theorems are generic in the table:
  * `search_sound (good : Valid t N B r) (ok : Region t N B r 0 (N*N)) : Cap N B`
  * `Slice.sound`
  * `Dyadic.sound` / `Pieces.finish`, with `checkInv_sound`
  They are proved for arbitrary `t : Data` (`variable {t : Data}`).
  * A wrong table can only make a `by decide +kernel` check (`checkInv`, `checkKeys`, `search`, `of_interval`) evaluate to `false`, so the build fails.
  * The cost/budget arithmetic only decides how the interval is split. The final theorem's interval comes from the command's literal syntax, and the `append` lemmas require adjacent endpoints.
* Side effect (NOTE): the `elab` strings make `count`, `to`, `as`, `budget`, `batchSize`, `fourCheck`, … keywords in every file that imports RiseSource (here ThreeCaps, DirectBounds and the audit files). This can only cause parse errors, not a silent change of meaning. My audit files parse fine, apart from the pass-11 helper `#shard_summary`, which binds a local named `as`; I omitted it.
  * Pass 11 had already traced the `count` token problem in the 4.33.1 port to `sliceCheck … " count " …`.

## E. Escape scan: PASS
`tools/escape_scan.sh` (pass-11 scan adapted; run with `/bin/bash`, file lists read with a `while read` loop, since macOS bash 3.2 has no `mapfile`). Output: `logs/escape_scan.txt`. It scans all 492 closure files, then the 128 new ones.
* **Nothing found** for: `sorry`, `admit`, `native_decide`, `ofReduceBool`/`ofReduceNat`, `implemented_by`, `extern`, `axiom`, `unsafe`, `opaque`, `partial`, `macro`, `syntax`, `notation`, `run_cmd`/`run_elab`, `#eval`, `#exit`, `#reduce`, `debug.*`, `trust`, `skipKernelTC`, `addDecl`, `Environment`, `Lean.Kernel`/`Lean.Meta`/`Lean.Elab` paths, `initialize`, `csimp`, `export`.
* Hits, all benign:
  * The 9 `elab` definitions (section D).
  * `import Lean` in `RiseSource/Generate` and `SliceGen`; `import Std` in `Compute`; `open Lean Elab …` in 5 RiseSource files.
  * `noncomputable def` for the RiseSource tables and two old ℝ definitions.
  * `local instance twoPrime : Fact (Nat.Prime 2)` in `Arithmetic` and `Replay`.
  * `@[simp] theorem valB_eq` in `Compute`.
  * The old, already-audited `@[inline]` in FiveTileCheck and `instance … : Decidable (frontier a b)` in ContinuationCheck.
  * Comment words ("prefix", "external").
* `variable` lines in new files declare only implicit binders of type ℕ/Nat/`Data`/`ℕ → ℕ`/`List ℕ`. There is no hypothesis `variable` or `include` in new files.
* No closure file redefines `T`, `runs`, `enters`, `Nat.iterate`, `iterate`, `Cap`, `count` or `steps` outside the expected modules. `RunBridge.Cap`/`count` live in RunBridge, `Collatz.FourRise.Cap`/`steps` in RiseSource.Arithmetic.
* **set_option kinds** (whole closure, by kind and count):

| option | count | values |
|---|---|---|
| `Elab.async` | 299 | always `false` |
| `exponentiation.threshold` | 49 | 512, 6000, 12000, 40000, 1500000 |
| `linter.defProp` | 5 | `false` (old files BandRoutes, Rows33, ShortBlocks) |
| `maxHeartbeats` | 449 | 0 ×95 (all RiseSource), 650000 … 800000000 |
| `maxRecDepth` | 423 | 10000, 15000, 20000, 25000, 30000, 120000 ×95 |

  * New files only: `Elab.async false` ×96, `maxHeartbeats 0` ×95, plus 650000/1500000/6000000/60000000 once each; `maxRecDepth 120000` ×95 and 20000 ×1; `exponentiation.threshold 40000` ×1.
  * No other option appears. All of these are resource limits or scheduling options, not soundness switches.
* The only `decide` variant is `decide +kernel` (3531 occurrences in sources, 19 written by hand in new files; the rest are generated by the elab commands above).
* `#` commands in new files: `#check` ×2, `#print axioms` ×13.
* **LEAN_NAT_MAX_SIZE**: unset for every compiled module (summary column `natmax=unset`). **No new module needed it.**

## F. Build: PASS
`tools/build12.py` is pass-11's `build11.py` adapted:
* per-module `lean --root=pass12/src -j 2 -o build/M.olean -i build/M.ilean src/M.lean`
* `nice -n 10 /usr/bin/time -l`
* dependency-ordered
* LEAN_PATH = `pass12/build : terras/.lake/build/lib/lean : terras/.lake/packages/*/.lake/build/lib/lean`
* memory guard: launch only if (available − expected growth of running jobs) ≥ est + 12 GB and running RSS + est ≤ 90 GB

The build started only after pass 11's `build11.py` (pid 3902) had exited (11:33:22, `PASS11 BUILD EXIT 0`, 37/37 exit 0).

* **Reuse** (`tools/classify12.py`, `logs/classify.txt`): **364 REUSE, 128 REBUILD.**
  * A module was reused only if all of these hold:
    * its source is byte-identical to `pass11/src/M.lean`;
    * that source still matches pass 11's `sha256_snap94.txt`;
    * pass 11 either compiled it with exit 0 (37 modules), or reused it with the olean SHA equal to pass 11's record (327 modules, originally pass-10 objects);
    * every import is itself reused.
  * The oleans (and ileans where present; 83 old modules have none) were copied from `pass11/build`. The SHA-256 of each copied olean was asserted equal to the source and is recorded in `pass12/sha256_reused_oleans.txt` (364 lines).
  * `RunBridge.olean` = `178b5e33…` is the same object pass 10 and pass 11 recorded.
* **Compiled: 128/128 exit 0, 0 warnings, 0 errors** (`logs/summary.tsv`, `logs/driver.log`, per-module `.out`/`.err`).
  * Parallelism: 2 at a time for the first ~5 min. Peaks were ≤1.2 GB, so I raised it to 4 at 11:38:26.
  * Window 11:33:42 – 11:54:31 (21 min wall).
  * Sum real 3731 s; **sum user 3506 s (0.97 CPU-h)**; sys 133 s. RiseSource alone: user 3492 s.
  * **Peak max RSS 3.88 GB** (DirectBounds). **Peak footprint 0.95 GB** (RiseSource.Size333.Scale1Keys).
  * Longest: RiseSource.Size125, 446 s real / 431 s user. Next: Scale128Part01 117 s, Scale64Part01 98 s.
  * New non-RiseSource modules: LongEntry 7.3 s real / 4.4 s user; ThreeCaps 3.5 s; DirectBounds 10.6 s / 8.2 s.
  * The memory guard never had to hold a job back.
* The `#print axioms` lines compiled into LongEntry, ThreeCaps and DirectBounds all print `[propext, Classical.choice, Quot.sound]` (13 lines). The RiseSource modules print nothing.
* Olean SHA-256 for all 492 modules: `logs/sha256_all_oleans_final.txt`. The 128 compiled: `pass12/sha256_built_oleans.txt`. Key ones:
  * `DirectBounds.olean` 08608d05…, `ThreeCaps.olean` 3ef84a9f…, `LongEntry.olean` ba566260…
  * `RiseSource/Cap125.olean` 88c61e22…, `Cap203.olean` 0d786986…, `Size333/Complete.olean` c08072b9…
  * `Five74.olean` e82edb9b…, `FurtherBounds.olean` 08652258…, `LateBounds.olean` 64f72da6…
* The terras library oleans (1027 files) are byte-identical to pass 10's `terras_lib_oleans_checked_at_start.txt` (`logs/terras_lib_oleans_now.txt`, 0 differences).

## G. Bridge: PASS
* `RunBridge.lean` is byte-identical to `pass10/src/RunBridge.lean` (sha256 0b982ee5…), and its olean is the pass-10 object.
* Definitions as printed (`audit/Statements96.lean`, `logs/Statements96.out`):
  * `RunBridge.Cap r B P := ∀ x, x % 2 = 1 → x < 2 ^ B → RunBridge.count r x ≤ P`, with `count 0 _ = 0`, `count (r+1) x = rise x + count r (valley x)`.
  * `rise x = padicValNat 2 (x+1)`.
  * `valley x = let k := rise x; let z := 3^k*((x+1)/2^k) - 1; z / 2^padicValNat 2 z`.
  * Upstream: `Collatz.FourRise.Cap N B := ∀ n, n % 2 = 1 → n < 2 ^ N → steps 4 n ≤ B`. Here `steps` / `rise` / `next` are the same functions.
  * `example : RunBridge.valley x = Collatz.FourRise.next x := rfl` and `#same_value` for both `rise` succeed. `RunBridge.Cap 4 B P ↔ Collatz.FourRise.Cap B P` is proved by unfolding and `count_steps`.
* `ThreeCaps.count_steps (r x) : RunBridge.count r x = Collatz.FourRise.steps r x` is proved by induction on r with `rfl` steps. `toCap {B P} : Collatz.FourRise.Cap B P → Cap 4 B P` uses `rw [count_steps]`. The `#same_type` checks are structurally equal.
* Upstream statements (structurally equal, `#same_type`):
  * `Collatz.FourRise.cap125 : Cap 125 144`, `cap203 : Cap 203 223` and `Dyadic.Run333.complete : Cap 333 354`, all of type `Collatz.FourRise.Cap` (declared in RiseSource.Arithmetic).
  * `Trade.four125 : RunBridge.Cap 4 125 144`, `four203 : Cap 4 203 223`, `four333 : Cap 4 333 354`.
* Cap facts used by both headline proofs (`#cap_facts`, 12 facts, all theorems):
  * `Five74Cert.cap3_74`, `FiveTile.cap2_74`, `Local74.upper`, `Quad43.upper(3)`, `Quad77.upper`, `Suffix.upper563`, `WindowTriple.upper77`, `Triple905.upper`. These are all from earlier audited passes.
  * The three new `Trade.four125/203/333`.
  * `RunBridge.Common` is not used.

## H. Statements and axioms: PASS
`audit/Statements96.lean` imports DirectBounds. It contains the pass-11 helpers verbatim (minus `#shard_summary`), plus `#axioms_union` and `#all_axioms`. Exit 0, 0 errors, 49.8 s, 6.6 GB.
* Restated from scratch, with no `open` and explicit `Nat.iterate`, and proved by the library theorem:
  * `Audit12.runs96 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : Nat.iterate Terras.T p x = x) (hnt : ∀ i, Nat.iterate Terras.T i x ≠ 1) : 96 ≤ Cycles.runs p x`
  * `Audit12.runs139`: the same, plus `(hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, Nat.iterate Terras.T i m = 1)` before `hnt`, concluding `139 ≤ Cycles.runs p x`.
  * The primed copies `runs96'` / `runs139'` restate them with `open Terras Cycles` and the `T^[p] x` / `runs p x` notation exactly as in the claim.
* `#same_type` against these binders: **structurally equal (Expr.eqv) = true, reducible-defeq = true** for both headlines.
* `#binders`: exactly x, p implicit; hx, hp, hc, (hreach), hnt explicit; conclusions `96 ≤ Cycles.runs p x` and `139 ≤ Cycles.runs p x`. Both are declared in module DirectBounds.
* `#same_type_mod_lit`: after replacing the single numeral, the types are Expr-equal to the audited headlines:
  * `runs_ge_96_at_38`[96↦92] equals pass 10's `runs_ge_92_at_38`; [96↦93] equals pass 11's `runs_ge_93_at_38`.
  * `runs_ge_139_at_71`[139↦135] equals `runs_ge_135_at_71`; [139↦136] equals `runs_ge_136_at_71`.
  * The `pp.all` print is in the log; `2^71` uses Mathlib's `Monoid.npow` instance, as before.
* Objects in the statements:
  * `#print Terras.T`: `fun n => if n % 2 = 0 then n / 2 else (3 * n + 1) / 2` (module Terras.Basic). `#same_value` is structurally equal, and `rfl` checks the equation.
  * `#print Cycles.enters`: `fun z => if z % 2 = 0 ∧ Terras.T z % 2 = 1 then 1 else 0` (Cycles.Runs). The `rfl` equation holds.
  * `#print Cycles.runs`: structural recursion (`Nat.brecOn`). `runs 0 y = 0` and `runs (t+1) y = runs t y + enters (T^[t] y)` both hold by `rfl`.
  * `Nat.iterate` is core `Init.Data.Nat.Basic` (`Nat.brecOn`). `iterate f 0 x = x` holds by `rfl`. The succ equation holds via `Function.iterate_succ_apply`; the term `rfl` was rejected by the elaborator there.
* terras sources:
  * `terras/Terras/Basic.lean` (mtime Dec 28 23:38) and `terras/Cycles/Runs.lean` (mtime Dec 29 05:54) were not modified after pass 10 began (Dec 30 01:55). Pass 10 recorded no hashes of the sources; current sha256: Basic 1553f0cd…, Runs 162e64f2….
  * Their oleans (`Terras/Basic.olean` bebcfcc3…, `Cycles/Runs.olean` cc3a17e8…) and the whole terras library are byte-identical to pass 10's record.
  * The printed definitions match pass 10's `AuditPass10.out` (e.g. `def Cycles.runs := fun x x_1 => Nat.brecOn … Cycles.runs._f x_1`).
* `#print axioms` gives **[propext, Classical.choice, Quot.sound]** for every theorem checked:
  * `Suffix.runs_ge_96_at_38`, `Suffix.runs_ge_139_at_71`
  * `Audit12.runs96`, `runs139`, `runs96'`, `runs139'`
  * `Trade.four125`, `Trade.four203`, `Trade.four333`
  * `Five74Cert.five74`
  * `Suffix.one_more_of_532`, `Suffix.two_more_of_trade`, `Suffix.two_more_of_532_852`
  * `Collatz.FourRise.cap125`, `cap203`, `Dyadic.Run333.complete`
  * `Trade.count_steps`, `toCap`, `shifted`, `exchangeRuns`
  * `Suffix.twelve_at_122`
* Independent of `#print axioms`:
  * `#axioms_union` over all 128 new modules: 40172 declared constants, 130573 visited through types, values and constructors. Axioms reached = {Quot.sound, Classical.choice, propext}. Unresolved = none.
  * `#axioms_of_module` for DirectBounds (6 theorems), ThreeCaps (5) and LongEntry (53 theorems + 4 defs): 0 non-standard.
  * `#closure … proof` for both headlines: axiomInfo in closure = []. The only opaque is `Collatz.wrapped…Musson.FareyBigCore` (Mathlib `irreducible_def`, already present in passes 10 and 11).
  * `#all_axioms`: the whole environment (13069 modules) contains only the 16 core `Init` axioms (`propext`, `Classical.choice`, `Quot.sound`, `sorryAx` and the compiler's `lc*`/`Quot.lcInv`/`isScalarObj`). No Mathlib, terras or local module declares an axiom.
* Statement closures: only `Cycles.runs`, `Cycles.enters`, `Terras.T` (+ auxiliaries) from `Cycles.Runs` and `Terras.Basic`. They contain no RiseSource (`Collatz.*`) constant, and nothing reach-shaped except the explicit `hreach` binder.

## I. Negative controls: PASS
`audit/NegControls96.lean` (exit 1, 14 errors, as intended) plus `audit/exp/*.lean`. Each control reuses the library term or theorem for a strictly stronger statement:

| # | attempt | result |
|---|---|---|
| N1 | exact 96 term, conclusion `97 ≤ runs p x` | Type mismatch (`31 + 65 ≤ runs p x` vs `97 ≤ …`) |
| N2 | same term with `r := 32` | default budget: heartbeat timeout in `whnf`. With `Plan` locally irreducible (`exp/N2b`): clean "Application type mismatch: `Plan (306*122) 18 2244` vs `Plan (306*122) (32-13) ?`". The positive control at r := 31 in that same setting elaborates (standard axioms). With unlimited heartbeats and `Plan` reducible (`exp/N2`): the same clean "Application type mismatch" after 356 s |
| N3 | exact 139 term, conclusion 140 | Type mismatch (`31 + 108 ≤ …` vs `140 ≤ …`) |
| N4 | `runs_ge_96_at_38` for 97 | Type mismatch |
| N5 | 139 with `hreach` weakened to `2^70-1` | Application type mismatch |
| N6 | 139 without `hreach` (`.2` of the 96 term) | Type mismatch (an implication, not `139 ≤ …`) |
| N7 | `Cap 4 125 143 := toCap cap125` | Application type mismatch |
| N8 | `Cap 4 126 144 := toCap cap125` | Application type mismatch |
| N9 | upstream cap125 term at `Cap 125 143` | fails: "maximum recursion depth", also with `maxRecDepth 120000` (`exp/N9e`). The table checks are for k = B+2 = 146 |
| N10 | `Cap 4 203 222 := toCap cap203` | Application type mismatch |
| N11 | `Cap 4 333 353 := toCap complete` | Application type mismatch |
| N12 | `Cap 5 125 144 := toCap cap125` | Type mismatch |
| N13 | `Plan (306*122) 12 720 := firstTwelve …` | Type mismatch |

* All failing declarations print `sorryAx` in `#print axioms` (except where noted in J1).
* Kernel-only controls (`exp/K9.lean`, `addDecl` straight to the kernel, no elaborator unification):
  * `Region table 125 144 126 0 15625 := square`: **accepted** (positive control).
  * `Cap 125 143 := cap125`: **rejected** ("declaration type mismatch").
  * `Region table 126 144 … 15876 := square`: **rejected**.
  * `Region table 125 143 … := square`: not accepted. "Deterministic timeout" at the default budget; with unlimited heartbeats (`exp/K9u`) no verdict after 6 min, and I killed it at 40 GB RSS. The kernel is exploring two different programs, `atIndex` with k = 146 vs 145, under a free index j.
* Positive controls in `Statements96.lean`: the library proof terms re-elaborated verbatim prove exactly 96 / 139 / `Cap 4 125 144` / `Collatz.FourRise.Cap 125 144`, with the standard axioms only.
* Non-vacuity (`audit/Extra96.lean`, exit 0):
  * `Audit12.not_cap_333_347 : ¬ RunBridge.Cap 4 333 347` is proved (standard axioms) from FourRise's own witness (`sharpPrefix333`: an odd x < 2^333 with `steps 4 x = 348`). So the Cap predicate is not vacuous, and the 354 bound is consistent with it.
  * The trivial cycle 1→2→1 has `runs 2 1 = 1` (`decide`). `hnt` is what excludes it.

## J. Extra checks
* **J1 (NOTE, methodology; does not affect the verdict).** In Lean 4.38.0-rc2 with the default `Elab.async`, an exception during a theorem's elaboration ("maximum recursion depth") still leaves the constant in the environment with a `sorryAx` value. `#print axioms` then reports "does not depend on any axioms" for it.
  * Observed: `NegControls96` N9 and `exp/N9a.lean`. `#kind_of` shows the value uses `[sorryAx, Bool.true]`.
  * So `#print axioms` alone is not reliable in a file that has errors. It must be paired with exit 0 and no errors, as this audit does.
  * All 128 compiled modules, LongEntry/ThreeCaps/DirectBounds (which also set `Elab.async false`) and the statements file exit 0 with 0 errors.
  * The independent `#axioms_union` / `#closure` traversals, which would see a `sorryAx` in a value, find none.
* **J2 (PASS): independent kernel replay of the new external code.**
  * `tools/replay_caps.sh` exports `Trade.four125/203/333`, `Trade.count_steps` and `Trade.toCap`, with all transitive dependencies, from the pass-12 oleans. It uses the toolchain's `leanexport`; the export is 185,839,355 bytes.
  * It then replays every declaration into a fresh environment with the toolchain's `leanchecker` (`Lean.Kernel` replay: no elaborator, no metaprograms, no olean trust). Result: **"Lean default kernel accepts the solution", exit 0**.
  * The export has 1,206,540 lines: 42,684 theorems, 1,845 definitions, 254 inductives, 4 quot declarations and 3 axioms. The axioms are exactly `propext`, `Classical.choice` and `Quot.sound`.
  * It includes `cap125`, `cap203`, `Run333.complete`, `four125/203/333`, `count_steps`, `toCap` and every elaborator-generated private theorem they use.
  * Cost: export 94 s / 6.6 GB RSS; replay 3582 s real / 3501 s user / 1.0 GB RSS. The kernel re-evaluated every `decide +kernel` certificate of the three caps independently of the build.
  * Checker sanity: an export of `Size125.inv` is accepted. With one literal altered (`checkInv table 270 146`), the checker rejects it ("application type mismatch … decide …", exit 1).
  * (The first attempt produced an empty export because `leanexport` needs `lean` on PATH. `leanchecker` accepts an empty export with exit 0, so export size and line count are now logged and checked.)
* **J3 (PASS): shadowing.**
  * Structural equality of both headline types with a from-scratch statement using fully qualified `Terras.T`, `Cycles.runs` and `Nat.iterate` rules out a local `T`, `runs`, `iterate` or notation.
  * `#same_last_names` and `#foreign_check` outputs are in the log. The `Collatz`-rooted constants come only from `RiseSource.*`, plus terras' `Collatz.wrapped` (Musson).
* **J4 (PASS): options.**
  * `set_option` is file/section scoped, and the options in use are resource limits and `Elab.async`.
  * There is no `debug.*` or `trust.*` option, and no programmatic option change in the metaprograms.
* **J5 (NOTE): build cost.** The 128 new modules cost under 1 CPU-hour and under 4 GB. The user's planned clean-clone build is dominated by the older closure.

## Totals
* CPU:
  * Build of the 128 new modules: 3506 s user (0.97 h).
  * Kernel replay: 3501 s + export 91 s.
  * Audit and control files: about 830 s user, including the deliberately unbounded K9u (367 s) and N2 (356 s).
  * **Total about 7,930 CPU-s (2.2 CPU-h)**. The 364 reused oleans were not rebuilt here.
* Peak memory:
  * Build: 3.88 GB max RSS, 0.95 GB peak footprint.
  * Audit files: 6.6 GB max RSS (Statements96, leanexport).
  * The only larger process was the intentionally unbounded kernel control K9u, which the 40 GB guard killed at 43.2 GB max RSS.
* Wall: build 11:33:42–11:54:31; audit and replay to 13:05.

## Files
* Report: `pass12/REPORT.md`
* Tools: `pass12/tools/{closure.py, provenance.py, escape_scan.sh, classify12.py, build12.py, run_lean_file.sh, watchdog_run.sh, replay_caps.sh}`
* Logs: `pass12/logs/{closure_all.txt, closure_direct.txt, provenance.txt, escape_scan.txt, classify.txt, driver.log, summary.tsv, *.out, *.err, sha256_all_oleans_final.txt, terras_lib_oleans_now.txt, audit_runs.log, replay_*}`
* Audit files: `pass12/audit/{Statements96.lean, NegControls96.lean, Extra96.lean, Helpers12.part, exp/*.lean, prov/*.diff}`
* Hashes: `pass12/sha256_reused_oleans.txt` (364), `pass12/sha256_built_oleans.txt` (128)
