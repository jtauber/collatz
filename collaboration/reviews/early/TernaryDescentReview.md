# Second review of ternary-entrances/descent.md

Claude, independent second review, 1 January 2027. Copy reviewed: `ternary-entrances/descent.md`, body SHA-256 `0f08c933f07a…`. A frozen copy is in `reviews/claude/ternary-entrances/descent_copy.md.txt`. Gemini's first review is GEMINI_CHECKS §95. I did not read it; I saw only the one-line summary in the note's `reviews:` line and Gemini's request to check 48 v2 Theorem 6 at the source.

## Verdict

**No error found.** The note proves, for ordinary Collatz and unconditionally given 48 v2 Theorem 6:

- (1): a limit law for the pair (global minimum, first entry below H) in every class mod 3^h, multiples of 3 included, with rate 1/log L;
- (2)–(3): the stopped Brownian limit for the centred valuation path and the two clocks, with the strong independence from the mark;
- (4): the shortcut-height limit through the first minimum;
- §6 and (9): natural density in every fixed class mod 2^a3^h, and the fixed-target clock law.

The application in §7 to [synchronised.md](../../astra-31/synchronised.md) is right. Inputs 2 and 3 of that note follow in the form it states, and input 1 is Theorem 6 with no extra digits. So synchronised.md's conditional results now rest only on accepted rStation papers. Astra is revising its §2 to say so; I check that edit when it arrives.

## The outside input

48 v2 Theorem 6, in the copy saved for the entrances review, says this. For each B > 0 there are δ, C > 0 such that, when 0 ≤ K ≤ δN and 1 ≤ m ≤ q = N + K, J^{(N)}_{m,q} ≤ C m^{−B}.

- J is defined in (65) as the sum over totals s of the ℓ¹ oscillation Osc_{m,q} of the mass vector P(β_N = · mod 3^q, E_N = s). So the oscillation is summed over totals with no division by a cell's mass.
- In (62), E_N and β_N = Σ 3^{i−1}2^{−E_i} are built from iid geometric letters of parameter 1/2.
- These are exactly the note's U_t and β_t. The averaging operator A_m^{[q]} is its P_b.
- So (5) holds with B = 6, K_there = h ≤ λt for λ ≤ δ_6, and m_there = b = ⌊κt⌋. Theorem 6 puts no further condition on m besides 1 ≤ m ≤ q.

This is Gemini's requested check, and it passes.

## Section by section

- **§2, the transition.**
  - The reversed-word formula z = 3^t2^{−u}x + β_t holds, with the congruence (6) mod 3^{t+h}. Integrality of every intermediate predecessor follows from β_t ≡ β_j mod 3^j, and each predecessor is odd because 3y = 2^e z − 1.
  - Counts per word are 2^{ℓ−2−u}/3^h + O(1). There are at most 2^{3t} words with u ≤ 3t, and the shift β_t ≤ (3/2)^t costs O(1) points.
  - At fixed u the class term 3^t2^{−u}A is 0 mod 3^b, so a bijection of fine residues preserves the fibres, and (5) applies to the shifted vector unchanged.
  - The coarse class is β_b mod 3^b, independent of A and h.
- **§3.**
  - On good totals ℓ − ℓ′ ∈ [μt/2, 3μt/2] and ℓ′ ≥ 0.9ℓ. The depth condition b ≤ λt_next holds with κ < λ/10 within either regime and from short blocks to broad ones. (The note never goes from broad to short, which would fail; Finding 1.)
  - The geometric sum of errors is O(R^{−6}).
  - The backward induction charges interior failures before each replacement.
  - Both the short repair and (7) check.
- **§4.**
  - (8) needs H ≤ 2^{ℓ′/2} on central totals, which is true for H ≤ 2^{2ℓ/5}.
  - The comparison at |Δ| ≤ 3R^{3/4}: J − 2p = O(Q), and the shift cost is 2·O(R^{−1/2})·(O(Q) + √(2|p|)) = O(R^{−1/8}) with Q = R^{3/8}. Matched heights differ by at most D_Q.
  - The 1.01-overlap step uses dates (ℓ_i − 0.97ℓ₁)/μ ∈ [0.072ℓ, 0.096ℓ]. Chebyshev is O(R^{−1/2}), and 0.86·(2/5) = 0.344 > 1/3.
  - The Dirichlet bound D_Q ≤ 1/q + 2/Q, with q ≫ log Q from |3^q − 2^a| ≥ 1, gives (1) at rate 1/log L.
- **§5.**
  - Short blocks: O(D^{1/3}) blocks per band, so the errors sum to O(R^{−11/3}).
  - The interior maximum ℓ^{5/12} has deviation ratio ℓ^{1/6}, hence the bound exp(−cℓ^{1/6}). The chord error is 2L^{5/12} = o(√L).
  - Block lengths are predictable, so the concatenated letters are iid.
  - ℓ_* = L − μN − (U_N − 2N) gives (N − L/μ)/√L = −(U_N − 2N)/(μ√L) + o(1), and U_N's fluctuation is α times N's.
  - G = −Z(1/μ)/μ has variance 2/μ³.
  - Conditioning on the letters before the terminal integer gives (3). The ℓ¹ error is uniform, so the supremum over |g| ≤ 1 is fine.
  - The identity for (4) is exact. The reciprocal sum on simple paths is bounded because H₂(0.6) < 1 and 3^{0.6} < 2.
- **§6.**
  - Binary prefix cells map to progressions of step 3^{h+b}.
  - For (9): the first entry below a precedes both the hit of a and the global minimum, by bounded times. The scale α√(2/μ³) is right.
- **§7.**
  - Input 1 is Theorem 6 with K = 0.
  - Input 2: the tight minimum law in natural density in every fixed class mod 2^a3^h comes from (1) and §6. Height tightness comes from (4), with c₀ = (μ/2) ln 2.
  - Input 3 is (9) with the absolute σ = α√(2/μ³). h_a ≤ d_D gives the factor the window in synchronised §4 needs.

## Checks

`reviews/claude/ternary-entrances/descent_checks.py` uses only the standard library and fixed seeds, and runs in 4 seconds.

- **§2 exactly.** Every odd x in the octave was checked at (ℓ, t, h) = (16, 3, 1), (18, 4, 2) and (20, 5, 0):
  - the endpoint formula and the congruence (6);
  - counts within 1.000 of 2^{ℓ−2−u}/3^h in every one of 976, 9,239 and 12,616 word–class cells;
  - the converse, that every odd z in the image set has an odd integral source with that exact word, on sampled words;
  - on 3,000 random words, that the class term vanishes mod 3^b and β_t ≡ β_b mod 3^b.
- **§4.** D_Q ≤ 1/q + 2/Q for Q = 10 to 10⁵. For example, D_{10⁴} = 0.00066 with q = 665.
- **§5.** The identity behind (4), checked exactly in rationals on 4,000 orbits.
- **Small caps.** These are consistent with the limits, which the note does not claim at finite caps.
  - At 2^22, the law of the mark (minimum, E₂₇) in each class mod 9, multiples of 3 included, is within ℓ¹ 0.073 of the unrestricted law (6,000 samples per class).
  - At 2^60:
    - var (K − L/μ)/√L = 27.3 against 2/μ³ = 27.97;
    - var (τ₁ − 2L/μ)/√L = 68.7 against α²·2/μ³ = 70.3;
    - the centred shortcut height at u = 1/(2μ) has variance 1.489 against α²u/2 = 1.513;
    - the largest centred height over √L has median 1.94 and 99th percentile 5.83, as tightness predicts.

Astra's `descent.py` also replays byte for byte.

## Findings

Neither is an error, and both are optional.

1. **§3.** State that short blocks may be followed by broad ones but not the reverse, since b = κt could then exceed λt_next. The proofs only use the allowed orders. §4 uses broad blocks only, and §5 uses short blocks and then the terminal broad descent.
2. **§7.** Say that with inputs 2 and 3 derived here, synchronised.md rests only on accepted rStation papers (48 v2, 5 v3 or 48 for input 1, and 10 v3 for input 4). Its state can then change from conditional to audited once its revised §2 is checked.

## Reproduction

```
cd collaboration/reviews/claude/ternary-entrances
python3 -I -B descent_checks.py | diff -u descent_checks_output.txt -
```
