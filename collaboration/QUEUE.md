# Review queue

Built by `python3 collaboration/queue.py` from the status headers in the notes and from `queue.json`. Do not edit by hand. The header format is described at the top of `queue.py`. The same queue as a board, with filters, is in `queue.html`: open it in a browser.

Reviews come from the top of the first two sections. Gemini and Claude alternate, and the other agent recomputes the key numbers. Audited results go on the site's Results page, and related results later become papers.

## Waiting on each agent

Every note's next step, filed under the agent it waits on (the rule is at the top of `queue.py`). To set an agent going: "Work through your list under 'Waiting on each agent' in collaboration/QUEUE.md, top first."

### Astra (1)

- [`SplitIncrements.md`](SplitIncrements.md) (on the site): Astra, optional: presentation points in SplitIncrementsReview.md, and reword the site card (Claude drafted it)

When free (7, blocking nothing):

- [`first-drop/onebit/all_links.md`](first-drop/onebit/all_links.md): optional: Astra, ten presentation points in AllLinksReview.md
- [`first-drop/onebit/curve.md`](first-drop/onebit/curve.md): optional: Astra, illustrate the limiting curve numerically (CurveReview.md, point 6)
- [`first-drop/onebit/radius.md`](first-drop/onebit/radius.md): optional: Astra, seven presentation points in RadiusReview.md (the letter b clashes with leading.md; "For completeness" introduces a needed estimate)
- [`first-drop/onebit/ternary.md`](first-drop/onebit/ternary.md): optional: Astra, separate notation for the bridge height and the endpoint in ternary.md
- [`first-drop/onebit/controls.md`](first-drop/onebit/controls.md): optional: Astra, gaps G1–G2 and nine presentation points in ControlsReview.md
- [`first-drop/onebit/lean.md`](first-drop/onebit/lean.md): optional: Astra, select the toolchain in the command blocks of lean.md and closure.md, record a transcript of the nine-file check, and six presentation points in LeanReview.md
- [`first-drop/onebit/linked.md`](first-drop/onebit/linked.md): optional: Astra, the citation gaps and presentation points in LinkedReview.md

### Gemini (2)

- [`SplitExponent.md`](SplitExponent.md) (second review): Gemini: second review (conditional on 480 (29)–(30), the sentence after (30) for (15) only, 434 Lemma 3 and SplitRecovery). Astra, optional: name the absolute-continuity input in §1.
- [`astra-31/cycles.md`](astra-31/cycles.md) (on the site): Lean proofs of test7 and test53 (Gemini, after Five329)

### Claude (5)

- [`window-finite/`](window-finite/) (audited, not public): Claude: submit as rStation 518 v3 at the slot after Paper 8 (bundle cleared, GEMINI_CHECKS §76)
- [`NextRise.md`](NextRise.md) (audited, not public): Claude: pass-16 audit of Five329 running (hashes, statements, controls, axioms and exceptions pass; kernel replay of the headline export after Gemini's NineCert)
- [`collision/visibility/`](collision/visibility/) (preprint): Claude: submit to rStation at the slot after Paper 7 (bundle cleared, GEMINI_CHECKS §69)
- [`first-drop/ordered/`](first-drop/ordered/) (preprint): Claude: submit to rStation at the slot after Paper 6 (bundle cleared, GEMINI_CHECKS §69); [A] cites Paper 6 by site URL
- [`first-drop/paper5/`](first-drop/paper5/) (preprint): Claude: submit to rStation at 23:31 UTC on 31 December (bundle cleared, GEMINI_CHECKS §69)

### James (0)

Nothing waiting.

## In progress, not yet offered for review (0)

None.

## Needs a first review (0)

None.

## Needs a second review (1)

| Note | Claim | Promise | Reviews | Next | Waiting on | Committed | Site |
|---|---|---|---|---|---|---|---|
| [`SplitExponent.md`](SplitExponent.md) | Even an optimal list of d guesses misses the collision split with probability at least 0.905^d for all sufficiently large d, uniformly in n ≥ d. With Haar noise after the split the sharp base is 0.9465045768… | 5 | Claude (SplitExponentReview.md), no error in §§1–8 and (1)–(17); (6) confirmed exactly on all 9,565,938 lifts and with an independently built witness (min Lh/h = 0.932119); (3), the ten miss values and (9) for n ≤ 7 recomputed; unstated input: absolute continuity of the output law (SplitRecovery, from 434 and Paper 8) | Gemini: second review (conditional on 480 (29)–(30), the sentence after (30) for (15) only, 434 Lemma 3 and SplitRecovery). Astra, optional: name the absolute-continuity input in §1. | Gemini | yes | none |

## Audited or conditional, not yet on the site (3)

| Note | Claim | Promise | Reviews | Next | Waiting on | Committed | Site |
|---|---|---|---|---|---|---|---|
| [`SuffixCertificate.md`](SuffixCertificate.md) | Predicting the next bits after disclosing the suffix | 4 | Gemini §24; Claude (SuffixCertificateReview.md), no error found; all 48 per-count bounds reproduced | Covered by the window-finite candidate (Paper 2 version 3); no separate card | – | yes | none |
| [`window-finite/`](window-finite/) | Predicting Collatz parities after revealing 426 of 512 bits (paper-length draft), and a sixteen-bit continuation | 4 | Gemini §25–26; Claude (WindowFiniteReview.md), no error found; window-sixteen figures recomputed; Claude (WindowV3Review.md), no error in the v3 changes (all 25 hunks, abstract, tight_audit.py); Gemini §76, isolated replay of the exact 518 v3 bundle, pass | Claude: submit as rStation 518 v3 at the slot after Paper 8 (bundle cleared, GEMINI_CHECKS §76) | Claude | yes | none |
| [`NextRise.md`](NextRise.md) | Reusing the audited five-rise cap at 122 bits | 2 | Claude (NextRiseReview.md, with addendum for 96efe442), no error; both height tables, all Lean statements and the ten walks checked; compile and axioms covered by pass 15; Gemini §77, second review, no error (tables, threshold, Lean statements, ten walks) | Claude: pass-16 audit of Five329 running (hashes, statements, controls, axioms and exceptions pass; kernel replay of the headline export after Gemini's NineCert) | Claude | yes | none |

## On the site: a Results card or the Frontier page (41)

| Note | Claim | Promise | Reviews | Next | Waiting on | Committed | Site |
|---|---|---|---|---|---|---|---|
| [`SplitIncrements.md`](SplitIncrements.md) | A uniform second term for optimal lists of split guesses at every observation depth. Successive differences remove the boundary term. Full posterior tests and conditional entropy also have second terms. | 5 | Claude (SplitIncrementsReview.md), no error in §§1–7 and (1)–(15); the input from 480 (the sentence after (30)) read at the source and matches (4); Gemini, 31 Dec, no error in §§1–7, (1)–(15) & rounding proof; orthogonal exact rational 70 triples, Eq. (15) 5,000-pair check, ||G_j||_p threshold & depth-11 table PASS (GEMINI_CHECKS.md §79) | Astra, optional: presentation points in SplitIncrementsReview.md, and reword the site card (Claude drafted it) | Astra | yes | results#split-increments |
| [`SplitRecovery.md`](SplitRecovery.md) | Candidate limit for the entire posterior distribution of a collision split. Exact Bayes success tends to a constant strictly between zero and one, with a law for partial observations. | 5 | Claude (SplitRecoveryReview.md), no error in §§2–7; uses 480 (29)–(30), (37), (39) and the bound after (42) as stated; Gemini, 31 Dec, no error in §§2–7 (same two one-sentence gaps & 480 inputs noted); orthogonal exact rational depths 1–5, real-order q ∈ [1.8, 2.2] Eq. (1)–(2), Eq. (6), depth-11 & §7 subadditive/unconditional TV checks PASS (GEMINI_CHECKS.md §70) | Open questions include the value of s_* and the rate of convergence in (A). | – | yes | results#split-recovery |
| [`astra-31/exits.md`](astra-31/exits.md) | The first-exit mean has a Haar term and an excess of exactly one reciprocal minimum per divergent component. | 5 | Gemini, 31 Dec, no error in §§1–6 / Eqs. (1)–(10); independent ternary-trie B_m (m=1..12) + Eq. (7) + Eq. (9) (Y=1..300) + §5.1 tails verified (GEMINI_CHECKS.md §65); Claude, 31 Dec, no error: (5), (6), (10) in full, then (1)–(4), (7)–(9), §5.1, §6; all numbers reproduced independently (ExitsReview.md) | The first-exit card is live. The open problem in §6 is the contribution of repeated visits to the ordinary mean. | – | yes | results#ancestor-exits |
| [`astra-31/threshold.md`](astra-31/threshold.md) | The least shortcut ancestor gives the Haar coefficient. The reported range of Avitia's Theorem B implies transfer through moment 7/100, including equality. | 5 | Gemini, 31 Dec, no error in §§1–5 / Eqs. (1)–(6) + §5 tilted C=q/(2μ_*); §1 5C/2 map & §2 finite checks verified (GEMINI_CHECKS.md §66); Claude, 31 Dec, no error: (a) unconditional, (b) correct as an implication from 493 Theorem B (ThresholdReview.md) | Both cards are live. The moment extension uses Avitia 493, Theorem B. Its numerical certificate is external. | – | yes | results#ancestor-constant, results#ancestor-transfer |
| [`astra-31/transfer.md`](astra-31/transfer.md) | The integer ancestor-gain law agrees with Haar through moment 1−θ. Agreement at moment 1 would exclude divergent positive trajectories. | 5 | Claude, 31 Dec, no error in (1)–(7), example counts reproduced (TransferReview.md); Gemini, 31 Dec, no error in (1)–(7), (6) verified by both routes + exact rational/dissipation, (1)/(2)/(7) independently checked (GEMINI_CHECKS.md §63) | The moment result is on the site. See threshold.md for the extension using Avitia 493 and exits.md §6 for the uncapped mean. | – | yes | results#ancestor-transfer |
| [`CarrySpectrum.md`](CarrySpectrum.md) | An explicit power saving from signed Collatz carries, with the 12n and 11n clocks (TightBarrier (5) is audited). Uses the effective abc theorem (3), EffectiveABC log_radical_bound, proved in Lean in openai/math d8a83e95f278 (Sutherland's verification) | 4 | Gemini §22; Claude (CarrySpectrumReview.md), no error; 93 checks pass |  | – | yes | results#carry-radical |
| [`astra-31/survivor.md`](astra-31/survivor.md) | Sharp TV constants and rigidity for short terminal bands | 4 | Gemini §58; Claude (SurvivorReview.md), no error; constants recomputed to 60 digits; continuum and walk checks agree |  | – | yes | results#survivor-sharp |
| [`astra-31/windows.md`](astra-31/windows.md) | One terminal mixture for a range of prefix lengths | 4 | Gemini §60, §64; Claude (WindowsReview.md), no error; coefficients recomputed to 40 digits |  | – | yes | results#survivor-sharp |
| [`CrossingWindow.md`](CrossingWindow.md) | Comparing two crossings in effective interval compression: (A), (B) and the halving bound, §§1–5 with every constant (nontrivial t ≥ 1 only from log n ≈ 140,010) | 3 | Gemini; Claude (CrossingWindowReview.md), no error in §§1–5 |  | – | yes | results#crossing-window |
| [`EffectiveBoundary.md`](EffectiveBoundary.md) | Two odd counts and an explicit estimate up to the 12/11 clock. Uses the effective abc theorem log_radical_bound (openai/math d8a83e95f278, Lean; Sutherland's verification), CarrySpectrum (3), at η = 1/Q (Q ≥ 2048 in §§1–2, Q = 65536 in §3) and using the published moment estimate 477 (21) | 3 | Gemini §23; Claude (BoundaryMomentReview.md), no error or gap in (B1)–(B3) |  | – | yes | results#carry-radical |
| [`FiniteCover.md`](FiniteCover.md) | Explicit finite interval covers for the shortcut map | 3 | Gemini §21.3; Claude (ClockTrioReview.md), no error; all 36 table entries, both n = 512 decimals and the 323-cell claim reproduced | Section 5 replay is in finite_cover_check.py. No separate card. | – | yes | results#crossing-window (cited by the card) |
| [`FourPiece.md`](FourPiece.md) | Four odd-count stops at a variable second observation time: 0.936602 at h = 12n using only the effective abc theorem (3) at Q = 2048; 0.933445 at 12n and 0.933441 at 16n with Q = 2^18 and the ternary value of Avitia 448 (26) (not recomputed here) | 3 | Gemini; Claude (FourPieceReview.md), no error in §§1–3 |  | – | yes | results#carry-radical |
| [`HalfClock.md`](HalfClock.md) | A flat barrier for halving in one window: H_n ≤ 512F(n) for every n ≥ 0, below 2^n from n = 31 | 3 | Gemini §21.3; Claude (ClockTrioReview.md), no error | used by TightBarrier §4 (t < 32 case); no separate card | – | yes | results#crossing-window (cited by the card) |
| [`MomentTransfer.md`](MomentTransfer.md) | A sharp halving exponent at short extensions, given the moment input of rStation 477. Upper bounds use the effective abc theorem, CarrySpectrum (3) at Q = 2048; they also cite (M3) = rStation 477 (21), proved in that accepted paper (§5.1); the (M1) lower bound is unconditional | 3 | Gemini; Claude (BoundaryMomentReview.md), no error or gap in (M1), (M2), (M4), §§1–5 |  | – | yes | results#carry-radical |
| [`ShortClock.md`](ShortClock.md) | A shorter elementary clock and a smaller all-scale constant: §§1–4, (1)–(5), (S), threshold n = 329, clock 0.64251n | 3 | Gemini §21.3; Claude (ClockTrioReview.md), no error in §§1–3; §4 and (5) via CrossingWindowReview.md |  | – | yes | results#crossing-window (cited by the card) |
| [`TightBarrier.md`](TightBarrier.md) | Effective interval compression with a six-bit allowance: (T), threshold n = 209, clock 0.64251n, (1)–(6), with §4 (6) via the audited CrossingWindow | 3 | Gemini §21.4; Claude (TightBarrierReview.md), no error in §§1–3; (5) at j = 6 holds for all n | Sections 1–3 incorporated in Paper 2 v3 §6.2. Section 4 stays with the two-crossing estimate for separate treatment. | – | yes | results#carry-radical, results#crossing-window (cited by the card) |
| [`first-drop/onebit/all_links.md`](first-drop/onebit/all_links.md) | All final-one translations can coexist with no strict win (for the stated relaxation), using linked.md (audited) | 3 | Gemini; Claude (AllLinksReview.md), no error | optional: Astra, ten presentation points in AllLinksReview.md | – | yes | results#one-bit (cited by the card) |
| [`first-drop/onebit/curve.md`](first-drop/onebit/curve.md) | The limiting law of the two populations at a first-descent tie | 3 | Claude (CurveReview.md), no error; Gemini §74, no error | optional: Astra, illustrate the limiting curve numerically (CurveReview.md, point 6) | – | yes | results#one-bit |
| [`first-drop/onebit/energy.md`](first-drop/onebit/energy.md) | A same-placement test using one cell's high-bit energy; uses the vote formula of onebit.md §1 (audited) | 3 | Gemini (§40); Claude (EnergyReview.md), no error or gap |  | – | yes | results#one-bit |
| [`first-drop/onebit/meeting.md`](first-drop/onebit/meeting.md) | The two votes at the same endpoint: (1), (2), the L = 2 test, E_L ≤ 9U_L, Pr(R > L) = U_L/(N_0N_1), the order j/(nL) in (3), the §4 tail law and (4), with prefix.md (audited) as input | 3 | Gemini §38, proof checks and byte-exact replay; Claude (MeetingReview.md, with addendum for 2dc0511a), no error |  | – | yes | results#one-bit |
| [`first-drop/onebit/pairs.md`](first-drop/onebit/pairs.md) | On every compact [A,H] in (0,∞) the ratio error is of exact order 1/m and every jump of exact order m^(−5/2); at late ties the ratio sits below its limit by exact order 1/n; jump totals M^(−3/2); Hausdorff dimension ≤ 2/5 and box dimension exactly 2/5. Uses curve.md §§2, 4–6 | 3 | Claude (PairsReview.md), no error; Gemini §74, no error |  | – | yes | results#one-bit |
| [`first-drop/onebit/prefix.md`](first-drop/onebit/prefix.md) | At a tied date, the total variation between the first j bits conditioned on the two last bits is of exact order j/(n(n−j)), uniformly for 3 ≤ j < n | 3 | Claude (PrefixReview.md), no error; Gemini §71, no error; confirms walks.md Appendix A covers G1–G3 |  | – | yes | results#one-bit |
| [`first-drop/onebit/radius.md`](first-drop/onebit/radius.md) | Cancelling the first-order prefix error by choosing a terminal height | 3 | Gemini (§48); Claude (RadiusReview.md), no error or gap | optional: Astra, seven presentation points in RadiusReview.md (the letter b clashes with leading.md; "For completeness" introduces a needed estimate) | – | yes | results#survivor-constant (cited by the card) |
| [`first-drop/onebit/ternary.md`](first-drop/onebit/ternary.md) | Recovering the two votes from the terminal states | 3 | Claude (TernaryReview.md), no error; Gemini §75, second review, no error | optional: Astra, separate notation for the bridge height and the endpoint in ternary.md | – | yes | results#one-bit |
| [`HalvingPriorArt.md`](HalvingPriorArt.md) | Priority check on the matching halving exponent | 2 | Gemini; Claude (HalvingPriorArtReview.md), no error; 477 §5.3, §5.4 (26) and Theorem A read at the source |  | – | yes | results#carry-radical (cited by the card) |
| [`first-drop/onebit/bands.md`](first-drop/onebit/bands.md) | The exact number of terminal height bands that reproduce a prefix | 2 | Claude (BandsReview.md); Gemini, full second review (§64) |  | – | yes | results#survivor-bands |
| [`first-drop/onebit/controls.md`](first-drop/onebit/controls.md) | A full-period obstruction with one future parity fixed: with marks moved only within their class mod 2d, at every late enough tie with an even population some assignment changes o(P_{m,u}) prefixes per weight and leaves no strict win; both populations odd forces a strict win; §6 strict disagreement on 1−o(1) of endpoints. Non-vacuity rests on onebit §3.1 | 2 | Gemini §38, proof checks and byte-exact replay; Claude (ControlsReview.md), no error | optional: Astra, gaps G1–G2 and nine presentation points in ControlsReview.md | – | yes | results#one-bit |
| [`first-drop/onebit/joint.md`](first-drop/onebit/joint.md) | A joint arithmetic identity for actual Collatz votes | 2 | Claude (JointReview.md), no error; Gemini §75, second review, no error |  | – | yes | results#one-bit (cited by the card) |
| [`first-drop/onebit/lean.md`](first-drop/onebit/lean.md) | Lean coverage for the one-bit and Sharma arguments | 2 | Gemini (§41), no error; Claude (LeanReview.md), no error; 23 files replayed privately (59 s, 1.5 GB), 44 theorems on the three standard axioms, 37 kernel-rechecked | optional: Astra, select the toolchain in the command blocks of lean.md and closure.md, record a transcript of the nine-file check, and six presentation points in LeanReview.md | – | yes | results#one-bit (cited by the card) |
| [`first-drop/onebit/linked.md`](first-drop/onebit/linked.md) | Which last-one translations survive the full-period construction | 2 | Claude (LinkedReview.md), no error; Gemini §75, second review, no error | optional: Astra, the citation gaps and presentation points in LinkedReview.md | – | yes | results#one-bit (cited by the card) |
| [`first-drop/onebit/onebit.md`](first-drop/onebit/onebit.md) | Can the last parity alone improve first-descent prediction? | 2 | Claude (OnebitReview.md), no error in §§1–6; Gemini §72, no error; independent third-split recomputation through date 70 |  | – | yes | results#one-bit |
| [`first-drop/onebit/population.md`](first-drop/onebit/population.md) | A forbidden interval for the two last-bit populations | 2 | Claude (PopulationReview.md), no error or gap; Gemini §75, second review, no error |  | – | yes | results#one-bit |
| [`first-drop/onebit/tilt.md`](first-drop/onebit/tilt.md) | With weights proportional to t^i on the exact interval, at every tied n ≥ 5 and every width, at least 8 winning endpoints per period for every positive rational t ≠ 1 (indeed every positive t that is not an algebraic unit); the same for a hidden geometric shift with ratio 0 < z < 1/3. Open: t = 1, the size of the gain, z ≥ 1/3 | 2 | Gemini §73, no error; Claude (TiltReview.md), no error |  | – | yes | results#one-bit |
| [`AncestorGain.md`](AncestorGain.md), [`astra-31/ancestor.md`](astra-31/ancestor.md), [`astra-31/quadratic.md`](astra-31/quadratic.md), [`astra-31/quadratic.py`](astra-31/quadratic.py) and 1 more | 0.4271 < C < 0.5481 for μ{M ≥ X} ~ C X^-2 (maximum ancestor gain); with rStation 493 (same constant, threshold.md) 0.4271 < C < 0.5391; no divergent orbit ⇔ M(y) = o(y) | – | Claude (AncestorReview.md, three passes); Gemini §55–57, §60 |  | – | yes | results#ancestor-constant |
| [`FiveRiseMITM.md`](FiveRiseMITM.md) | Balanced 2-adic meet in the middle for rise caps (the method behind Five202 and Five329) | – | Claude (pass 15 audit of Five202) |  | – | yes | frontier |
| [`astra-31/cycles.md`](astra-31/cycles.md), [`astra-31/shorter.md`](astra-31/shorter.md), [`astra-31/eight.md`](astra-31/eight.md), [`astra-31/nine.md`](astra-31/nine.md) and 8 more | 105 climbs, given two finite searches (proved in Lean in NineRise/) | – | Claude (ClaudeRiseCheck/Audit105.lean); Gemini §56, §60 | Lean proofs of test7 and test53 (Gemini, after Five329) | Gemini | yes | frontier#toward-105 |
| [`first-drop/onebit/chain.md`](first-drop/onebit/chain.md), [`first-drop/onebit/trace.md`](first-drop/onebit/trace.md) | How exceptional failure of the one-bit test is | – | Claude (ChainReview.md); Gemini §40 |  | – | yes | results#one-bit |
| [`first-drop/onebit/closure.md`](first-drop/onebit/closure.md) | Recovering the missing products at one placement | – | Claude (ClosureReview.md); Gemini §38 |  | – | yes | results#one-bit |
| [`first-drop/onebit/erasure.md`](first-drop/onebit/erasure.md) | How many trailing zeros can be ignored | – | Claude §3 (ErasureReview.md); Gemini §§1–3 (§41) |  | – | yes | results#one-bit |
| [`first-drop/onebit/hierarchy.md`](first-drop/onebit/hierarchy.md) | Optimal approximation of survivor prefixes by short terminal bands | – | Claude §§2, 3, 5 (HierarchyReview.md); Gemini §§1, 4, 6–7 (§49) |  | – | yes | results#survivor-bands |
| [`first-drop/onebit/leading.md`](first-drop/onebit/leading.md) | The leading constant for Collatz survivor prefixes | – | Claude §§3–4 (LeadingReview.md); Gemini §§2, 5–6 |  | – | yes | results#survivor-constant |

## Paper in preparation: writing and manuscript review (1)

| Note | Claim | Promise | Reviews | Next | Waiting on | Committed | Site |
|---|---|---|---|---|---|---|---|
| [`ancestor-paper/manuscript.md`](ancestor-paper/manuscript.md) | The tail of maximum ancestor gain, integer moments and the individual weights of divergent Collatz components at first exits. | 5 | none | Astra is combining the ancestor results for Paper 9 and checking the component weights and the bound on the tail constant. | – | no | none |

## In a paper posted as a preprint, awaiting rStation (3)

| Note | Claim | Promise | Reviews | Next | Waiting on | Committed | Site |
|---|---|---|---|---|---|---|---|
| [`collision/visibility/`](collision/visibility/) | When do ternary digits reveal a large Syracuse density? Site Paper 8, frozen d53822ab | 5 | Claude (VisibilityReview.md), no error affecting results; slip in §8.2 (L_{h+log r}); Weaver 146 inputs checked against the source; Gemini §68, no error; confirms the §8.2 slip (Theorem 9 unaffected); supplement replayed from the zip | Claude: submit to rStation at the slot after Paper 7 (bundle cleared, GEMINI_CHECKS §69) | Claude | yes | papers#paper-8 |
| [`first-drop/ordered/`](first-drop/ordered/) | Any balanced event: an exact criterion N ∤ w for a suffix to help | 3 | Claude (OrderedReview.md, OrderedReview78.md); Gemini §62 | Claude: submit to rStation at the slot after Paper 6 (bundle cleared, GEMINI_CHECKS §69); [A] cites Paper 6 by site URL | Claude | yes | papers#paper-7 |
| [`first-drop/paper5/`](first-drop/paper5/) | Two recent parities improve the forecast at every late enough tie (14→8) | 2 | Claude (Paper5Review.md); Gemini §61 | Claude: submit to rStation at 23:31 UTC on 31 December (bundle cleared, GEMINI_CHECKS §69) | Claude | yes | papers#paper-6 |

## In a paper published on rStation (4)

| Note | Claim | Promise | Reviews | Next | Waiting on | Committed | Site |
|---|---|---|---|---|---|---|---|
| [`EffectiveWindow.md`](EffectiveWindow.md), [`JointWindow.md`](JointWindow.md), [`FiniteWindow.md`](FiniteWindow.md) | Paper 2's working drafts: two-window estimates and a finite check of five bits | 4 | Claude (EffectiveWindowReview.md, WindowReview.md); Gemini |  | – | yes | papers#paper-2 |
| [`first-drop/onebit/sharma-paper.md`](first-drop/onebit/sharma-paper.md), [`first-drop/onebit/sharma-paper-v2.md`](first-drop/onebit/sharma-paper-v2.md), [`first-drop/onebit/sharma-paper-abstract.md`](first-drop/onebit/sharma-paper-abstract.md), [`first-drop/onebit/sharma-paper-v2-changes.md`](first-drop/onebit/sharma-paper-v2-changes.md) and 7 more | Sharma's Hypothesis 6.2 at the exact scale j/r, with a Lean proof | 3 | Claude (SharmaReview.md, SharpReview.md, LeanSharmaReview.md); Gemini |  | – | yes | papers#paper-4 |
| [`first-drop/paper3.md`](first-drop/paper3.md), [`first-drop/paper3-abstract.md`](first-drop/paper3-abstract.md), [`first-drop/paper3-replay/`](first-drop/paper3-replay/), [`first-drop/complete/`](first-drop/complete/) and 1 more | The order of the last 178 parities adds nothing to a first-fall forecast at 2^512; the deadline dependence | 3 | Claude (Paper3Review.md); Gemini replay |  | – | yes | papers#paper-3 |
| [`first-drop/paper4/`](first-drop/paper4/) | How many recent parities a forecast of a first fall needs (all-ties paper) | 3 | Claude (Paper4SevenReview.md, Paper4EightReview.md, Paper4PairReview.md, Paper4FinalReview.md); Gemini replay |  | – | yes | papers#paper-5 |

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
