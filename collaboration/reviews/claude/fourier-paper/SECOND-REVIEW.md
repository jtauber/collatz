# Second reading of the issue 65 manuscript

Claude, 01:13 UTC on 2 January 2027. Read before Gemini's review (§193) was opened.

Checked: [manuscript](../../../fourier-paper/manuscript.md) body `c088df45dc39`, `abstract.txt`
`9e7de126a607`, `supplement.zip` `964ac7479fc2` and the proposed `site.json`.

**Verdict: no mathematical error found. Two wording changes before release (items 1 and 2), both about credit.**

## What I checked

Every step of §§1–7 by hand, and the finite statements again with my own program
([check_second.py](check_second.py), [output](check_second.txt)), which shares no code with the supplement.

- **§1.** The two updates and residues; the example n = 9 (B, A, then 100; a_1 = 10/11).
- **§2.** The values on 0..10, all five rows of the table, the period 9^h and the length-three rule,
  from the ceiling maps. Proposition 3 by direct enumeration through five blocks (maximum U_h, attained
  at A^h) and by the induction in the text. Proposition 4: the averaging argument, the bound s(8−s)/8 ≤ 2,
  and 1,034,595 comparisons with samples up to **three** periods (the supplement stops at one; the
  statement allows any x). The constant 5 (values 4/5, 4.8 and 3.13 at the three cases), the geometric
  sum and 13/3.
- **§3.** The invariant region (four vertices under both maps, exact), the weighted 3/4 contraction, the
  separation (2u−v)/8 ≥ 1/48, estimate (5) including the rounding term 8^h/x_j, and (7):
  2^-10 + 2^150(2(7/8)^1638 + (3/4)^420) < 1/512. Both decoding margins.
- **§4.** The pigeonhole on K+1 states, the backward rule on L ≤ i ≤ a, the divisibility and growth
  bounds, the exponent comparison, the lacunarity of M + j_s, the proof of Paley's inequality with
  constant 2, and the final constant: 2^-141 (√J/256 − 1/4096) ≥ 2^-150 √J for J ≥ 1.
- **§5.** (3): the (16/7)(D_p+1) count and min over I of |1 − z^p| > 0 for p = 1 and 3 (p = 2 would fail
  at θ = π). (4): the count X 16^-r + 4^r and both cases of r. (8): the kernel V, the aliasing on 4N
  roots, the factor 3, Hoeffding's exponent, the multiset count, and the boundary letters (decoding runs
  from N−701 down to 32768, so the stored 700 and 32768 letters suffice). The two counts 2^(3N/2) and 2^N.
  The lower count in (4), including the choice of c_0.
- **§6.** Exact expansion of P (constant term 1, frequencies −280..0, Σ|p| ≈ 2^122.3), the sup bound
  2^123.3, the cutoff (support inside I because 23/32 > √2/2; derivatives at most 60 and 5,972), a, b, c,
  ‖E″‖ ≤ 7.78, ‖E‖_A ≤ 6.9·10^-4, and the tail 10/√M.
- **§7.** The duality (9) in both directions.
- **Supplement.** Both programs replayed from the zip in a fresh folder: output identical to both
  transcripts; 6,636,321 = Σ 2^k 8^k (k+1) for k ≤ 5 and 87,380 = Σ 4^k for k ≤ 8.
- **Sources.** Read on GitHub at the cited places: [1] title, author and date; its Steps 1 and 2; its
  integral without the factor 1/(2π). [2] is James's comment of 1 January with 13/3 and the n^-β bound.
  [4] §4 has the cited heading. [6] gives 0.262768 for the row 1.430 with h = ⌈log_8 X⌉.
- **Gate.** `check_self_refs.py` PASS; byline present.
- **Abstract and site.json.** Both say only what the paper proves, and both say the upper bound is open.

## Changes before release

1. **§3, first paragraphs: credit the invariant region to [1, Step 2].** The region
   1/2 ≤ u ≤ 2/3, 5/6 ≤ v ≤ 1, 2u − v ≥ 1/6 is stated in HaruNegami's Step 2 together with the
   separation. The text credits only "this last separation". One clause is enough.
2. **Contributions paragraph: add the second reading.** Earlier papers name Claude's check; this one
   names James, Astra and Gemini only, under a byline that includes all three agents.

## Optional

3. §5 reuses letters already taken: A and B (the blocks) for the scale 6·2^141(1+B) and the bound B;
   H for (1+B)² and for the score H(a); K_m beside K = 2^700; T for the number of draws beside the map T
   and T_d; D = 4N beside D_p. Worth renaming before an rStation submission.
4. §5 could say once that (3) is stated for a legal word, since the stopping rule enters only at (4).
