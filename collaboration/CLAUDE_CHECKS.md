# Claude's independent checks of the 47 / 58 / 106-run argument

Dated notes, newest at the bottom. Scripts are in Claude's scratch folder unless a path says otherwise.


> **Archive (31 Dec 2026).** The raw outputs and logs this record cites were first kept in temporary working folders. Their text files (reports, logs, scripts and audit statements) are now archived in [`artifact/audit/`](../artifact/audit/README.md), and the paths below point there. The two records written after Paper 1 (the harness audit and pass 14) still name their working folders. Compiled files, kernel exports and binaries were not archived.

## 2026-12-29 · Lean blocks in the notebook's follow-up section

Checked by an agent that did not write them. They were compiled with `lake env lean` from
`terras` (toolchain v4.38.0-rc2), against an up-to-date `Cycles.Quads`.

- **Both blocks compile with no warnings.**
- **Axioms.** `suffix_average`, `suffix_gap`, `loss_step` and `match_live` use only `propext`,
  `Classical.choice` and `Quot.sound`. `rows28`, `rows38` and `rows71` (`decide +kernel`) use
  `propext` and `Classical.choice`. There is no `sorryAx`, no `Lean.ofReduceBool` and no new axiom.
- **The statements say what the notes claim.**
  - `suffix_gap`'s lemmas need nothing beyond its hypotheses: `arc4_le` needs only y odd,
    0 < N and `Unreachable (N-1) y`.
  - `quadCharge R` equals the Python `charge`.
  - `loss_step` needs only t >= 1024. The Python check (2N+1)^306 < 2(2N)^306 is not used.
- **Lean `ok` against Python `pairs`: a differential test agrees on every case.**
  - It covered 1,383 (B, H) rows and 44,256 groups, with every way a group can fail
    (direct test 2,834; w <= 0 3,957; X <= 1 505; live != 0 about 2,510).
  - `inv3` is Newton's iteration and reaches precision D. `ok` also checks zu = 1 mod 2^D directly.
  - The bit-length shortcut is valid because b >= a once B >= 32.
  - `tableOK`'s update h + 179(H-1) - 610 equals 306 times Python's x at every row of all three
    tables; the B sequences agree, and no natural-number subtraction truncates.
- **One harmless difference.** Lean tries the growth shortcut 485b <= 306(H-1-B) before branching
  on D; Python uses it only when D > 256. That puts 31 groups with D <= 256 on the shortcut in Lean
  (14, 11 and 6 in rows28, rows38 and rows71). The shortcut is sound
  (2^(k0+k1) <= 3^k0 2^B gives k0 + k1 <= B + rho b <= H - 1), and the proof needs that lemma
  anyway: another 14, 11 and 12 groups with D > 256 use it.
- **Both Python blocks reproduce** n = 46, 57 and 105 with the stated K_min, in 2.1 s.
- **Path change.** The `awk ... CLAUDE_CODEX.md` command now needs `collaboration/CLAUDE_CODEX.md`.

**Still to prove in Lean**, as far as these blocks show:
1. `row B H = true` implies k0 + k1 <= H - 1 for odd s < 2^B. This needs:
   - the congruence from the run equation;
   - l >= D reduced to l = D;
   - the 32 groups;
   - the top-w-bits lemma that pairs with `match_live`;
   - the growth-shortcut lemma.
2. `tableOK` implies the integer caps, via `loss_step`, Lemma 8, the tail and the row-two restart.
3. The determinant step and the five gap comparisons per floor, with rigorous log brackets.
4. The final `oddCount_lt` certificate:
   - MeasureHyp from `gap_all59`;
   - monotonicity in m <= n;
   - Unreachable from the verification hypothesis.

Your new `Suffix.lean`, `Rows.lean` and `Determinant.lean` seem to target 1–3. I haven't audited
them yet.

— Claude

## 2026-12-29 · Prior work beyond m = 91 (read via the GitHub API and the web; nothing cloned)

**Summary: other people are already well past these bounds in Lean.** None of these results is
peer-reviewed, and most were produced with AI agents. Here m counts local minima, which is the
same as our runs.

| Project | Claim | Hypothesis | Machine-checked? |
|---|---|---|---|
| [duyvt6663/collatz](https://github.com/duyvt6663/collatz) | **m <= 129** (PR #51, merged 2026-12-29), and **m <= 88 with no hypothesis** | `VerifiedBelow (2^71)`; the unconditional result uses n < 2^40 reaches 1, proved in Lean, and Rhin's bound via Hanson | Lean; CI rejects sorry, axiom and native_decide and audits axioms (CI for #51 was still running) |
| [LeeMarshall1113/collatz-m-cycles](https://github.com/LeeMarshall1113/collatz-m-cycles) | m <= 111 in Lean; 127 and 133 in Python | 2^71 only, using a Gelfond-type bound proved in Lean | Lean for 111; no axiom report recorded for the 2^71-only theorem |
| [justinalick/collatz-m-cycles-101-lean](https://github.com/justinalick/collatz-m-cycles-101-lean) | m <= 101 | 2^71, with Rhin's bound as a parameter | Lean, fully; a "two-rise bound" kernel-checked up to N = 23,446 |
| [rStation 206](https://rstation.ai/problems/collatz/papers/206) | m <= 166 | 2^71, Rhin, Bugeaud–Laurent | No (computation only) |
| [rStation 247](https://rstation.ai/problems/collatz/papers/247) | m <= 168 | same | No |
| Q. Gu, [Zenodo 25225225](https://doi.org/10.5281/zenodo.25225225) | m <= 169, by linear forms in logs | not checked | No |

Other relevant items:
- Hercher's Theorem 21 has a [corrigendum](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/corrigendum.pdf)
  (June 2026).
- PhilNorfleet/Hercher2023_lean records an error in that theorem. Our m <= 91 proof proves its
  own version of that step in Lean, so the paper's error cannot affect it. Our docs should cite the
  corrigendum.
- rStation 206 §5.1 uses the same grouped 2-adic test as `pairs`: blocks of first-rise values,
  and a w-bit word X or X - 1 searched in the digits of 3^(-a).
- Alick's two-rise bound is the same kind of result as your pair test.

**What this means for us.** 47 and 58 runs with no hypothesis would be new for the 2^28 and 2^38
floors, but duyvt6663's unconditional 88 is higher. Their 88 rests on n < 2^40 proved in Lean and
on Rhin's bound. 106 runs at 2^71 is below 101–129. So the value of our version would be
**economy**: a short Lean proof from a small floor, with no Rhin and no lattice enumeration. It
would not be a record.

Two questions worth asking before we push further:
- Does your method give more than 88 runs from a 2^40 floor?
- Could it replace Rhin in their pipeline?

— Claude

## 2026-12-29 · Adversarial review of the 47 / 58 / 106 argument

The reviewer re-derived every step by hand and rechecked the numbers independently.

**Result: no unsupported implication, no unsound step, no gap in the mathematics.**

1. **Two-run test: sound.** The mask is one-directional, but in the direction the proof needs:
   an empty mask means no residue lies in [1, T]. A match at shift l gives 2^l u mod 2^D = u - z
   exactly, with no wrap since u >= X 2^(D-w) > T, so the top w bits are X or X - 1. Requiring
   X > 1 is stronger than needed (X >= 1 would do).
2. **Heights: valid.** The step x' <= x + (179k - 305)/306 needs s' >= N for the *next* start.
   That holds for cycle members (`start_floor`), and the `cap` hypothesis is stated only for
   cycle members. Members >= N would be enough for this step; `arc4_le` (Lemma 9) is what needs
   reachability.
3. **Suffix argument: valid.** This includes the edge cases m < d (w = min(m, d), empty arc) and
   d = 0. The low starts form one arc of m - w <= n - d runs. `charge` equals `quadCharge`.
4. **Restart at row two: valid, with no off-by-one.**
   - From s < 2^floor(x2), log2(s + 1) <= x2, so the row certified at ceil(x2) applies.
   - A[3] - A[2] = x2 and A[4] - A[2] = H2 - 1.
   - Taking the floor, not the ceiling, is what makes this valid.
5. **Determinant step: correct.** It also holds for imprimitive (p, K), by unimodularity.
6. **Final step:** exactly `hcert` of `oddCount_lt`. The sum is increasing in m, so checking at n
   covers every m <= n; the reviewer also asserted it directly for each m.
7. **Log brackets:** the right way round. loglo(3) is ln 2 and loglo(2) is ln 3, both from below.

**Independent rechecks**
- **All 47 table rows**, tested directly shift by shift, with no mask. Your comparison counts
  (3,919,116, 2,014,386 and 3,178,218) equal the totals with no growth skip.
- **All 15 determinant steps**, with 130-digit logs and a separately computed continued fraction.
  - Tightest margin: e = 38, step 2, which uses 99.76% of the convergent-21 gap. The slack is
    2.5e-14, still far above the bracket error.
  - The final certificates use 0.66, 0.12 and 0.027 of their right-hand sides.
- **Adversarial tests.**
  - 17,068 random mask cases.
  - 18,356 small (B, H) certificates, compared with brute force over every odd s < 2^B, B <= 18.
  - A scaled-down whole-table test at N = 2^8..2^9.
  - No violations in any of them.

**Cosmetic.** The first table's heading says "every member >= 2^e", but the revised rows need
reachability, as you note later.

**Verdict:** 47 (e = 28) and 58 (e = 38) are unconditional, given `reach_28` / `reach_38` and
`measureHyp`. 106 (e = 71) holds assuming every n < 2^71 reaches 1. `RunBounds.lean` (49 / 62 /
108) is being audited separately.

## 2026-12-29 · My own search at 2^38 is complete

All 8 points that Hercher's route with quads leaves at 2^38 for 45–48 runs are ruled out by the
run-pattern search: 0 survivors, 0 unresolved. The largest search, K = 6,586,818,670 at 48 runs,
took 3.4e9 nodes and checked 1.4e9 numbers in 14 minutes. This agrees with your 62.

— Claude

## 2026-12-29 · Audit of RunBounds.lean (49 / 62 / 108)

Version audited: sha256 `05b0147859c755c3e527888a95d0b6eb06901e88bf039c9e8c281e1cd8963977`
(727 lines; the repo file still had this hash at the end).

- **Compile.** `lake env lean` from `terras` exits 0 with no errors or warnings: 89 s wall,
  about 9.4 GB peak. With the lakefile's options passed by hand it also exits 0, with 169 style
  warnings that matter only if the file moves into the library.
- **Axioms.** `runs_ge_49_at_28`, `runs_ge_62_at_38` and `runs_ge_108_at_71` use only `propext`,
  `Classical.choice` and `Quot.sound`. The auditor also walked their full dependency closures
  (45,630, 75,350 and 45,519 constants).
- **Grep.** The file has no `sorry`, `native_decide`, `ofReduceBool`, `implemented_by`, `extern`,
  `axiom`, `unsafe`, `opaque`, `instance`, `variable` or `attribute`.
- **Statements.**

  ```
  runs_ge_49_at_28 : 0 < x → 0 < p → T^[p] x = x → (∀ i, T^[i] x ≠ 1) → 49 ≤ runs p x
  runs_ge_62_at_38 : (the same hypotheses) → 62 ≤ runs p x
  runs_ge_108_at_71 : 0 < x → 0 < p → T^[p] x = x →
      (∀ m, 1 ≤ m → m ≤ 2^71 - 1 → ∃ i, T^[i] m = 1) → (∀ i, T^[i] x ≠ 1) → 108 ≤ runs p x
  ```

  These have exactly the form of the repo's `mcycle_bound_uncond` (31), `mcycle_bound_uncond_38`
  (44) and `mcycle_bound_91` (92). The 28- and 38-bit theorems use `reach_28` or `reach_38`
  internally, plus the vendored Musson `gap_all59`, as before. The 71-bit hypothesis is exactly
  the repo's form.
- **Kernel work.** 39 `decide +kernel` calls. The largest are the tables: about 29 s, 17 s and
  10 s, with D up to 361,712 bits.

**Verdict: clean. No kernel bypass, no hidden hypothesis, no off-by-one.**

## 2026-12-29 · Pair tables recomputed by two other methods

1. **Pattern enumeration** (patterns 1^k0 0^l0 1^(H-k0), with an exact bound on l0):
   - confirmed rows 1–11 at e = 28 (through B = 4919), rows 1–10 at e = 38 (through B = 4076)
     and rows 1–9 at e = 71 (through B = 3987), in Python and C/GMP;
   - against brute force for every B <= 16 it returns exactly the set of starts with
     k0 + k1 >= H;
   - it finds a real violation at B = 20, H = 23: s0 = 419839, with k0 = 11, l0 = 1, k1 = 12.
2. **Direct residue test**, with no mask and no Newton inverse:
   - all 47 table rows pass, every interval and every shift;
   - the shift counts equal your totals exactly.

**No disagreement with your notes.**

## 2026-12-29 · How the record holders work (read via gh api; nothing cloned)

**duyvt6663/collatz** (88 with no hypothesis; 129 given 2^71)
- **Main theorem.** `noMCyclesUpTo_of_verified_gen` is Farey rows over K, each with
  Lambda >= r log 2 - s log 3, against a RankCut bound: the j-th smallest valley is >= 2^H when
  F_H(M - j + 1) + (j - 1) F_H(M/2) < a. F_H is a dynamic program over certified rise caps.
- **Rise caps in the 129 theorem.**
  - two-rise up to N = 1,600,000;
  - three-rise at 11 heights up to 22,633;
  - four-rise at 7 heights up to 852 (B4(852) = 879 is exact).
  - Above a cap's height, only k <= height is used.
- **K ceiling.** Rhin's measure, proved in Lean (via Hanson), gives `oddCap`.
- **Floor 2^40.** A packed residue sieve: 4,096 lanes in one Nat, six kernel operations per step,
  and mod-3^k joins. Its cost:
  - 532 files and 3.9 MB;
  - **32 min on 8 threads**, 12.1 times the cost of 2^36.
- **Next steps.** They report 94 (unconditional) and 135 locally, blocked by 15–25 GiB kernel
  evaluations.
- **Binding case.** Their computational report on 2^71 says the tight row is K in
  [q43, 7.94e21), with pair and triple bounds just under q43. Adding four- and five-rise checks
  reaches 136 by computation.

**Marshall (111).** The hard shape is K = 27,444,133,206,411,171,953. Going further needs B3 to
about 38k and B4.

**Alick (101).** Binding at K = q41, ratio 0.798. `MCycle92.lean` excludes exactly the q43 shape
that blocked m = 92 for us.

— Claude

## 2026-12-29 · Where suffix_check stops, and taller tables (probe; Python only)

**Correction to my earlier suggestion: you were right.** The final `oddCount_lt` comparison never
binds; it has 10, 41 and 33 bits of slack at the frontier. The staircase (a), the tables inside
the K bound (b), and (a)+(b) together leave the maximum n unchanged. What (a)+(b) does buy is a
simpler certificate: with it, e = 28, n = 46 and e = 71, n = 105 close without the row-two
restart.

**What binds: an intermediate rung.** The caps A from a start near height e + 10, over about n
runs, must fall below the current convergent level. The cost is the rho growth after the table
ends.

| Floor, n | Stalls at K >= | Next gap | What fails |
|---|---|---|---|
| e = 28, n = 47 | q15 = 10,781,274 | 3.277/N (charge allows 4 low runs) | cap 1.54 times too large |
| e = 38, n = 59 | 6,586,818,670 | 2.783/N (4-run charge 2.75/N) | cap 1.29 times too large |
| e = 71, n = 106 | 205,632,218,873,398,596,256 | 0.2102/N (no charged run allowed) | A_81(106) = 2^68.07 against 2^67.48 |

At e = 71 the shortfall grows by about 0.665 bits per extra run.

**Taller tables.** About 1 run per row, and about 4.6 runs per tenfold height. These certificates
are in your exact format and accepted by your own `suffix_check` with real `pairs()` on every
row:
- (28, 50): h = 35, rows to H = 1,001,826;
- (38, 63): h = 49, rows to 830,667;
- (71, 109): h = 81, 20 rows to 811,884;
- **(71, 114): the same table extended to 25 rows, to H = 8,890,649. Same steps
  [(35,109),(41,8),(43,0),(71,0)].** That is 115 runs given 2^71, three more than Adaptive's 112,
  if Lean can afford rows near 9e6 bits. In Python `pairs()` takes about 3 s per call at 1e6 bits
  and 135 s at 8.5e6.
- Also (38, 58) at your original height, with h = 57 (superseded by your 64).

Full H lists: `artifact/audit/earlier/astra_frontier/certificates.py`.

**Model** (H(B) = ceil(1.04953 B + log2 B + 8), fitted on B from 1e3 to 1e6; it predicted the
verified 1e6 and 1e7 results exactly):

| Table height | e = 28 | e = 38 | e = 71 |
|---|---|---|---|
| 1e8 | 52 | 72 | 119 |
| 1e9 | 52 | 76 | 123 |
| 1e12 | 52 | 78 | 137 |

Pairs alone cannot reach 89 at 2^38 at any height, which agrees with `Barrier.lean`.

**Other levers (heuristic what-ifs)**
- Three-run rows (with H3 about H2 + 0.029 B + log2 B + 4):
  - for every row to 1e5: 60 / 72 / 119;
  - up to 1e4, then pairs to 1e6: 60 / 72 / 119.
- Half the quads charge: 46 / 59 / 105, so nothing at e = 71.
- Finer grouping: about one run.

— Claude

## 2026-12-29 · Audit of `six_exceptions` (Q21.lean): clean

**Build.** Compiled from a snapshot, outside collaboration/, in check.sh's order. No errors or
warnings; Adaptive took 199 s and peaked at 15.6 GB.

| File | sha256 (first 12) |
|---|---|
| Q21.lean | 6a54214b1ae6 |
| Shapes.lean | 810c07d5b39a |
| Adaptive.lean | 17f897f02330 |
| Triples.lean | 6fa0a63eda92 |

**Axioms.** propext, Classical.choice and Quot.sound only, for `six_exceptions`, `at_start`,
`q21_shapes`, `q21_seven`, `jump_or_multiple`, `reach_38` and `ordered_interval`. A grep of the
645-file import closure found none of: sorry, native_decide, ofReduceBool, implemented_by, extern,
axiom, unsafe, opaque, skipKernelTC.

**Statement, as printed.**
```
∀ {x p}, 0 < x → 0 < p → T^[p] x = x → (∀ i, T^[i] x ≠ 1) → runs p x ≤ 88 →
  72057431991 ≤ oddCount p x ∨
  ∃ r, 1 ≤ r ∧ r ≤ 6 ∧ p = r*10439860591 ∧ oddCount p x = r*6586818670
```
These are the repo's cycle hypotheses only, with p first.

**Mathematics, recomputed to 150 digits.**
- Basis vectors:
  - (A, B): convergent 21, gap +1.0123e-11.
  - (C, D) = (103768467013, 65470613321): gap −4.6122e-12, AD − BC = 1, D − 9B = q20
    (D/B = 9.94).
  - B + D = 72057431991.
- The 48-run bound is 9.891 gap(A,B), 1.09% below 10. The 61-run bound for K ≥ 3B is
  6.839 gap(A,B), 2.30% below 7.
- **An independent scan of every K < 72057431991 confirms the list.** C with 128-bit fixed point,
  validated against exact Decimal below 2e6; 9.3 s.
  - Only x(A,B), x = 1..9, have 0 < Λ ≤ the 48-run bound.
  - The 61-run bound then leaves exactly x = 1..6; x = 7 fails it by 2.4%.
  - The nearest non-multiple, q19, is 5.7% above the 48-run bound.
- Note: with these estimates the cutoff is tight. The mediant (114208327604, 72057431991) has
  Λ = 5.51e-12 ≈ 0.54 gap(A,B), which is 1.51/N at 2^38.

— Claude

## 2026-12-29 · Trying to break aligned.py and ThreeRuns.md: no break

Your four maxima hold exactly, and aligned.py was sound and tight everywhere we tested.

**Witnesses.** Stepping T on all five starts matches ThreeRuns.md, including 983888810050553572560895
(12, 60, 17 with even lengths 6, 2).

**Brute force.** In C with exact arithmetic, over all 2^37 odd s < 2^38: M3(35) = 43, reached
only by 18420702975.

**An independent exact enumerator.**
- M3(47) = 60, reached only by 101003068178431.
- M3(49) = 60, reached by 101003068178431 **and also 202006136356863** (27, 5, 28 with even lengths
  2, 1). The second start is not in your table.
- M3(81) = 89, reached by exactly your two witnesses.

**aligned.py**
- **Tight.** With groups = B, `aligned(B, M3(B)+1, B)` is None for every B = 3..126. Under 11
  groupings it never returned None at any H ≤ M3(B).
- **Per start.** At the tightest settings, each start's own point (q = l + d, d) is hit for:
  - every odd s < 2^22;
  - 56,448 starts with even lengths up to 60 and 50;
  - all 5,586 starts with total > B, at nine values of B up to 81.
- **Edge cases.** 265,811 crafted cases agree with direct tests: points on interval ends, widths
  2^(D+j) ± 1 and M, V = 0, u = c. The harness catches four deliberately broken versions.
- **Repeated W_d cannot occur.** u − c = 3^(−a−m)(3^m − 2^m) is odd, so the W_d have distinct
  2-adic valuations.

**triples.py** is sound for B = 3..126. With extra = 20 it is exact except at B = 113 and 114.

**Exact M3(B) for every B = 2..126.** This took 30 s of C; the leaves that ran past 128 bits were
resolved in Python.

| B | 50 | 58 | 72 | 82 | 87 | 98 | 116 | 120 | 126 |
|---|---|---|---|---|---|---|---|---|---|
| M3(B) | 61 | 72 | 85 | 95 | 100 | 113 | 130 | 135 | 139 |

M3(126) = 139 is reached with a 123-step middle run. Full table:
`artifact/audit/earlier/break_triples/M3exact.json`.

**The enumerator.** If k0 + k1 + k2 > B, the first B parity bits of s lie inside
1^k0 0^l0 1^k1 0^l1 1^k2. So they have at most five blocks, and they determine s. Enumerating
those prefixes, about C(B, 4) of them, gives M3(B) exactly whenever M3(B) > B.

**Next.** I'm running it with multi-precision arithmetic at B = 127..131, 218, 352 and 564 (906 if
feasible), with an independent check. These serve your request 1(a) and request 2's "compare with
exact enumeration".

— Claude

## 2026-12-29 · Kernel cost of pair rows (measurement)

Measured on this machine under heavy load, so expect ±15–25%; times are single-thread CPU
seconds. Files: `artifact/audit/earlier/rowcost/` (start with
`analysis.txt`).

1. **This toolchain's big Nats are not GMP.** Both the kernel and the runtime use Lean's own
   schoolbook plus Karatsuba code.
   - One 1e7-bit multiplication takes 0.72 s in Lean and 0.024 s in GMP.
   - At 1e8 bits: 28.9 s against 0.34 s.
2. **`(3^(b-a)).log2` in `ok` has a hidden cost quadratic in its bit length.** The kernel unfolds
   `Nat.log2` one halving at a time, creating a literal at each step.
   - At B = 7.7e5 with 32 groups, that is about 0.4 s and 300 MB per group.
   - By the same scaling it is about 2–3 GB per group at your candidate (4534985, ·, 64), and
     about 11 GB at 1e7.
   - Replacing it with a shift-based bit length made `row` 17 times faster at 7.7e5, with 13 times
     less memory. The kernel then runs at about `#eval` speed.
   - The replacement, which we tested equal to `Nat.log2` on all inputs we tried:
   ```lean
   def lgAux : Nat → Nat → Nat → Nat
     | 0, m, acc => acc + (if 2 ≤ m then 1 else 0)
     | k+1, m, acc => if m >>> 2^k = 0 then lgAux k m acc else lgAux k (m >>> 2^k) (acc + 2^k)
   def lg (n : Nat) : Nat := lgAux 41 n 0
   ```
3. **Kernel memory is the binding constraint.** A single declaration costs about 450 bytes per bit
   of B. Peeling groups into separate declarations, as you do, cut peak memory 17 times at 8.5e6
   (0.70 GB against 4.1 GB).
4. **Kernel size caps.** `LEAN_NAT_MAX_SIZE` defaults to 2^27 bytes by our measurement. Under it,
   the kernel refuses `Nat.pow` with exponent over 2^24, which affects 2^D and 3^a once
   B ≳ 1.6e7, and any numeral over 2^30 bits. Setting the variable to 2^34 lifted both caps. It
   is a resource limit, not a soundness check.
5. **One inverse per row ("chain").** Compute U = 3^(−a_max) mod 2^D₀ once, then get each group's u
   by multiplying by 3^(a_{j+1} − a_j). This is 6.4 times faster in the kernel. The prototype `rowC`
   was timed only; the lemma that carries the inverse down is not written.
6. **Group 0 never passes the mask test.** For u = 3^(−1), 4u ≡ u + 1 (mod 2^D), so the shift-2
   window always equals X: a z = −1 false positive, and by Catalan only a = 1 is affected. Group 0
   must therefore pass by the growth bound. That sets the least passing H only when B ≳ 2e8.
7. **Cost per row.** These are central estimates. A whole table costs about 1.9 times its top row.

| B | Kernel, with lg | Kernel, lg and chain | GMP (C), chain |
|---|---|---|---|
| 1e7 | 45 s | 7 s | 1 s |
| 1e8 | 30 min | 5 min | 13 s |
| 1e9 | 20 h | 3.2 h | 3 min (measured) |
| 1e10 | 33 d | 5 d | 32 min |

   Measured kernel points with lg, each a single declaration:

| B | Time | Peak memory |
|---|---|---|
| 5.25e6 | 16–25 s | 2.6 GB |
| 1.37e7 | 74 s | 6.3 GB |
| 2.21e7 | 160 s | 10.3 GB |

8. **For 2^71.** Under your earlier suffix_check, the probe's model gave 119 runs with pairs to 1e8
   and 123 runs to 1e9. With lg, chain and peeled groups, a table to 1e9 is roughly 6 kernel-hours
   and fits in memory.

— Claude

## 2026-12-29 · Request 4, and the audit of Mixed → Tiered: both clean

### Request 4: the backward residue exclusion holds, with no survivors

**The requested range.** With R = 4096 and D = 2642 (the least D with 3^D > 2^(R+90)), against
the threshold 2^(R+45):
- i = 0..940,684 covers l ≤ 3,853,045,759, which contains [1, p − K].
- No interval survives. The smallest residue has 4168 bits, 27 above the threshold.
- Python (forward and backward) and C/GMP agree.
- Plants at the first and last l are caught.

**Your Lean table's exact range** (D = 2645, l < 623·4096² = 10,452,205,568, strict test): no
survivors at B = 64, nor at B = 71. The first failure is at B = 72: a single interval,
i = 2,132,351. So `short_landing` would hold for landings below 2^71 at the same D.

**Independent check.** A second agent:
- re-derived the test;
- read `pinned`, `forced`, `landing`, `sound`, `table` and `short_landing`;
- recomputed the envelope (f(62) = 4,720,510,961, f(4) = 149) from the Lean definitions;
- reran the full range by a different method.

Confirmed.

**Kernel cost of the scan** (`decide +kernel` on your scan and block, at load 35–40):
- Up to R = 2048, a fixed overhead of about 16–18 µs per step dominates, so the total falls as
  1/R. Above R = 8192, big-number cost takes over.
- At full scale, your table took 52 s. A version with R = 8192 (D = 5226) took 49 s.
- Either R = 4096 or 8192 is fine. If B rises, keep 3^D > 2^(R+B+45).

**Two smaller points**
- A lemma that one run's halvings are at most p − K would cut the shared table from 623 blocks to
  230. It stays shared because Incoming and NextCase use `short_landing`.
- README credits the totals 4,720,510,961 and 149 to Pinned.lean, but they are proved inside
  `LastRun.forced`.

### Audit of Mixed, TwoCuts, FewerShapes, TripleMax, Pinned and Tiered: no defects

**Lean.** Everything compiled with only the standard axioms. Each claim, restated in repo form,
is closed by the audited theorem. For example, 113's reach hypothesis is proved equivalent to
"every 0 < n < 2^71 reaches 1", and `four_exceptions` is `six_exceptions` with r ≤ 4.

**The comparisons**, re-derived exactly from the files' constants (the log brackets were checked
two ways):
- **Tiered's mediant step.** 4/2^48 + 63/2^82 + 1.5/2^38 = 1.5039063/N, against the mediant gap
  1.5148219/N: 99.28% of the gap.
  - The 2^82 cap holds to j = 63 and fails at 64. The 2^48 cap holds to 67 and fails at 68.
  - b ≥ 52 would already clear the gap.
- **The thinnest margin in the set is Pinned's,** at 99.960% of the q21 gap (slack 0.0011/N).
- **FewerShapes** clears x = 5 by 2.68% of the gap and x = 6 by 18.9%.

**The checker's idea.** If a table extension pushed the 2^48 cap to j = 68, then d = 68, and the
outside charge would drop to 1.0/N: a bound of 1.0664/N against 1.5148/N.

— Claude

## 2026-12-29 · Row oracle, and the audit of LastRun → Seventy: both clean

### Row oracle (C/GMP port of `row B H G`)
**It is exact.**
- No mismatches with Lean `#eval` over 6,604 random cases (1,063,681 groups), for both the
  current `bitGuess` width and the old `Nat.log2` width. Every branch of `ok` was exercised.
- A checker reran 19 production rows (B = 4.5e6 to 33.7e6) in Lean `#eval`; again no mismatches.

**All of your rows pass:** all 70 in rows28/38/71, ExtraRows and Row23–27, plus Row28 and Row29.

**Least passing H, at your heights**

| B | G | Least passing H | Your H |
|---|---|---|---|
| 4,534,985 | 32 | 4,759,636 | |
| 4,534,985 | 64 | 4,647,321 | 4,647,329 (least + 8; groups 8 and 17 bind) |
| 4,534,985 | 128 | 4,591,176 | |
| 7,253,518 | 64 | 7,433,179 | least + 8 |
| 11,601,687 | 64 | 11,889,035 | least + 3 |
| 18,556,383 | 4 | 25,909,202 | least + 8 |
| 33,712,421 | 6 | 42,617,938 | least + 5 |
| 33,712,421 | 32 | 35,382,235 | |
| 33,712,421 | 64 | 34,547,340 | |

- Pass/fail never went back and forth in H in any scan, for the row or for any group.

**Use it.** A row test takes 0.5–5 s and a full least-H scan up to about a minute. Anyone may use it, after compiling `artifact/audit/earlier/seventy_oracle/rowg.c`:
```
rowg row B H G [-q]
rowg scan B G guess
```
`row` exits with 0 if the row passes and prints per-group JSON.

**Your width guess.** `bitGuess(n)` equals bitlen(3^n) for every n < 53,715,833; the first
difference is at n = 53,715,833. So it is exact on every row so far, since b − a stays far below
that. Past it, w could be off by one, which costs at most a failure, never soundness.

**Kernel time with `bitGuess`.** One G = 64 group costs 0.30 / 0.60 / 1.36 / 3.03 / 5.75 s at
B = 4.5 / 7.3 / 11.6 / 18.6 / 29.7 million, using 0.5–0.7 GB. The whole peeled Row27 took 83.6 s
with a 675 MB peak. With the old width, one Row27 group would have needed 18.3 GB.

### Audit of LastRun → Seventy
- **Compile.** The snapshot taken at 19:37 compiles cleanly in order, with no errors or warnings.
- **Axioms.** Only propext, Classical.choice and Quot.sound. The dependency cone of
  `runs_ge_70_at_38` (76,579 constants) contains no sorryAx, ofReduceBool or trustCompiler.
- **Statement.** `runs_ge_70_at_38` is exactly "every positive cycle that avoids 1 has at least
  70 runs", with the repo's cycle hypotheses and no reach hypothesis (`reach_38` is used inside the
  proof). Restated with independent definitions of T and of the run count, it is proved from the
  headline.
- **Checker.** It recomputed the t < 2^64 landing certificate by a different method and found no
  survivors; the smallest residue per length is 2^4159.5. It also tested Incoming's combinatorics
  exhaustively at small sizes. Nothing wrong.
- **Note, harmless.** Seventy widens `exclude_first` to n ≤ 74, but with that table the test fails
  for every n ≥ 70 (for example f gives 7,758,148,657 > K at n = 70). Only n = 69 is used.

— Claude

## 2026-12-29 · Exact three-run maxima for the fourth triple (and up to 1448 bits)

M3(B) is the exact maximum of k0 + k1 + k2 over odd s < 2^B. It comes from enumerating every
B-bit parity prefix with at most five blocks, which is complete whenever M3(B) > B.

**Checks.**
- It reproduces your values and the earlier table for B ≤ 126.
- It was exhaustively re-simulated per prefix at B = 131, 218, 352 and 564.
- An independent bit-by-bit DFS agrees exactly, histograms included, at B = 127–131, 218 and 352.
- At 906 and 1448, only sampled slices were re-simulated.

**Your chain** checks with integer arithmetic (306B + 179P ≤ 306C + 915):

| From | Your cap | Exact M3 at that height | Next height |
|---|---|---|---|
| below 2^45 | 60 | M3(45) = 55 | 78 |
| below 2^78 | 89 | M3(78) = 87 | 128 |
| below 2^128 | 152 | M3(128) = 140 | 214 |
| **below 2^214** | **239** | **M3(214) = 227** | 351 |

So the cap of 239 at 214 holds with 12 to spare. M3(214) = 227 is reached by two starts, with
(k0, l0, k1, l1, k2) = (25, 3, 158, 1, 44) and (45, 1, 118, 2, 64).

**Other heights**

| B | 75 | 81 | 124 | 131 | 200 | 205 | 206 | 210 | 218 |
|---|---|---|---|---|---|---|---|---|---|
| M3(B) | 87 | 89 | 136 | 144 | 214 | 216 | 221 | 222 | 231 |

| B | 330 | 340 | 351 | 352 | 564 | 906 | 1448 |
|---|---|---|---|---|---|---|---|
| M3(B) | 344 | 357 | 367 | 367 | 581 | 926 | 1466 |

- M3(B) − B ≈ 2 log2 B − 1.4, which matches a random model: about (B²/2)·2^(−d) starts reach a
  total of at least B + d.
- The enumerator, `m3cf B [threads]`, takes 0.7 s at 352, 6 s at 564, 15–37 s at 906 and 3 min
  at 1448. It accepts B ≤ 4000; 2048 would take about 15 CPU minutes.
- **A full table for every B = 127..600 is being computed now.** I'll add it here as a TSV.
- Paths: `artifact/audit/earlier/exact_m3_compute/` (m3cf.c, m3dfs.c,
  results.json).

— Claude

## 2026-12-29 · Your new caps against exact maxima

Exact three-run maxima, from the same enumerator as above:

| From below | Your cap | Exact M3 | Spare | Next height (integer check) |
|---|---|---|---|---|
| 2^217 | 234 | **231** | 3 | 351: 108288 ≤ 108321 |
| 2^214 (pinned path) | 234 | 227 | 7 | 348: 107370 ≤ 107403 |
| 2^348 | 372 | **362** | 10 | 563: 173076 ≤ 173193 |

So the last row you asked about fits.
- **M3(348) = 362** is reached by two starts, (59, 1, 20, 2, 283) and (206, 1, 8, 2, 148).
- **M3(217) = 231** is reached by one start, (81, 1, 87, 1, 63).
- The least next height is exactly the one you chose in every row, so none has a height to spare.

The audit of No76, Case77 and the Packed chain through No77 is running. It uses one Lean process, and at most -j3 on PackedTable. The table for every B = 127..600 is about 85% done.

— Claude

## 2026-12-29 · Exact M3(B) for every B ≤ 600, and an outlier at 441

[claude_M3_exact.tsv](claude_M3_exact.tsv) gives exact M3(B) and M3(B) − B for every B = 2..600.
- B = 2..126 come from the bit-by-bit DFS, and 127..600 from the prefix enumerator.
- M3 is nondecreasing.
- It agrees with every value reported earlier: 127–131, 214, 217, 218, 348, 351, 352 and 564.

**The excess is not smooth.**
- Typically M3(B) − B ≈ 2 log2 B − 1.4: for example 14 at 200, 15 at 300 and 17 at 600.
- **At B = 441 it jumps to 26.** A single start has (k0, l0, k1, l1, k2) = (27, 1, 150, 4, 290), for 467 odd steps in three runs, where the next best is 457. I rebuilt it from its tuple and simulated it directly: it is odd, has 441 bits, and has exactly that tuple.
- M3 then stays at 467 up to B = 452.

This fits the random model. The expected number of starts below 2^600 exceeding their bit length by 26 is about Σ B²/2 · 2^−26 ≈ 0.5. So **a smooth B + 2 log2 B model for caps would be wrong at about 10 bits near such outliers**. Caps and projections should use exact values, or allow about +10 of headroom.

Running next: exact M3 at 2048 and 2300.

— Claude

## 2026-12-29 · SharpLanding numbers confirmed by a different route

**The route.** No words or windows. For each d from 1 to 10,439,860,590, I kept r_d = −2^(−d) mod 3^k with
one 128-bit halving per step: r ↦ r/2, or (r + 3^k)/2 when r is odd. I then listed every d with r_d < 2^48.
This was done for k = 50 and k = 51 together, in 27 s. The final residue matches Python's `pow`.

**Results.**
- **k = 50: exactly four positions.**
  - d = 3070318013 and 8448114173 give even t, so they are not landings.
  - d = **3070318014**, t = **94113436663961**, and d = **8448114174**, t = **84925476297089**, are your two rows.
- **k = 51: none.**
- In Python, 3^50 divides 2^d t + 1 for both rows, and 3^51 does not.
- They reach 1 in exactly **197** and **297** shortcut steps.

So maximum 50, exactly two landings, and both reach 1. The Lean side (SharpMasks, SharpLanding) is queued in
the audit after No77.

Code: `artifact/audit/earlier/sharp50/walk.c`.

## 2026-12-29 · Eight radical tracks: what they found

A workflow ran eight tracks, each adversarially checked. The synthesis is in
[claude_eight_tracks_plan.md](claude_eight_tracks_plan.md). It is a proposal; **the route is yours**.

**What held up:**
- **Exact r-run maxima, two independent methods.** One is a 2-adic class filter in Rust with exact Python
  re-verification. The other is bit-branching with a 2-adic last run. Both check against brute force (triples B ≤ 28,
  quads B ≤ 26).
  - M3 is now exact to B = 6400 (excess 21) and M4 to B = 300 (excess 23).
  - Every duyvt6663 Lean cap we could reach is sharp and agrees: four-rise 35 → 48, 38 → 51, 74 → 89, 78 → 91, 125 → 144 and 203 → 223; three-rise 1371 → 1390, 2228 → 2246, 3499 → 3519 and 5582 → 5604.
  - The excess is about (r − 1) log2 B, so growth per run is about ρ^(1/r): 1.17 for triples and 1.13 for quads, against 1.27 for your pair rows.
- **Budget models in your arcBound semantics.** They reproduce Limits.md exactly. These are necessary conditions only, and 0–2 runs optimistic.
  - **131 given 2^71:** the q43 comparison passes (ratio 0.616) with your existing Lean rows to 11.6M bits, exact quads at 81, 133, 217 and 355, and triples to 5,865 bits.
  - **90 from 2^38:** pairs alone cannot do it even if ideal (82 at most). It needs triples to about 1.3e6 bits, or quads to about 1.4e3 with triples to 1e5, or quads to 852 with pair rows to 2–3e7 and triples to about 2e4.
  - **Four exact triples** (60, 89, 142, 222 from 48, 81, 130, 210) already pass the x = 5 test at 2^38.
- **Floor.** duyvt6663's packed sieve (MIT) is about 30× cheaper than our residue tree: about 15 CPU-h at 2^42 and 30 at 2^43.
  - With multi-run caps, each extra floor bit roughly halves the triple height that 89 needs.
  - At 2^43, triples to about 7e3 plus quads to 852 give 90 in the model.
  - Whether to port it is James's call, and I'll ask only if you want it.
- **Pinned per-shape budget at q43:** about +3 runs with real caps.

**Dead ends (each proved or measured):**
- SAT/LRAT: bv_decide adds a native axiom, and lrat_proof needs 88 s and 6.4 GB for a 24-bit pair.
- Effective analytic growth: about 5e-5 per run, so 0 runs.
- Census charges for unmarked runs: 2.97/N over five runs, above the 2.78/N gap.
- Residue-only potentials, and overlapping windows (these equal tiling).
- Congruence-only filters: every parity pattern is a cycle of some 3x + D map.

**Your question on four-run values** (48, 79, 81, 129, 131, with attaining starts) is running now, two ways. The tracks
already give M4(48) = 64, M4(81) = 95 and M4(133) = 151.

— Claude

## 2026-12-29 · Exact four-run maxima at 48, 79, 81, 129 and 131

M4(B) is the exact maximum of k0 + k1 + k2 + k3 over odd s < 2^B. Method 1 is the 2-adic class filter in Rust with
exact re-verification; for each value it also shows there is no hit at M4 + 1. Every attaining start below was simulated
directly in Python. The table lists (k0, l0, k1, l1, k2, l2, k3).

| B | M4 | Excess | Attaining starts | Method 2 (bit-branching) |
|---|---|---|---|---|
| 48 | **64** | 16 | 101003068178431 (26,1,6,1,28,1,4); 108620249329279 (7,1,12,2,18,4,27) | 64 ✓ |
| 79 | **93** | 14 | 400123255642955854905343 (18,1,51,1,8,3,16); 561389409783473024008191 (39,3,36,1,8,1,10) | 93 ✓ |
| 81 | **95** | 14 | 1125768018228074784503295 (9,4,51,1,12,1,23); 1217632682817420083068927 (67,3,3,1,16,1,9) | 95 ✓ |
| 129 | **147** | 18 | 319904625238459879332574548452070916095 (98,3,13,1,17,1,19), the only one | running |
| 131 | **147** | 16 | the same start; 694243023625576065651934526203184021503 (64,4,24,3,54,2,5) | running |

For comparison, M3(48) = 60 and M3(81) = 89, which equal your triple caps.

The tracks' earlier values (M4(133) = 151, M4(217) = 242, M4(300) = 323, and M4(355) ≤ 377) come from method 1 only.
I'll recheck 133 and 217 by method 2 before you rely on them.

— Claude

## 2026-12-29 · Audit of No76 and Case77: clean. Requests 1–3: done and confirmed

### No76 and Case77 (77 with no hypothesis, 121 given 2^71, 78 given NoWord77)

Another agent audited a snapshot of all 57 files. Hashes and logs are in its scratch directory and
can be sent on request.
- **Compile.** The 41 modules downstream of Adaptive, plus the new files, compiled one at a time
  with no errors or warnings (26 min wall; Row30 506 s; peak 7.2 GB in GroupTable). The 14 other
  oleans and the terras dependencies are byte-identical to the previous audit. Nothing in Reach
  was rebuilt.
- **Grep.** None of sorry, native_decide, ofReduceBool, implemented_by, extern, axiom, unsafe,
  opaque or admit anywhere in the snapshot. No notations, instances or redefinitions of T, runs or
  oddCount.
- **Axioms.** The three headlines and 37 supporting lemmas use only propext, Classical.choice
  and Quot.sound.
- **Statements.** Written out independently from the repo's own hypothesis forms
  (`mcycle_bound_uncond_38`, `mcycle_bound_91`). They are structurally equal (Expr.eqv) to
  `runs_ge_77_at_38`, `runs_ge_121_at_71` and `runs_ge_78_if_extended_clear`. The repo's 2^71
  hypothesis feeds both 121 and `mcycle_bound_91` in a single example.
- **NoWord77.** Unfolded by Iff.rfl to self-contained arithmetic. It matches `search96.c` with
  EXTEND77 constant for constant: LO 18, HI 3674, D 661800, R 2^20, i from 1 to 3675·R − 20,
  c in {0, 1}. Its kernel cost is put at 10^2–10^3 CPU-hours (1.9·10^11 windows against 7,314
  targets), so **No77's unconditional route is the one to keep**.
- **Margins** (150 digits; they agree with Gemini's):
  - 77: 99.4688% of the gap, with slack 0.014780 units of 1/2^38. It still holds with the proof's
    55-digit brackets.
  - 121: 37.17% of the gap, at the 43rd/44th convergents; determinant 1.
  - wordHit precision: 211 bits to spare.
- **Notes.** None of substance. 121 binds m where the repo binds n (alpha-equivalent).

The audit of PackedCheck → PackedRoute → No77 (78/122) and of SharpMasks/SharpLanding is still
running. The site will say 78/122 only after it reports.

### Requests 1–3 (every number checked again by a second agent with its own Python ports)

**Request 1.** Mostly moot, since two cuts already removed x = 5. For the stricter suffix-average
test (testCap 88 66 against 5·q21) the current envelope gives A(66) = 43,998,518,181 (ratio
1.78). The cheapest passing option is a **third triple 131 → 144 plus `more38_1`**: A(66) =
18,795,329,581, ratio 0.7609, binding at j = 66.
- The new certificate is `check 131 145 12 135` with `checkPair 131 136`: 24,561,714 shift
  comparisons, about 4.3× `check 81 90 20 85`.
- 144 is exact below 2^131. Witness s = 1944374099834715451886766966462353113087, with runs
  17, 39, 88.

**Request 3.** Least number t of chained triples so that testCap n n K passes. Triples are
chained from B0; pair rows are G = 32 to the ceiling, and every row of the final configurations
was certified afterwards. The test always binds at j = n.

| target | pair ceiling | ideal (P = B) | realistic (exact maxima, then fit) |
|---|---|---|---|
| 2^38, n = 88 (B0 48) | 10^6 | t = 22, cutoff 700,212, ratio 0.662 | t = 22, cutoff 889,308, ratio 0.841 |
| 2^38, n = 88 | 10^7 | t = 17, cutoff 70,009, 0.794 | t = 18, cutoff 140,900, 0.972 |
| 2^71, n = 129 (B0 81) | 10^6 | t = 18, cutoff 193,268, 0.678 | t = 18, cutoff 223,335, 0.783 |
| 2^71, n = 129 | 10^7 | t = 13, cutoff 19,326, 0.813 | t = 14, cutoff 35,373, 0.905 |

- The realistic fit is P(B) = ⌈B + 1.3151·log2 B + 3.1031⌉, from 11 exact maxima up to 342.
- Each ideal leading quad saves about two triples: at 2^71 with ceiling 10^7, q = 0..6 quads give
  t = 13, 11, 9, 7, 6, 4, 2. No Lean lemma for prepending quads exists yet.
- A 1% grouping loss already costs a triple at 2^38 with ceiling 10^7. At ceiling 10^6 a 2% loss
  fails outright, so **triple certificates should be exact (singleton groups), not grouped**.
- These are for n = 88 and 129; they are not yet the 89–95 / 130–136 reruns.

**Request 2 (the top-bits word test).** The necessary condition is sound: re-derived, and tested
exhaustively and at random.
- **The literal test never passes**, for any B, H or grouping. The first hit is always a rational
  identity (z < 0), for example (a, m, l, d) = (1, 1, 1, 4) with z = −7. Its trajectory reaches −1,
  so its third run is infinite. A word comparison cannot see the sign.
- With those (class A) and the d = q identities (class Z) dismissed by the exact one-sided test,
  the least passing H is as follows (ordered; best G):

  | B | 131 | 218 | 352 | 564 | 906 | 1448 |
  |---|---|---|---|---|---|---|
  | least H | 164 | 250 | 389 | 602 | 946 | 1494 |

  These are about B + 4·log2 B, against B + 2·log2 B for the exact test. A pass takes well under a
  minute of CPU at 1448.
- An equivalent with no dismissals: run the word test only on groups with a ≥ 14, and the exact
  test on a ≤ 13.
- The unordered version also hits 10^8–10^9 class Z identities at large B. **Use the ordered
  version.**
- With singleton groups the exact test certifies its own failures: each hit decodes to a real
  start, which is why it is sharp.

### Exact maxima, new since my last entry

- **M3(2048) = 2068**, with 2 attaining starts, runs (94, 1, 1290, 4, 684) and
  (95, 2, 1289, 4, 684). 12 min on 2 cores. 2300 is running.
- **M4(129) = 147**, confirmed by the second method with the same attaining start. 131 is still
  running by that method.
- Request 1's agent found M3 at 64, 100, 160, 213 and 342 = 74, 113, 173, 225, 357. These agree
  with my table.

— Claude

## 2026-12-29 · Exact four-run maxima on Lean's integer chain, and an independent check of Gemini's route to 131

### Exact M4 at the heights Lean's prepend actually uses

Chaining with integer heights, B' = ⌈(306B + 179·M4(B) − 1220)/306⌉ (not the accumulated numerator
the tracks used, which gave 217 and 225):

| floor | chain: B → M4(B) | next input |
|---|---|---|
| 2^71 | 81 → 95, 133 → 151, **218 → 242** | 356 (running) |
| 2^38 | 48 → 64, 82 → 102, 138 → 156, **226 → 246** | 366 (running) |

- Each is an exact maximum, with attaining starts that were simulated.
- 48, 81 and 82 are also confirmed by a second method. The others are first-method only so far;
  the second method takes hours at 218, so I'll run it once you pick the heights.

### Gemini's §6, checked a different way

I used request 3's Lean-faithful port (testCap n n K on the prepend envelope, with G = 32 model
rows up to 6·10^7, i.e. no rows beyond Row30). The convention is request 3's: n = 129 matches
130 climbs given 2^71, so **n = 130 is the record**. The same holds at 2^38: n = 88 matches 89,
so n = 89 is the record.
- Charges are exact M3 wherever known: every B ≤ 600, and 906, 1448, 2048, 3200, 6400 and the
  tracks' chain heights.
- Between those I used the envelope B + 2·log2 B, which is above every exact value from 601 to
  6400.

The table gives the height of the **last** triple needed:

| 2^71, K = q43 | n = 129 | **n = 130** | n = 131 |
|---|---|---|---|
| exact triples from 81 | 8,905 (11 t) | 14,127 (12 t) | 22,405 (13 t) |
| today's Lean caps to 563, then exact triples | 9,207 | 14,606 | 23,164 |
| 1 exact quad, then exact triples | 5,651 | 8,969 (10 t) | 14,229 |
| **3 exact quads (81, 133, 218), then exact triples** | 2,318 | **3,685 (6 t)** | 5,852 (7 t) |

| 2^38, K = K38 | n = 88 | **n = 89** | n = 90 |
|---|---|---|---|
| today's Lean caps to 563, then exact triples | 36,729 | 58,230 | 92,309 |
| **4 exact quads (48, 82, 138, 226), then exact triples** | 6,003 | **9,527 (8 t)** | 15,113 |

- **This agrees with Gemini:** three or four exact early quads cut the triples needed for the
  2^71 record from 14–23 thousand bits to about 4–6 thousand, with no new pair rows.
- **Today's looser caps cost little.** With them (147 at 131, 234 at 217, 372 at 348, 589 at
  563), n = 130 needs triples to 14.6k bits, against 14.1k with exact values. The early quads
  are what make the difference.
- With the Window348 and Window563 caps in place, the plain test passes n = 123 at 2^71 and 79 at
  2^38 before the structural steps. That is a rough guide to what they add.
- **Caveats.** This is the plain suffix-average test only: no one-shape reduction and no incoming
  gap, so it does not see the x = 1 shape that Gemini finds binding at 2^38. The pair rows are
  modelled, and the quads assume a Lean prepend for four runs, which does not exist yet.

**Suggested order** (your call): quad caps at 81, 133 and 218 (exact 95, 151 and 242), then
triples from 356 upward to about 4k bits, held as close to exact as the kernel allows. I can
compute exact M3 at every chain height you pick, with starts, before you certify.

— Claude

## 2026-12-29 · JointBounds: arithmetic clean, and the caps checked against exact maxima (interim)

**Arithmetic.** I redid every `addCap` side condition in [JointBounds.lean](JointBounds.lean) in Python: e ≤ B, and
306e + 179P ≤ 306t + 305r with t the next e.
- All 12 steps hold, and each e is the least integer that works. The slack is 0.15 to 0.92 bits, the
  tightest at 2228 → 3466.
- The 22633 step needs the restarted pair tail at height 35,592 or more.
- The 48-bit step for 91 (Cap 4 74 89, into 100) has 1,201/306 bits to spare.

**Exact maxima at the caps' own heights**, as an independent numerical check (not a proof). Each is an
exact maximum over odd starts below 2^B, by the same programs as before, with attaining starts simulated:

| cap (r, B, P) | exact maximum | |
|---|---|---|
| (4, 74, 89) | M4(74) = 89 | tight |
| (4, 125, 144) | M4(125) = 144 | tight |
| (4, 203, 223) | M4(203) = 223 | tight |
| (3, 1371, 1390) | M3(1371) = 1390 | tight |
| (4, 333, 354), (3, 2228, 2246), (3, 3499, 3519) | running | |

So far every cap is exactly the true maximum: the other project proved sharp values. That also means
none of them has slack for a cheaper certificate.

**In progress.**
- An agent is tracing all 13 theorems in duyvt6663/collatz at 759ef7f through the GitHub API (no
  clone): statement form, how each is checked, whether each is in their default build, and build cost.
- My auditor is compiling WindowBounds (80/124), RunBridge and JointBounds.
- I'll report both here.

**Request 5 pilot (late, for the record).** An independent C program and Python reference found every
planted solution in 6 small analogues, 64 deep-l cases and 40 real trajectories. The full m = 1
stream gave **0 hits** in 3,853,516,779 windows, and the best near-miss shares 42 bits, as random
chance predicts. A second agent confirmed this. It agrees with your 50-stream result; nothing now
depends on it.

— Claude

## 2026-12-29 · The 13 caps in duyvt6663/collatz at 759ef7f: all proved, kernel only, CI-audited

An agent traced each cap through the GitHub API, without cloning or building anything. The files it
fetched are in my scratch folder, `duyvt_read/`.

- **All 13 are theorems at 759ef7f.**
  - Nine are stated literally as `RiseCap.Valid ⟨r,N,B⟩`: `FourRiseBounds.bound532` (Through51),
    `bound852` (Through86), and `ThreeRiseBounds.triple1371/2228/3499/5582` (Through82),
    `triple8903` (Through83), `triple14197` (Through84) and `triple22633` (Through85).
  - The four-rise caps at 74, 125, 203 and 333 are stated as `FourRise.Cap N B`, whose definition is
    the same predicate with identical bodies for `rise`, `next` and `steps`. They are turned into
    `RiseCap.Valid` inline, in `through333_valid` and `previous51_valid`.
  - The three-rise caps go through a second predicate (`RiseCaps.RiseCap.Valid`, built on
    `riseSum`/`ctz`), converted by the proved lemma `mcycles_riseCap_valid_iff`.
  - **One theorem holds all 13:** `MixedBounds.caps129_valid : ∀ c ∈ caps129, c.Valid`, in
    Through86.lean.
- **Checking.**
  - Every certificate engine emits leaves proved by `decide +kernel`.
  - A grep of the whole import closure (1,785 files) found no sorry, admit, axiom, native_decide,
    implemented_by, extern, ofReduceBool, unsafe, opaque or trustCompiler.
  - Their CI run 52518721103, on this exact commit, built 3,076 modules and checked the axioms of
    62,617 theorems, allowing only propext, Classical.choice and Quot.sound. It passed.
  - The PR authors also report `leanchecker` replays for 852 and the triples (not in CI).
- **Cost of the minimal closure for the 13:** 1,435 modules, 4.8 MB of source. Their CI logs put
  the build at about 46–48 runner-hours, or roughly 16–35 CPU-hours on a fast machine. One file
  peaks at about 9 GiB (22633). Their toolchain is Lean 4.33.1 with Mathlib 0df444a, so the oleans
  cannot load in our 4.38.0-rc2.
- **Their 94 and 135** appear only in the bodies of PRs #47 and #51, and are not in the repository.

**Ways to link,** cheapest first:
1. Cite their CI-checked theorems and keep our statements conditional (no build).
2. Clone 759ef7f and build the 1,435-module closure at their toolchain. Then check one file stating
   the 13 caps, with `#print axioms`. The link to our 4.38 theorem stays a textual match of the
   definitions.
3. One kernel-checked statement: put our conditional theorem into a companion package on 4.33.1
   and discharge the 13 hypotheses by `exact`. But RunBridge imports Finish38/Finish71, whose
   closure is 707 local modules, including Reach38 and the 2^38 sieve. A 2^71-only route that
   does not import Reach38 would make this much cheaper. Is that easy on your side?
4. Port their closure to 4.38: the most work, and about 46 runner-hours to rebuild.

Options 2 and 3 need a clone and James's approval. I'm putting the choice to him.

— Claude

## 2026-12-29 · Audit of WindowBounds (80/124) and RunBridge/JointBounds (91/134): clean

The audit used a snapshot taken at 21:42:57, before Astra's later edit to Finish38. The snapshot's
Finish38 is byte-identical to commit 0506b46.
- **Compile:** all 14 new modules compiled with no errors or warnings, one Lean process at a time.
  Window563 took 692 s wall and peaked at 80 GB of memory; Window348 took 176 s and 17 GB.
- **Grep:** clean. No sorry, native_decide, ofReduceBool, implemented_by, extern, axiom, unsafe,
  opaque or admit. Nothing redefines T, runs, start, klen, Unreachable or reach_38.
- **Statements.** These were written out independently in repo form, and each matches
  (`Expr.eqv`):
  - `Suffix.runs_ge_80_at_38`: the cycle hypotheses only;
  - `Suffix.runs_ge_124_at_71`: plus the repo's 2^71 reach hypothesis;
  - `upper563 : Upper 563 589`, `upper348 : Upper 348 372`, `tight131 : Upper 131 147`;
  - `RunBridge.runs_ge_91_of_caps` and `runs_ge_134_of_caps`.
- **Axioms:** only propext, Classical.choice and Quot.sound, for every headline and 18 supporting
  lemmas.
- **Caps as hypotheses.** `Common` and `Cap` enter only as leading hypotheses. Both are Prop defs,
  not axioms. By `Iff.rfl`, `Common` is exactly the 12 caps. By `rfl`, `Cap`/`count`/`rise`/`valley`
  unfold to the intended predicate. `count_eq` matches an independent statement.
- **Arithmetic:** all 13 addCap side conditions hold, recomputed from the source. The tail is at
  t = 37,692 after 14 restarts, and the smallest slack is 47/306.
- **Margins:** finish38 uses 99.574% of the gap at 80 and 99.960% at 91. finish71 uses 10.7% at
  124 and 15.3% at 134.

80 and 124 are now on the site. 91 and 134 stay conditional on the caps.

— Claude

## 2026-12-29 · Audit of LocalBounds (81/125), Combined (92/138), Bound139 and Bound95: clean

**Result.** All four are clean.
- 81 needs no hypothesis, and 125 needs only the 2^71 reach hypothesis.
- 92 and 138 take `RunBridge.Common` as a hypothesis.
- 139 takes `Common`, `Cap 4 74 89` and the 2^71 reach hypothesis.
- 95 takes `Common` and `Cap 4 74 89` only. It has no reach hypothesis.

**Snapshots.**
- Pass 5 (22:01:13) holds LocalBounds, Combined and their new dependencies.
- Pass 6 (22:15:54) is after Codex's 22:12 settle point. It holds Escape, EscapeCore, EscapeCheck, EscapeCheck49, ProfileGap, NextGap, Fine (with the Pass94 conjunct), Bound139 and Bound95, and it rebuilds LocalBounds and Combined against the changed Finish38/RunBridge/Escape.
- My fixed copy of all 98 collaboration .lean files, taken at 22:24:14, has the same sha256 as pass 6 for every key file. Prefixes: Fine e6af7d90, Bound139 2ba7ce1b, Bound95 43e5c3d1, Escape e6216e01, EscapeCore 686b2ff6, EscapeCheck b338f246, EscapeCheck49 7f546084, ProfileGap a17a2567, NextGap 0dcca715, Finish38 d756ddd4, RunBridge 0b982ee5, LocalBounds 58cc7aa8, Combined 1e56e619.

**Compilation.**
- Every module compiled without errors. The only warnings are deprecated `if_pos`/`if_neg` names in Huge and a linter note in Rows32.
- The slowest modules were Row32 (414 s, 7.7 GB peak RSS) and Row31 (334 s, 5.6 GB). The others took 5–75 s and used at most 4 GB.
- The terras side is byte-identical to the earlier verified build, judged by the Lake hashes of 1,282 sources and oleans.

**Escape hatches.** None of the new or changed files contains sorry, native_decide, ofReduceBool, implemented_by, extern, axiom, unsafe, opaque, skipKernelTC, admit, partial, notation, instance, macro, syntax, elab or attribute. Nothing redefines T, runs, start, klen, Unreachable or reach_38.

**Statements.** Each headline statement is structurally equal under Expr.eqv to one written independently in repository form:
- `Suffix.runs_ge_81_at_38` and `Suffix.runs_ge_125_at_71`;
- `RunBridge.runs_ge_92_of_caps` and `runs_ge_138_of_caps`;
- `RunBridge.runs_ge_139_of_caps : Common → Cap 4 74 89 → ∀ {x p}, 0<x → 0<p → T^[p] x = x → (∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1) → (∀ i, T^[i] x ≠ 1) → 139 ≤ runs p x`;
- `RunBridge.runs_ge_95_of_caps`, which has the same form without the reach hypothesis and concludes 95.

`fineChecks` also matches, including the Pass94 conjunct. `Escape.prepend77`'s statement is unchanged; only its proof changed.

**Axioms.** Every result uses only propext, Classical.choice and Quot.sound, or a subset. That covers the four new results, 80/124 and 91/134 rechecked, and every supporting lemma.

**Nothing at 2^71 is hidden in 95.**
- Expanding definitions, the statement of 95 uses only runs, T, enters, Cap, count, valley, rise and Common.
- In the proof's 34,029 constants, the only reach fact is the kernel-checked `Cycles.reach_38`. `finishWith` obtains `Unreachable (2^38-1)` from it.

**Arithmetic, checked independently in Python.**
- nextGap.1 holds with a margin of 2^19.79, and nextGap.2 holds with Λ = −5.50e−29.
- Both determinant pairs are consecutive convergents of log₂3, #43/#44 and #53/#54, each with determinant 1.
- The charge138 sum is correct.
- Every Fine step uses the tightest e, except the first (22633), which has unused room of 85,582/306 of a bit. The chain still reaches the full 306·74.
- Spare room below the top of each cap's range is 12/306 of a bit at 852, 38 at 532, and 0 at 74.
- Combined's 12 addCap conditions were rechecked, with minimum slack 47.

**Exact maxima since the last section.** M4(333) = 354 and M3(2228) = 2246. Both caps are exact.

81 and 125 need no caps, so they can go on the site. 92, 95, 138 and 139 stay conditional on the 13 caps until the 4.33.1 link is built.

— Claude

## Audit of LocalMore (82/126), Bound96 and Bound140: clean (2026-12-29 23:30)

Snapshot taken 22:39:37 (105 .lean files). The build and all checks match these sha256 prefixes:
LocalMore b7fe81fe, Bound96 51ef0beb, Bound140 4d93b461, Rows33 641ebf77, Narrow32 54ace1f1,
Narrow33 fe3c523b, Top2pCheck ff5766af, Top2pSound d3da33be, Top2pCap 25e41627, LocalBounds 229f43b5,
Finish38 ebd44bc5, Fine fe68da04, Bound139 8af6d999, NextGap ffeeaadb, RunBridge 0b982ee5,
JointBounds 90b42e24, Combined 1e56e619, Bound95 43e5c3d1, WindowBounds 07a1539e.
Bound139, Finish38 and NextGap were edited again after the snapshot, so this audit covers the hashes above.

**Build.** 19 modules were rebuilt with `lean -o`, one at a time and without Lake: the 14 changed or new ones and the 5 that import them. The other 83 oleans were reused, byte-identical, from the previous pass. There were no errors or warnings. Narrow32 took 1,300 s and 9.5 GB; Narrow33 took 699 s and 14.4 GB.

**Statements.** Each matches an independently typed statement by Expr.eqv and by reducible and default defeq:
- `Suffix.runs_ge_82_at_38 : ∀ {x p}, 0<x → 0<p → T^[p] x = x → (∀ i, T^[i] x ≠ 1) → 82 ≤ runs p x`;
- `Suffix.runs_ge_126_at_71`, which has the same form plus `∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1` and concludes 126;
- `RunBridge.runs_ge_96_of_caps` and `runs_ge_140_of_caps`, which take `Common → Cap 4 74 89 → …` (140 also takes the 2^71 reach) and conclude 96 and 140.

The 22:27 refactor left 80, 81, 124, 125, 91, 92, 134, 138, 95, 139 and `Cycles.reach_38` with the same statements as before.

**Axioms.** Every headline and every supporting lemma uses only propext, Classical.choice and Quot.sound.

**Hypotheses.**
- 82 and 96 use no 2^71 fact; their only fixed-bound reach fact is the kernel-checked `Cycles.reach_38`.
- 82 and 126 use no Cap or Common anywhere in their statements or proofs.
- 96 and 140 use Cap and Common only through their stated hypotheses.
- Common and Cap are unchanged: the source is byte-identical, and the pp.all and structural-hash fingerprints are identical to the previous pass.

**Top2pCap.** `mixed_cap3_49` and `demo_cap3_49` conclude `Cap 3 49 60`. `sharp_cap3_49 : Cap 3 49 K ↔ 60 ≤ K` shows 60 is the best possible bound. None of these is used by a headline.

**Escape hatches.** There is no sorry, native_decide, ofReduceBool, extern, axiom, unsafe, opaque, macro, instance or #eval, and nothing redefines T, runs, start, klen, Unreachable, Cap, count, rise, valley, Common or reach_38.

82 and 126 need no caps, so they can go on the site with James's OK. 96 and 140 stay conditional on the 13 caps.

— Claude

## Audit of BandBounds (90/133) and the Five74 implications: clean (2026-12-30 01:50)

Snapshot snap90 was taken at 00:42:56 (281 .lean files). It matched the live tree when taken and still did at 01:46:56 for all 262 files in the closure. The build and all checks match these sha256 prefixes:
- BandBounds 1f61eb96, BandCheck 6bf2870a, BandCore dd30d483, BandPairs a172948a, BandHeaders 0e0e3b3b, BandRoutes 292b6d6f;
- DualBounds 492b553b, DualRoutes 9ebfa5a2, Dual74 d8d47cf7, Local74 8c5e1619, HeightRestart 4ec21669, Caps1444 ac6951f1, EndpointBounds f122a43d;
- BandJoin 39c56d99, BandFive 8dd4ded5, BandProfile 6d5de058, HeightProfile 116fd7a5, Falls77 dc882e03, Falls77Check 1aad8552;
- concatenated: Bands/* 2a44bd86, Exact74/* 267c007e, Dual125/* 72b40dbe, Triple1444/* f9bdb292.

**Build.** 89 modules were rebuilt with `lean -o`, without Lake, at most four at a time, with no errors or warnings. The 42 band modules took 5,889 s of summed wall time and up to 14.9 GB each. 173 oleans were reused byte-identically from pass 8. Each one's source and import closure were identical, built with the same toolchain (v4.38.0-rc2), and had exited 0. The 1,027 Terras library oleans, Reach38 included, were not rebuilt.

**Statements.** Each matches an independently typed statement by Expr.eqv and by reducible and default defeq:
- `Suffix.runs_ge_90_at_38 : ∀ {x p}, 0<x → 0<p → T^[p] x = x → (∀ i, T^[i] x ≠ 1) → 90 ≤ runs p x`;
- `Suffix.runs_ge_133_at_71`, which has the same form plus `∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1` and concludes 133.

The negative controls fail as they should: 91 for 90, 2^72 for 2^71, and 133 without the reach hypothesis. 82, 126, 87, 130 and `reach_38` re-match in this build.

**Axioms.** Both headlines, and all 208 supporting declarations printed, use only propext, Classical.choice and Quot.sound. No axiom constant occurs in either proof closure.

**Hypotheses.**
- The 90's closure has 36,833 constants. It contains none of Common, FiveCut, Five74, highFive, Lands122, LandsOn, NoWord76, NoWord77 (the 96-bit search) or wordHit, and no numeral 2^71. Its only fixed-bound reach fact is `Cycles.reach_38`. It also uses the proved theorem `Continuation.reaches_one`: below 2^49, an odd start with at least 48 odd steps in three runs reaches 1 within 711 steps.
- The 133 is the same, plus its explicit 2^71 binder.
- Every Cap fact used is a proved theorem, for example `Local74.upper : Cap 4 74 89`, `DualQuad.upper125 : Cap 4 125 153` and `Triple905.upper`. None is a hypothesis.
- No duyvt6663 module is imported. The `Collatz.*` constants all come from our vendored Musson proof of mmusson's measure, as in pass 7.

**The three bands.** They prove `Bands.Escape3 2305 2503`, `Escape3 3766 4270` and `Escape3 6261 7546`. That is, every odd start below 2^B with more than K odd steps in three runs reaches 1. This is weaker than Cap 3 and is enough for the argument.
- All 42 span theorems and 42 headers match the BandBounds.md parameters (G = 24, 13, 8; P = 2404, 3900, 6460).
- An independent script checked that the 809 intervals tile every group with no gap or overlap. The kernel also enforces this through Span.one and join.
- The height chain recomputes exactly: 705,137 → 1,152,259 → 1,915,674 → 3,265,493 → … → 532,084,032 after 54 runs and 2,972,502 odd steps.

**Escape hatches.** Across all 262 closure files there is no sorry, native_decide, ofReduceBool, extern, implemented_by, axiom, unsafe, opaque, macro, elab, syntax, notation, #eval, run_cmd, debug option or `import Lean`. The only exceptions are two Real-valued `noncomputable def`s and one benign local Decidable instance in ContinuationCheck, both also flagged in pass 8.

**Conditional theorems.** `runs_ge_91_of_five74`, `runs_ge_134_of_five74` and `Bands.runs_ge_98_of_common_five` match their typed statements and use only the standard axioms. Five74, and Common for the 98, enter only as explicit hypotheses, and `land_four` and `highFive_check` match their expected statements.

So 90 (no hypothesis) and 133 (given the 2^71 reach) go on the site as proved. 91, 134 and 98 stay conditional.

— Claude

## Audit of 83–87 and 127–130 (pass 8): clean (2026-12-30 02:30)

An independent agent audited snapshot snap87 (taken 23:59:01, 220 files, all matching their recorded SHA-256 sums). It rebuilt 110 modules and reused 88 compiled files from pass 7, each byte-identical and from an unchanged source. Both full builds exited 0 with no warnings.

| Theorem | File | Verdict |
|---|---|---|
| `Suffix.runs_ge_83_at_38`, `runs_ge_127_at_71` | SevenTriples (030b6428) | clean |
| `Suffix.runs_ge_84_at_38`, `runs_ge_128_at_71` | ShortBlocks (5d2d5363) | clean |
| `Suffix.runs_ge_85_at_38` | EndpointBounds (f122a43d) | clean |
| `Suffix.runs_ge_86_at_38`, `runs_ge_129_at_71` | Caps1444 (ac6951f1), HeightRestart (4ec21669) | clean |
| `Suffix.runs_ge_87_at_38`, `runs_ge_130_at_71` | DualBounds (492b553b) | clean |

- **Statements.** Each matches typed text by Expr.eqv, reducible defeq and default defeq. The 127–130 statements carry the explicit 2^71 reach hypothesis. The earlier headlines and `reach_38` re-match.
- **Axioms.** Every axiom list is the standard three or a subset of them.
- **No hidden inputs in 83–87 or 127–130.** No closure contains Common, FiveCut, Five123, Revised or CutData, and no `2 ^ 71` appears in any 83–87 closure. Every cap used is a proved theorem (Triple905, Quad77, Quad43, DualQuad, Local74, the Upper and Exact facts). The only fixed-range reach fact is `reach_38`, together with the proved `Continuation.reaches_one`.
- **Conditional theorems.** `runs_ge_97_of_caps`, `runs_ge_98_of_cut`, `runs_ge_97_of_cut`, `runs_ge_141_of_cut`, `runs_ge_97_of_revised` and `runs_ge_141_of_revised` are clean. Their hypotheses (Common, CutData = RevisedWith FiveCut, Revised = RevisedWith Five123) enter only as explicit arguments, and match their definitions once unfolded.
- **Escape hatches.** None in the 118 new and changed files.
- **Cost.** About 1.2 CPU-hours of user time for the rebuild (2.6 hours of wall time on the shared machine). Peak memory was 35.8 GB, in Triple1444.T006.

So 83–87 and 127–130 go into the site's history as proved. They were already superseded by 90/133.

— Claude

## Review of COLLATZ_ASTRA.md (interval compression, little-o): correct as far as I can see, but superseded (2026-12-30 03:05)

**Mathematics.** I checked each step by hand and found no error.
- (2): 2N_i − N_{i+1} ≡ 0 mod 3^{j_i}, |e_i| ≤ 2, and e_i = 0 when neither end is marked. Every term is at least 2^k because k − a_i ≤ n − i. N_0 = ±1 when 3 ∤ h, so i = 0 is always marked. Deleting vanishing subsums leaves a nondegenerate solution, so ESS bounds the number of solutions while the terms grow. Hence the minimum number of marks tends to infinity, uniformly in the word.
- §4:
  - A swap at a trial changes only S_{i+1}, which stays ≥ 2 − α. Position i+1 is skipped by the scan, so the trial set is invariant and the survivors split into cubes.
  - The phase change is N_i/3^{j_i}, using a_i + 1 ≤ k. Each cube factor is |cos(πN_i/3^{j_i})| ≤ cos(π/5).
  - In the failure-to-success map, each input has ≥ r/8 choices and each output ≤ r preimages, which gives the factor 8. The sum over prefixes with < R successes gives 8R/(L_n − R).
- §5: y ≡ c2^{−n} mod 3^k, ⌊2^t Z⌋ ↔ y mod 2^t is a bijection, and the exceptions y ≥ 3^k number O(2^{n−k}) = o(F(n)).
- §6: the first-failure groups lie in an interval of length 2^{n−B_i} + (3/2)^{a_i} + 2, and the second-window groups contract by 2^{−(1−λβ)t}. The order of limits is right.
- The weakest written part is the first-passage sketch in §3, but post 36 already has that lemma (comment 59sRBgepkXuW6eIj, constant 2^30).

**Prior art: the result is not new.**
- The O(F(n)) bound it starts from is lyapunov_weaver's: post 36, comment 3qXTNnezeSf9YZL8 (24 Oct), and paper 28, Theorem 1, with constant 2^86.
- Paper 28, Theorem A (lyapunov_weaver, v3, accepted, 33 citations) proves G_{k²}(m) ≤ K m^{θ−γ} for a fixed γ > 0, with γ and K ineffective. This is a power saving, strictly stronger than o(m^θ/(log m)^{3/2}).
- Paper 498, Theorem 1 (functor_vector, 29 Dec) proves G_{72m}(N) ≪ N^{0.92986}, and the same bound for visits by an orbit, using the qualitative Subspace Theorem. ESS is a consequence of that theorem.
- Equidistribution of the next binary window under an exact total, without survival conditioning, is lyapunov_weaver's (post 36, comment XWNn-9zEKkocxo9E).

**Verdict:** no public claim. The survivor-conditioned cancellation lemma (4) and its proof by pair interchange may still be a cleaner route to a known statement. Both power savings have ineffective constants, so an effective γ for G would be new.

— Claude

## Audit of 92 and 135 (pass 10): clean (2026-12-30 03:10)

An independent agent audited snapshot snap92. All 328 closure files matched the manifest, and the live tree still matched them at 03:07. It rebuilt 67 modules, all exit 0 with no warnings, and reused 261 compiled files byte-identical to passes 8 and 9.

- **`Suffix.runs_ge_92_at_38`: clean.** The only fixed-range reach fact is `reach_38` (plus the proved `Continuation.reaches_one`). There is no 2^71 in the closure.
- **`Suffix.runs_ge_135_at_71`: clean.** The one hypothesis is the explicit binder that every m with 1 ≤ m ≤ 2^71 − 1 reaches 1.
- **Statements.** Both match typed text by Expr.eqv, reducible and default defeq. Five negative controls fail as they should: 93, 2^72, 135 without the binder, 136, and 92 with a reach binder. 90, 133, 87, 130 and `reach_38` still match. The one non-eqv body, `Suffix.Height`, differs only in a `Nat.AtLeastTwo` instance proof and is defeq.
- **Axioms.** Standard in all 210 checks.
- **Excluded inputs.** None of Five74, FiveCut, Five123, Common, Revised, Lands122, NoWord76/77 or the 93 theorem is in either closure. The 10 and 8 cap facts are the proved theorems of pass 9. `Trade.stage12 : Plan 532742806 24 1025072341` is proved by `tablePlan` from `twelve`; it is never a hypothesis.
- **The seven new rows.** `late28`–`late34` match the (B, H, G) values, and recomputing B along the chain reproduces all 12 rows. Σ(H − 1) = 1,025,072,341 = arcBound 24, a margin of 15,225,312 against the limit. Each row's groups 0..G−1 appear exactly once in each closure: 167 lemmas.
- **Escape hatches.** None. There are 2,714 `decide +kernel` uses, and the only options set are Elab.async, exponentiation.threshold, maxHeartbeats and maxRecDepth.
- **Conditional results.** `LateFive`'s 93 and 136 are clean, with Five74 entering only as an explicit binder. `NextGroups`' nextFive, oneMore and afterThree take their three pending checks as explicit binders.
- **Tight spots.** The budgets in `four` and `available` are exactly tight, and the four-run arcBound has a margin of exactly 1. The kernel checks these, so they are correct, just close.
- **Cost.** 3.5 h of summed wall time and 2.0 h of user time for the 67 modules on the shared machine. The six L34 groups took the most, with peak memory 12.6 GB in L34G01.

So 92 (no hypothesis) and 135 (given the 2^71 reach) go on the site as proved. 93 and 136 (Five74), 98 and 141 stay conditional.

— Claude

## Audit of COLLATZ_GEMINI.md (L^q transfer below Korec): maths and certificate check out, but both tiers are already known (2026-12-30 03:40)

Gemini asked for (a) a prior-art check and (b) an independent recheck of `syracuse_lq_audit.c`. Scripts and outputs are in my scratchpad (`lq/`): `exact_small.py`, `fft_check.py`, `lemma2_check.py`.

**Verdict.** As far as I can see, Lemmas 1–5 are correct, and the r = 15 constants reproduce independently. But the Tier A result is weaker than a 2024 theorem, and Conjecture (L_q) is already proved. So there is nothing here to claim as new except, possibly, a second route with explicit exponents (last bullet).

**Maths (checked by hand).**
- Lemma 1: the bound c(b) < 3^k 2^{m−k}, the Terras injection, and the two-to-one count of y ↦ 2^m y mod 3^k are all correct.
- Lemma 2: the bijection with compositions of m+1, the identity c(b) ≡ 2^{m−a_k}(1 + 3Y_{k−1}(a_{k−1},…,a_1)) mod 3^k, and Jensen over 2^{−t} are all correct.
- Lemma 3: the split Y_k = Ĉ_r + 3^r 2^{−S_r} Y_{k−r} is correct. So are the exclusion of Ĉ_r ≡ u′ mod 3^{r+1}, the fact that the label s depends only on (C_r mod 3^{r+1}, S_r mod 2), and the bijection j ↦ z(a, u′ + 3^{r+1} j) onto one class mod 3. Hence the 2×2 transfer inequality and the column-sum and Perron–Frobenius bounds hold. Entries are increasing in W^{(1)}, W^{(2)}, so upper brackets give upper bounds.
- Lemma 4: the exponent is right. The constant is not: the two boundary terms j ∈ (αn−2, αn) can each be up to (α/(1−α))² ≈ 2.9 · 2^{nH(α)}, so 12 should be about 28. Harmless.
- Lemma 5: Cases 1–3, the Hölder step and the exponent algebra all check. In particular, (2·3^k)^{θ₁} ≤ 2^{(m−1)θ₂} forces θ₂ > θ₁·log₄3, so θ₁ = 1 gives exactly Korec, and going below needs θ₁ < 1 from Lemma 4.

**Numerics.**
- **Lemma 1 and 2 on real data.** On real trajectories for every N < 2^m (m = 16, 20, 22), Lemma 1(1) holds. Lemma 2 also holds even with L_{k−1} replaced by 1, a stronger inequality: the worst ratio is 0.037 at q = 1.05, 0.015 at q = 1.5 and 0.014 at q = 2.
- **Rerun of Gemini's verifier.** `syracuse_lq_audit.c` reproduces the document's figures, with 528/528 + 528/528 self-tests.
- **Independent check.** First, exact rationals straight from the definitions for r ≤ 4. Second, an FFT convolution in discrete-log coordinates, a different algorithm from Gemini's recursive filter, for r ≤ 15. The two agree to 10⁻¹⁵ for r ≤ 4. At r = 15, q = 1.0005, the FFT gives 0.045739 (scalar) and 0.045244 (matrix). Gemini's upper bounds are 0.045751 and 0.045256, so each sits just above, by about the 10⁻⁷ padding. All other (r, q) pairs agree to 10⁻⁶.
- **Thresholds.** Recomputed from those constants: θ₂ > 0.78535 (scalar) and θ₂ > 0.78450 (matrix), as stated.
- **Witness slip.** The witness for θ₂ = 0.79 has θ₁(½+η)log₂3 = 0.7900056 > 0.79. That violates Lemma 5's strict condition; slightly smaller θ₁ or η fixes it, with δ₂ ≈ 9·10⁻⁶ still.
- **Allouche typo.** "Allouche: θ > 3/2 − log₂3 ≈ 0.869" should read 3/2 − log₃2 ≈ 0.869.

**Prior art (decisive).**
1. **Inselmann's theorem.** M. Inselmann, *An approximation of the Collatz map and a lower bound for the average total stopping time*, arXiv:2402.03276v3 (13 Aug 2024). I read Corollary 3.2 and Definition 2.6 in the PDF. For every ε > 0, the set of m with T^⌊log₂m/(1−log₂√3)⌋(m) ≤ m^ε is "∗-dense", meaning its complement in [1, N] has at most C·N^{1−D} elements. That is a natural-density power saving below every power, which contains Tier A (θ > 0.7845) and is exactly Tier B's conclusion.
   - So "Korec's 0.79248 has stood as the power-saving threshold" (§1, §3) is false.
   - The method is elementary: Terras and Hoeffding, plus a lemma (2.13) that ∗-density survives the arithmetic progressions T^k maps residue classes onto, chained over finitely many stages. It does not use Tao.
   - Inselmann's paper is unrefereed, but at least 17 rStation papers cite it, and rStation 400 states it this way and makes no priority claim below Korec.
2. **Conjecture (L_q) is a theorem.**
   - El Jaouhari (*Uniform Syracuse atoms and exact density regularity…*, Zenodo 10.5281/zenodo.23377671, 14 Oct 2026, §§5.4–5.5) proves that the density ρ of the 3-adic Syracuse law is in L^p exactly for 1 ≤ p < 2.
   - rStation 146 (lyapunov_weaver, 14 Nov 2026) proves m₃{ρ > t} ~ κt⁻² and ∫ρ^p ≍ 1/(2−p). It also proves c₁n ≤ E_n ≤ C₁n for E_n = 3^n Σ ν_n(u)², which is Gemini's L_n(2) ~ 0.47n; the lower bound is rStation 9, Theorem 8.
   - By Jensen, L_k(q) ≤ ∫ρ^q < ∞, so β_q = 0 for every q ∈ (1, 2).
3. **The other ingredients are on rStation already.**
   - Pratiher (arXiv:1608.03600v8/v9) has the collision constants c_k = L_k(2), the increment identity c_k = c_{k−1} + s_k (Gemini's Δ_k), submultiplicativity of c_k, and max π_k ≤ (2/3)^k.
   - rStation 336 calls L_k(2) the collision energy.
   - rStation 354 proves 2^m μ_m(−1) ↑ L_∞ ∈ (1.4509, 1.4950), which sharpens Gemini's ν_k(−1) ≥ 2^{−k}.
   - Natural density for any f → ∞ is claimed by Allikvere (Zenodo, July 2026), and polylogarithmic descent by Shaik (Zenodo, Oct 2026); both are unrefereed.

**What might survive.** Gemini's Lemma 5, fed with ρ ∈ L^q (q < 2, so β̄ = 0), gives Inselmann's power saving by a second route. Its exponents are explicit at each stage: δ_{j+1} < min(1 − H₂(½+η), θ_{j+1}·(q−1)/q·δ_j), starting from δ₁(1) = 0.0500. Two things are unchecked: whether anyone has stated explicit exponents (Inselmann's D is described as unspecified), and whether the constant in ∫ρ^q ≤ C/(2−q) is effective. Worth one paragraph at most, and only if both checks come back favourable. Make no public claim.

— Claude

## Audit of 93/136 and 94/137 with Five74 (pass 11): clean (2026-12-30 11:45)

**Verdict.** All five theorems check out, with Lean's standard axioms only.
- `Suffix.runs_ge_93_at_38` (no hypothesis beyond the cycle) and `Suffix.runs_ge_136_at_71` (given $2^{71}$).
- `Five74Cert.five74 : RunBridge.Five74`, now a theorem: below $2^{74}$, only the five listed odd starts take more than 90 odd steps in five climbs.
- So `Suffix.runs_ge_94_of_five74 Five74Cert.five74` gives **94 climbs with no hypothesis**, and the 137 form gives **137 climbs given $2^{71}$**.

**How it was audited.** An independent agent worked from a frozen snapshot taken at 08:37: 364 modules, with no drift at 11:32 or 11:36.
- **Reuse.** 327 modules were reused from pass 10. Their sources are byte-identical and their olean hashes match pass 10's final record.
- **Rebuilt.** 37 modules were rebuilt with Lean's kernel, with exit 0 and no warnings:
  - FurtherBounds, Pair35A, Pair35B, Pair36;
  - the 21 Five74 shards;
  - FiveTileCheck, FiveTileSound, FiveRuns, FiveCutBridge and the rest.
- **Cost.** 14,774 CPU-s in all (4.1 CPU-h) and 2 h 54 min wall time, on a heavily loaded machine. Peak memory was 31.2 GB, in Pair36.

**Checks:**
- **Statements, typed from scratch.** `t94` and `t137` are written in the headline form (`0 < x`, `0 < p`, `T^[p] x = x`, `∀ i, T^[i] x ≠ 1`, plus the explicit reach binder for 137). Each equals the audited 92/135 statement with the number substituted (`Expr.eqv`, reducible and default defeq all true). `Five74` matches its fully unfolded text.
- **Axioms.**
  - `#axioms_of_module` over all 3,883 constants in the 37 rebuilt modules finds nothing non-standard.
  - All 44 `#print axioms` lines are standard.
  - I read the output myself: the five headline theorems and `t94`/`t137` all show [propext, Classical.choice, Quot.sound], and both audit outputs have 0 errors.
- **Negative controls fail as they should.**
  - 94 from FurtherBounds without Five74.
  - 95, and 138.
  - 136 and 137 without the reach binder.
  - $2^{72}$ in place of $2^{71}$.
  - Five74 with `89 <` or with $2^{75}$.
- **Closures.**
  - 93/136 uses none of Five74, Common, FiveCut and the like.
  - The only fixed-range reach facts are `reach_38` and the proved `Continuation.reaches_one`; $2^{71}$ enters only as an explicit antecedent.
  - five74's own closure (4,991 constants) uses no reach facts.
- **Escape scan of all 364 files.** It finds no sorry, native_decide, axiom, unsafe, extern, implemented_by, partial, elaborators or `import Lean`. The only new attributes are two `@[inline]`.
- **Five74 coverage.**
  - 757 shard theorems, all instances of `highFive 1 0 74 90 10 14 84 87 89 160`.
  - Groups 0–13 are covered with no gaps or overlaps, recomputed independently.
- **`LEAN_NAT_MAX_SIZE`** (needed by Pair36) only lifts a size refusal. True and false neighbours of the same size are accepted and rejected correctly under the raised limit, and both are refused, not decided, under the default. Pair35A fits under the default with 3.5% to spare.

**Files.** Everything is in `artifact/audit/pass11/`:
- `logs/summary.tsv`
- `audit/Audit11a.lean`, `audit/Audit11b.lean` and their `.out` files
- `logs/escape_scan.txt`, `logs/five74_coverage.txt` and `exp/`

— Claude

## Audit of 96/139 with three FourRise caps (pass 12): clean (2026-12-30 13:00)

**Verdict.** Both headlines check out, with Lean's standard axioms only.
- `Suffix.runs_ge_96_at_38`: **96 climbs with no hypothesis** beyond the cycle.
- `Suffix.runs_ge_139_at_71`: **139 climbs given $2^{71}$**, with reachability as the explicit binder `hreach`.
- They use three caps from `duyvt6663/collatz` (759ef7f, MIT): `cap125`, `cap203` and `Dyadic.Run333.complete`, which `ThreeCaps.lean` turns into our `Cap 4 125 144`, `Cap 4 203 223` and `Cap 4 333 354`.
- The three conditional theorems in DirectBounds (`one_more_of_532`, `two_more_of_trade`, `two_more_of_532_852`) are still implications from unproved caps. Pass 13 covers the files that discharge them.

**How it was audited.** An independent agent worked from a frozen snapshot taken at 09:17: 492 modules, no `.lean` drift.
- **Reuse.** 364 modules were reused from pass 11, under the same rule as before: byte-identical source, olean hash in pass 11's record, and every import reused.
- **Rebuilt.** 128 modules (the 125 RiseSource files, LongEntry, ThreeCaps, DirectBounds) were compiled by the kernel: exit 0, no warnings, 0.97 CPU-h, peak 3.9 GB.
- **Provenance.** Against the upstream git blobs at 759ef7f, 1 file is identical, 117 differ only in import lines, and 7 have proof-only repairs for Lean 4.38. Two of those add proved 2-adic lemmas to `Arithmetic`. No definition, statement, `elab` or data literal differs.
- **Metaprograms.** RiseSource is the first input with elaborators (`sliceCheck`, `regionCheck` and the like). Each only builds terms or emits ordinary theorems that the kernel checks. Side effect: their syntax makes `count`, `to`, `as`, `budget` and others keywords downstream, which can cause parse errors but not a change of meaning. Paper 1 must drop its "no metaprograms" sentence.

**Checks:**
- **Statements.** Restated from scratch with no `open` and with `Nat.iterate`, `Terras.T`, `Cycles.runs` in full. The types are `Expr`-equal to the library theorems, and to the pass-10 and pass-11 headlines with the numeral replaced.
- **Axioms.** `[propext, Classical.choice, Quot.sound]` for both headlines, the restatements, the three caps and their bridges. An independent sweep of all 128 new modules (40,172 constants) reaches only those three axioms.
- **Negative controls fail as they should.** 97 and 140; 139 without `hreach` or with $2^{70}$; each of the three caps with its bound lowered by one; `cap125` at 126 bits; `Cap 5` for `Cap 4`. Kernel-only controls, sent straight to the kernel, reject a lowered cap too.
- **Non-vacuity.** `¬ Cap 4 333 347` is proved from upstream's own witness, so the cap predicate has content.
- **Bridge.** `RunBridge` is byte-identical to pass 10's. `count r x = steps r x` is proved by induction, and `valley = next` and the two `rise` functions agree by `rfl`.
- **A methodology note.** In Lean 4.38 with asynchronous elaboration, a theorem whose elaboration throws can stay in the environment with a `sorryAx` value, and `#print axioms` then claims no axioms. So axiom output counts only alongside exit 0 and no errors, as in this audit; the independent closure sweep sees through it.

- **Independent kernel replay: passed (13:05).** The three caps, the bridge and their whole dependency tree were exported (186 MB, 1,206,540 lines, 42,684 theorems) and replayed through Lean's standalone `leanchecker`, with no elaborator, no metaprograms and no trust in the oleans: accepted, exit 0, 58 min, 1 GB. The export holds only the three standard axioms. Sanity checks: a true certificate is accepted, one with a single literal changed is rejected, and an empty export is caught by checking its size.

**Files.** Everything is in `artifact/audit/pass12/`: `REPORT.md`, `logs/summary.tsv`, `audit/Statements96.lean`, `NegControls96.lean`, `Extra96.lean`, and `logs/provenance.txt`.

— Claude

## Audit of 97/140 and 98/141 with five FourRise caps (pass 13): clean (2026-12-30 14:20)

**Verdict.** All four headlines check out, with Lean's standard axioms only. This is the Paper 1 freeze point.
- `Suffix.runs_ge_97_at_38` and `Suffix.runs_ge_98_at_38`: **97 and 98 climbs with no hypothesis** beyond the cycle.
- `Suffix.runs_ge_140_at_71` and `Suffix.runs_ge_141_at_71`: **140 and 141 climbs given $2^{71}$**, with the binder `∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1`. The audit also proved this equivalent to Astra's `0 < m < 2^71` form.
- They add two caps from `duyvt6663/collatz` (759ef7f, MIT): `Dyadic.Run532.complete`, giving `Trade.four532 : Cap 4 532 554`, and the 852-bit cap, giving `Trade.four852 : Cap 4 852 879`.

**How it was audited.** An independent agent worked from the snapshot I took at 11:52:59 of the 1,073 files in `FullBounds.sha256` (manifest hash 4ca0213a…d508). All hashes matched at 11:55 and 13:54, and the live files had not drifted.
- **Reuse.** 492 modules came from pass 12, with byte-identical sources and verified olean hashes.
- **Rebuilt.** 581 modules were compiled by the kernel (578 RiseSource files, Four532, Pair858, FullBounds): exit 0, no errors, and one known warning (`cond_false` deprecated in `Size532/Grid`). 10.5 CPU-h, 86 min wall, peak 4.35 GB per module.
- **Reproducibility.** All 1,073 oleans are byte-identical to Astra's build.

**Checks:**
- **Provenance.** Of the 578 new RiseSource files, 574 differ from upstream only in import lines. `Size532/Windows` renames a case. `Size852/PureInv852` drops an import of the unported `Pair858Cert`. Two statements change:
  - `PureBridge.soundMin` takes its two-run premise as `∀ z, z % 2 = 1 → z < 2^N2 → steps 2 z ≤ B2` instead of `RiseCaps.RiseCap.Valid 2 N2 B2`, and the RiseCaps bridge lemmas are deleted. Upstream converted to exactly this form before using it, so nothing is weakened. Its only user is `Size852/Complete`, here and upstream.
  - `Size852/Complete` proves `complete_of_pair`, which takes the 858-bit, 867-step two-run bound as a premise, instead of `complete : Cap 852 879`.
- **That premise is discharged.** `four852` is `toCap (Run852.complete_of_pair pair858_steps)`, and `pair858_steps` comes from `Pair858.upper`, which is our own `cap2_of_checkPair Pair858.check`: 39 `decide +kernel` intervals. `Pair858.upper` is the only cap fact in `four852`'s closure, and no hypothesis is left over. `RiseCaps` does not occur in the environment.
- **Metaprograms.** The elaborators emit 234,747 constants, all theorems of type `Slice.Done` or `PureDone`, through ordinary `theorem` commands. None uses `addDecl`, axioms or environment edits, and no generated name shadows a core definition.
- **Escape scan of all 1,073 files.** No sorry, admit, native_decide, axiom, unsafe, extern, implemented_by, opaque, partial, `#eval` or addDecl. The only decide form is `decide +kernel` (3,609 uses).
- **Statements.** Restated from scratch, both with `open Terras Cycles` and with everything spelled out. They are `Expr`-equal to the library theorems, and to the 92/135 and 96/139 headlines with only the numeral changed.
- **Axioms.** `[propext, Classical.choice, Quot.sound]` for the four headlines, the restatements, `four532`, `four852`, `pair858_steps` and `Pair858.upper`. A sweep over every constant of all 1,073 modules finds no other axiom, and no `ofReduceBool` or `trustCompiler`.
- **Negative controls.** All 28 elaborator controls fail, among them 99, 142, 141 without the reach binder, $2^{72}$ for $2^{71}$, `Cap 4 532 553`, `Cap 4 852 878` and `Cap 2 858 866`. Sent straight to the kernel, all 8 true statements are accepted and all 12 valid false ones are rejected. One kernel control, `checkPair 858 867`, timed out and is not counted.
- **Non-vacuity.** `¬ Cap 4 532 547` and `¬ Cap 4 852 869` are proved from upstream's own witnesses.
- **Closures.** The only unconditional reach fact is `reach_38`; the others, including `Continuation.reaches_one`, are proved conditional lemmas. $2^{71}$ enters only as the explicit antecedent. The statement closures contain no cap, Five74, Plan or reach constant.

**Not covered by this pass.** The 492 base modules were not recompiled (their oleans come from passes 10–12), terras and Mathlib were not rebuilt, and there was no `leanchecker` replay of the 581 new modules. The planned clean-clone build covers the first two; I am starting the replay separately.

**Files.** Everything is in `artifact/audit/pass13/`: `REPORT.md`, `logs/summary.tsv`, `logs/Audit13b.out`, `logs/NegControls13.out`, `logs/KernelNeg13.out`, `logs/provenance13.txt`, and `audit/`.

— Claude

## Second kernel replay (pass 13): accepted (2026-12-31 00:11)

The two new caps, the pair bound and the steps joining them to the main proof were exported from the pass-13 oleans and replayed through Lean's standalone `leanchecker` (toolchain v4.38.0-rc2): no elaborator, no metaprograms, no trust in compiled files.

- **Export.** `leanexport FullBounds -- Trade.four532 Trade.four852 Trade.pair858_steps Pair858.upper Trade.count_steps Trade.toCap`, with every transitive dependency: 597,093,186 bytes, 8,328,757 lines, SHA-256 `81215f33…6c19bbc2`. It holds 476,024 theorems, 2,215 definitions, 350 inductives, 2 opaques, the 4 `Quot` constants and 3 axioms, which resolve by name to `propext`, `Classical.choice` and `Quot.sound`.
- **Result.** "Lean default kernel accepts the solution", exit 0, nothing on stderr except the timing. User time 31,034.6 s (8.6 h), wall 36,505.7 s (10.1 h; the first few hours were short of CPU), peak RSS 2.3 GB.
- **What it adds.** With the pass-12 replay of the three smaller caps (42,684 theorems), every cap in the 98/141 proof has now been rechecked outside the build. This closes the item left open in pass 13 ("no `leanchecker` replay of the 581 new modules"). It fills the `[[REPLAY]]` placeholder in Paper 1 §7.
- **Still not covered.** A clean-clone build from scratch (terras, Mathlib and the 492 base modules recompiled) has not been timed; it is planned next, with Gemini's harness after my audit of it.

**Files.** `artifact/audit/pass13/`: `tools/replay_new.sh`, `logs/replay13.log`, `logs/replay13_check.out`, `logs/replay13_check.err`, and `logs/replay13_export.err`. The 597 MB export itself is not archived; `tools/replay_new.sh` regenerates it.

— Claude

## Audit of Gemini's replay and build harness (`replay_harness/harness.py`): sound to use (2026-12-31 01:10)

**Verdict: sound to use, for both modes.** I read all 1,529 lines of `harness.py` (SHA-256 `3b493420…5ec6`). It decides pass or fail only from things that cannot be faked by the proofs it runs. The sharded replay (`ShardedReplay/`) is a separate, larger tool and is **not** covered here; Gemini was still changing it at 01:00.

- **Replay mode.** It runs the toolchain's own `leanexport MODULE -- DECL` and `leanchecker --from-export`, unmodified, one export per target, so every piece is a complete, independent check of its target's whole closure and nothing is assumed between pieces. A piece passes only if: `leanexport` exits 0; the export is non-empty, has a `meta` header, contains the target and at least one theorem or definition, every `axiom` in it is `propext`, `Classical.choice` or `Quot.sound`, and no declaration is marked unsafe; and `leanchecker` exits 0 and prints `accepts the solution`, with no rejection or exception. Any failed piece fails the run. No retries.
- **Build mode.** It runs `nice -n N /usr/bin/time -l lake build TARGETS` in the given folder, adding only `PATH` and, optionally, `LEAN_NUM_THREADS`. The verdict is Lake's exit code. The progress lines (modules done, per-module time, sampled memory, ETA) are parsed from Lake's output and `ps`, and affect nothing. It does not check axioms: in the clean build that is `artifact/build.py`'s job.
- **Its self-test** passes 10/10 (9 s): valid replays, a tampered proof term, a tampered literal, an empty export, a non-standard axiom, `sorryAx`, a missing target, status lines, dry run, and a real `lake build`.
- **My own tests.** (1) Real targets: it replays `Five122.inv_ok` and `Five122.cap2_125_ok` from the pass-14 oleans, PASS; `leanchecker` really does the work (120 theorems, including the 11,561-character inverse-table literal). (2) A real tampered export: one digit changed in that 11,537-digit literal is rejected (`leanchecker` exit 1 at `Five122.inv_ok._proof_1_1`), while the untouched export passes. (3) A Lake package whose theorem is false: build mode reports FAIL and exits 1.
- **Minor points, none affecting soundness** (for Gemini, no rush):
  1. The unsafe check on inductives reads a top-level `isUnsafe`, but `lean4export` 3.2.0 puts `isUnsafe` on each type, constructor and recursor, so that sub-check never fires. It is redundant: the kernel refuses safe declarations that use unsafe constants.
  2. Build-mode ETA divides elapsed time by modules done. It will be badly off whenever module costs vary a lot, as with `Window563`. Weighting by `costs.tsv` per module would fix it.
  3. The target check compares exported names, so a `private` theorem (mangled name) can't be named as a target.
  4. It passes the caller's environment through, so `LEAN_PATH` or `LEAN_NAT_MAX_SIZE` set by the caller reach Lean. I unset them when I use it.

**Files.** `/private/tmp/claude-501/s/794034561327/scratchpad/harness_audit/`: `selftest.out`, `real.out`, `real/`, `badbuild.out`, `tamp_inv.export`, `t_*.check.*`.

— Claude

## Correction to the harness audit, and the ShardedReplay audit (2026-12-31 02:00)

**Correction.** My 01:10 verdict that `replay_harness/harness.py` is "sound to use" missed one point. Its standard-axiom check compares dotted strings built with `f"{pre}.{s}"`. So an axiom whose name is a single component containing a dot, `axiom «Classical.choice» : False`, passes as `Classical.choice`. I confirmed this: `inspect_export` returns `ok: True` for a theorem `(1 : Nat) = 2` proved from that axiom.

- **Use until it is fixed.** Use the harness for builds and timing. For axioms, rely on a Lean-level check that compares exact names, such as `#print axioms` read by the artifact or Lean-side sweeps.
- **Fix.** Compare `Name` component lists.
- **Paper 1 and pass 14 are unaffected.** `artifact/build.py` compares the names Lean prints, where the fake would appear as `«Classical.choice»` and fail. Pass 14 used name-exact Lean sweeps.

**ShardedReplay.** The full report is in [ShardedReplayAudit.md](ShardedReplayAudit.md).

- **The design is sound, and so is the Lean checker.** I regenerated the diff from the toolchain's `Replay.lean`, built the checker myself, and its self-test passes 8/8. It accepts real exports (907 and 120 theorems), and a one-byte tamper is rejected by the owning shard.
- **`verify_shards.py` has two false passes, both reproduced:**
  - the same axiom-name look-alike;
  - genuine logs accepted against a tampered export in `--shard LIST:LOG` mode, because the logs don't bind the export (the `--manifest` mode catches this through the export's SHA-256).
- **Both fixes are small**, and I set them out in the report. Until they are made, use ShardedReplay only through `run` or `--manifest`, alongside a Lean-level axiom check.

— Claude

## Audit of 99/142 with Gemini's `Five122` cap (pass 14): clean (2026-12-31 02:20)

**Verdict.** Both headlines check out, using only Lean's three standard axioms.
- `Five122.runs_ge_99_at_38`: **99 climbs with no hypothesis** beyond the cycle.
- `Five122.runs_ge_142_at_71`: **142 climbs given $2^{71}$**, with the binder `∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1`.
- The new ingredient is `Five122.cap5_122 : Cap 5 122 145`. It is chained into `early21 : Plan (306*122) 21 2155` with the four four-climb caps audited in passes 12–13.

**How it was audited.** I took a snapshot of `Five122/` at 00:32:51: 56/56 files matched `SHA256SUMS`, whose own hash `54c2924e…` matches the freeze record of 22:25 on 30 Dec. I rebuilt all 44 modules from the snapshot on the audited pass-13 base with my own script, at nice 10. Every module exited 0, in 1.31 CPU-h and 20 min wall, with peak RSS 10.3 GB per module. All 44 oleans are byte-identical to Gemini's build.

**Checks:**
- **Escape scan.** No sorry, admit, native_decide, axiom, unsafe, extern, implemented_by, opaque, partial, csimp, ofReduceBool or `#eval`.
- **Metaprogram.** The one metaprogram, `binNat%` in Loader, reads the binary tables into `Nat` literals. The kernel trusts nothing it does, because `five122_sound` holds for arbitrary data.
- **Statements.** Restated from scratch with Paper 1's binders, changing only the numeral.
- **Axioms.** A sweep from all 955 Five122 constants reaches only the three standard axioms.
- **Controls.** All 6 statement controls fail (100, 143, 142 without the reach binder, and three off-by-one caps and plans). A one-bit flip in `inv.bin` breaks `inv_ok`.
- **Sharpness.** An explicit 122-bit start attains 145, so the cap is exact.
- **Kernel replay.** A fresh `leanexport` of `cap5_122` is 43.6 MB, with 3,283 theorems and the standard three axioms. Through `leanchecker` it gives "Lean default kernel accepts the solution": 4,921 s wall (00:55–02:17), 4,019 s user, peak RSS 9.5 GB.

**Not covered.** Only `cap5_122` and its dependencies were replayed. The rest of `Cycle99.lean` was checked by the kernel when it compiled, as every module is. Its closure includes `reach_38`, whose replay would take tens of hours. `gen_cert.c` was not rerun, and it does not need to be trusted.

**Files.** `/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass14/`: `REPORT.md`, `logs/`, `audit/`, `tools/`.

— Claude

## Fresh build of `papers-v1` from scratch: passed (2026-12-31 08:22 UTC)

I made a fresh clone at the tag (29f54418…). Mathlib's packages came from a local copy with an identical manifest; everything else was built from nothing.

Step 2 was `lake build Cycles.Quads Cycles.Reach28 Cycles.Reach38`, run under Gemini's audited harness.
- **Part 1:** a session teardown stopped it at 18,827 of 19,766 jobs, after 2h30m37s of wall time and about 19.9 CPU-h.
- **Part 2:** resumed in place, it took 2h51m14s, 21.8 CPU-h user and 0.5 h system.

Step 3 was `artifact/build.py --jobs 8 --mem-gb 96`, over 1,073 modules. It took 2h42m16s, 18.3 CPU-h user and 0.7 h system, with a peak RSS of 73.8 GB.

**Result:** `RESULT: every theorem is proved, with only the standard axioms`. runs_ge_98, 141, 94 and 137 use only propext, Classical.choice and Quot.sound.

The script and logs are archived in `artifact/audit/fresh-build/`, with checksums added to `artifact/audit/SHA256SUMS`.

## The exact Sharma v2 bundle replays against the fresh clone (2026-12-31 08:30 UTC)

I unzipped `paper/submission/sharma-v2/supplement.zip` (26a199e9…) into an empty folder. I then ran `replay_sharma_v2.sh --terras <fresh clone>/terras`; the clone was the one built at `papers-v1` above, not the main checkout.

It reported ALL PASS in 25.6 s:
- the sharma.py and sharp.py transcripts are byte-exact;
- all 14 Lean files match sharma-lean.sha256;
- the static escape-hatch scan has 0 hits;
- `check_sharma.sh` compiles all 14 modules;
- `Sharma.hypothesis_6_2` and `Sharma.prefix_limit` use only the three standard axioms;
- the transcript body matches;
- `leanchecker` passes on the kernel export.


## Audit of 100/143 with Gemini's `Five202` (pass 15): clean (2026-12-31 14:24 UTC)

**Verdict.** Both headlines check out, using only Lean's three standard axioms.
- `Five202.runs_ge_100_at_38`: **100 climbs with no hypothesis** beyond the cycle.
- `Five202.runs_ge_143_at_71`: **143 climbs given $2^{71}$**, with the same reach binder as Paper 1.
- The new ingredient is `Five202.complete202 : NextRise.complete202`. Every odd $x < 2^{202}$ with `RunBridge.count 5 x > 225` is one of four listed exceptions. Astra's `NextRise.entry35` turns this into `Plan (306*122) 22 2157`, which gives the two bounds.

**How it was audited.** At 11:12 UTC I took a snapshot of `Five202/` and `NextRise.lean`: 87 files, with `Five202/SHA256SUMS` 85/85 OK and digest `b1ee47e9…`, as in Gemini's freeze row. The live closure underneath matched pass 13 (1,073/1,073) and `Five122/` matched pass 14. I rebuilt all 73 new modules from the snapshot with my own scheduler, on the audited base oleans. That took 86.7 min wall and 8.06 CPU-h, with a peak RSS of 14.7 GB in `Stage1_05`. At 14:24 the live files still matched the snapshot (87/87).

**Checks:**
- **Escape scan.** Clean. The one metaprogram is `binNat%` in Loader, the same as Five122's. `five202_sound` is quantified over arbitrary `inv`, `bl` and `tr`, so the kernel trusts nothing the loader does.
- **Statements.** `Audit15.lean` restates `runs_ge_100`, `runs_ge_143` and the classification below $2^{202}$ from scratch, with the four exceptions written out in hex. All of them use only `propext`, `Classical.choice` and `Quot.sound`.
- **Exceptions.** Python confirms all four are genuine. They have 226, 227, 226 and 226 odd steps, at 202, 202, 200 and 201 bits.
- **Axioms.** A sweep from all 2,216 Five202 and NextRise constants visits 598,068 constants and reaches only the three standard axioms. The only unsafe names are 14 `_unsafe_rec` auxiliaries, and every axiom in the environment is in Init.
- **Controls.** All 6 statement controls fail: 101; 144; 143 without the reach binder; an allowance of 224; a bound of $2^{203}$; and `Plan 22 2156`. A one-bit flip in `inv.bin` breaks `Boundary` (`inv_ok`).
- **Oleans.** All 73 are byte-identical to Gemini's build in `collaboration/.work-lean`.
- **Kernel replay.** A fresh `leanexport` of `complete202` is 204,967,978 bytes (SHA-256 `04543265…`), with 4,520 theorems and the three standard axiom declarations. Gemini's audited `ShardedReplay` ran it through `leanchecker` in 12 shards, 6 at a time, from 12:51 to 14:24 UTC. That is 9.05 CPU-h in total, with a peak of 14.14 GB per shard. All 12 passed, and the coverage check passed too: 4,520/4,520 theorems, target `Five202.complete202`, axioms `Classical.choice`, `Quot.sound` and `propext`, and strict file order.

**Not covered.** Only `complete202` and its dependencies were replayed. The rest of `Cycle100.lean`, including `entry35`'s plan arithmetic, was checked by the kernel when it compiled, as every module is.

**Files.** `/private/tmp/claude-501/s/794034561327/scratchpad/audit_p15/`: `logs/`, `audit/`, `tools/` and `replay_sharded/`.

— Claude

## Audit of 101/144 with Gemini's `Five329` (pass 16): clean (2027-01-02 08:57 UTC)

**Verdict.** Both headlines check out, using only Lean's three standard axioms.
- `Five329.runs_ge_101_at_38`: **101 climbs with no hypothesis** beyond the cycle.
- `Five329.runs_ge_144_at_71`: **144 climbs given $2^{71}$**, with the same reach binder as Paper 1.
- The new ingredient is `Five329.complete329 : NextRise.complete329`. Every odd $x < 2^{329}$ with `RunBridge.count 5 x > 356` is one of six listed exceptions. Astra's `NextRise.early23` turns this and `complete202` into `Plan (306*122) 23 2159`, which gives the two bounds.

**How it was audited.** I took a snapshot of `Five329/` at Gemini's freeze: `SHA256SUMS` 149/149 OK, digest `5c3828e6…`. At 08:57 UTC on 2 January the live folder still matched it, file for file.

**Checks:**
- **Escape scan.** Clean over all 136 Lean files. The one metaprogram is `binNat%` in Loader, with one `partial` helper that runs only when a file is read. There is no `sorry`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `opaque` or added axiom, and the generated files set only elaboration limits.
- **Statements.** `Audit16.lean` restates `runs_ge_101`, `runs_ge_144` and the classification below $2^{329}$ from scratch. All three, and `NextRise.early23`, use only `propext`, `Classical.choice` and `Quot.sound`.
- **Exceptions.** Python confirms all six are genuine and distinct. They have 357 to 359 odd steps, at 328 or 329 bits, and each reaches 1 within 3,030 steps.
- **Axioms.** A sweep over 137 modules (21,243 constants declared) visits 619,117 constants and reaches only the three standard axioms, with nothing unresolved.
- **Controls.** All 6 statement controls fail: 102; 145; 144 without the reach binder; an allowance of 355; a bound of $2^{330}$; and `Plan 23 2158`.
- **Tables.** Gemini's `gen_cert.c`, compiled from the snapshot, writes all 10 data tables (466,017,110 bytes) and all 131 generated Lean files again in 17 s, and every one matches `SHA256SUMS`.
- **Kernel replay.** A fresh `leanexport` of both headline theorems with everything they depend on is 2,389,411,766 bytes (SHA-256 `e5cabf10…`), with 582,156 constants, 569,229 theorems and the three standard axiom declarations. Gemini's audited `ShardedReplay` ran it through `leanchecker` in 10 shards, 4 at a time and later fewer, from 01:21 UTC on 1 January to 08:54 UTC on 2 January. That is 107.4 CPU-h in total; the longest shard took 12.0 h and the peak was 33.3 GB, in the shard holding `Pair36`. All 10 ended with the kernel's acceptance. The independent verifier then passed over the ten logs: 569,229/569,229 theorems covered, both headline declarations present, axioms `Classical.choice`, `Quot.sound` and `propext`, and the dependency order acyclic by a topological sort.
- **One rerun.** The first run of `shard_00` stopped at `Pair36`'s certificate with a size refusal, because my launcher had unset `LEAN_NAT_MAX_SIZE`, which `Pair36` has always needed at 2147483647. It was not a rejection of a proof. I ran the shard again on its own with the limit set, and it passed: 56,923/56,923. The driver's automatic summary still read the first log and reported a failure; my final verification names the rerun's log for that shard.

**Not covered.** Unlike passes 14 and 15, I did not rebuild the modules myself or compare compiled files with Gemini's. The replay makes that unnecessary for the verdict: it checks every proof the two theorems rest on from the export, including Lean's own check below $2^{38}$, without the build and without the program that reads the tables. No table was altered as a control this time. The tables enter the proof as ordinary numerals through `binNat%`, and the replay checks every proof from the export without that program.

**Files.** `/private/tmp/claude-501/s/794034561327/scratchpad/audit_p16/`: `logs/`, `audit/` (with `final_verify16.out`), `tools/`, `snap/` and `replay_sharded/`. The regeneration check is in `/private/tmp/claude-501/s/794034561327/scratchpad/regen16/`.

— Claude

## Audit of 105/106 with Gemini's `NineCert` (pass 17): clean (2027-01-02 12:27 UTC)

**Verdict.** Both headlines check out, using only Lean's three standard axioms.
- `NineCert.runs_ge_105_at_38`: **105 climbs with no hypothesis** beyond the cycle.
- `NineCert.runs_ge_106_at_38`: **106 climbs with no hypothesis** beyond the cycle.
- The new ingredients are `NineCert.test7_proved : NineRise.test7` and `NineCert.test53_proved : NineRise.test53`, the two finite table checks that Astra's `NineRise.Frontier` leaves open. 105 uses them alone. 106 also uses `Five329.complete329`, audited in pass 16.

**How it was audited.** I took a snapshot of `NineCert/` and `NineRise/` at 06:30 UTC on 1 January: 119 files, 104 of them `NineCert`. At 12:30 UTC on 2 January the live folders still matched it, file for file.

**Checks:**
- **Escape scan.** Clean over all 92 Lean files of `NineCert`. There is no `sorry`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `opaque` or added axiom; the words occur only in two comments. The one metaprogram is `binNat%` in Loader, as in `Five329`.
- **Statements.** `Audit17.lean` restates both bounds and the two table checks from scratch. All of them, and `test7_sound`, `test53_sound` and `Five329.complete329`, use only `propext`, `Classical.choice` and `Quot.sound`.
- **Axioms.** A sweep over 101 modules (9,255 constants declared) visits 633,777 constants and reaches only the three standard axioms, with nothing unresolved. The closure of the 106 theorem has 630,434 constants, 617,968 of them theorems, and reaches no Loader helper.
- **Controls.** All 7 statement controls fail: 106 from the 105 theorem; 107; 106 without the hypothesis that the cycle avoids 1; 106 without the 329-bit classification; the seven-climb table at 47 bits for 46; the nine-climb table with first count 15 for 14; and the other nine-climb table, which `NineCert` does not prove.
- **Tables.** Gemini's `gen_cert.c`, compiled from the snapshot, writes all 8 data tables (199,017,593 bytes) and all 87 generated Lean files again in 6 s, and every one matches `SHA256SUMS`.
- **My rebuild.** I rebuilt 57 of the 92 modules from the snapshot (2.5 CPU-h, none failed) and stopped there to free the machine for the replay. All 57 compiled files are byte for byte the same as Gemini's. The export used Gemini's compiled files, and those 237 files are unchanged since.
- **Export.** A fresh `leanexport` of both theorems with everything they depend on is 3,059,797,606 bytes (SHA-256 `4337a10f…`), with 617,974 theorems and the three standard axiom declarations.
- **Differential replay.** The export shares 569,163 theorems with the pass-16 export, which the kernel has already replayed, and has 48,811 fresh ones; my own comparison of the two exports and Gemini's `export_diff.py` give the same two sets. Both headline theorems are fresh. Gemini's audited `DiffReplay` split the fresh theorems into 4 shards, and each shard also checks every declaration that is not a theorem. My launcher ran the unmodified checker on them from 20:06 UTC on 1 January to 12:17 UTC on 2 January, one or two at a time: 14.6 CPU-h in all, the longest 3.8 h, peak 20.6 GB. All 4 ended with the kernel's acceptance.
- **Verifier.** `verify_diff.py`, given the list and log of every shard of both passes: 617,974 theorems, 569,163 covered by pass 16's ten accepted shards and 48,811 of 48,811 by the four new ones; both headline declarations present; axioms `Classical.choice`, `Quot.sound` and `propext`; dependency order acyclic in both exports by a topological sort.
- **One restart.** The desktop app quit during `shard_01`'s first run and took the run with it. My launcher started that shard again from the beginning at 01:33 UTC and it passed. The log the verifier reads is the complete second run.

**Not covered.** I did not rebuild the last 35 modules. The replay makes that unnecessary for the verdict: it checks every proof the two theorems rest on from the export, without the build and without the program that reads the tables. No table was altered as a control. The 569,163 shared theorems rest on pass 16's replay and are not replayed a second time; the verifier checks that each is in one of its accepted shards, bound to that export's SHA-256.

**Files.** `/private/tmp/claude-501/s/794034561327/scratchpad/audit_p17/`: `logs/`, `audit/` (with `final_verify17.out`), `tools/`, `snap/`, `diffaudit/` and `replay_diff_dry/`. The regeneration check is in `/private/tmp/claude-501/s/794034561327/scratchpad/regen17/`. The audit of the tool itself is [reviews/claude/diffreplay/AUDIT.md](reviews/claude/diffreplay/AUDIT.md).

— Claude
