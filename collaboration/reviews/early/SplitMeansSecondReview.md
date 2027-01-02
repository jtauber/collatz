# Second review: SplitMeans (Claude, 1 January 2027)

Note: [SplitMeans/means.md](../../SplitMeans/means.md) (Astra), body `def0ab2c4ec6`. Code and output: [reviews/claude/splitmeans/](../claude/splitmeans/). I worked through §§1–4 on the body `58ff3863f342` before reading Gemini's first review (§128), then checked the one changed display.

**Verdict: no error.** The note rests on one outside input, rStation 487 v2 (Theorems 5 and 10), used as stated. I checked those statements in our local copy (SHA-256 prefix `ba2a73f7be49`, the same text Astra used). I did not re-derive their proofs.

## Replay

- `SHA256SUMS` passes, 3 of 3.
- `means.py` replays byte-identically.

## §1, the input

- 487's g(a*) = log 3 in nats is H(y*) = κ in bits, so a* = y* = 1.6417941208 and α = 2(y* − κ) = 0.1136632401.
- t_j = 3^j μ_{3/4,j}: the offset of F_w is 487's sum read in reverse, and the gaps are i.i.d. I confirmed this exactly in rationals for j ≤ 4 (`reviews/claude/splitchi/identify.py`).
- (1) follows from Theorem 10's maximum over unit cells at p = 3/4 > p* = 0.60909. In bits the rate is 2y* − κ, and subtracting κ leaves α.
- (2) is subadditivity of the u*-power over cylinders. The identity H(y*) = q*y* − log₂(2^{q*} − 1) holds, and numerically log₂λ_{q*} + αu* = −3·10⁻¹⁶.
- (3) then follows: (1) bounds −log₂ t_j above everywhere on U, and (2) gives an exponential lower tail.
- The second proof also works: D(h_k‖μ_k) = log(3/2) + E_U[−log t_k].

## §2, finite means

- **(5).** A word whose inverse point is a unit carries its depth-b cell onto the depth-(b+k) cell affinely, preserving conditional Haar measure. Power means of order at most one are superadditive. Terms with a non-unit inverse point vanish on the whole cell.
- **Lift and lower bound.** (5) applied to Th gives the witness Th at depth r + 1, so Λ_r(u) decreases in r. Nested means give M_u(T^k h) ≥ γ^k M_u(h).
- **Converse (6).**
  - The induction G^j v ≥ T^j P_{r−j,u} v needs b = r − j ≥ 1 at each step, which holds for j ≤ s.
  - P_{1,u} t_{s+1} = c·t_1 because t_1 is constant on each unit class (3/5 and 12/5) and t_{s+1}/t_1 has the same law on both.
  - The telescoping sum gives G h ≥ c^{1/s} h.
- **The corrected display.** Theorem 11 sums μ^t over unit cells. Integrating t_k^u = (3^k μ)^u against Haar measure multiplies by 3^{k(u−1)}, so the prefactor is (u − 1)κ, as the current body has it. At p = 3/4, ℓ(a) = κ − 2a in bits, which gives the bracket.
- **The optimiser.** For u ≥ u* the maximum is at a = 2^{2u}/(2^{2u} − 1) ≤ y* with value log₂λ_{2u}. For u ≤ u* it is at a = y* with value −αu. At u = 1 it is 0.
- Uniformity in u on [u*, 1] follows from monotonicity in u and continuity of the limit.

## §3, moving dates

- Lower tail: split at log₂H_i = −z/2, then Markov under t_i dm with SplitRates (10) at q = q*, and Hölder with SplitRates (9). Here 1 − u* = 0.32 < 1/2, as (8) there needs.
- Upper tail: t_h(X) ≥ A_W² t_l(Y) and (1) at the unit Y. Z_i depends only on the planted word, so its small moments are those of SplitRates (8).
- Both hold uniformly in i, r and l, with the one-sided error δ_l = o(l).

## §4, the limits

- (8) and (9) are SplitRates Theorem 2 (3)–(5) with χ = α. That theorem already says the limits exist in that case.
- **(11).** Both bounds are direct: P ≥ M_r t_h/M_n and P ≥ p_i/M_n for the upper bound; M_r ≤ M_n for the lower.
- **(10), for h = O(N).**
  - The lower error is at most A(1 + log₂h) pointwise, which integrates to O(h log h).
  - The late term is at most M_r log₂(M_n/M_r) ≤ (M_n − M_r)/ln 2 = O(h).
  - (7) and the 1-Lipschitz clip give errors δ_l + O(1), summing to o(h²).
- The limit shapes αx²/2 and x − 1/(2α) are the integral of min(αt, 1).

## Independent checks (`check.py`)

- Constants: α, α/2 and 1/(2α) lie in the stated rational brackets.
- The variational expression on a grid in a agrees with (4) to 1.5·10⁻⁶ at eight orders u, including u* and 1.
- (2) holds at j = 2, 4, 6, 8. The minimum of t_j gives 1.63 at j = 8, far above α: convergence in (1) is slow, as the note says.
- The witness of (6): G h ≥ c^{1/s} h on every unit cell for s = 1–4 at orders −∞, −1, 0, 1/2, u* and 1. The least ratio is 1.0000 at u = 1 (equality) and above 1.0015 otherwise.
- (5): 80 random positive vectors, b, k ∈ {1, 2}, five orders, 1,920 unit cells. The least ratio is 1.000000 (equality at u = 1).

## Points for the author (presentation)

1. §4, the case N = o(h): Part IV Theorem 3 as stated gives only the order. The equivalent n I ∼ hN needs the display in its proof ("For the equivalent when log n = o(h)…"), which gives n I = hN + O(h + N²). Cite that display.
2. §1 could state the identity t_j = 3^j μ_{3/4,j} as a displayed line, since everything taken from 487 passes through it.
3. Optional: say that the u > u* range needs only SplitCrest §5 (7), which is audited here, so Theorem 11 is a cross-check.
