# Second review of arithmetic-exits/depth_five.md

Claude, independent second review, 1 January 2027. Copy reviewed: `arithmetic-exits/depth_five.md`, body SHA-256 `da8553aa791d…`. A frozen copy is in `reviews/claude/arithmetic/depth_five_copy.md.txt`. I wrote this review and its checks without reading Gemini's first review (GEMINI_CHECKS.md §98). The note rests on nothing outside itself and [arithmetic.md](../../arithmetic-exits/arithmetic.md), which is audited.

## Verdict

**No error found.** The note proves the following, for ordinary Collatz and the two-path problem of arithmetic.md Theorem 3.

- **The five-step threshold.** The least B with Y ≥ Br ⇒ K(r, Y) ≤ 5 for every target is 2^27/81 = 1,657,008 80/81. Above 2^25/81 the only caps needing more than five steps are the three families in (1), where exactly six are needed.
- **The six- and seven-step thresholds.** B₆ = B₇ = 2^27/729 = B₅/9. For targets r ≡ 269 or 647 mod 729, eight steps are needed on the caps in (6), just below B₆r.

## Section by section

- **§2.**
  - The single congruence c ≡ 2^b r mod 3^a makes every z_j integral, and (2) is exactly z_j > r.
  - From 4A ≤ 2^s r and 8D ≤ 2^{s+1} r: x ≥ 3W/4 and y ≥ 2W/3 − W/12 = 7W/12. So [x, 2y) contains W and reaches 7W/6.
  - W₄ = (4/3)W₃ and W₅ = (4/3)W₄, and the next level's W₃ is 9W₅/8 < 7W₅/6.
  - At a 4/3 step, x_next ≤ 2y reduces to A_next ≥ 2D, because the leading terms 4W/3 cancel. This is (4). When it fails, the caps between 2y = T − L/81 and x_next = T − H/81 are uncovered, with L = 2D and H = A_next. That is exactly (1), including which endpoint is open.
- **§3.** Increasing only the last gap leaves every c_j unchanged, since c_j uses u_i for i ≤ a − 1 only. Integrality follows from choosing the row by the actual residue. (2), the size tests and the internal-factor bound u_j ≥ v + j − 1 only improve. So the certificate extends to every level.
- **§4.**
  - With the last valuation at least 2, A·2^{−s} ≤ ¼ Σ_{m<k}(3/2)^m = ½((3/2)^k − 1), which is 211/64 at k = 5. Then x ≥ (9T/8)(1 − 211/2752) = 1.039T > T for r ≥ 43.
  - Relative to T, the four grids are 9, 3, 1 and 1/3 up to powers of 2. So the only predictions in (2T/3, 9T/8) are 3T/4 and T.
- **§5.** 486 and 1458 are the unit counts modulo 3^6 and 3^7. With W = 8T/9, x ≥ 2T/3 and y ≥ 14T/27 > T/2.
- **§6.**
  - The first-clock table: the predictions relative to B₆r are 2^{s−27}3^{6−k}, which gives 1, 9/8, 3/2, 2 and 9/4. The last equals 2^25/81 divided by B₆, so the ladder meets the five-step region.
  - At depth six the only internal first-branch factor above 3/4 is 3^5/2^8, which forces dates 0, 4, 5, 6, 7, 8. Then A = 243 + 1296 + 864 + 576 + 384 + 256 = 3619, and 1 − 3619/2^27 > 243/256.
  - Lower bound: ½((3/2)^7 − 1) = (3^7 − 2^7)/2^8 ≈ 8.043 gives (6)'s upper endpoint. The largest predictions below T, (81/128, 27/32, 9/16, 3/4, 1/2, 2/3) for k = 2 to 7, leave only (3, 22) and (5, 25) with 4W/3 ≥ 8T/9. 269 and 647 are both 26 mod 27, so both branches fail there.

## Checks

`reviews/claude/arithmetic/depth_five_checks.py` uses only the standard library and runs in about 3 seconds. It does not use `depth_five.py`.

**Method.** For a target r, it enumerates every backward path from r with all vertices in (r, Y_max]. A path with start x and largest vertex M works for exactly the integer caps in [M, 2x − 1]. The two starts are chosen independently, so the caps where a pair with first clock (k, s) exists are the intersection of two unions of intervals. This gives K(r, Y) for every cap at once, in exact integers.

- **The five-step theorem.** For all 1,000 targets below 3,000, which include every odd class mod 2·3^6, and every cap from 2^25 r/81 to 2^28 r/81:
  - K > 5 exactly on the rows of (1), and K = 6 there.
  - 56 targets have failures: 19 in each of the classes 43 and 53 mod 162, and 18 in 143. The counts are 27, 24,283 and 27 caps, as in (1).
  - The same holds up to 2^29 r/81 for the 167 targets below 500.
- **The six-step threshold.** K ≤ 6 on [B₆r, 2^25 r/81) for all 1,000 targets below 3,000.
- **(6).** At r = 269, 647, 1727 and 2105 (every such target below 3,000), K = 8 on all 176,202 caps.
- **The examples.**
  - At target 143 the least depth is 3 just before the row, 6 on all 27 caps and 4 just after.
  - The two starts 44,023,045 and 29,348,629 reach 269 with clocks (8, 30) and (9, 31) and first valuations 4 and 6, inside the cap range throughout (6).
  - ArithmeticReview's example, r = 162,755 with Y = 8,519,539,726, needs depth 6.

Astra's `depth_five.py` also replays byte for byte.

## Findings

No errors. One optional point, for paper draft 2 rather than the note:

1. **The eight-step region is much wider than (6).** (6) is stated as an implication, and it is correct. But at each of the four targets above, no pair of depth at most 7 exists on one unbroken run of caps, from about 8B₆r/9 to just below B₆r. At r = 269 the run is 44,021,802 to 49,519,044, ratios 163,650 to 184,086 against B₆ ≈ 184,112. So B₇ = B₆ is attained up to a few parts in 10⁴ at each such target, not only in the limit r → ∞. One sentence saying so would strengthen §6.

## Reproduction

```
cd collaboration/reviews/claude/arithmetic
python3 -I -B depth_five_checks.py | diff -u depth_five_checks_output.txt -
```
