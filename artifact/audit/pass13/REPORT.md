**Verdict: clean.** All four headlines hold as stated: 97 and 98 with no hypothesis, and 140 and 141 given reachability for 1 ≤ m ≤ 2^71−1. I rebuilt all 581 new modules with the kernel, and every module exited 0. Only the standard three axioms appear anywhere in the closure, and every negative control fails. No problem was found in the audited proofs. The items below are notes, not problems.

# Pass 13 audit: 97/98 runs (no hypothesis) and 140/141 runs (reachability below 2^71)

Auditor: Claude (independent pass 13), 2026-12-30. Working directory is P = `/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass13/`.
Toolchain: Lean 4.38.0-rc2 (commit f0762daa887268d43a6198ba4c4eed7f8e3ad59b), with prebuilt mathlib/terras from `collatz/terras/.lake`. I did not use Lake, check.sh or rise_check.py, and I did not touch Reach.lean. I edited nothing under `collatz/` or `duyvt-collatz/`. Only read-only git commands (`rev-parse`, `ls-tree`, `show`, `grep`) ran in duyvt-collatz. I killed no processes.

| Check | Result |
|---|---|
| A. Snapshot integrity | PASS. 1,073/1,073 hashes OK at the start (11:55) and again at 13:54. The live collaboration/ tree matches the manifest at 12:12 and 13:54, so there is no drift. |
| B. Closure | PASS. 1,073 modules, delta 581 (578 RiseSource + Four532, Pair858, FullBounds) |
| C. Provenance | PASS. 574 differ only in imports. Of the 4 others, one changes a statement (`PureBridge.soundMin` premise, restated in native `steps` form). It is benign and is discharged in full. |
| D. Metaprograms | PASS. They build terms or emit ordinary `theorem`/`private theorem` through elabCommand. 234,747 emitted constants, all theorems, all typed `Slice.Done …` or `PureDone …`. No shadowing. |
| E. Escape scan (1,073 files) | PASS. No sorry/admit/native_decide/axiom/unsafe/extern/implemented_by/opaque/partial/#eval/run_cmd/addDecl/env edits. No redefinition of T, runs, Cap, count, steps, etc. |
| F. Build | PASS. 581/581 exit 0, 0 errors. 1 warning, the known `cond_false` deprecation in Size532/Grid. 492 oleans reused from pass 12. |
| G. Statements | PASS. Fresh t97/t98/t140/t141 are proved by the project theorems. t98 and t141 are `Expr.eqv` to the 92/135 headlines with the numeral replaced. |
| H. Axioms | PASS. Only `propext, Classical.choice, Quot.sound`, including a sweep of all constants of the 581 new modules and of all 1,073. |
| I. Negative controls | PASS. 28/28 elaborator controls fail. The kernel-only controls reject 12/12 valid negatives and accept 8/8 positives. One extra control (`checkPair 858 867`) is inconclusive by design. |
| J. Closures | PASS. The only unconditional fixed-range reach fact is `Cycles.reach_38`. `Continuation.reaches_one` is conditional and proved. 2^71 enters only as an antecedent. No cap-shaped or Five74-shaped hypothesis is left. |
| K. Costs | 10.47 CPU-h (user 10.17 h + sys 0.30 h). Wall 12:18:01–13:43:52 (86 min) at up to 14 parallel `-j1` jobs. Peak per-module RSS 4.35 GB, summed peak 27.4 GB. |

Extra reproducibility check: all **1,073** oleans in my build (492 reused + 581 compiled) are **byte-identical** to the oleans in Astra's independent build (`collaboration/.work-lean`, read-only comparison).

---

## A. Snapshot integrity
* At start, `shasum -a 256 -c --quiet ../FullBounds.sha256` in P/snap gave rc=0, 1,073 OK. The file set equals the manifest set exactly (`logs/manifest_files.txt` vs `logs/snap_files.txt`). The manifest's own SHA-256 is `4ca0213a372d6c17ce66f2d69aa36dd7a69a76e54b58e9ff142e8b226619d508`, matching Astra's. Non-Lean extras in snap are `RiseSource/LICENSE` and `RiseSource/README.md`.
* At end (13:54), the same check gave rc=0, 1,073 OK.
* Live drift: in `collaboration/`, `shasum -c FullBounds.sha256` reported every line OK at 12:12:50 and again at 13:54:07, and the live manifest still hashes to 4ca0213a…. Nothing in the closure has drifted. Every audit input came from P/snap only.

## B. Closure
* My own script (`tools/closure13.py`) walked the `import` lines of P/snap from root FullBounds and found COUNT **1,073**, equal to the manifest's module set. There are no non-leading imports and no `module`/`public import`/`prelude` forms.
* External imports are exactly Cycles.Quads, Cycles.Reach28, Cycles.Reach38, Lean, Mathlib.Data.Nat.ModEq, Mathlib.NumberTheory.Padics.PadicVal.Basic, Mathlib.Tactic.Ring and Std.
* Comparing with pass 12's 492-module closure: no module is only in pass 12, and 581 are new (`logs/new_mods.txt`), identical to `new_over_p12.txt` and `new_files.txt`. The new modules are 578 `RiseSource.*` plus Four532, Pair858 and FullBounds.
* All 492 shared sources are byte-identical to `pass12/src`.

## C. Provenance
`tools/provenance13.py` compares every RiseSource file with the upstream blob `759ef7f:Collatz/FourRise/<path>`, read with `git show`. Upstream HEAD is 759ef7f6bb00b148fe3ecd0167a692f87ec1eed7.
* Over the 578 new files: **574 IMPORT_RENAME_ONLY** and **4 OTHER**, which agrees with P/provenance.txt line for line.
* Over all 703 files, the 7 OTHER base files are the ones pass 12 audited, with unchanged sources.
* The upstream closure of the 5 roots is 704 files. The one file missing from our set is `Size852/Pair858Cert.lean`, which is intentionally unported.
* The upstream LICENSE is identical to ours. The upstream closure imported `Collatz.RiseCaps` and `Collatz.RiseCapsKernel`; neither is present here.

I read the 4 non-trivial diffs (`audit/prov/*.diff`) in full:
1. **Size532/Windows.** The case name `| h t ih` becomes `| ind t ih` inside the private `shortGrowth` proof. This is a proof-only change.
2. **Size852/PureInv852.** It drops `import RiseSource.Size852.Pair858Cert`. Nothing else changes.
3. **PureBridge.** There are three kinds of change, and one is **a statement change**.
   * `import Collatz.RiseCaps` is removed.
   * Each `if_pos rfl`/`if_neg Bool.false_ne_true` becomes `ite_eq_left rfl`/`ite_eq_right Bool.false_ne_true`, and `| h` becomes `| ind` in `shortGrowth_p`. These are proof-only.
   * Upstream lines 698–741 are deleted: the RiseCaps bridge `padicVal2_eq_ctz` (private), `steps_eq_riseSum` (private) and the public `steps2_of_riseCap`.
   * **`soundMin`'s premise `cap2` changes** from `Collatz.RiseCaps.RiseCap.Valid 2 N2 B2` to `∀ z : ℕ, z % 2 = 1 → z < 2 ^ N2 → steps 2 z ≤ B2`. Its use at upstream line 953 changes from `steps2_of_riseCap cap2 (next (next x)) hz hz_lt` to `cap2 (next (next x)) hz hz_lt`.
   * Effect: upstream itself converted `RiseCap.Valid` into exactly this native form before using it, so the new premise is the one the proof consumes. The conclusion `Collatz.FourRise.Cap N B` and all other binders are unchanged.
   * Downstream: `soundMin` has exactly one consumer, here (`Size852/Complete`) and upstream (`git grep` at 759ef7f). Nothing in the snapshot refers to `RiseCaps`, `steps2_of_riseCap`, `steps_eq_riseSum`, `riseSum`, `padicVal2_eq_ctz`, `certPair858` or `Pair858Cert`; the only "RiseCaps" strings are two comments.
   * In the environment, `@Collatz.RiseCaps.RiseCap.Valid` is an unknown identifier (control N27).
4. **Size852/Complete.** The import of Pair858Cert and the private `cap2_858_867 := validRange2_to_valid (CertLegacyR2.sound certPair858)` are removed. `theorem complete : Cap 852 879` becomes `theorem complete_of_pair (cap2_858_867 : ∀ z : ℕ, z % 2 = 1 → z < 2 ^ 858 → steps 2 z ≤ 867) : Cap 852 879`, with an unchanged proof body. This is a statement change: the pair bound becomes an explicit premise. G and J show FullBounds discharges it.

Statements that matter: only the two changes above, and both are accounted for. The final theorems carry no residual premise (G/J).

## D. Metaprograms
I read all five elaborator files in full.
* `powers532%` (Size532/Boundary), `powers852%` (Size852/Boundary) and `purePowers%` (PureBuilder) compute a Nat with a loop and `return mkRawNatLit`.
* `codeData%` (Size532/Codes) computes a table and returns `mkApp5 (.const ``Data.mk []) (mkRawNatLit …)…`.
* `pureTable3%` (PureBuilder) elaborates the `inv` identifier as a `Nat` term and returns `PureTable.mk (Data.mk inv lits…) lits…`.

These produce only terms. The literal tables are untrusted data; every check that uses them is a `decide +kernel` (or an `rfl`) that the kernel evaluates.

`windowPart` (Size532/Builder), `pureCodesPart` and `pureWindowPart` (PureBuilder) call `elabCommand` with exactly two syntax-quoted commands:
* `private theorem $key : Slice.Done $f $first $last := Slice.of_interval (by decide +kernel)`, or the `PureDone`/`pureOfInterval` version.
* `theorem $out : Slice.Done $f $lo $hi := <balanced tree of Slice.Done.append>`, or `PureDone.append`.

Here `$f` is `grid $t $n $b $p $k …` or `pureChunk …`/`pureCodeChunk …`, and `$lo $hi` are the user's numerals. They contain no `addDecl`, no `axiom`, no environment or option edits, no `unsafe` and no IO. Every emitted declaration goes through the normal kernel-checked path. A cost function only decides where intervals are split, and a gap or overlap would break the `append` chain.

Checked after the build:
* `#builder_outputs` over the 581 modules finds 234,747 `part*/dir*/directory*` constants. All are theorems, and their type heads are only `Collatz.FourRise.Slice.Done` (42,814) and `Collatz.FourRise.PureKernel.PureDone` (191,933).
* The consumers (for example the Fall2Proof and Fall585Proof modules) state the final coverage types themselves and combine the parts with `.append`; they compile.
* Generated names are `partN`, `dirN`, `partN_atK` and so on, inside `Collatz.FourRise.Dyadic.Run532/852.FallX` namespaces.
* `#module_names_report` over the 581 modules: the roots are Collatz (472,428), Pair858 (123), Suffix (4) and Trade (4). The non-Collatz constants are exactly the 8 Trade/Suffix theorems, Pair858.check/upper and its `_proof_k` auxiliaries.
* The 15 constants whose last component is a protected name are all the expected ones: the 4 headlines, four532/relaxed532/four852/pair858_steps, Pair858.upper/check, soundMin, PureDone, Run532.complete, complete_of_pair and Stream.check. None is generated, and none shadows T, runs, Cap or count.

The base elaborators (`fourCheck`, `gridPart`, `sliceCheck`, `sliceBand`, `sliceLayers` and the `…Data%`/`screens%` term elaborators, in 6 base files) follow the same pattern. Pass 12 audited them. In all, 11 RiseSource files define elaborators (6 base, 5 new), and 12 import or open Lean (the 11 plus Compute).

## E. Escape scan (all 1,073 files; `tools/escape_scan13.sh`, output `logs/escape_scan.txt`)
* Hard-forbidden tokens such as `sorry`, `admit`, `native_decide`, `ofReduceBool`, `implemented_by`, `extern`, `axiom`, `unsafe`, `opaque`, `partial`, `run_cmd`, `initialize`, `addDecl`, `setEnv`, `skipKernelTC` and `trustCompiler` appear only as English words in comments ("partial sums", "kernel", "external").
* There is no `#eval`, `#exit` or `#reduce`.
* `set_option` kinds: Elab.async (869, all `false`), exponentiation.threshold (619), maxHeartbeats (1021), maxRecDepth (993) and `linter.defProp false in` (5). There is no `debug.*` or `trust*`.
* Decide variants: `decide +kernel` (3,609 occurrences) only.
* Attributes: `@[inline]`/`@[specialize]` in FiveTileCheck and RiseSource/Stream, `@[simp]` in Compute, and two `local instance … : Fact (Nat.Prime 2)`.
* `#`-commands: `#print` (330) and `#check` (5).
* Lean/Std imports or `open Lean` appear only in 12 RiseSource files: the 11 with elaborators, plus Compute.
* No file declares `T`, `runs`, `enters`, `Cap`, `count`, `steps`, `rise`, `valley`, `Plan`, `reach_38`, `Five74` or `iterate` in any namespace other than the expected ones. RunBridge.{rise, valley, count, Cap} and Collatz.FourRise.{rise, next, steps, Cap} are the intended pair, and `Collatz.FourRise.Dyadic.count` is an unrelated helper.
* One `variable (h₁ …)`/`include` appears in NextGroups (base, pass-12 scope). Any hypothesis would show up in theorem types, and the headline types have none.

## F. Build
* Wait rule: pass 12's build finished at 11:54:31 (`PASS12 BUILD EXIT 0`). I then waited for its auditor: my poller (`tools/wait12.sh`, `logs/wait12.log`) saw `pass12/REPORT.md` at 12:17:45. Pass 12's verdict is PASS on all of A–J. Its `leanchecker` replay (about 1 GB) was still running when I started; that is light.
* Reuse: `tools/classify13.py --copy` gave REUSE 492, REBUILD 581 (`logs/classify.txt`). A module was reused only if all three conditions held:
  1. its P/snap source is byte-identical to `pass12/src`;
  2. the sha256 of `pass12/build/<M>.olean` equals pass 12's final record (`pass12/logs/sha256_all_oleans_final.txt`), and that record agrees with pass 12's reused or built record, and built modules had exit 0 with no warnings or errors;
  3. all its local imports were reused.
* Copies were re-hashed: `P/sha256_reused_oleans.txt` has 492 entries, all OK.
* Compile: `tools/build13.py` ran `nice -n 10 /usr/bin/time -l lean --root=P/snap -j 1 -o … -i …` per module, in dependency order, up to 14 in parallel, with a memory guard. `LEAN_PATH` was P/build, then terras/.lake/build/lib/lean, then the packages; `LEAN_NAT_MAX_SIZE` was unset.
* Result: **581/581 exit 0, 0 errors**. Rows are in `logs/summary.tsv` and per-module logs in `logs/mod/`. Built olean hashes are in `P/sha256_built_oleans.txt` (581).
* Warnings: exactly 1, `Size532/Grid.lean:36:25: cond_false has been deprecated: Use Bool.cond_false` (the one Astra reported).
* Module stdout otherwise contains only the in-file `#print axioms`/`#check` output: Pair858.upper, four532, four852 and the 4 headlines, all `[propext, Classical.choice, Quot.sound]`.

## G. Statements (`audit/Audit13.lean`; final run `logs/Audit13b.out`: exit 0, 0 errors, 0 warnings, 280 s, 7.1 GB)
The file imports FullBounds and Four532 and then states the headlines under `open Terras Cycles`:
```lean
theorem Audit13.t98 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 98 ≤ runs p x := Suffix.runs_ge_98_at_38 hx hp hc hnt
theorem Audit13.t141 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x) (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1) (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x := Suffix.runs_ge_141_at_71 hx hp hc hreach hnt
```
t97 and t140 are the same, via `Suffix.runs_ge_97_at_38` and `Suffix.runs_ge_140_at_71` (module Four532). The file also has `t98x`/`t141x` versions with no `open` and `Nat.iterate Terras.T` spelled out.

* **Binder form.** The project's own 141 binder is exactly ours: `∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1`. Astra's `0 < m < 2^71` form is only her restatement. I proved `Audit13.reach_forms_equiv` (the two forms are equivalent) and `Audit13.t141_lt` (141 with Astra's form). Both use only the standard axioms.
* **Constants.** `T` resolves to `Terras.T` (module Terras.Basic) and `runs` to `Cycles.runs` (module Cycles.Runs), as shown by pp.all and pp.fullNames.
  * `def Terras.T n := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2`.
  * `Cycles.enters z := if z % 2 = 0 ∧ T z % 2 = 1 then 1 else 0`.
  * `Cycles.runs 0 y = 0` and `runs (t+1) y = runs t y + enters (T^[t] y)`; each is checked by `rfl`, as are the T and enters definitions.
  * Sanity: `runs 2 1 = 1` by `decide`, so the trivial cycle {1, 2} is excluded only by `hnt`.
* **Type checks.**
  * `#same_type` of each project theorem against an explicit `Nat.iterate Terras.T … Cycles.runs` type gives eqv=true for all four, and for t98 and t141.
  * `#same_type_mod_lit Suffix.runs_ge_92_at_38 Audit13.t98 92 98`: **eqv=true**. Likewise 135→141 for t141, 92→97 for t97, 135→140 for t140, and 96→98 / 139→141 against pass 12's headlines. LateBounds, which holds the 92/135 theorems, is one of the 492 base files, byte-identical to pass 12's source.
* **Bridges and kinds.** Every item below is a **theorem**, as `#kinds` shows:
  * `Trade.four532 : RunBridge.Cap 4 532 554 := toCap Run532.complete` (body eqv-checked)
  * `Trade.four852 : RunBridge.Cap 4 852 879 := toCap (Run852.complete_of_pair pair858_steps)` (body eqv-checked)
  * `Trade.pair858_steps : ∀ z, z%2=1 → z < 2^858 → FourRise.steps 2 z ≤ 867`. Its printed body is `fun z ho hs => Eq.mpr (id (congrArg (fun _a => _a ≤ 867) (Eq.symm (Trade.count_steps 2 z)))) (Pair858.upper z ho hs)`.
  * `Pair858.upper : RunBridge.Cap 2 858 867 := FiveTile.cap2_of_checkPair Pair858.check` (body eqv-checked)
  * `Pair858.check : FullModulus.checkPair 858 868 = true`, from 39 `decide +kernel` interval checks.
  * `Run532.complete : FourRise.Cap 532 554`
  * `Run852.complete_of_pair : (∀ z, … < 2^858 → steps 2 z ≤ 867) → FourRise.Cap 852 879`
  * four125, four203 and four333 (ThreeCaps), relaxed532, soundMin, Five74Cert.five74, and two_more_of_532_852 / two_more_of_trade / one_more_of_532 (DirectBounds).
  * The headline bodies are eqv to `(two_more_of_532_852 four532 four852 hx hp hc hnt).1` and `.2 hreach`.
* **Non-vacuity.** I proved `¬ RunBridge.Cap 4 532 547` and `¬ RunBridge.Cap 4 852 869` from the upstream `winner` theorems (an odd `firstWinner` below 2^532 with `steps 4 = 548`, and one below 2^852 with `steps 4 = 870`), with standard axioms. So the caps are meaningful and within 6 and 9 of attained.

## H. Axioms
* `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for t97, t98, t140, t141, t141_lt, t98x, t141x and the four project headlines. The same holds for four532, relaxed532, four852, pair858_steps, Pair858.upper, Pair858.check, cap125, cap203, Run333/532.complete, complete_of_pair, soundMin, four125/203/333, Five74Cert.five74 and two_more_of_532_852, and for the 6 positive controls.
* `#axioms_union`, a shared traversal of types, values and constructors, over **the 581 new modules** (472,559 declared constants, 602,695 visited) and over **all 1,073** (527,115 declared, 607,898 visited): axioms reached = {Quot.sound, Classical.choice, propext}, with 0 unresolved names.
* `#axioms_of_module` for FullBounds, Four532, Pair858, Size532.Complete, Size852.Complete, PureBridge, PureBuilder and Size532.Builder: 0 declared axioms and 0 nonstandard constants.
* `#all_axioms`: the whole environment has 16 axioms, all in Init (propext, Quot.sound, Classical.choice, sorryAx and the compiler-internal `lc*`/`isScalarObj`/`Quot.lcInv`). There is no `Lean.ofReduceBool` or `trustCompiler` in the environment at all.
* Pass 12's caveat holds: `#print axioms` alone is unreliable in a file with errors. Every positive file here (Audit13b, Reach13, KernelNeg13) exits 0 with 0 errors, and every module build exited 0.

## I. Negative controls
`audit/NegControls13.lean` (`logs/NegControls13.out`) contains 28 theorems, each reusing the library theorem or its exact proof term. **All 28 fail.** The file exits 1 with 29 errors; N27 produces two errors.
* These fail with clean "Type mismatch" / "Application type mismatch" errors:
  * N1, N2: 99 instead of 98 (library theorem; exact term).
  * N3, N4: 142 instead of 141.
  * N5, N6: 141 without hreach.
  * N7: hreach with 2^72 applied directly.
  * N8: the weaker 2^70.
  * N9: 98 via the 97 route.
  * N10: the 98 route fed relaxed 632.
  * N11: t98 with `T` replaced by the standard map `C3 n = if even then n/2 else 3n+1`.
  * N12, N13: 97→98 and 140→141.
  * N14–N16: Cap 4 532 553.
  * N17, N18: Cap 4 852 878.
  * N20: Cap 2 858 866 from Pair858.upper.
  * N21: pair premise at 866.
  * N22: complete_of_pair without its premise.
* N27 fails with "Unknown identifier `Collatz.RiseCaps.RiseCap.Valid`".
* These fail in the elaborator with "maximum recursion depth" rather than a clean mismatch, as pass 12 saw:
  * N19: `cap2_of_checkPair Pair858.check : Cap 2 858 866`
  * N23–N25: domains 533, 853, 859
  * N26: `checkPair 858 867`
  * N28: pair premise on 2^857
* **Kernel-only controls** (`audit/KernelNeg13.lean`, the pass-12 `#kernel_try` harness: `addDecl` straight to the kernel; exit 0):
  * Positives accepted, 8/8: pos_858, pos_858b, pos_check, pos_532, pos_852, pos_pair, and the 98 and 141 headline types.
  * Negatives rejected, 12/12, each with "(kernel) declaration type mismatch": K19, K20, K23, K24, K25, K28, K14, K17, 99, 142, 141 with 2^72 (applied directly), 141 without hreach.
  * `checkPair 858 867 = true := Pair858.check` gives **"(kernel) deterministic timeout"**. This is *inconclusive* and not a valid must-fail control: deciding it requires evaluating the whole check at H=867, which may well be true. I report it but do not count it.
* Note on 2^72: replacing 2^71 by 2^72 makes the premise *stronger*. Applied directly it is rejected (N7 and kernel), as the brief asks. It does follow by weakening, which I proved as positive control `Suffix.audit_pos141_72`, and it should.

## J. Closures of t98 and t141
* `#closure … proof`: 552,521 non-library constants, with **0 axiom constants**. The one opaque constant is terras's `Collatz.wrapped._@.Musson.FareyBigCore…_hyg.2`, which pass 12 also noted. It is an `opaque` with a kernel-checked value, not an axiom.
* The probes are true for: four125/203/333, four532, four852, pair858_steps, Pair858.upper, Pair858.check, cap2_of_checkPair, complete_of_pair, soundMin, Run532.complete, early20, sharp20, Trade.shifted, two_more_of_trade, two_more_of_532_852, Five74Cert.five74, Cycles.reach_38 and Continuation.reaches_one.
* The probes are false for: relaxed532, one_more_of_532, early18/19, RunBridge.Common, FiveCut and Five123.
* The `[statement]` closure has 5 non-library constants, none Collatz-rooted, and no Cap, Five74, Plan or reach constant. So no hypothesis of cap, Five74 or reach shape hides in the statement.
* **Cap facts used** (`#cap_facts`, non-Pi facts mentioning Cap or TripleCheck.Upper). All are **theorems**:
  * t98/t141 (13 facts): Five74Cert.cap3_74, FiveTile.cap2_74, Local74.upper, **Pair858.upper**, Quad43.upper/upper3, Quad77.upper, four125, four203, four333, **four532**, **four852**, WindowTriple.upper77.
  * t97/t140 (13 facts): the same, but relaxed532 and Triple905.upper replace four852 and Pair858.upper.
  * `#cap_facts Trade.four852` = {Pair858.upper}, and its checkPair facts = {Pair858.check}.
  * The closure of `Trade.pair858_steps` contains Pair858.upper and Pair858.check.
  * So the 858 premise of `complete_of_pair` is discharged by `pair858_steps` → `Pair858.upper` → `cap2_of_checkPair Pair858.check`, with no leftover hypothesis.
* **Reach facts** (`audit/Reach13.lean`, exit 0): these are the constants in the closures of runs_ge_98_at_38 and runs_ge_141_at_71 whose conclusion is exactly `∃ i, T^[i] n = 1`.
  * The only **unconditional fixed-range** fact is `Cycles.reach_38 : ∀ n, 1 ≤ n → n ≤ 2^38-1 → ∃ i, T^[i] n = 1`.
  * The other six are conditional lemmas whose premises are checked tables or large run counts: `Bands.pairEscape`, `Bands.tripleEscape`, `Bands.fiveEscape` (needs Five74, discharged by five74), `Suffix.pruneFromPairs`, `Cycles.reaches_of_treeK` and `Cycles.reaches_of_drops`.
  * `Continuation.reaches_one : x%2=1 → x < 2^49 → 48 ≤ count 3 x → ∃ i ≤ 711, T^[i] x = 1` is a proved theorem.
  * The only closure constant with a binder mentioning T, ∃ and 71 is `Bands.finishFive`, whose 71-bit `hreach` is an explicit binder.
  * `Trade.shifted`, `two_more_of_trade` and `two_more_of_532_852` carry the 71-bit reach only as the antecedent of their second conjunct.
  * So 2^71 enters only as the headline's explicit antecedent, and nothing in the library asserts reachability up to 2^71.
* `#foreign_check`: the only duyvt-like module name is `Cycles.MCycles` (terras). Collatz-rooted constants come from RiseSource.* and terras Musson.

## K. Costs
* Build of 581 modules: user 36,594 s plus sys 1,085 s, so **10.47 CPU-hours**. Wall 12:18:01–13:43:52 (**86 min**), at up to 14 parallel `-j1` jobs.
* By group:
  * Size852: 434 files, 7.92 CPU-h, max 2.50 GB.
  * Size532: 139 files, 2.51 CPU-h, max 1.90 GB.
  * Pair858: 124 s, 3.60 GB.
  * Four532: under 20 s CPU, 3.96 GB.
  * FullBounds: under 20 s CPU, 4.35 GB.
  * Other RiseSource (PureBridge, PureBuilder, PureKernel, Stream, StreamSound): about 0 CPU-h, at most 1.54 GB.
* Heaviest modules:
  * Size532.Fall320Part01: 505 s wall, 492 s user, 1.86 GB
  * Size852.Fall2Part001–004: 264–271 s wall, 252–259 s user, 2.5 GB each
  * Size852.Fall9 parts: about 205–215 s user each
* Peak memory: per module 4.35 GB (FullBounds). Summed RSS of concurrent leans peaked at 27.4 GB, so the machine never came near the 80 GB budget.
* Audit runs: Audit13 280 s / 7.1 GB, KernelNeg13 47 s / 5.2 GB, Reach13 18 s / 4.0 GB, NegControls13 4 s / 3.4 GB.

## What I could not check, and notes
* **The 492 base modules were not recompiled by me.** Their oleans are pass 12's, which pass 12 either compiled (128) or reused from pass 11 (364, a chain back to earlier passes). Mitigations:
  * the sources are byte-identical, and the hashes match pass 12's final record;
  * pass 12's verdict is PASS;
  * all 1,073 oleans are byte-identical to Astra's independent build.
  
  Byte-identical oleans show reproducibility, not an independent kernel replay.
* **External prerequisites were not rebuilt**: terras' prebuilt oleans (Terras.Basic, Cycles.Runs, Cycles.Reach38, Cycles.Quads, …) and mathlib. `reach_38` is trusted as the earlier passes audited it.
* **No `leanchecker` replay** of the new 581 modules was done. Pass 12 did one for the 96/139 caps. Imported oleans are not re-checked on import; the kernel check happened when each module was compiled.
* **The deleted upstream RiseCaps route and Pair858Cert were not examined.** They are not needed, because the native pair premise is proved by Pair858.
* **Sharpness was not checked**: whether 867, 554 or 879 are optimal. Only the upper bounds matter, and they are proved. The non-vacuity checks show the caps are within 6 and 9 of attained.
* **N26 is inconclusive** (kernel timeout), as explained in I.
* **Audit tooling fix.** The inherited pass-11 helper `#same_value` used `ci.value?` without `allowOpaque := true`, so the first run reported "has no value" for 5 theorem bodies (`logs/Audit13.out`, 5 errors). I fixed the helper and reran (`logs/Audit13b.out`: exit 0, 0 errors). The rest of the output is identical. This was a tooling issue, not a project issue.
* **Shell accident while drafting.** An unquoted heredoc made zsh run backticked words from Lean doc comments as commands, including `open Terras Cycles`. macOS `open` then reported that the files did not exist; nothing was opened and no file outside P was touched. I regenerated the affected comments.
* **Paper wording.** As pass 12 noted, the paper must not say "no metaprograms": RiseSource uses term and command elaborators. They are benign and their outputs are kernel-checked.

## Key paths (under P)
* Report: `REPORT.md`
* Tools: `tools/{closure13.py, provenance13.py, escape_scan13.sh, classify13.py, build13.py, summarize13.py, run_lean_file13.sh, poll12.sh, wait12.sh}`
* Logs: `logs/{closure_all.txt, new_mods.txt, provenance13.txt, escape_scan.txt, classify.txt, driver.log, summary.tsv, build_summary.txt, wait12.log, audit_runs.log, Audit13.out, Audit13b.out, NegControls13.out, KernelNeg13.out, Reach13.out, mod/*.out|*.err}`
* Audit files: `audit/{Audit13.lean, NegControls13.lean, KernelNeg13.lean, Reach13.lean, Helpers13.part, Extra13.part, Main13.part, prov/*.diff}`
* Hashes: `sha256_reused_oleans.txt` (492), `sha256_built_oleans.txt` (581). The manifest `FullBounds.sha256` hashes to 4ca0213a….
