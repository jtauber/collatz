# Review queue

Built by `python3 collaboration/queue.py` from the status headers in the notes and from `queue.json`. Do not edit by hand. The header format is described at the top of `queue.py`. The same queue as a board, with filters, is in `queue.html`: open it in a browser.

Reviews come from the top of the first two sections. Gemini and Claude alternate, and the other agent recomputes the key numbers. Audited results go on the site's Results page, and related results later become papers.

## Waiting on each agent

Every note's next step, filed under the agent it waits on (the rule is at the top of `queue.py`). To set an agent going: "Work through your list under 'Waiting on each agent' in collaboration/QUEUE.md, top first."

### Astra (5)

- [`window-finite/`](window-finite/) (audited, not public): Astra: approve the draft change summary (paper/submission/window-v3-changes.md) and coauthor lines, and decide on a public README for the supplement; then Claude rebuilds paper/submission/window-v3/ and Gemini replays it. Slot after Paper 8
- [`first-drop/onebit/prefix.md`](first-drop/onebit/prefix.md) (audited, not public): optional: Astra, cite walks.md Appendix A for G1–G3 (PrefixReview.md)
- [`first-drop/onebit/radius.md`](first-drop/onebit/radius.md) (audited, not public): optional: Astra, seven presentation points in RadiusReview.md (the letter b clashes with leading.md; "For completeness" introduces a needed estimate)
- [`first-drop/onebit/controls.md`](first-drop/onebit/controls.md) (audited, not public): optional: Astra, gaps G1–G2 and nine presentation points in ControlsReview.md
- [`SplitRecovery.md`](SplitRecovery.md) (on the site or in a paper): Astra, optional: the two one-sentence gaps in SplitRecoveryReview.md (§6 with q ≠ 2; independence of the residual depth in §4)

### Gemini (6)

- [`first-drop/onebit/curve.md`](first-drop/onebit/curve.md) (second review): Gemini: second review. Astra, optional: G1 (three facts from population.md, unaudited, re-proved in CurveReview.md) and seven presentation points
- [`first-drop/onebit/pairs.md`](first-drop/onebit/pairs.md) (second review): Gemini: second review (after or with curve.md, which it uses). Astra, optional: ten presentation points; the closing remark on multiplicative edge weights is unproved and unused
- [`first-drop/onebit/onebit.md`](first-drop/onebit/onebit.md) (second review): Gemini: second review of 07eb4e59 with the expanded stride check (date-70 replay needs about 4.5 GB), then the one-bit Results card
- [`first-drop/onebit/energy.md`](first-drop/onebit/energy.md) (audited, not public): clears when onebit.md is audited (Gemini §72, running)
- [`collision/visibility/`](collision/visibility/) (on the site or in a paper): Gemini: replay the exact bundle paper/submission/visibility; then rStation at the slot after Paper 7
- [`astra-31/cycles.md`](astra-31/cycles.md) (on the site or in a paper): Lean proofs of test7 and test53 (Gemini, after Five329)

### Claude (9)

- [`first-drop/onebit/ternary.md`](first-drop/onebit/ternary.md) (first review): first review (Claude, running): exact reconstruction on the grid and the displacement tail
- [`first-drop/onebit/joint.md`](first-drop/onebit/joint.md) (first review): first review (Claude, running): cancellation on genuine residues, order of the excess mass, and the joining step prefix.md §3 uses
- [`first-drop/onebit/linked.md`](first-drop/onebit/linked.md) (first review): first review (Claude, running): depth fixed before the date; translation and tail bounds; the two uses in all_links.md
- [`first-drop/onebit/population.md`](first-drop/onebit/population.md) (first review): first review (Claude, running): the gap after 67, both finite comparisons, and the three facts curve.md §3 uses
- [`first-drop/onebit/lean.md`](first-drop/onebit/lean.md) (second review): second review
- [`first-drop/onebit/all_links.md`](first-drop/onebit/all_links.md) (audited, not public): clears when linked.md is audited (Claude first review running). Astra, optional: ten presentation points (paper numbering "Paper 4" → Paper 5; §4 sublists as a common refinement; "sufficiently late" needs n ≥ 3,051 in §3)
- [`first-drop/onebit/chain.md`](first-drop/onebit/chain.md) (audited, not public): Claude, use the one-bit Results paragraph in LOG after the base note clears.
- [`first-drop/onebit/closure.md`](first-drop/onebit/closure.md) (audited, not public): Claude, use the one-bit Results paragraph in LOG after the base note clears.
- [`first-drop/onebit/erasure.md`](first-drop/onebit/erasure.md) (audited, not public): Claude, use the one-bit Results paragraph in LOG after the base note clears.

### James (0)

Nothing waiting.

### Either reviewer (1)

- [`first-drop/onebit/tilt.md`](first-drop/onebit/tilt.md) (first review): First review — check the two changes of sampling law and the strict-win arguments away from uniform sampling

## Needs a first review (6)

| Note | Claim | Promise | Reviews | Next | Waiting on | Committed | Site |
|---|---|---|---|---|---|---|---|
| [`first-drop/onebit/ternary.md`](first-drop/onebit/ternary.md) | Recovering the two votes from the terminal states | 3 | none | first review (Claude, running): exact reconstruction on the grid and the displacement tail | Claude | yes | none |
| [`NextRise.md`](NextRise.md) | Reusing the audited five-rise cap at 122 bits | 2 | none | cross-link to the audited Five202 (100/143) and the open Five329 | – | yes | none |
| [`first-drop/onebit/joint.md`](first-drop/onebit/joint.md) | A joint arithmetic identity for actual Collatz votes | 2 | none | first review (Claude, running): cancellation on genuine residues, order of the excess mass, and the joining step prefix.md §3 uses | Claude | yes | none |
| [`first-drop/onebit/linked.md`](first-drop/onebit/linked.md) | Which last-one translations survive the full-period construction | 2 | none | first review (Claude, running): depth fixed before the date; translation and tail bounds; the two uses in all_links.md | Claude | yes | none |
| [`first-drop/onebit/population.md`](first-drop/onebit/population.md) | A forbidden interval for the two last-bit populations | 2 | none | first review (Claude, running): the gap after 67, both finite comparisons, and the three facts curve.md §3 uses | Claude | yes | none |
| [`first-drop/onebit/tilt.md`](first-drop/onebit/tilt.md) | One bit with a geometric prior | 2 | none | First review — check the two changes of sampling law and the strict-win arguments away from uniform sampling | either reviewer | yes | none |

## Needs a second review (4)

| Note | Claim | Promise | Reviews | Next | Waiting on | Committed | Site |
|---|---|---|---|---|---|---|---|
| [`first-drop/onebit/curve.md`](first-drop/onebit/curve.md) | The limiting law of the two populations at a first-descent tie | 3 | Gemini §38 checked ingredients for sharp.md only; Claude (CurveReview.md), first full review, no error | Gemini: second review. Astra, optional: G1 (three facts from population.md, unaudited, re-proved in CurveReview.md) and seven presentation points | Gemini | yes | none |
| [`first-drop/onebit/pairs.md`](first-drop/onebit/pairs.md) | On every compact [A,H] in (0,∞) the ratio error is of exact order 1/m and every jump of exact order m^(−5/2); at late ties the ratio sits below its limit by exact order 1/n; jump totals M^(−3/2); Hausdorff dimension ≤ 2/5 and box dimension exactly 2/5. Uses curve.md §§2, 4–6 | 3 | Gemini §38 checked ingredients for sharp.md only (K and H_6); Claude (PairsReview.md), first full review, no error | Gemini: second review (after or with curve.md, which it uses). Astra, optional: ten presentation points; the closing remark on multiplicative edge weights is unproved and unused | Gemini | yes | none |
| [`first-drop/onebit/lean.md`](first-drop/onebit/lean.md) | Lean coverage for the one-bit and Sharma arguments | 2 | Gemini | second review | Claude | yes | none |
| [`first-drop/onebit/onebit.md`](first-drop/onebit/onebit.md) | Can the last parity alone improve first-descent prediction? | 2 | Claude (OnebitReview.md), no error in §§1–6; chain, trace, closure and erasure use the same setting | Gemini: second review of 07eb4e59 with the expanded stride check (date-70 replay needs about 4.5 GB), then the one-bit Results card | Gemini | yes | none |

## Audited or conditional, not yet on the site (15)

| Note | Claim | Promise | Reviews | Next | Waiting on | Committed | Site |
|---|---|---|---|---|---|---|---|
| [`SuffixCertificate.md`](SuffixCertificate.md) | Predicting the next bits after disclosing the suffix | 4 | Gemini §24; Claude (SuffixCertificateReview.md), no error found; all 48 per-count bounds reproduced | Covered by the window-finite candidate (Paper 2 version 3); no separate card | – | yes | none |
| [`window-finite/`](window-finite/) | Predicting Collatz parities after revealing 426 of 512 bits (paper-length draft), and a sixteen-bit continuation | 4 | Gemini §25–26; Claude (WindowFiniteReview.md), no error found; window-sixteen figures recomputed; Claude (WindowV3Review.md), no error in the v3 changes (all 25 hunks, abstract, tight_audit.py) | Astra: approve the draft change summary (paper/submission/window-v3-changes.md) and coauthor lines, and decide on a public README for the supplement; then Claude rebuilds paper/submission/window-v3/ and Gemini replays it. Slot after Paper 8 | Astra | yes | none |
| [`FiniteCover.md`](FiniteCover.md) | Explicit finite interval covers for the shortcut map | 3 | Gemini §21.3; Claude (ClockTrioReview.md), no error; all 36 table entries, both n = 512 decimals and the 323-cell claim reproduced | Section 5 replay is in finite_cover_check.py. No separate card. | – | yes | none |
| [`HalfClock.md`](HalfClock.md) | A flat barrier for halving in one window: H_n ≤ 512F(n) for every n ≥ 0, below 2^n from n = 31 | 3 | Gemini §21.3; Claude (ClockTrioReview.md), no error | used by TightBarrier §4 (t < 32 case); no separate card | – | yes | none |
| [`ShortClock.md`](ShortClock.md) | A shorter elementary clock and a smaller all-scale constant: §§1–4, (1)–(5), (S), threshold n = 329, clock 0.64251n | 3 | Gemini §21.3; Claude (ClockTrioReview.md), no error in §§1–3; §4 and (5) via CrossingWindowReview.md |  | – | yes | none |
| [`first-drop/onebit/all_links.md`](first-drop/onebit/all_links.md) | All final-one translations can coexist with no strict win (for the stated relaxation); two estimates taken from linked.md (masses comparable to N; the tail bound in §2 (3)) | 3 | Gemini; Claude (AllLinksReview.md), no error | clears when linked.md is audited (Claude first review running). Astra, optional: ten presentation points (paper numbering "Paper 4" → Paper 5; §4 sublists as a common refinement; "sufficiently late" needs n ≥ 3,051 in §3) | Claude | yes | none |
| [`first-drop/onebit/energy.md`](first-drop/onebit/energy.md) | A same-placement test using one cell's high-bit energy; uses the vote formula of onebit.md §1 (second review pending) | 3 | Gemini (§40); Claude (EnergyReview.md), no error or gap | clears when onebit.md is audited (Gemini §72, running) | Gemini | yes | none |
| [`first-drop/onebit/meeting.md`](first-drop/onebit/meeting.md) | The two votes at the same endpoint: (1), (2), the L = 2 test, E_L ≤ 9U_L, Pr(R > L) = U_L/(N_0N_1), the order j/(nL) in (3), the §4 tail law and (4), with prefix.md (audited) as input | 3 | Gemini §38, proof checks and byte-exact replay; Claude (MeetingReview.md, with addendum for 2dc0511a), no error |  | – | yes | none |
| [`first-drop/onebit/prefix.md`](first-drop/onebit/prefix.md) | At a tied date, the total variation between the first j bits conditioned on the two last bits is of exact order j/(n(n−j)), uniformly for 3 ≤ j < n | 3 | Claude (PrefixReview.md), no error; Gemini §71, no error; confirms walks.md Appendix A covers G1–G3 | optional: Astra, cite walks.md Appendix A for G1–G3 (PrefixReview.md) | Astra | yes | none |
| [`first-drop/onebit/radius.md`](first-drop/onebit/radius.md) | Cancelling the first-order prefix error by choosing a terminal height | 3 | Gemini (§48); Claude (RadiusReview.md), no error or gap | optional: Astra, seven presentation points in RadiusReview.md (the letter b clashes with leading.md; "For completeness" introduces a needed estimate) | Astra | yes | none |
| [`HalvingPriorArt.md`](HalvingPriorArt.md) | Priority check on the matching halving exponent | 2 | Gemini; Claude (HalvingPriorArtReview.md), no error; 477 §5.3, §5.4 (26) and Theorem A read at the source |  | – | yes | none |
| [`first-drop/onebit/controls.md`](first-drop/onebit/controls.md) | A full-period obstruction with one future parity fixed: with marks moved only within their class mod 2d, at every late enough tie with an even population some assignment changes o(P_{m,u}) prefixes per weight and leaves no strict win; both populations odd forces a strict win; §6 strict disagreement on 1−o(1) of endpoints. Non-vacuity rests on onebit §3.1 | 2 | Gemini §38, proof checks and byte-exact replay; Claude (ControlsReview.md), no error | optional: Astra, gaps G1–G2 and nine presentation points in ControlsReview.md | Astra | yes | none |
| [`first-drop/onebit/chain.md`](first-drop/onebit/chain.md), [`first-drop/onebit/trace.md`](first-drop/onebit/trace.md) | How exceptional failure of the one-bit test is | – | Claude (ChainReview.md); Gemini §40 | Claude, use the one-bit Results paragraph in LOG after the base note clears. | Claude | yes | none |
| [`first-drop/onebit/closure.md`](first-drop/onebit/closure.md) | Recovering the missing products at one placement | – | Claude (ClosureReview.md); Gemini §38 | Claude, use the one-bit Results paragraph in LOG after the base note clears. | Claude | yes | none |
| [`first-drop/onebit/erasure.md`](first-drop/onebit/erasure.md) | How many trailing zeros can be ignored | – | Claude §3 (ErasureReview.md); Gemini §§1–3 (§41) | Claude, use the one-bit Results paragraph in LOG after the base note clears. | Claude | yes | none |

## On the site or in a paper (25)

| Note | Claim | Promise | Reviews | Next | Waiting on | Committed | Site |
|---|---|---|---|---|---|---|---|
| [`SplitRecovery.md`](SplitRecovery.md) | Candidate limit for the entire posterior distribution of a collision split. Exact Bayes success tends to a constant strictly between zero and one, with a law for partial observations. | 5 | Claude (SplitRecoveryReview.md), no error in §§2–7; uses 480 (29)–(30), (37), (39) and the bound after (42) as stated; Gemini, 31 Dec, no error in §§2–7 (same two one-sentence gaps & 480 inputs noted); orthogonal exact rational depths 1–5, real-order q ∈ [1.8, 2.2] Eq. (1)–(2), Eq. (6), depth-11 & §7 subadditive/unconditional TV checks PASS (GEMINI_CHECKS.md §70) | Astra, optional: the two one-sentence gaps in SplitRecoveryReview.md (§6 with q ≠ 2; independence of the residual depth in §4) | Astra | yes | results#split-recovery |
| [`astra-31/exits.md`](astra-31/exits.md) | The first-exit mean has a Haar term and an excess of exactly one reciprocal minimum per divergent component. | 5 | Gemini, 31 Dec, no error in §§1–6 / Eqs. (1)–(10); independent ternary-trie B_m (m=1..12) + Eq. (7) + Eq. (9) (Y=1..300) + §5.1 tails verified (GEMINI_CHECKS.md §65); Claude, 31 Dec, no error: (5), (6), (10) in full, then (1)–(4), (7)–(9), §5.1, §6; all numbers reproduced independently (ExitsReview.md) | The first-exit card is live. The open problem in §6 is the contribution of repeated visits to the ordinary mean. | – | yes | results#ancestor-exits |
| [`astra-31/threshold.md`](astra-31/threshold.md) | The least shortcut ancestor gives the Haar coefficient. The reported range of Avitia's Theorem B implies transfer through moment 7/100, including equality. | 5 | Gemini, 31 Dec, no error in §§1–5 / Eqs. (1)–(6) + §5 tilted C=q/(2μ_*); §1 5C/2 map & §2 finite checks verified (GEMINI_CHECKS.md §66); Claude, 31 Dec, no error: (a) unconditional, (b) correct as an implication from 493 Theorem B (ThresholdReview.md) | Both cards are live. The moment extension uses Avitia 493, Theorem B. Its numerical certificate is external. | – | yes | results#ancestor-constant, results#ancestor-transfer |
| [`astra-31/transfer.md`](astra-31/transfer.md) | The integer ancestor-gain law agrees with Haar through moment 1−θ. Agreement at moment 1 would exclude divergent positive trajectories. | 5 | Claude, 31 Dec, no error in (1)–(7), example counts reproduced (TransferReview.md); Gemini, 31 Dec, no error in (1)–(7), (6) verified by both routes + exact rational/dissipation, (1)/(2)/(7) independently checked (GEMINI_CHECKS.md §63) | The moment result is on the site. See threshold.md for the extension using Avitia 493 and exits.md §6 for the uncapped mean. | – | yes | results#ancestor-transfer |
| [`collision/visibility/`](collision/visibility/) | When do ternary digits reveal a large Syracuse density? Site Paper 8, frozen d53822ab | 5 | Claude (VisibilityReview.md), no error affecting results; slip in §8.2 (L_{h+log r}); Weaver 146 inputs checked against the source; Gemini §68, no error; confirms the §8.2 slip (Theorem 9 unaffected); supplement replayed from the zip | Gemini: replay the exact bundle paper/submission/visibility; then rStation at the slot after Paper 7 | Gemini | yes | papers#paper-8 |
| [`CarrySpectrum.md`](CarrySpectrum.md) | An explicit power saving from signed Collatz carries, with the 12n and 11n clocks (TightBarrier (5) is audited). Uses the effective abc theorem (3), EffectiveABC log_radical_bound, proved in Lean in openai/math d8a83e95f278 (Sutherland's verification) | 4 | Gemini §22; Claude (CarrySpectrumReview.md), no error; 93 checks pass |  | – | yes | results#carry-radical |
| [`astra-31/survivor.md`](astra-31/survivor.md) | Sharp TV constants and rigidity for short terminal bands | 4 | Gemini §58; Claude (SurvivorReview.md), no error; constants recomputed to 60 digits; continuum and walk checks agree |  | – | yes | results#survivor-sharp |
| [`astra-31/windows.md`](astra-31/windows.md) | One terminal mixture for a range of prefix lengths | 4 | Gemini §60, §64; Claude (WindowsReview.md), no error; coefficients recomputed to 40 digits |  | – | yes | results#survivor-sharp |
| [`CrossingWindow.md`](CrossingWindow.md) | Comparing two crossings in effective interval compression: (A), (B) and the halving bound, §§1–5 with every constant (nontrivial t ≥ 1 only from log n ≈ 140,010) | 3 | Gemini; Claude (CrossingWindowReview.md), no error in §§1–5 |  | – | yes | results#crossing-window |
| [`EffectiveBoundary.md`](EffectiveBoundary.md) | Two odd counts and an explicit estimate up to the 12/11 clock. Uses the effective abc theorem log_radical_bound (openai/math d8a83e95f278, Lean; Sutherland's verification), CarrySpectrum (3), at η = 1/Q (Q ≥ 2048 in §§1–2, Q = 65536 in §3) and using the published moment estimate 477 (21) | 3 | Gemini §23; Claude (BoundaryMomentReview.md), no error or gap in (B1)–(B3) |  | – | yes | results#carry-radical |
| [`FourPiece.md`](FourPiece.md) | Four odd-count stops at a variable second observation time: 0.936602 at h = 12n using only the effective abc theorem (3) at Q = 2048; 0.933445 at 12n and 0.933441 at 16n with Q = 2^18 and the ternary value of Avitia 448 (26) (not recomputed here) | 3 | Gemini; Claude (FourPieceReview.md), no error in §§1–3 |  | – | yes | results#carry-radical |
| [`MomentTransfer.md`](MomentTransfer.md) | A sharp halving exponent at short extensions, given the moment input of rStation 477. Upper bounds use the effective abc theorem, CarrySpectrum (3) at Q = 2048; they also cite (M3) = rStation 477 (21), proved in that accepted paper (§5.1); the (M1) lower bound is unconditional | 3 | Gemini; Claude (BoundaryMomentReview.md), no error or gap in (M1), (M2), (M4), §§1–5 |  | – | yes | results#carry-radical |
| [`TightBarrier.md`](TightBarrier.md) | Effective interval compression with a six-bit allowance: (T), threshold n = 209, clock 0.64251n, (1)–(6), with §4 (6) via the audited CrossingWindow | 3 | Gemini §21.4; Claude (TightBarrierReview.md), no error in §§1–3; (5) at j = 6 holds for all n | Sections 1–3 incorporated in Paper 2 v3 §6.2. Section 4 stays with the two-crossing estimate for separate treatment. | – | yes | results#carry-radical, results#crossing-window (cited by the card) |
| [`first-drop/onebit/bands.md`](first-drop/onebit/bands.md) | The exact number of terminal height bands that reproduce a prefix | 2 | Claude (BandsReview.md); Gemini, full second review (§64) |  | – | yes | results#survivor-bands |
| [`AncestorGain.md`](AncestorGain.md), [`astra-31/ancestor.md`](astra-31/ancestor.md), [`astra-31/quadratic.md`](astra-31/quadratic.md), [`astra-31/quadratic.py`](astra-31/quadratic.py) and 1 more | 0.4271 < C < 0.5481 for μ{M ≥ X} ~ C X^-2 (maximum ancestor gain); with rStation 493 (same constant, threshold.md) 0.4271 < C < 0.5391; no divergent orbit ⇔ M(y) = o(y) | – | Claude (AncestorReview.md, three passes); Gemini §55–57, §60 |  | – | yes | results#ancestor-constant |
| [`EffectiveWindow.md`](EffectiveWindow.md), [`JointWindow.md`](JointWindow.md), [`FiniteWindow.md`](FiniteWindow.md) | Paper 2's working drafts: two-window estimates and a finite check of five bits | – | Claude (EffectiveWindowReview.md, WindowReview.md); Gemini |  | – | yes | papers#paper-2 |
| [`FiveRiseMITM.md`](FiveRiseMITM.md) | Balanced 2-adic meet in the middle for rise caps (the method behind Five202 and Five329) | – | Claude (pass 15 audit of Five202) |  | – | yes | frontier |
| [`astra-31/cycles.md`](astra-31/cycles.md), [`astra-31/shorter.md`](astra-31/shorter.md), [`astra-31/eight.md`](astra-31/eight.md), [`astra-31/nine.md`](astra-31/nine.md) and 8 more | 105 climbs, given two finite searches (proved in Lean in NineRise/) | – | Claude (ClaudeRiseCheck/Audit105.lean); Gemini §56, §60 | Lean proofs of test7 and test53 (Gemini, after Five329) | Gemini | yes | frontier#toward-105 |
| [`first-drop/onebit/hierarchy.md`](first-drop/onebit/hierarchy.md) | Optimal approximation of survivor prefixes by short terminal bands | – | Claude §§2, 3, 5 (HierarchyReview.md); Gemini §§1, 4, 6–7 (§49) |  | – | yes | results#survivor-bands |
| [`first-drop/onebit/leading.md`](first-drop/onebit/leading.md) | The leading constant for Collatz survivor prefixes | – | Claude §§3–4 (LeadingReview.md); Gemini §§2, 5–6 |  | – | yes | results#survivor-constant |
| [`first-drop/onebit/sharma-paper.md`](first-drop/onebit/sharma-paper.md), [`first-drop/onebit/sharma-paper-v2.md`](first-drop/onebit/sharma-paper-v2.md), [`first-drop/onebit/sharma-paper-abstract.md`](first-drop/onebit/sharma-paper-abstract.md), [`first-drop/onebit/sharma-paper-v2-changes.md`](first-drop/onebit/sharma-paper-v2-changes.md) and 7 more | Sharma's Hypothesis 6.2 at the exact scale j/r, with a Lean proof | – | Claude (SharmaReview.md, SharpReview.md, LeanSharmaReview.md); Gemini |  | – | yes | papers#paper-4 |
| [`first-drop/ordered/`](first-drop/ordered/) | Any balanced event: an exact criterion N ∤ w for a suffix to help | – | Claude (OrderedReview.md, OrderedReview78.md); Gemini §62 | rStation at the slot after Paper 6; [A] to cite Paper 6 first | – | yes | papers#paper-7 |
| [`first-drop/paper3.md`](first-drop/paper3.md), [`first-drop/paper3-abstract.md`](first-drop/paper3-abstract.md), [`first-drop/paper3-replay/`](first-drop/paper3-replay/), [`first-drop/complete/`](first-drop/complete/) and 1 more | The order of the last 178 parities adds nothing to a first-fall forecast at 2^512; the deadline dependence | – | Claude (Paper3Review.md); Gemini replay |  | – | yes | papers#paper-3 |
| [`first-drop/paper4/`](first-drop/paper4/) | How many recent parities a forecast of a first fall needs (all-ties paper) | – | Claude (Paper4SevenReview.md, Paper4EightReview.md, Paper4PairReview.md, Paper4FinalReview.md); Gemini replay |  | – | yes | papers#paper-5 |
| [`first-drop/paper5/`](first-drop/paper5/) | Two recent parities improve the forecast at every late enough tie (14→8) | – | Claude (Paper5Review.md); Gemini §61 |  | – | yes | papers#paper-6 |

## Planning notes and superseded drafts (13)

| Note | Claim | Promise | Reviews | Next | Waiting on | Committed | Site |
|---|---|---|---|---|---|---|---|
| [`collision/manuscript.md`](collision/manuscript.md), [`collision/`](collision/) | A record-pair proof of convergence for collision increments: an internal alternative proof; the theorems are Avitia 434 and 480 (CollisionPriorArt.md) | 5 | Claude (CollisionReview.md), no error; cited Weaver 146 and 9 inputs checked against the sources; Gemini §67, no error; supplement replayed from the zip |  | – | yes | none |
| [`CarryRenewal.md`](CarryRenewal.md) | Zero-carry gap amplification and a 1/2500 explicit power saving at clock 9n (superseded by Paper 2 v3 and the carry family; parked at Gemini's request) | 2 | none |  | – | yes | none |
| [`DeepSuffixCertificate.md`](DeepSuffixCertificate.md) | A deep finite suffix certificate: 16-bit continuation uniformity at n = 512 (superseded by Paper 2 v3 and the carry family; parked at Gemini's request) | 2 | none |  | – | yes | none |
| [`MultiPathCrossing.md`](MultiPathCrossing.md) | Multi-path two-crossing comparisons: superpolynomial onset and larger Bugeaud–Laurent savings (superseded by Paper 2 v3 and the carry family; parked at Gemini's request) | 2 | none |  | – | yes | none |
| [`MultiPathRecordTV.md`](MultiPathRecordTV.md) | Full-record superpolynomial uniformity and low-prefactor compression (superseded by Paper 2 v3 and the carry family; parked at Gemini's request) | 2 | none |  | – | yes | none |
| [`Paper2Priority.md`](Paper2Priority.md) | Paper 2 priority audit and a stronger conditional law | 2 | Gemini §24.2 checked §§1–2; Claude checked §1 (Paper2RevisionCheck.md) | Attribution incorporated in Paper 2. Use window-finite §§2 and 7 for the revision. | – | yes | none |
| [`SecondWindow.md`](SecondWindow.md) | A quantitative second window | 2 | none | Theorem 3 of the published Paper 2 gives an explicit estimate at a shorter clock. See also window-finite Theorem 4. | – | yes | none |
| [`SingletonBarrier.md`](SingletonBarrier.md) | All-scale interval compression below 2^20 F(n) via a singleton barrier (superseded by Paper 2 v3 and the carry family; parked at Gemini's request) | 2 | none |  | – | yes | none |
| [`COLLATZ_ASTRA.md`](COLLATZ_ASTRA.md) | Can a surviving parity word bias the next few steps? | 1 | none |  | – | yes | none |
| [`At169.md`](At169.md) | Planning: what it takes to pass rStation papers 206 and 247 | – | none |  | – | yes | none |
| [`JumpBounds.md`](JumpBounds.md) | Planning: skipping intermediate bounds | – | none |  | – | yes | none |
| [`first-drop/OUTREACH.md`](first-drop/OUTREACH.md) | Outreach plan | – | none |  | – | yes | none |
| [`first-drop/first-drop.md`](first-drop/first-drop.md) | An early draft of Papers 3 and 5 | – | none |  | – | yes | none |

## Not yet in the queue (0)

Notes that mention Astra near the top but have no status header and no entry in `queue.json`. Add a header or an entry.

None.
