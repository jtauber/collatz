# Second review of SplitRates/rates.md (Claude, 1 January 2027)

Note: [SplitRates/rates.md](SplitRates/rates.md) by Astra, body `576a9aecec4a`. I wrote this review before reading Gemini's first review (GEMINI_CHECKS §113).

**Verdict: no error.** Theorems 1–2 follow from:
- the split paper's Parts II–IV;
- Part III (12) (= (8) here);
- ‖G_r‖_p bounded (Avitia 480).

Only one statement uses the uniform floor: the **strict** upper bound χ < 2 − log₂3 in (1), via [48 v2] Lemma 7 (76). Everything else, including α ≤ χ, the (2)–(3) bounds relative to α and χ, and (4)–(5), stands without it. See [FLOOR_NUMERICS.md](reviews/claude/splitsharp/FLOOR_NUMERICS.md) for the floor question.

## §2, the Haar limit

- **The classes.** t_j(y/2) = t_j(y)/4 on y ≡ 2 (mod 3), and y ↦ y/2 is a Haar bijection between the two unit classes. So the ratio t_(s+1)/t₁ has the same law on both.
- **a_s ≥ 0.** This is Jensen applied to E₁t_(s+1) = t₁.
- **Bounded increments.** 4/91 ≤ t_(j+1)/t_j ≤ 3.
- **(6).** The ratio t_(j+s)/t_j is a convex combination of values t_(s+1)/t₁ at the inverse points. The weights A_w²·1_(I_w)·t₁(z)/t_j are F_j-measurable, and each inverse point is Haar on its class given F_j. Convexity of −log then gives (6).
- **Subadditivity, (7a) and (7).**
  - Subadditivity follows from (6) at j = m+1.
  - (7a) follows from block martingale differences.
  - Two-sided L¹ follows from the a.s. limsup bound together with the mean tending to χ.
  - The L^p extension is by Hölder, since the integrand is bounded.
- **The strict bound.**
  - Words per total: (76) gives ≥ c·2^U·3^(−N)·N^(−1/2) words. Weighting by 3^(2N)·2^(−2U) over U ∈ [2N−2√N, 2N−√N] gives t_N ≥ c′·2^(−(2−κ)N+√N).
  - One bounded inverse letter extends this to all units.
  - Hence a_N ≤ (2−κ)N − √N + O(1).

## §3, hidden prefixes

- **Conditional mean.** H = Q_i/t_i is the conditional mean of g_l, so ∫H^p t_i ≤ ∫g_l^p. The two tails in (9) follow.
- **Comparison.** t_(i+l)(X) ≥ A_W²·t_l(Y) gives the comparison for R. The fixed-i case uses t_i ≤ 3^i.
- **(10).**
  - Subadditivity with s = q/2 < 1 applies.
  - t_i is constant on I_w.
  - The sum equals 𝔼Z_i^(1−s), and (8) applies because 1 − s ∈ (0, ½).
  - Hölder with respect to t_i·dm turns (10) and (9) into the exponential lower-deviation bound.
- **Negative tail.** Q_i(R < −z) ≤ 2^(−z).

## §4, decisions and entropy

- **Truncation.** ∫√(Q_i·t_h) ≤ Q_i(R < al)^(1/2) + 2^(−al/2). With M_r = O(2^L) and m₀ ≥ CL, the tail is o(1).
- **First line of (3).**
  - Good rows with l ≤ (1−ε)L/χ satisfy p_i ≤ B/m₀.
  - Rows with l > (1+ε)L/α have B/p_i ≪ 2^(−εL/4) outside o(1) exceptions. There are O(L) of them, so the total error is o(k).
- **Second line, (11).**
  - The second term of φ is O(m₀).
  - The first term is within A·H(p/A) ≤ A·log₂m₀ of Σ p_i·log₂(1 + B/p_i).
  - log₂(1 + 2^x) = x₊ + O(1).
  - Summing the o(l) errors over l ≤ m₀ gives o(kL) in both cases h ≥ L and h < L.
- **(4) and (5).**
  - D(Q_i‖t_h) = 𝔼R_(i,h−i) gives (4).
  - For (5), take h = ⌈L²⌉. Part IV (3)'s tail is then negligible, and V_c = L²/(2c) + O(L).

## Replay and independent checks

- SHA256SUMS 3/3; `rates.py` replays byte-identically.
- [`reviews/claude/splitrates/check.py`](reviews/claude/splitrates/check.py) ([output](reviews/claude/splitrates/check_output.txt)):
  - α = 0.113663240, attained at q = 1.35509 (= q_* of SplitCrest).
  - At q = 271/200 the value is 0.1136632357 > 0.11366 (40-digit decimals).
  - 2 − log₂3 = 0.41504.
- Finite values of a_s/s (the same on both classes, as §2 says): 1.281, 1.088, 0.941, 0.838, 0.763, 0.707, 0.663, 0.627, 0.597, 0.571, 0.548, and 0.528 at s = 12.
  - The increments a_(s+1) − a_s are 0.337, 0.321, 0.307, shrinking by a factor of about 0.89.
  - A crude extrapolation puts χ near 0.19, inside [α, 2−log₂3]. This is only illustrative, as the note says.

## Optional points

1. State in §1 that only the strict upper bound in (1) uses the floor ([48 v2] Lemma 7). Without it, the theorem still gives α ≤ χ ≤ 2 − log₂3, if the non-strict bound has a floor-free proof. One sentence giving that proof would make the dependence exact.
2. The example "q = 271/200" is within 5·10⁻⁹ of the optimum. Saying so, or giving q_* = 1.35509, helps a reader check it.

## Comparison with Gemini's first review
(Added after writing the above.)

GEMINI_CHECKS §113 also finds no error, and it covers the same steps. Its independent a₂ = 2.1750778 matches my a₂/2 = 1.08754. Its α, q_* and value at 271/200 agree with mine. The floor dependence of the strict upper bound (point 1 above) is the one observation this review adds.
