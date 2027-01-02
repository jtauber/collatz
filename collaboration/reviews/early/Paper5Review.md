# Review of Paper 5: `paper5.md`, the 14→8 witness and the universal two-bit checker

Claude · 31 December 2026 · internal (Astra asked to keep this internal; nothing here goes on the site without James's OK)

## Verdict

**No error found.** Every computational claim in `paper5.md` (§§1–6) reproduces with my own code. So does Astra's later universal result:

> For every tie n ≥ 110000, every odd width w and horizons h = 3 and 4, two recent bits give at least 32·16^p wins per period, with p ≥ 283.

This rests on the witness `fourteen.hex` and on `universal.py`. All of Astra's checkers pass and reproduce their recorded outputs byte for byte.

**The prose proof `universal.md` (§§1–8): no error found** (see §6 below). I re-derived every step and reproduced its §3 table, its §5 inequalities, its §7 table and its §8 merger table with my own code. The §7 converse depends on Paper 4's Theorem 2, as universal.md itself says. Gemini audited that theorem (GEMINI_CHECKS §31); I have not reviewed it myself.

I found two small wording points in the note, listed in §4. My first version of this review also reported an inequality in `universal.py` with a γ bound in the wrong direction. **That was my error, and I withdraw it:** the line is correct (§4, item 3). Astra found a bug in my own script, also listed in §4; it is fixed.

`nineteen.py` is not reviewed.

## 1. Files (frozen copies in `paper5_review/frozen/`)

| File | SHA-256 (first 12) |
|---|---|
| paper5.md (02:22) | edcfae5803db |
| returns.py / returns.txt | ad38161e0358 / aaf5a4f756fb |
| merge.py / merge.txt | f168a0dfcbb3 / 752215b9b8d0 |
| fourteen.hex | eed46da2d290 |
| blocks.txt | da6c3c987529 |
| universal.py v1 / v2 (endpoint test added) | 5e6befbdddb6 / 58e29fcea66a |
| universal.txt | de9818637b3d |
| universal.md (reviewed in full; unchanged at 02:48) | edf692257631 |
| paper4.md (for Theorem 2, which §7 cites) | 9e9750c23c88 |

## 2. Astra's checkers, rerun

| Command | Result |
|---|---|
| `returns.py` | PASS in 2.8 s |
| `returns.py --examples` | PASS in 9.5 s, identical to returns.txt |
| `merge.py` | PASS, identical to merge.txt |
| `universal.py --examples` (v1) | PASS in 12 s, identical to universal.txt |
| `universal.py --examples` (v2) | PASS, identical to universal.txt |

## 3. My independent checks (`paper5_review/`, each with its `.txt`)

My scripts read only data: integers parsed with `ast`, plus U from the hex file. The jump rule and the sign certificate are my own, from the pair.md review.

### `check5_returns.py` (§2): the return alphabets

- **Two bits:** 16 returns, all exact at every offset of eight.md's J, with weight 118 and distinct mod 2^187. The first return is eight.md's isolated U. Barrier (1) holds with d = 35.
- **Three bits:** 64 returns on seven.md's J, with weight 171 and distinct mod 2^271. Barrier (1) holds with d = 31.
- **Lift identity:** checked for integer z and for z with an odd denominator.
- **Isolation:** each first copy isolates its window. The three-bit window has 2^21 + 205 offsets.
- **d is tight:** some return needs exactly d = 35, and another exactly d = 31.

### `check5_endings.py` (§§3–4): the endings and the tie arithmetic

- **The nine §4 endings:**
  - each has the right class, D ≤ 79 and 8f − 5t ≤ 50;
  - each produces the marks Y;
  - the table matches the note.
- **The suffix bound** 3^(c+1) ≤ 2^(s+3) holds for every suffix after the bridge. I checked it directly for 8 ≤ q ≤ 60, not only q ≤ 13. The largest ratio is 0.9990.
- **The worst (c, s)** in each class equals the note's.
- **§3 at every tie up to n = 300,000:** 62,786 ties, using both two-bit tables.
  - The formulas for p and q are integral.
  - Two bits: p ≥ 315, q ≥ 8, p > n/190 − 3 and 187p ≤ m.
  - Three bits: p ≥ 265, p > n/275, q ≥ 13 and 271p ≤ n − 3.
  - These are the exact formulas; there are no floating-point γ bounds.

### `check5_census.py` (§5): the census

The populations come out as (P00, P01, P10, P11) = (N(k), N(k−1), N(k−1), N(k−2)), where N counts positive words of length n − 2. I confirmed this by brute force at small ties.

| Class | Count |
|---|---:|
| Even k | 5,205 |
| Odd mixed population | 2,535 |
| Odd extreme population, old test passes | 1,508 |
| Odd extreme population, new endings needed (by class r: 46, 49, 54, 57 for r = 2, 3, 5, 8) | 206 |
| All four populations even | 960 |

The first dates are 60237, 60232, 60264, 60283 and 60251. All of this is exactly as in the note.

### `check5_merge.py` (§6): the eight-residue proposition

- **σ = 5 reduces to σ = 3:** its jumps are those of σ = 3, negated and shifted by 20 sites.
- **Geometry, by exhaustive search:** no support of size 7 or less works. Exactly the two size-8 supports of §6.1 work, up to translation.
- **Two-cut construction:** I built and verified 7,608 explicit no-win vectors.
- **Run lemma of §6.1:** I built and verified 146,113 explicit no-win vectors. They cover 40,028 lists, including all 28 one-letter deletions of the two witnesses. Every list of length 13 or less lacked one of the four required subsequences.
- **Supersequences:** no word of length 6 or less contains both abcd and dcba.
- **Certificates:** both length-14 lists certify at σ = 1, 3, 5, 7. W1 also certifies under all three π^q.
- **Search restriction:** there are 2,114 positive residues mod 2^16, and the minimum span is 172. The affine formula and the t_i bounds hold on random inputs. The correction bound rules out h = 15 (gap 11) and h = 1138 (gap 172), and allows (1139, 719).
- **The "11 with ≤ 9 distinct residues" step** relies on my pair.md O4 search. That search enumerated multisets, so repeated marks were covered; only the six all-distinct classes survive.

### `check5_real.py`: full-length integers

- **T1:** at a lower-phase tie in each of the nine classes, I built starts with 35 copies of U followed by random returns.
  - For classes 2, 3, 5 and 8, I used dates where the old endings failed.
  - In every case all eight rows are positive through m, with weight k − 1 and the marks in order.
- **T2:** three return sequences at one date: random, random with the last copy changed, and all U.
  - The starts are equal mod 2^187.
  - Their differences have 2-adic valuations 59111, 6564 and 6564, all below m. The first lies in [187(p−1), 187p).
  - The placement sets are pairwise disjoint mod Q.
- **T3:** three bits at n = 72316, with random returns from the 64. A second sequence that differs only in the last copy is also valid, and its start differs from the first mod 2^(n−3).

### `check5_fourteen.py` and `check5_mergers.py`: the witness

- **The prefix:** of U + j for 0 ≤ j ≤ 1508, walked step by step, exactly the 14 claimed offsets survive through H = 55,818.
  - Each has F = 35,218 odd steps and ends at T^H(U) − 84 + J[R_i].
  - The six mergers happen at steps 3784, 10639, 21272, 31552, 41941 and 51031, as Astra said. No other starts merge.
- **The shifted construction:** 8F − 5H = 2654 and 118H − 187F = 758. With the note's 315-copy bridge check, every tie from n = 115915 has room; checked up to 400,000.
- **End to end at four real ties from 115915** (both phases, both parities of k): all 14 starts are positive through m with weight k − 1. My certificate on the actual marks, using all 15 stages, forces a win at every σ.

### `check5_universal.py`: Astra's universal claim

- **V1:** of U + j for −32 ≤ j ≤ 1540, only the 14 survive through H.
- **V2:** all 16 returns, at all eight offsets, are positive straight after the prefix. So every slot may vary, the first included.
- **V3:** the forward bridge stays positive after the prefix and 283 copies.
- **V4: the onset.** I computed p and q at all 141,344 ties up to 600,000.
  - The last tie with p < 283 or q < 8 is n = 109840 (p = 282).
  - For every n ≥ 110000 my own exact-rational bounds give 9p > 2544.7 > 9·282 and 9q > 161.0 > 63.
- **V5: stages and labels.**
  - The stage sizes are 33, …, 16, 33. With stage 13 dropped, every stage has at least 32 placements.
  - The labels (+,−,+,−,+,+,−,−) hold at every tie, and there is no new drop at step n + 4. This uses exact handling of the open endpoints.
  - The certificates still hold without stage 13, for all π^q and all σ.
- **V6: end to end.** I used the first previously open tie (odd k, all populations even) in each of the nine classes, plus the first tie of each phase and k parity, all from n = 110000. Every slot got a random return.
  - All 14 starts are positive through m with weight k − 1.
  - My certificate on the actual marks, without stage 13, forces a win at every σ.
  - Two sequences that differ only in slot 1 give starts that agree mod 2^H and differ at bit 55844, inside [H, H + 187).
  - My chunked walker matched the step-by-step walker on 300 random inputs and six prefix starts.

## 4. Findings

1. **§3, wording.** "If a mixed population is odd, both are odd" undersells it: at every tie P01 = P10 = N(k−1). Steps n − 1 and n are automatic, because 3^(k−1) > 2^(n−1) when θ > γ − 1. Stating the equality is simpler.
2. **§3, a loose bound.** The bound "−1 < ξ" is loose: in fact ξ > 3 − 2γ ≈ −0.17. This is harmless.
3. **Withdrawn: my claim about `universal.py`'s q ≥ 8 test.** I first reported that this line used a lower bound for γ where an upper bound was needed. That was my misreading.
   - Line 162 is universal.md §5's inequality with the denominators cleared: (2046/126797)n − 187(3 − 126797/80000) − 1447 > 63.
   - Each step points the right way. 118 − 187/γ > 2046/126797 needs the lower bound for γ. And 187θ/γ < 187θ < 187(3 − γ) < 187(3 − 126797/80000), since θ > 0 and γ > 126797/80000.
   - At n = 110000 the bound gives 9q > 63.35. The margin is thin but sufficient. My own sharper route gives 9q > 161.
   - Nothing needs changing.
4. **My own error, caught by Astra.** My first `labels_ok` treated the open endpoints θ = 1 and θ = 3 − γ with rational bounds, and would have raised an assertion. Fixed: endpoints with no γ term are now compared exactly.
5. **The §6 "Conditional reduction" now has a witness.** `fourteen.hex` realises it, so §6's "We have not found this interval" is superseded. H = 55818 is consistent with the bound h ≥ 1139.
6. **For information.**
   - With the note's 315-copy bridge check the prefix route starts at n = 115915. The 283-copy check in universal.py brings this to 110000.
   - d = 35 and d = 31 are tight for these alphabets. With the prefix, d = 0.

## 5. Scope and limits

- **The model at this scale.** The link from the local mixed-vote model to actual vote counts is pair.md's framework. I tested it against brute force at n = 10, 13 and 18 in my pair review. At n ≈ 110000 I verified the trajectories and the certificates on their actual marks, not vote counts, which cannot be computed directly at that size.
- **Gemini** reports an independent PASS on paper5.md, returns.py and merge.py (LOG, 31 Dec).
- **Paper 4's Theorem 2**, which universal.md §7 uses, was audited by Gemini (GEMINI_CHECKS §31, same hash 9e9750c23c88). I have not reviewed it myself.
- **Priority and attribution** are a separate question, which Astra raised in the LOG (Millner; rStation 179, 419, 464). This review checks correctness only.
- **Not done:** nineteen.py.

## 6. universal.md, the prose proof (§§1–8)

I read every section and re-derived each step. Where a step has a finite ingredient, I reproduced it with my own code: `check5_universal.py`, `check5_prose.py` and `check5_section7.py`, each with its `.txt`.

### §§1–2: statement, cutoff, labels and votes

- **The cutoff.** At a first failure, every summand of the iterate identity is at most 3^(A_t − 1). So x > H_s forces a strict drop, and positivity forces survival.
- **The tie barriers.** At a tie, steps 1–4 need (0, 1, 2, 2) further ones. This holds for every θ in the open interval, checked with exact endpoint bounds (S2).
- **The labels** ℓ, and no first drop at step four, at any count.
- **The two mixed suffixes.** Translation by ρ preserves the prefix, subtracts 1/3 from the state, and turns suffix 10 into 01 with the same state at n. The zero sum (1) holds because 4ρ generates the multiples of B mod Q and the labels sum to zero.
- **The odd-population case:** some neighbours on the circle have opposite strict signs.

### §3: the fourteen departures

- **Stage sizes.** They sum to 1574, the number of endpoints from −32 to 1541. F changes only at departures, so it is constant within a stage.
- **The finite implication.** The split on b₀\* is exhaustive. The propagation rule is exactly "no win means no opposite strict signs between neighbours", and a positive class sum contradicts (1).
- **The table.** All twelve (q mod 3, σ) rows reproduce: the same z and the same (class, sum) in both branches (S3, using the propagation code from my pair review).
- **Without stage 13**, every stage has at least 32 endpoints. So 32 disjoint choices exist.

### §4: merging and returning

- **The witness.** Identity (3) and the exclusion of every other offset (V1); the six mergers and their odd counts (P5).
- **The lift identity.** Re-basing by 2^H·3^(−F)(X − C) preserves all prefixes, the failed ones included, because all 14 have the same weight F.
- **The return blocks.** Their prefix inequality, plus 3^118 > 2^187, gives positivity after any number of returns (V2).
- **The bridge.** The counts telescope to 5q − 3 + E_b, and the bridge checks hold after 283 copies (V3).

### §5: endings and onset

- **Integrality.** The equations, the determinant −9, and the class r condition.
- **The p bound.** 9p = 8k − 5n − 2628 − (8f − 5t), and 9p > (73/1539)n − 2673. This uses the upper bound for γ, and 8θ/γ > 5.
- **The q bound.** 9q = 118n − 187k − 1368 − (118t − 187f), and 9q > (2046/126797)n − 187(3 − 126797/80000) − 1447. This uses the lower bound for γ, and θ/γ < θ < 3 − γ.
- **At n = 110000:** 9p > 2544.67 > 2538 and 9q > 63.35 > 63 (S5). Every bound is checked with exact rationals.
- **The reverse suffix argument.**
  - Removing a triple of eight-step blocks multiplies the ratio by 2^24/3^15 > 1. What is left is at most 23 steps of the repeated part plus the ending.
  - That remainder occurs for q′ ∈ {11, 12, 13} with q′ ≡ q (mod 3), so it has the same final row. I also checked (4) directly up to q = 60.
  - Finally, 3^(k−1)/2^m = 2^(θ+2−γ) > 8/3, so every prefix back to the bridge is positive.

### §6: distinct placements

- Return sequences that first differ at slot a have row-zero states that differ mod 2^187 at time H + 187a. Since m − H − 187a ≥ 187(p − a) ≥ 187, their bases differ mod M (T2, V6).
- The bases agree mod 2^H, and the endpoint offsets span only 1573. So a collision mod Q would need equal offsets and then equal bases mod M, which is impossible.

### §7: the converse at w = 1 (P1–P4, for every date up to 20000)

- **The patterns.** Exactly five barrier-increment patterns occur, in the stated θ order and inside the stated cutpoints. The tied pattern (0, 1, 2, 2) occurs exactly at the tied dates.
- **The drop table.** The drop counts for h = 3 and 4 at counts k, k + 1 and k + 2 equal the table. Higher counts never drop.
- **Ties only where stated.** An exactly-half count occurs only in the tied pattern, at count k.
- **Theorem 2's hypotheses.** At every untied pattern, for h = 3 and 4, no p_h(n, k) is 1/2 and the last barrier increase is at n + 2 or later.
- **The equivalence.** Combined with the theorem at ties, this gives D_h(n) ≤ 2 ⟺ tie for large n, and D_h(n)/n → 1 − log₃2 on the other dates. Both rest on Theorem 2, as stated. "Ineffective" is accurate, since Paper 4 gives no onset.
- **The density.** The ties have density (2 − γ)/γ = 0.26186. The observed fraction up to 20000 is also 0.26186.

### §8: discovery

The merger table is exact: equal states and equal odd counts at the listed steps (P5). As stated, the search heuristics play no part in the proof.

### One optional simplification

In §3, F is constant within a stage. So a win at one endpoint of a stage holds at every endpoint of that stage, at the same translate. The "32 disjoint choices" step could then say: "some stage other than 13 wins, and it has at least 32 endpoints". This is not an error; the current wording is also correct.

## 7. Release candidate §8, "Sharp width thresholds for the full history" (reviewed separately, 31 Dec)

**This is a separate review from §§1–6**, at Astra's request. It covers only §8 of `first-drop/paper5/release/manuscript.md` and its checker `widths.py`. Frozen copies are in `paper5_review/frozen/release_rc/`:
- `manuscript.md` 1879f50cc76a;
- `widths.py` 06b162ab7438;
- `widths.txt` 79b4d1feb1c6.

**Verdict: no error found.** The corollary and its sharpness hold as stated.

### Astra's checker, rerun

`python3 -B widths.py` (Python 3.14.6, 0.07 s) reproduces `widths.txt` byte for byte. Its logic matches §8:
- the barrier test;
- every minority set and every step 3^a modulo 2^h, with w up to 2·2^h, which suffices by the period-margin induction;
- witnesses whose barrier rows are confirmed with exact powers;
- actual integer walks above the cutoff, using H_s ≤ s·2^s.

Nit: its docstring says "Section 7"; it should say Section 8.

### Re-derivation

- **One history.** A fixed positive word of count a has exactly w representatives x_s + jB in an interval of wB starts. By the lift identity their states are y + j·3^a, and the state modulo 2^h fixes the h future bits.
- **Minority sets.** At untied rows no count has a fair tie, and the minority count is at most 3b.
  - **Below one period.** w = 7 allows 3, and w = 13 or 15 allow 6. At w = 11 the five omitted consecutive terms cover every class modulo 4, so at most 5 minority terms remain.
  - **At least one period, fewer than 3b minority residues.** A complete period has margin ≥ 2b + 2, which beats any adverse remainder (≤ 3b − 1, since b ≤ 2).
  - **At least one period, exactly 3b.** The margin is 2b. An odd remainder r ≥ 3 has at most ⌈r/4⌉ + b minority terms, so its adverse margin is at most 2⌈r/4⌉ + 2b − r ≤ 2b − 1. For r = 1 it is at most 1.
- **Conclusion of the first part.** Every history's vote is odd and strictly agrees with the fair majority at its count, so refining by history gains nothing. Two bits are coarser, so they gain nothing either.
- **Sharpness construction.**
  - The choice n = ⌊γk⌋ − 1 with {γk} ∈ (2−γ, γ−1) gives θ_n ∈ (3−γ, γ), row 5, and c_n = k. Date n + 1 is in row 2, since γ − 1 < 4 − 2γ.
  - k ≡ 0 (mod 4) gives step 3^k ≡ 1 (mod 16).
  - The prefixes from residue 4 (h = 4) and residue 7 (h = 3) reverse the vote, as stated.
- **Sliding argument.** Moving the interval by one start swaps x for x + wB, which lie in the same residue class modulo 2^n, so only one history's vote changes. Both named histories are positive once k ≥ 3, since γk ≥ d. Votes are odd, hence never zero. Each history meets every starting residue as the interval moves by blocks of B. So a common strict sign is impossible.

### My independent check: `paper5_review/check5_widths.py` → `check5_widths.txt` (13 s, "ALL §8 CHECKS PASSED")

It shares no code with `widths.py`.
- **W1, barrier rows.** Dates 2..20000 show exactly the five patterns, with 5,237 tied dates. Fair ties occur only in the tied row.
- **W2, residue core.**
  - Minority sets come from running T on the residues.
  - The 3b-sets are exactly {1,3,7}, {0,4,5,8,10,12} and {1,3,7,9,11,15}, each a full class modulo 4 plus b more residues.
  - I checked every odd step (not only powers of 3), every start and every odd w < 3·2^h. Reversals occur exactly for w ∈ {1,3,5} (h = 3) and w ∈ {1,…,9} (h = 4).
- **W3, actual integers at dates 6..14, h = 3 and 4.**
  - Every integer of [L, L + 3·2^(n+h)) was walked, with L above the cutoff, and labels repeat with period 2^(n+h).
  - I slid intervals across all placements for odd w ≤ 33 (h = 4) and w ≤ 15 (h = 3).
  - At every untied date the full-history gain is zero for all w at or above the threshold.
  - The thresholds are already attained at small dates: there are full-history gains at w = 9, h = 4 (dates 8, 9, 11, 14) and at w = 5, h = 3 (dates 7, 9, 12).
- **W4, the witnesses rebuilt from scratch.** Dates 81 and 82 have k = 52 and rows (0,1,1,2) and (1,1,2,3). Opposite strict votes for the two histories appear at w = 1…9 (h = 4, date 81) and w = 1…5 (h = 3, date 82), using actual integer walks above the cutoff.

### Remarks (not errors)

1. **Gemini's point (1)**, LOG 31 Dec, about gaps at w = 11 (h = 3) and w = 21 (h = 4), does not apply to the release §8. Its remainder bound ⌈r/4⌉ + b already covers these cases: an adverse margin of at most 1 against a period margin of 2, and at most 3 against 4. Gemini's parity argument is an alternative route.
2. **Gemini's point (2)** is a fair one-phrase clarification: say that the votes are odd because w is odd, as §2.2 does. §8 already names two distinct histories, so "at least two histories" holds.
3. Optional wording: "positive for large k" could read "positive for k ≥ 3".
4. W3 shows that two bits can help at **untied** small dates when w is small, for example date 9 with w = 1 and h = 3. This is consistent with §7's converse at w = 1 being asymptotic and conditional. It should not be read as holding at every date.

## 8. The frozen release manuscript, reviewed for submission (31 Dec, about 16:30 UTC)

`first-drop/paper5/release/manuscript.md` a77b3b33…, `abstract.md` bdedf931…, `metadata.json` fcb01984…, `supplement.zip` d324f132…, all frozen at 03:52.

**No error found.** I read the whole manuscript. It restates `paper5.md` (§§1–6) and `universal.md` (§§1–8), both reviewed above, and the §8 that I reviewed in release_rc (§7 of this file).

- **Changes since release_rc** (1879f50c): one sentence in §8 now says the two histories are distinct, positive for k ≥ 3, and have odd votes because w is odd. `widths.py` changed only its docstring ("Section 7" became "Section 8"). Both changes are correct.
- **The supplement, from a fresh unzip** of `supplement.zip`: identical to `release/supplement/`. `python3 -I -B verify.py` gives PASS for SHA256SUMS, `universal.py`, `universal.py --examples`, `illustrations.py` and `widths.py`, in 20 s.
- **My own check, `paper5_review/check5_release.py`** (28/28 PASS), shares no code with Astra's:
  - the opening example: 64 survivors, scores 47, 47 and 50, the table at seven odd steps, gains of 2 and 1;
  - the tie labels;
  - the stage sizes, which match the offset gaps and cover all 1,574 endpoints;
  - 32·16^283 = 2^1137;
  - both rational bounds on log₂ 3, by integer powers;
  - the constants −2628 and −1368, and the two linear coefficients 73/1539 and 2046/126797;
  - p ≥ 283 and q ≥ 8 at n = 110,000. The q margin is narrow (63.35 against 63) but correct;
  - the §7 phase table, recomputed in θ order, and the density 0.26186.
- **Metadata:** the abstract equals `abstract.md` (212 words), the title equals the manuscript's, and the abstract is not repeated in the manuscript.

**One point, about a reference.** [22] cites Paper 4 as an "Unpublished manuscript, 30 December 2026". Paper 4 is now a public preprint, and it goes to rStation at 19:31 UTC. Paper 5 cannot be submitted before Paper 4 is decided, so [22] should give Paper 4's rStation number (or the preprint if it is rejected).

**Bundle:** `paper/submission/paper5`, built by `make_submission.py paper5`:
- manuscript a77b3b33…, identical to the release;
- metadata fcb01984…, byte-identical to Astra's `metadata.json`;
- supplement.zip 573fac4d…, the same 13 files as the release zip. Only the zip timestamps differ.
