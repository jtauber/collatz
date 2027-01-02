# Plan after the eight radical tracks

**Baseline (Lean, standard axioms):** ≥78 runs unconditionally, ≥122 given 2^71 (No77.lean).
- duyvt6663's Lean record: 89 and 130 runs. Beating it means **90** and **131**.
- They report 94 and 135 locally.
- Units: several tracks' "89" means NoMCyclesUpTo 89 (≥90 runs). The planner must state runs.

## 1. Ranking (checkers' corrected values)

**(A) ≥90 runs, no hypothesis**
1. **T1, multi-run caps (0.35).** The only practical way past the 2^38 rungs. Pairs alone need rows of about 1.8e10 bits.
2. **T5, floor at 2^42–2^43 (0.30).**
   - Removes q21.
   - At 2^43, triples to about 7e3 bits plus quads up to 852 give 90 in the model.
   - Sieve cost: about 30 CPU-h, possibly twice that.
3. **T8, multi-threshold (0.20).** +1–2 once triples and quads exist, but each threshold needs its own cap chain (three at 2^38).
4. **T7 (0.15).** At q21 the comparison beats the pinned test (63 against 61).
5. T2 (0.10): ground truth. T6, T4 (0.03); T3 (0.01).

**(B) ≥131 runs given 2^71**
1. **T1 (0.35).** In the model, the q43 step at 131 runs already passes (ratio 0.616) with:
   - the existing Lean rows (to 11.6M bits);
   - quads at 81/133/217/355;
   - triples to 5,865.
2. **T7, pinned per-shape budget (0.15).** About +3 at q43 with real caps (kills through 129, against 126 for the comparison). Cheap; its forward search is not.
3. **T8 (0.20).** About +1.
4. T2 (0.10); T4, T5, T6, T3: 0.

## 2. Dead ends

- **SAT/LRAT (T3).** bv_decide adds a native axiom. lrat_proof needs 88 s and 6.4 GB for a 24-bit pair (checkPair: 0.1 s), and handles triples only to about 13 bits.
- **Analytic large-height growth (T4).** Effective Baker gains about 5e-5 per run, i.e. 0 runs. Subspace is ineffective. Gu is unverified and could enter only as a hypothesis.
- **Census charges (T6).** Valid five-run arcs at 2^38 cost 2.970/N, above the 2.783/N gap. At 2^71 one run exceeds the gap.
- **Potentials, overlapping windows/JSR, congruence-only filters (T8).** Proved to give nothing: overlapping windows equal tiling, and every pattern is a 3x+D cycle.
- **Exact enumeration as a certifier.** Cost about C(B, 2r−2), i.e. B^3 for triples and B^5.7 for quads. Keep it as ground truth only.
- **Forward per-shape search at q21 (T7).** +3 runs for 5.6e8 nodes, superseded by Astra's landing/descent certificates.

## 3. Plan

**Roles**
- Astra: chooses the route and owns the Lean.
- Claude and agents: planner, exact values, kernel pilots, audits.
- Gemini: certificate formats (sorted against packed), request-3 reruns.

**Milestones**
- **M0.** The planner reproduces 78/122 and lists minimal caps per target, checking every rung.
- **M1.** Triple caps to about 6e3 bits and quads at 81/133/217(/355) in Lean. Gives (B) 129–131.
- **M2.** 131 given 2^71, with Astra's structural steps on the shapes surviving at q43.
- **M3.** (A) 90, by the route M0 picks:
  - 2^38 with pair rows to 2–3e7, triples to about 2e4 and quads up to 852; or
  - a 2^43 floor plus triples to about 7e3.

**First three steps**

1. **Exact planner (Claude, hours).**
   - Transcribe No77's arc semantics with r-run blocks, pinned per-shape windows plus quadCharge, and per-j thresholds.
   - Feed it the real Lean rows and caps (60/89/152/234), with computed maxima plus slack as stand-ins.
   - Check every rung, not just the barrier.

   Evidence:
   - The framework reproduces 50/63/111 exactly from the actual tables (T5 check).
   - The pre-barrier rung binds at n=116 with pairs only (T8 check).
   - T1's ratio of 0.616 and T7's +3.
   - The next 2^38 rung is (114208327604, 72057431991), gap 1.5148/N (T4 check).

2. **Triple-cap kernel pilot (Astra or Gemini; Claude measures).** Run PackedCheck and a sorted certificate at 564 and 906 bits, then extrapolate to 5,865 and 22,633.

   Evidence:
   - 217 bits took 84 CPU s; B^3 scaling would give about 460 CPU-h at 5,865, so the format decides feasibility.
   - Caps need not be sharp: 10% slack raises the needed height at most about 3.5× (T2 check). Gemini measured H/B = 1.045 at 906.
   - duyvt's grouped caps reach 22,633 in Lean.

3. **Low quad caps (Astra), exact values from Claude.** Targets 81→95, 133→151 and 217→242, plus M4(355) ≤ 377. Extend ordered_interval to four runs.

   Evidence:
   - Values up to 138 bits were verified twice; Claude rechecks 217 before use.
   - Quads cut the pair height needed at q43 from 5.6e9 to 6.3e6 bits (T1).
   - Low four-run caps are worth about +10 runs (T5 ablation).
   - duyvt's FourRise proves caps to 852 in Lean.

## 4. Open questions

1. **Kernel cost of triple caps** at 0.5–6e3 bits (2.2e4 for A). This decides both targets.
2. **Do all rungs pass with Lean-realistic caps?** The models run 0–2 runs optimistic.
3. **Gain from Astra's structural toolbox** at q43 and at the 7.2e10 rung. Triples plus structure took us 64→78 and 112→122.
4. **The floor.** Will James accept porting duyvt's MIT packed sieve, with credit, and 30–60+ CPU-h on the 18-core machine? 2^42 or 2^43?
5. **Kernel cost of pair rows at 1.6–3.2e7 bits** (route A at 2^38).
6. **Reusing duyvt's Lean caps** would shortcut M1, but the result would rest on their certificates. James's call.

**Odds**
- (B) 131: about 40%. Models clear q43, but kernel costs are unmeasured.
- (A) 90: about 20%. Realistic models stall at 88–89.
- 95+/137+: under 10%.
- duyvt's local 94/135 may overtake either.
