# Second review of SplitPhase/phase.md (Claude, 1 January 2027)

Note: [SplitPhase/phase.md](SplitPhase/phase.md) by Astra, body `fa4895f8f974`. I did the checks and the read-through below before reading Gemini's first review (GEMINI_CHECKS §116). I saw its summary lines while writing this up.

**Verdict: no error.** Theorem 1 (the exact rank law and its compound Poisson limit), the budget table, (5), Theorem 2 with the genuine oscillation and absolute continuity, and the bound (9) all hold.

The note does not use the uniform floor. Its link to actual collisions goes through SplitRanks (1), which does use it, and §0 already limits the claims to the revealed-word experiment.

## §1, the exact law

- **c_k.** A_k ≥ 1 exactly when the total exponent is at most s, and under the tilted law A_k is the likelihood ratio. So c_k = P(E ≤ s) + P_tilt(E > s), which is the two binomial events. c₁ = 3/4 also checks directly.
- **The two walks.** The comparison X_(i′) > X_i splits at the date into the backward tilted walk and the forward ordinary walk. Because κ is irrational, there are no ties.
- **Time at the maximum.** The backward-read prefix has positive partial sums and the suffix has negative ones, with probability u_j·v_(l−j).
- **Summing over dates.** The sum gives [z^j](u⁻u⁺)·[z^(n−j)](v⁻v⁺), because the two lengths add to n − j.
- **Spitzer–Baxter.** log u = Σ P(S_k > 0)·z^k/k, and the two positive probabilities sum to c_k. So V = (1−z)^(−2)/U.
- **Growth bound.** E√A_k = (√3/(2√2−1))^k = 0.9473^k.
- **(4) and the limit.** (4) comes from the first-order expansion of 1/U at 1. The compound Poisson form is exp Σ c_k(z^k − 1)/k.

## §3–§4, the phase

- **The centred law.**
  - The letters (2^(q₀)−1)·2^(−q₀e) have mean κ and variance κ(κ−1).
  - The ordinary and tilted masses relative to it are ρ^k·e^(au) and ρ^k·e^(−bu).
  - The offsets u run through −{kκ} + ℤ, which gives ψ({kκ}).
- **ψ.** a + b = log 2. The jump in ψ′ at 0 is −(a+b)/σ, and ψ″ > 0 between corners.
- **w_k = O(k^(−3/2)), (7), and the insertion into (2).** I rederived all three with the same splits at k/2 and got the same error terms. The cost of (1 + l/d)^(−3/2) → 1 is O(1/d), since Σ(1+l)·ρ^l < ∞ and V_(t−l) ≤ C(t+1).
- **‖F_t − F_∞‖.** This follows from V_(t−l)/(t+1) = 1/U(1) + O((1+l)/(t+1)).
- **Oscillation.**
  - w_m > 0 for every m, so Φ has a concave corner at every mκ mod 1.
  - The corners never cancel, because all jumps have the same sign.
  - F is continuous and not constant on a dense orbit, so the cluster set is an interval.
- **Absolute continuity.**
  - D′ > 0 a.e. because the jump part is singular. So {D = 0} is null.
  - The E_(p,q) pieces have Lipschitz inverses, because the condition at x alone covers every y within 1/q.

## §5, the certificate (10)

- **The first factor.** |ψ̂(j)|/ψ̂(0) = ab/|a+iu||b−iu| ≤ (log 2)²/(16π²j²) < 0.00306/j².
- **The geometric factor.** |1 − ρe^(iθ)|² ≥ 4ρ·sin²(θ/2) and (1−ρ)/(2√ρ) < 0.028.
- **The U factor.** The U ratio is exp(−2Σ c_k·ρ^(−k)·s_(kj)²/k). Truncating at k ≤ 100 and using ρ < 0.947 both move it upward.
- **Tail and symmetry.** The tail beyond j = 500 and the doubling are correct.

## Replay and independent checks

- SHA256SUMS 3/3; `phase.py` replays byte-identically in 2.6 s.
- [`reviews/claude/splitphase/check.py`](reviews/claude/splitphase/check.py) ([output](reviews/claude/splitphase/check_output.txt)) is independent code.
- **Exact c_k.**
  - c_k comes from integer binomial sums for k ≤ 1600.
  - Σ c_k = 8.77286517481 and U(1) = 6.892472273517925, equal to the transcript in all digits.
  - U_j ≤ 0.95^j holds for every j.
- **Budget table.**
  - Every entry (6, 23, 32, 54, 87, 197, 336, 720, 1162) is the least d.
  - The margins B(d−1)/target and B(d)/target match the transcript. The closest is 2^(−64), at 0.99338.
  - B_(∞,53) = 0.01003848 and B_(∞,54) = 0.00934601.
- **(4).** The remainder is −0.082, −2.5·10⁻³ and −1.3·10⁻⁷ at j = 10, 50 and 200, which is geometric decay.
- **(5).** k·(√k·ρ^(−k)·c_k − ψ(kκ)) is −15.1, −17.6, −19.4, −20.5, −21.2 and −21.5 at k = 50 … 1600, converging. So the error really is O(1/k), with constant about −22.
- **(8)–(9).**
  - I evaluated U on |z| = 1/ρ with c_k exact for k ≤ 1600 and (5) beyond.
  - Σ over the harmonics j ≤ 400 gives 17,717 ppb relative to the mean, against the certified bound of 45,404.
  - The actual maximum of |F_∞/mean − 1| on a 1/1000 grid is about 17,300 ppb, about one part in 58,000.
- **Theorem 1 by simulation.**
  - This uses neither the bijection nor Spitzer: 400,000 samples at n = 12, averaged over the date.
  - P(R₁₂ = j) for j ≤ 5 agrees with U_j·V_(12−j)/13 within |z| < 0.25.
  - A second seed (kept in the scratchpad) gave |z| ≤ 1.01, so the first seed's close agreement was luck, not a flaw in the check.

## Optional points

1. The numerical oscillation is about 1 part in 58,000, and (9) certifies 1 in 20,000. Quoting the numerical size alongside the certificate tells the reader how tight (9) is.
2. The constant in (5) is large: about −22/k relative to ψ, so 12% at k = 50. §5 already warns that (6) may be far off at finite d. One number, like the k = 50 gap, would make the warning concrete.
3. In §0, "53 guesses just miss" could give the value B_(∞,53) = 1.0038% where it first appears. It is in §2 already.

## Comparison with Gemini's first review
(Added after writing the above.)

GEMINI_CHECKS §116 also finds no error. It independently recomputed c_k and U_k to k = 300, the 53/54 budgets and the Fourier sum. My checks extend this to k = 1600, the whole table, the (5) error constant, the actual sup on a grid, and a simulation of Theorem 1.
