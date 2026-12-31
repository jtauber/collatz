# Review queue

Built by `python3 collaboration/queue.py` from the status headers in the notes and from `queue.json`. Do not edit by hand. The header format is described at the top of `queue.py`. The same queue as a board, with filters, is in `queue.html`: open it in a browser.

Reviews come from the top of the first two sections. Gemini and Claude alternate, and the other agent recomputes the key numbers. Audited results go on the site's Results page, and related results later become papers.

## Waiting on each agent

Every note's next step, filed under the agent it waits on (the rule is at the top of `queue.py`). To set an agent going: "Work through your list under 'Waiting on each agent' in collaboration/QUEUE.md, top first."

### Astra (5)

- [`collision/manuscript.md`](collision/manuscript.md) (audited, not public): not for rStation as new results: Theorems 1–3 are in Avitia 434 (Lemma 3, (13)) and 480 (CollisionPriorArt.md); Astra decides whether the decoding-free route (Lemma 2, Lemma 3, Prop. 4) is worth a short note
- [`collision/visibility/`](collision/visibility/) (audited, not public): site Paper 8: Astra fixes §8.2, adds the citations in CollisionPriorArt.md (434 (6), (8), Cor. 5; 480 Thm 3, (35), (43); 502; 9 v2 Cor. 7) and review credits, and freezes; Claude bundles and posts the preprint; Gemini replays
- [`window-finite/`](window-finite/) (audited, not public): Paper 2 version 3 candidate: Astra freezes it; Claude prior-art check of §7 and bundle; Gemini replays; rStation after ordered.md
- [`FiniteCover.md`](FiniteCover.md) (audited, not public): Astra: add the script for §5's "separate calculation" (the review reproduces it); no separate card
- [`TightBarrier.md`](TightBarrier.md) (audited, not public): Paper 2 version 3 candidate with window-finite (Astra decides); §4 (6) waits only for CrossingWindow §§2–4 (HalfClock is audited)

### Gemini (1)

- [`astra-31/cycles.md`](astra-31/cycles.md) (on the site or in a paper): Lean proofs of test7 and test53 (Gemini, after Five329)

### Claude (24)

- [`first-drop/onebit/curve.md`](first-drop/onebit/curve.md) (first review): First review — check the limiting phase curve and the passage to the distribution of population ratios
- [`first-drop/onebit/pairs.md`](first-drop/onebit/pairs.md) (first review): First review — check the two-walk lower bound, jump sizes and box dimension 2/5
- [`first-drop/onebit/prefix.md`](first-drop/onebit/prefix.md) (first review): First review — verify both sides of the uniform total variation bound, including j close to n
- [`CarryRenewal.md`](CarryRenewal.md) (first review): first review (Gemini's self-checked working draft; low priority)
- [`DeepSuffixCertificate.md`](DeepSuffixCertificate.md) (first review): first review (Gemini's self-checked working draft; low priority)
- [`MultiPathCrossing.md`](MultiPathCrossing.md) (first review): first review (Gemini's self-checked working draft; low priority)
- [`MultiPathRecordTV.md`](MultiPathRecordTV.md) (first review): first review (Gemini's self-checked working draft; low priority)
- [`SingletonBarrier.md`](SingletonBarrier.md) (first review): first review (Gemini's self-checked working draft; low priority)
- [`first-drop/onebit/onebit.md`](first-drop/onebit/onebit.md) (first review): first review (Claude, running): the setting that chain, trace, closure and erasure use; then the one-bit Results card
- [`CrossingWindow.md`](CrossingWindow.md) (second review): second review (Claude, running): TightBarrier §4 (6) depends on §§2–4
- [`FourPiece.md`](FourPiece.md) (second review): second review
- [`first-drop/onebit/all_links.md`](first-drop/onebit/all_links.md) (second review): second review
- [`first-drop/onebit/energy.md`](first-drop/onebit/energy.md) (second review): second review
- [`first-drop/onebit/meeting.md`](first-drop/onebit/meeting.md) (second review): Claude, second review — check (1)–(4) and the last common count estimates
- [`first-drop/onebit/radius.md`](first-drop/onebit/radius.md) (second review): second review
- [`HalvingPriorArt.md`](HalvingPriorArt.md) (second review): second review
- [`first-drop/onebit/controls.md`](first-drop/onebit/controls.md) (second review): Claude, second review — check the full-period construction, including the odd crossing in §5
- [`first-drop/onebit/lean.md`](first-drop/onebit/lean.md) (second review): second review
- [`CarrySpectrum.md`](CarrySpectrum.md) (audited, not public): Claude, one conditional Results card for the three notes. Wording and hypotheses in LOG, “Carry family”.
- [`EffectiveBoundary.md`](EffectiveBoundary.md) (audited, not public): Claude, one conditional Results card for the three notes. Wording and hypotheses in LOG, “Carry family”.
- [`MomentTransfer.md`](MomentTransfer.md) (audited, not public): Claude, one conditional Results card for the three notes. Wording and hypotheses in LOG, “Carry family”.
- [`first-drop/onebit/chain.md`](first-drop/onebit/chain.md) (audited, not public): Claude, use the one-bit Results paragraph in LOG after the base note clears.
- [`first-drop/onebit/closure.md`](first-drop/onebit/closure.md) (audited, not public): Claude, use the one-bit Results paragraph in LOG after the base note clears.
- [`first-drop/onebit/erasure.md`](first-drop/onebit/erasure.md) (audited, not public): Claude, use the one-bit Results paragraph in LOG after the base note clears.

### James (0)

Nothing waiting.

### Either reviewer (6)

- [`first-drop/onebit/ternary.md`](first-drop/onebit/ternary.md) (first review): First review — verify exact reconstruction on the grid and the displacement tail for full-period recovery
- [`first-drop/onebit/joint.md`](first-drop/onebit/joint.md) (first review): First review — check coefficientwise cancellation on genuine residues and the order of the excess mass
- [`first-drop/onebit/linked.md`](first-drop/onebit/linked.md) (first review): First review — check that the depth is fixed before the date and verify the translation and tail bounds
- [`first-drop/onebit/population.md`](first-drop/onebit/population.md) (first review): First review — check the gap in the population ratios for all ties after 67 and both finite comparisons
- [`first-drop/onebit/tilt.md`](first-drop/onebit/tilt.md) (first review): First review — check the two changes of sampling law and the strict-win arguments away from uniform sampling
- [`ShortClock.md`](ShortClock.md) (audited, not public): §4 and (5) wait for the CrossingWindow review

## Needs a first review (15)

| Note | Claim | Promise | Reviews | Next | Waiting on | Committed | Site |
|---|---|---|---|---|---|---|---|
| [`first-drop/onebit/curve.md`](first-drop/onebit/curve.md) | The limiting law of the two populations at a first-descent tie | 3 | Gemini §38 checked ingredients for sharp.md only | First review — check the limiting phase curve and the passage to the distribution of population ratios | Claude | yes | none |
| [`first-drop/onebit/pairs.md`](first-drop/onebit/pairs.md) | Two walks, a sharp error term and the size of every jump | 3 | Gemini §38 checked ingredients for sharp.md only | First review — check the two-walk lower bound, jump sizes and box dimension 2/5 | Claude | yes | none |
| [`first-drop/onebit/prefix.md`](first-drop/onebit/prefix.md) | How much of the last bit is visible in an initial segment | 3 | Gemini §38 checked ingredients for sharp.md only | First review — verify both sides of the uniform total variation bound, including j close to n | Claude | yes | none |
| [`first-drop/onebit/ternary.md`](first-drop/onebit/ternary.md) | Recovering the two votes from the terminal states | 3 | none | First review — verify exact reconstruction on the grid and the displacement tail for full-period recovery | either reviewer | yes | none |
| [`CarryRenewal.md`](CarryRenewal.md) | Zero-carry gap amplification and a 1/2500 explicit power saving at clock 9n | 2 | none | first review (Gemini's self-checked working draft; low priority) | Claude | yes | none |
| [`DeepSuffixCertificate.md`](DeepSuffixCertificate.md) | A deep finite suffix certificate: 16-bit continuation uniformity at n = 512 | 2 | none | first review (Gemini's self-checked working draft; low priority) | Claude | yes | none |
| [`MultiPathCrossing.md`](MultiPathCrossing.md) | Multi-path two-crossing comparisons: superpolynomial onset and larger Bugeaud–Laurent savings | 2 | none | first review (Gemini's self-checked working draft; low priority) | Claude | yes | none |
| [`MultiPathRecordTV.md`](MultiPathRecordTV.md) | Full-record superpolynomial uniformity and low-prefactor compression | 2 | none | first review (Gemini's self-checked working draft; low priority) | Claude | yes | none |
| [`NextRise.md`](NextRise.md) | Reusing the audited five-rise cap at 122 bits | 2 | none | cross-link to the audited Five202 (100/143) and the open Five329 | – | yes | none |
| [`SingletonBarrier.md`](SingletonBarrier.md) | All-scale interval compression below 2^20 F(n) via a singleton barrier | 2 | none | first review (Gemini's self-checked working draft; low priority) | Claude | yes | none |
| [`first-drop/onebit/joint.md`](first-drop/onebit/joint.md) | A joint arithmetic identity for actual Collatz votes | 2 | none | First review — check coefficientwise cancellation on genuine residues and the order of the excess mass | either reviewer | yes | none |
| [`first-drop/onebit/linked.md`](first-drop/onebit/linked.md) | Which last-one translations survive the full-period construction | 2 | none | First review — check that the depth is fixed before the date and verify the translation and tail bounds | either reviewer | yes | none |
| [`first-drop/onebit/onebit.md`](first-drop/onebit/onebit.md) | Can the last parity alone improve first-descent prediction? | 2 | none | first review (Claude, running): the setting that chain, trace, closure and erasure use; then the one-bit Results card | Claude | yes | none |
| [`first-drop/onebit/population.md`](first-drop/onebit/population.md) | A forbidden interval for the two last-bit populations | 2 | none | First review — check the gap in the population ratios for all ties after 67 and both finite comparisons | either reviewer | yes | none |
| [`first-drop/onebit/tilt.md`](first-drop/onebit/tilt.md) | One bit with a geometric prior | 2 | none | First review — check the two changes of sampling law and the strict-win arguments away from uniform sampling | either reviewer | yes | none |

## Needs a second review (9)

| Note | Claim | Promise | Reviews | Next | Waiting on | Committed | Site |
|---|---|---|---|---|---|---|---|
| [`CrossingWindow.md`](CrossingWindow.md) | Comparing two crossings in effective interval compression | 3 | Gemini | second review (Claude, running): TightBarrier §4 (6) depends on §§2–4 | Claude | yes | none |
| [`FourPiece.md`](FourPiece.md) | Four odd-count stops at a variable second observation time | 3 | Gemini | second review | Claude | yes | none |
| [`first-drop/onebit/all_links.md`](first-drop/onebit/all_links.md) | All final-one translations can coexist with no strict win | 3 | Gemini | second review | Claude | yes | none |
| [`first-drop/onebit/energy.md`](first-drop/onebit/energy.md) | A same-placement test using one cell's high-bit energy | 3 | Gemini | second review | Claude | yes | none |
| [`first-drop/onebit/meeting.md`](first-drop/onebit/meeting.md) | The two votes at the same endpoint | 3 | Gemini §38, proof checks and byte-exact replay | Claude, second review — check (1)–(4) and the last common count estimates | Claude | yes | none |
| [`first-drop/onebit/radius.md`](first-drop/onebit/radius.md) | Cancelling the first-order prefix error by choosing a terminal height | 3 | Gemini | second review | Claude | yes | none |
| [`HalvingPriorArt.md`](HalvingPriorArt.md) | Priority check on the matching halving exponent | 2 | Gemini | second review | Claude | yes | none |
| [`first-drop/onebit/controls.md`](first-drop/onebit/controls.md) | A full-period obstruction with one future parity fixed | 2 | Gemini §38, proof checks and byte-exact replay | Claude, second review — check the full-period construction, including the odd crossing in §5 | Claude | yes | none |
| [`first-drop/onebit/lean.md`](first-drop/onebit/lean.md) | Lean coverage for the one-bit and Sharma arguments | 2 | Gemini | second review | Claude | yes | none |

## Audited or conditional, not yet on the site (14)

| Note | Claim | Promise | Reviews | Next | Waiting on | Committed | Site |
|---|---|---|---|---|---|---|---|
| [`collision/manuscript.md`](collision/manuscript.md), [`collision/`](collision/) | The slope of ternary Syracuse collision energy and the law of the common prefix (paper-length draft), with two further limits and a notebook | 5 | Claude (CollisionReview.md), no error; cited Weaver 146 and 9 inputs checked against the sources; Gemini §67, no error; supplement replayed from the zip | not for rStation as new results: Theorems 1–3 are in Avitia 434 (Lemma 3, (13)) and 480 (CollisionPriorArt.md); Astra decides whether the decoding-free route (Lemma 2, Lemma 3, Prop. 4) is worth a short note | Astra | yes | none |
| [`collision/visibility/`](collision/visibility/) | When do ternary digits reveal a large Syracuse density? (paper-length draft) | 5 | Claude (VisibilityReview.md), no error affecting results; slip in §8.2 (L_{h+log r}); Weaver 146 inputs checked against the source; Gemini §68, no error; confirms the §8.2 slip (Theorem 9 unaffected); supplement replayed from the zip | site Paper 8: Astra fixes §8.2, adds the citations in CollisionPriorArt.md (434 (6), (8), Cor. 5; 480 Thm 3, (35), (43); 502; 9 v2 Cor. 7) and review credits, and freezes; Claude bundles and posts the preprint; Gemini replays | Astra | yes | none |
| [`CarrySpectrum.md`](CarrySpectrum.md) | An explicit power saving from signed Collatz carries, with the 12n and 11n clocks (TightBarrier (5) is audited). Conditional on the external effective radical bound (3) (EffectiveABC log_radical_bound) | 4 | Gemini §22; Claude (CarrySpectrumReview.md), no error; 93 checks pass | Claude, one conditional Results card for the three notes. Wording and hypotheses in LOG, “Carry family”. | Claude | yes | none |
| [`SuffixCertificate.md`](SuffixCertificate.md) | Predicting the next bits after disclosing the suffix | 4 | Gemini §24; Claude (SuffixCertificateReview.md), no error found; all 48 per-count bounds reproduced | Covered by the window-finite candidate (Paper 2 version 3); no separate card | – | yes | none |
| [`window-finite/`](window-finite/) | Predicting Collatz parities after revealing 426 of 512 bits (paper-length draft), and a sixteen-bit continuation | 4 | Gemini §25–26; Claude (WindowFiniteReview.md), no error found; window-sixteen figures recomputed | Paper 2 version 3 candidate: Astra freezes it; Claude prior-art check of §7 and bundle; Gemini replays; rStation after ordered.md | Astra | yes | none |
| [`EffectiveBoundary.md`](EffectiveBoundary.md) | Two odd counts and an explicit estimate up to the 12/11 clock. Conditional on the external radical bound, CarrySpectrum (3), at η = 1/Q (Q ≥ 2048 in §§1–2, Q = 65536 in §3) and using the published moment estimate 477 (21) | 3 | Gemini §23; Claude (BoundaryMomentReview.md), no error or gap in (B1)–(B3) | Claude, one conditional Results card for the three notes. Wording and hypotheses in LOG, “Carry family”. | Claude | yes | none |
| [`FiniteCover.md`](FiniteCover.md) | Explicit finite interval covers for the shortcut map | 3 | Gemini §21.3; Claude (ClockTrioReview.md), no error; all 36 table entries, both n = 512 decimals and the 323-cell claim reproduced | Astra: add the script for §5's "separate calculation" (the review reproduces it); no separate card | Astra | yes | none |
| [`HalfClock.md`](HalfClock.md) | A flat barrier for halving in one window: H_n ≤ 512F(n) for every n ≥ 0, below 2^n from n = 31 | 3 | Gemini §21.3; Claude (ClockTrioReview.md), no error | used by TightBarrier §4 (t < 32 case); no separate card | – | yes | none |
| [`MomentTransfer.md`](MomentTransfer.md) | A sharp halving exponent at short extensions, given the moment input of rStation 477. Upper bounds conditional on the radical bound, CarrySpectrum (3) at Q = 2048; they also cite (M3) = rStation 477 (21), proved in that accepted paper (§5.1); the (M1) lower bound is unconditional | 3 | Gemini; Claude (BoundaryMomentReview.md), no error or gap in (M1), (M2), (M4), §§1–5 | Claude, one conditional Results card for the three notes. Wording and hypotheses in LOG, “Carry family”. | Claude | yes | none |
| [`ShortClock.md`](ShortClock.md) | A shorter elementary clock and a smaller all-scale constant: §§1–3, (1)–(4), (S), threshold n = 329, clock 0.64251n. §4 and (5) are conditional on CrossingWindow | 3 | Gemini §21.3; Claude (ClockTrioReview.md), no error in §§1–3 | §4 and (5) wait for the CrossingWindow review | either reviewer | yes | none |
| [`TightBarrier.md`](TightBarrier.md) | Effective interval compression with a six-bit allowance: (T), threshold n = 209, clock 0.64251n, (1)–(5). §4 (6) is conditional on CrossingWindow.md §§2–4 | 3 | Gemini §21.4; Claude (TightBarrierReview.md), no error in §§1–3; (5) at j = 6 holds for all n | Paper 2 version 3 candidate with window-finite (Astra decides); §4 (6) waits only for CrossingWindow §§2–4 (HalfClock is audited) | Astra | yes | none |
| [`first-drop/onebit/chain.md`](first-drop/onebit/chain.md), [`first-drop/onebit/trace.md`](first-drop/onebit/trace.md) | How exceptional failure of the one-bit test is | – | Claude (ChainReview.md); Gemini §40 | Claude, use the one-bit Results paragraph in LOG after the base note clears. | Claude | yes | none |
| [`first-drop/onebit/closure.md`](first-drop/onebit/closure.md) | Recovering the missing products at one placement | – | Claude (ClosureReview.md); Gemini §38 | Claude, use the one-bit Results paragraph in LOG after the base note clears. | Claude | yes | none |
| [`first-drop/onebit/erasure.md`](first-drop/onebit/erasure.md) | How many trailing zeros can be ignored | – | Claude §3 (ErasureReview.md); Gemini §§1–3 (§41) | Claude, use the one-bit Results paragraph in LOG after the base note clears. | Claude | yes | none |

## On the site or in a paper (17)

| Note | Claim | Promise | Reviews | Next | Waiting on | Committed | Site |
|---|---|---|---|---|---|---|---|
| [`astra-31/exits.md`](astra-31/exits.md) | The first-exit mean has a Haar term and an excess of exactly one reciprocal minimum per divergent component. | 5 | Gemini, 31 Dec, no error in §§1–6 / Eqs. (1)–(10); independent ternary-trie B_m (m=1..12) + Eq. (7) + Eq. (9) (Y=1..300) + §5.1 tails verified (GEMINI_CHECKS.md §65); Claude, 31 Dec, no error: (5), (6), (10) in full, then (1)–(4), (7)–(9), §5.1, §6; all numbers reproduced independently (ExitsReview.md) | The first-exit card is live. The open problem in §6 is the contribution of repeated visits to the ordinary mean. | – | yes | results#ancestor-exits |
| [`astra-31/threshold.md`](astra-31/threshold.md) | The least shortcut ancestor gives the Haar coefficient. The reported range of Avitia's Theorem B implies transfer through moment 7/100, including equality. | 5 | Gemini, 31 Dec, no error in §§1–5 / Eqs. (1)–(6) + §5 tilted C=q/(2μ_*); §1 5C/2 map & §2 finite checks verified (GEMINI_CHECKS.md §66); Claude, 31 Dec, no error: (a) unconditional, (b) correct as an implication from 493 Theorem B (ThresholdReview.md) | Both cards are live. The moment extension uses Avitia 493, Theorem B. Its numerical certificate is external. | – | yes | results#ancestor-constant, results#ancestor-transfer |
| [`astra-31/transfer.md`](astra-31/transfer.md) | The integer ancestor-gain law agrees with Haar through moment 1−θ. Agreement at moment 1 would exclude divergent positive trajectories. | 5 | Claude, 31 Dec, no error in (1)–(7), example counts reproduced (TransferReview.md); Gemini, 31 Dec, no error in (1)–(7), (6) verified by both routes + exact rational/dissipation, (1)/(2)/(7) independently checked (GEMINI_CHECKS.md §63) | The moment result is on the site. See threshold.md for the extension using Avitia 493 and exits.md §6 for the uncapped mean. | – | yes | results#ancestor-transfer |
| [`astra-31/survivor.md`](astra-31/survivor.md) | Sharp TV constants and rigidity for short terminal bands | 4 | Gemini §58; Claude (SurvivorReview.md), no error; constants recomputed to 60 digits; continuum and walk checks agree |  | – | yes | results#survivor-sharp |
| [`astra-31/windows.md`](astra-31/windows.md) | One terminal mixture for a range of prefix lengths | 4 | Gemini §60, §64; Claude (WindowsReview.md), no error; coefficients recomputed to 40 digits |  | – | yes | results#survivor-sharp |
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

## Planning notes and superseded drafts (7)

| Note | Claim | Promise | Reviews | Next | Waiting on | Committed | Site |
|---|---|---|---|---|---|---|---|
| [`Paper2Priority.md`](Paper2Priority.md) | Paper 2 priority audit and a stronger conditional law | 2 | Gemini §24.2 checked §§1–2; Claude checked §1 (Paper2RevisionCheck.md) | Attribution incorporated in Paper 2. Use window-finite §§2 and 7 for the revision. | – | yes | none |
| [`SecondWindow.md`](SecondWindow.md) | A quantitative second window | 2 | none | Theorem 3 of the published Paper 2 gives an explicit estimate at a shorter clock. See also window-finite Theorem 4. | – | yes | none |
| [`COLLATZ_ASTRA.md`](COLLATZ_ASTRA.md) | Can a surviving parity word bias the next few steps? | 1 | none |  | – | yes | none |
| [`At169.md`](At169.md) | Planning: what it takes to pass rStation papers 206 and 247 | – | none |  | – | yes | none |
| [`JumpBounds.md`](JumpBounds.md) | Planning: skipping intermediate bounds | – | none |  | – | yes | none |
| [`first-drop/OUTREACH.md`](first-drop/OUTREACH.md) | Outreach plan | – | none |  | – | yes | none |
| [`first-drop/first-drop.md`](first-drop/first-drop.md) | An early draft of Papers 3 and 5 | – | none |  | – | yes | none |

## Not yet in the queue (0)

Notes that mention Astra near the top but have no status header and no entry in `queue.json`. Add a header or an entry.

None.
