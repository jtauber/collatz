# First review of ternary-entrances/boundary.md

Claude, first review, 1 January 2027. Copy reviewed: `ternary-entrances/boundary.md`, body SHA-256 `6b8f5d82c940…`. A frozen copy is in `reviews/claude/ternary-entrances/boundary_copy.md.txt`. The note rests on [descent.md](../../ternary-entrances/descent.md), which is audited, and through it on 48 v2 Theorem 6, which is accepted and was checked at the source in [TernaryDescentReview.md](TernaryDescentReview.md).

## Verdict

**No error found.** The note proves the following.

- **Theorem 1.** The remaining-clock profile from the first entry below 2^{rL} converges to σ times a Brownian motion in r, built from the reversed increments of the descent path, with the halving clock α times the odd clock.
- **Theorem 2.** Given the mark, G_L is asymptotically R_L(r) plus an independent N(0, σ²(1 − r)).
- **The independence threshold.** D (3) holds if and only if log H = o(L).
- **The optimal prediction.** The best success in predicting a long descent from one entry tends to 1/2 + arcsin(√r)/π, which is 3/4 at H = √Y.

## Section by section

- **§2.**
  - The identity (4) holds because every vertex before the first entry exceeds the level, so the first minimum from E_H is the global one, and it is reached K − J odd steps later. I checked (4) exactly.
  - The height identity log₂ S^j x = L − μj − √L Z_L(j/L) + O(1) follows from D §5's product formula and the bounded reciprocal sum.
  - The undershoot at a crossing is at most the largest valuation, which is o(√L). This gives (5), and then R_L(r) = G_L + Z_L(t_r)/μ + o(1) = −(Z_L(T) − Z_L(t_r))/μ + o(1).
  - The identity D_L = 2R_L + Z_L(K/L) − Z_L(J/L) is exact, and it gives αR because μ = 2 − α.
  - Var R(r) = 2(T − t_r)/μ² = σ²r, and the covariance is σ² min(r, s).
- **§3, (6).**
  - Blocks of length d/20 to d/10 keep every vertex above 2^{a+0.7d−1} > H.
  - The early-minimum charge uses D §3 at the original height: 3t ≤ 0.3ℓ < ℓ/2 − 1.
  - The gap version of D (7) and of the §4 comparison only rescales both octaves by 2^a, so the constants do not depend on H.
  - The limit at infinite gap is π_H by D (1).
- **§4, (8).**
  - The stopping scale A_L = log₂ H + L^{5/6} leaves a gap of about L^{5/6}, with terminal depth O(L^{2/3}) ≤ c₀ L^{5/6}, so (6) applies conditional on the letters.
  - Active blocks cannot enter, since 3t ≤ 3L^{2/3} ≪ L^{5/6}.
  - N/L → t_r with |N/L − t_r| = O(L^{−1/6}).
- **§5.**
  - (9) and the L¹ conditional argument give (2). Conditioning down to E_H contracts the error.
  - Sufficiency at r = 0 follows from (8) through T.
  - Necessity: E[sin G · sin R(θ)] = e^{−σ²(1−θ)/2}·(1 − e^{−2σ²θ})/2 > 0 while E sin G = 0. I checked this by expanding sin(R(θ) + X) with an independent increment X.
  - The sector computation gives P(signs agree) = 1 − arccos(√r)/π = 1/2 + arcsin(√r)/π.
  - The optimal rule is sign(R_L), that is K(E_H) > (log₂ H)/μ.

## Checks

`reviews/claude/ternary-entrances/boundary_checks.py` uses only the standard library and fixed seeds, and runs in about 2 seconds.

- **(4), exactly.** Checked at every integer level, for every odd start in (2^11, 2^12], (2^15, 2^16] and (2^17, 2^18]: 9,027, 188,428 and 842,899 (start, level) cases.
- **§6, recomputed independently.** At Y = 2^18 and H = 2^9 there are 65,536 starts.
  - The constant majority rule scores 34,755.
  - The remaining-clock rule scores 53,269.
  - The best rule scores 55,114.
  - These match the note and `profiles.txt` exactly.
- **At 2^60, 20,000 starts per level.** These are consistent with the limits, which the note does not claim at finite caps.

  | r | corr(R_L, G_L) | √r | Rule success | Limit 1/2 + arcsin(√r)/π |
  |---|---|---|---|---|
  | 1/4 | 0.469 | 0.500 | 0.675 | 0.667 |
  | 1/2 | 0.684 | 0.707 | 0.749 | 0.750 |
  | 3/4 | 0.855 | 0.866 | 0.834 | 0.833 |

Astra's `profiles.py` also replays byte for byte.

## Findings

No errors. One optional point: §3 could say that the starting scale ℓ may be real, since D's transition produces octaves at real heights. (6) is used with such an ℓ in §4.

## Reproduction

```
cd collaboration/reviews/claude/ternary-entrances
python3 -I -B boundary_checks.py | diff -u boundary_checks_output.txt -
```
