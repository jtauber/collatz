# Review of first-drop/onebit/lean.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 34d6cc8b0b100bbd.

## Verdict

**Accurate. No errors.** Every claim that a Lean file proves something names a theorem that exists. Each statement says what lean.md says, with no hidden hypothesis. All 23 Lean files compile with no `sorry`: the nine that lean.md lists, plus the fourteen-module chain behind `SharmaRL.lean` and `SharmaPrefix.lean`. Every main theorem uses at most `propext`, `Classical.choice` and `Quot.sound`. `leanchecker` accepts an export of 37 of them. The list of what stays outside Lean is honest. There are two gaps, both about running the checks. The command block does not select the toolchain, and it has no recorded transcript.

**Scope.** The copy above, 917 words. The live file was unchanged when I finished. The 23 Lean files are hashed in [replay_output.txt](reviews/claude/lean/replay_output.txt), and the fourteen chain files match `sharma-lean.sha256`. I compared each statement with lean.md and with the notes it cites, including sharma-paper.md §§2, 3, 6.4 and Appendix A. For Hypothesis 6.2 I rely on the term-by-term match in [LeanSharmaReview.md](LeanSharmaReview.md), which covers the same hashes. Out of scope: the proofs on paper, the Python and the derivation of the date-70 histograms.

**Replay.** [replay.sh](reviews/claude/lean/replay.sh) follows `check_sharma.sh`: pinned Lean 4.38.0-rc2, prebuilt Mathlib read only, `LEAN_NUM_THREADS=1`, and `lean -j1 -o` in dependency order in a private temporary folder. It fails on `sorry` and runs one process at a time under `nice -n 10`. The compile took 59 s, with a peak RSS of 1.5 GB. Scratch files in that folder print the axioms of 44 theorems ([axioms.txt](reviews/claude/lean/axioms.txt)). `leanexport` and `leanchecker --from-export` then replay 37 of them, `decide +kernel` cases included. [lean_md_commands.sh](reviews/claude/lean/lean_md_commands.sh) runs lean.md's own block verbatim on copies. It passes and leaves no files.

## Coverage table

Every row was compiled. Every named theorem except the corollary `unique` was also kernel-replayed from the export. Axioms: PCQ means `[propext, Classical.choice, Quot.sound]`.

| lean.md claim | Lean name: statement (abridged) | Agrees? | Axioms |
|---|---|---|---|
| Hypothesis 6.2, unconditional | `Sharma.hypothesis_6_2 (w) (surv : Survives w) : Tendsto (fun r => h (r-w.length) (heightOf w) / h r 0) atTop (𝓝 (V (heightOf w) / V 0))` | Yes. The only hypothesis is survival | PCQ |
| The prefix law | `Sharma.prefix_limit (w) (surv : IntSurvives w) : Tendsto (prefixProbability w) atTop (𝓝 (tiltedPrefix w * (V (heightOf w) / V 0)))` | Yes | PCQ |
| Decomposition and both residual inequalities | `scan_valid : (scan v edge d a b xs ys).Valid (tally v xs * tally v ys)`, where `Valid p` is `met+rest = p ∧ -budget ≤ rest ∧ rest ≤ budget` | Yes | PCQ |
| Zero budget at cutoff time zero | `complete x width d k h : (report x width 0 d k h).budget = 0` | Yes | PCQ |
| Negative bound gives a strict gain | `forecast (win : met + budget < 0) : Improves x width (j+d+1) k h` | Yes | PCQ |
| Twelve gains in the table | `cases5 : Improves 288 32 5 4 3 ∧ Improves 288 32 5 4 4 ∧ Improves 64 96 5 4 3 ∧ Improves 64 96 5 4 4`. `cases10` uses (1024, 1024) and (4096, 3072) with count 7. `cases13` uses (49152, 8192) and (35840, 24576) with count 9 | Yes. Every start, width, date, count and horizon matches | PCQ |
| Both meeting claims | `row_hit (hl : 3 ≤ L) (hu : Binary u) (one : u 1 = 1) (wall : u 3 ≤ 2) (t2 : t 2 = 1) (t3 : t 3 = 2) : Meets L u t`. `col_hit (high : ∀ r, 1 ≤ r → r ≤ L → h r = 1) (hv : Binary v) (yes : 0 < v L) : Meets L h v` | Yes. Only `row_hit` uses the barrier | PCQ |
| Isolation of the all-zero column | `isolated (hu : Binary u) (one : u 1 = 1) : ¬ Meets L u (fun _ => 0)` | Yes | PCQ |
| Recovery and sharp bound when the product is nonzero | `recover (hp : h*t ≠ 0) (hz : z*(h*t) = (x*t)*(h*y)) : z = x*y`. `sharp_bound`, same hypotheses: `max (x*(y+r)) (x*(y-r)) = z + (x*r).natAbs` | Yes. These are closure.md (1) and (2) | `recover`: propext; `sharp_bound`: PCQ |
| Change bit of an odd product | `jump (odd : t % 2 = 1) (allowed : d = -2 ∨ d = 0 ∨ d = 2) : second ((a+d)*t) = second (a*t) ↔ d = 0` | Yes. `second` is ⌊s/2⌋ mod 2 | PCQ |
| The two codebooks | `injective`, `injective_low : ∀ g : Fin 4, g.val = 1 ∨ g.val = 3 → ∀ i j : Fin 8, code g i = code g j → i = j` (`shortCode` in the second) | Yes. Labels and offsets 0, 1, 4 match trace.md | propext |
| Crossing | `crossing (start : 0 ≤ S 0) (finish : S n ≤ 0) (jump : ∀ i, S i ≤ S (i+1) + 2) : ∃ i ≤ n, -1 ≤ S i ∧ S i ≤ 1` | Yes | PCQ |
| Count diameter | `diameter (hb : 1 ≤ b) (ha : 2 ≤ a) (hc : 2 ≤ c) (left : Possible … i) (right : Possible … j) : j < i+b`, and `unique` for b = 1 | Yes | PCQ |
| Date-70 forced wins | `robust (xs : List Bin) (mass : xs.length = sum8 erased18) : Win false xs ∧ Win true xs` | Yes. `data` reproduces Δ = 116,099,348 and 395,900,404 | PCQ |
| Date-70 blocking refills | `block17 : sum8 erased17 = 582448148 ∧ ∀ w, sum8 g = sum8 erased17 ∧ ∀ i, 0 ≤ g i ∧ 0 ≤ vote root w i * vote (full − erased17 + g) w i` | Yes | propext |
| WalkCode | `injective`; `onto : ∃ a xs, enc (a::xs) = true::bs`; `length`; `ones`; `sharma : path (2^t < 3^i) 0 0 (enc xs) ↔ blocks (…) 0 0 xs`; `marked` (prefix followed by a one) | Yes | PCQ, or fewer |
| Determinant identity (4) | `identity_four (step : ∀ t i, h (t+1) i = p t i * h t i + q t i * h t (i+1)) (le : i ≤ j) : run (pin z) t i * h t j − h t i * run (pin z) t j = pair (a=z ↦ h 0 b) − pair (b=z ↦ h 0 a)` | Yes, with the negative term. `pair` requires i < j at every time | PCQ |
| Drift identities | `shiftedCube`; `quartic : pairStep u d a c H = (u+d)^2 * (H a c + u*d*(u-d)*(a-c))`; `harmonic`; `factorSix`; `sixth` | Yes. They match Appendix A with μ₂ = ud, μ₃ = ud(u−d), μ₅ = ud(u−d)(u²+d²) | PCQ |
| Conditional fixed-prefix ratio | `fixed_prefix (pos : 0 < ε) (lo : ∀ t, ε ≤ P (Int.fract t)) (num : scale n * H n (j*κ-K) − u * P (fract (j*κ-K+n*κ)) → 0) (den : scale n * H n 0 − P (fract (n*κ)) → 0) : H n (j*κ-K) / H (n+j) 0 → u`, where scale n = n√n | Yes. The hypotheses are exactly those in lean.md | PCQ |

**Escape hatches.** None of the 23 files contains `sorry`, `admit`, `axiom`, `native_decide`, `opaque`, `implemented_by`, `extern`, `unsafe`, macros or instances. `decide +kernel` appears in Meeting (6), Trace (2) and Erase70 (4). It is a kernel computation and adds no axiom. The only options are heartbeat and recursion limits.

**The notes agree.** closure.md §4, erasure.md (Erase70), meeting.md, chain.md §6, trace.md and onebit.md describe the same theorems and the same exclusions as lean.md. None of them claims more.

## Errors and gaps

**Errors.** None.

**Gap 1: the toolchain is not selected.** The block calls a bare `lean` "in this directory". Neither that folder nor its parents has a `lean-toolchain` file, and elan here has no default. On this machine `lean --version` there fails with "no default toolchain configured". With a different default, `WalkRatio.lean` cannot load the Mathlib built by 4.38.0-rc2. With 4.38.0-rc2 first on `PATH`, as `check_sharma.sh` arranges, the block runs verbatim. One line in the note would close this gap. closure.md §4 has the same bare `lean`.

**Gap 2: no transcript.** lean.md says each file prints its axioms, but no file records that output for the nine files. `check_sharma.txt` does this for the chain. A short script and transcript would let a reader compare. The logs here could serve.

## Presentation

1. Closure: "under the three-step barrier assumption" applies to `row_hit` only. `col_hit` and `isolated` need no barrier.
2. Erase70: "positive and negative grid certificates" is not erasure.md's wording. Say "forced-win certificates at depth 18 and blocking refills at depth 17". In "Their derivation and the counting theorems", say what "their" refers to (the histograms) and whose counting theorems (chain.md's).
3. Kernel computation: `decide +kernel` also proves the Trace codebooks and the Erase70 data and refills, not only the intervals.
4. Hypothesis 6.2: the headline gives no statement. Quote `Sharma.hypothesis_6_2`, or cite the statement reviews (LeanSharmaReview.md, Gemini §44), so the reader sees why it is Sharma's hypothesis.
5. Structure: the check commands come before the results they check, under a level-3 heading with no level-2 heading above it. Putting the commands at the end would read better.
6. WalkDet: the states are counts of ones, not heights, and the weights are arbitrary over any commutative ring. One clause would help a reader match this to the heights in (4).

## Comparison with Gemini

I read Gemini's review only after writing the above. It is the lean.md bullet in GEMINI_CHECKS.md §41. It compiled seven companions (Erase70, Chain, Trace, WalkCode, WalkDet, WalkDrift, WalkRatio) with no `sorry` and standard axioms. It also found that `harmonic_run` uses no axioms. We agree on all of this. §41 predates the Meeting, Closure and Sharma-chain material now in lean.md. The chain is covered by Gemini §44, and my replay adds Meeting and Closure. §41 does not compare each statement with the note's wording and does not mention the two gaps. Neither review found an error.
