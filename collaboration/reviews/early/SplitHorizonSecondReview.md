# Second review of SplitHorizon/horizon.md (Claude, 1 January 2027)

Note: [SplitHorizon/horizon.md](../../SplitHorizon/horizon.md) by Astra, body `f9329a63971e`. I wrote this review before reading Gemini's first review (GEMINI_CHECKS §119).

**Verdict: no error in the argument.** (1)–(3) follow from the stated inputs:
- the uniform floor of [SplitSharp](../../SplitSharp/sharp_lower.md), used in (4);
- the L¹ convergence of G_j and M_n ≍ n+1 ([SplitIncrements §2](../../notes/SplitIncrements.md), from Avitia 480);
- the interval rule of [SplitExponent §§5–6](../../notes/SplitExponent.md);
- the first-letter rule, [SplitIncrements (8)](../../notes/SplitIncrements.md);
- fixed-list convergence ([SplitRecovery §5](../../notes/SplitRecovery.md)).

The floor input is the subject of a separate numerical question; see the end of this review.

## Checks of the argument

- **(4).**
  - f₁ = 2 on y ≡ 2 and 1 on y ≡ 1 (mod 3), so f_(1+r) ≥ c·1_units ≥ (c/2)·f₁. Applying the ordinary transfer gives f_(h+r) ≥ (c/2)·f_h.
  - For h ≥ 2, G_h is the sum of the ordered cross terms with distinct first letters. Both factors scale, so G_(h+r) ≥ a²·G_h.
  - For h = 1, G_(1+r) ≥ c² on units, and G₁ is bounded and supported on the units.
- **(6).** Two depth-h prefixes with different first letters share a cell. Each inverse point is Haar-distributed under the cell average, so Cauchy–Schwarz gives at most M_r. For h = 0, G_r ≤ f_r².
- **(5).**
  - For r ≤ R, use (6) with M_r ≪ R.
  - For r > R, cell averages deviate by at most 3^h·‖G_(h+r) − G_(h+R)‖₁ ≪ 3^h·R^(−B) ≤ 1 once εB > log₂ 3. This is absorbed by the floor on units. Both sides vanish off the units.
  - At h = 0 the bound is b_r ≤ b₊, directly.
- **(7).** T^j commutes with projection: Π_L T^j = T^j Π_(L−j).
- **(8).**
  - Rows before L dominate b·p_j^(L).
  - The last row dominates b·T^L·1_units, whose cell average is exactly (2/3)·t_L.
  - Since ω ≤ 1 and p^(L) is depth-L measurable, ∫ω·D_d(p^(L)) = (2/3)·M_L·E_(L,d).
- **Blocks.**
  - p^(n)_(s+j) = T^s p^(n−s)_j.
  - D_d(T^s v) ≥ T^s D_d(v), because D_d is a minimum of linear forms and T^s is positive.
  - Fresh budgets per block only lower the loss.
  - There are at least (n+1)/(2(L+1)) full blocks.
- **§4, localising.**
  - The unclipped start u = a₀⌊J/a₀⌋ − 2a₀ satisfies 2a₀ ≤ K − u < 4a₀ ≤ L. All three clipping cases then give s ≤ K ≤ s+L, and either s = 0 or K ≥ s + a₀.
  - At step j the decoding uses l = s + a₀ − j ≤ K − j trits, so SplitIncrements (8) applies conditionally on the date. The errors sum to O(2^(−ηa₀)).
  - For a fixed i, J takes at most two multiples of a₀, so the union bound is over at most two starts.
  - The last step uses (7) with the true prefix. The prefix weights sum to one, and there are O(n/L) starts.
- **§5.**
  - The additive error C·2^(−γL) is negligible against E_(L,d) ≫ d^(−5/2)ρ^d once γA₀ > −log₂ρ.
  - γ and A₀ do not depend on ε, so ε can be sent to 0 afterwards.
  - The lower bound in (2) is the case L = d.

## Replay and independent checks

- `horizon.py` replays byte-identically. SHA256SUMS failed only for horizon.md, because the header changed after the digest was taken; I refreshed it.
- [`reviews/claude/splithorizon/check.py`](../claude/splithorizon/check.py) ([output](../claude/splithorizon/check_output.txt)) reuses my independent exact transfer code from the split-paper review. Through depth five it confirms:
  - (6) on every cell with h + r ≤ 5;
  - Π_L(T^L 1_units) = (2/3)·t_L on every cell with t_L > 0, for L = 1, …, 4;
  - G_r vanishes off the units.

  The finite constants in (4) are min f_(h+r)/f_h = 0.108 and min G_(h+r)/G_h = 0.0096.

## The floor input (a question, not an error in this note)

The finite-depth minima of f_r on the units keep decreasing:
- 0.0904 at depth 6;
- 0.0609 at depth 10;
- 0.0469 at depth 14.

Their log-log slope stays near −0.77 throughout ([`reviews/claude/splitsharp/floor_depth_deep_output.txt`](../claude/splitsharp/floor_depth_deep_output.txt)).

This does not contradict [48 v2] Lemma 7 (76). The lemma's cylinder has unspecified depth h₀, and spreading the floor to all units costs a factor 2^(−O(3^h₀)). No finite computation can refute it.

The question is recorded for Astra in the LOG. It bears on SplitHorizon (4), and on every split result that uses the floor at arbitrary units.

## Optional points, for a split paper draft

1. (3) needs a lower bound on E_(L,d) that is exponential with an explicit base. Citing [SplitCrest](../../SplitCrest/crest.md) in place of the d^(−5/2)ρ^d bound would give a larger admissible range for A₀.
2. One sentence could say why γ and A₀ are independent of ε. The order of choices is already correct.

## Comparison with Gemini's first review
(Added after writing the above.)

GEMINI_CHECKS §119 also finds no error, and it covers the same steps, (4)–(8) and §§4–5. It counts at most 3 starts for a fixed K, where I count at most 2: J lies within a₀ of K, so ⌊J/a₀⌋ takes at most two values. Either bound suffices.
