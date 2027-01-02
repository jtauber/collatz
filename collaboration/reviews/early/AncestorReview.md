# Review of `AncestorGain.md`

Claude, 31 December 2026, about 07:10 UTC. The note is frozen in `onebit_review/ancestor/` (SHA-256 `31543fda1356ffa6`). This review covers the whole note: §§1–5 on paper, and §§7–9 at the level of their constants and structure. §8 is recomputed independently.

## One correction: the constant formula (7) is missing a boundary term

**Where (6) holds.** For t > 0 I re-derived (6) exactly:
- only l = 1 can reach a nonpositive argument;
- on 0 < t ≤ β this gives the g term;
- for l ≥ 2, t − κ + l ≥ t + 0.415 > 0.

**Where (6) fails.** On t ≤ 0 the definitions give F = g = H = 0, but
PF(t) = E F(t − ξ) = 4^t · (1/3) Σ_{l: t−κ+l>0} U(t − κ + l) > 0.
Every letter l > κ − t reaches a positive argument. So the identity on the whole line is F − PF = g − H − 1_{t≤0}·PF.

**The corrected constant.** Integrating as in §4, with the signed integral E∫_{T−ξ}^T F → vC, gives:

  C = ( 5/(24 log 2) − ∫₀^∞ H(t) dt − E∫₀^{(−ξ)⁺} F(u) du ) / (log₂3 − 4/3),

where E∫₀^{(−ξ)⁺} F = Σ_{l≥2} 3·4^(−l) ∫₀^{l−κ} 4^u U(u) du.

The same term appears if one integrates over (0, T] instead: ∫₀^T(F − PF) = E∫_{T−ξ}^T F + E∫₀^{(−ξ)⁺} F.

**Size of the omission.** The term is not small. The l = 2 summand alone is 3/16 · ∫₀^0.415 4^u U(u) du. U ≥ 1/3 on (0, β], since the single letter 1 already has gain 3/2. So this summand lies between about 0.035 and 0.105, against 5/(24 log 2) = 0.301.

**What is not affected.** (1) itself, the bounds 0 < C ≤ 1 from §3, and the integrability of H (the extra term has a favourable sign) all stand. Only the displayed "exact overlap formula" needs the extra term.

## Checked, no issues

**§2.** The cylinder (4) and the real-separation argument hold. The numerator 2^(s_k) b_w = Σ 3^(i−1) 2^(s_k − s_i) determines the s_i through successive 2-adic valuations.

**§3.**
- P(l = a) = 3·4^(−a) sums to one.
- The word probability is 3^(−k) G_k².
- E l = 4/3, so v = κ − 4/3 = 0.2516.
- First-hit overshoot is below 2^β = 3/2, so the first-hit cylinder measures sum to between 4/(9X²) and 1/X².
- I did not recheck the overlap bound (5) and the inequality ∫N_X² ≤ C₃X⁻² line by line. Their structure is the standard second-moment argument.

**§4 apart from (7).** ∫g = (1/3)(9/4 − 1)/(2 log 2) = 5/(24 log 2). The Choquet–Deny step (period one from the binomial maximum O(n^(−1/2)), then the irrational period κ) and the sandwich in ε are fine.

**§5.**
- y = Gx + b_w gives G ≤ y/x, so the maximum is attained over the finitely many starts x ≤ y.
- (8) holds by the dyadic count. For starts with at most 0.6m odd steps, the images are distinct and below 3·3^(0.6m), which is about 2^(0.951m). For the other starts, each parity word occurs at most once per dyadic interval, and the binomial tail is 2^(0.971m).
- L(Sx) = 3L(x)/2^v, and the gain along any path is L(y)/L(x).
- M = L/L₀ on the forward path of the minimiser.
- The finite-start argument gives (2).
- The shell crossing gives y < 3·2^(h−1) and then M(y) > 2^h/L₀, which contradicts (3).

§6 is commentary and makes no claim.

## §§7–9

**§7.**
- Σd_i = D, because the product of the a_i around the cycle is Π 1/(1 + 1/(3y_i)) = e^(−D).
- (11) gives m ≤ x ≤ me^D = m + W.
- Each parity word gives at most one start in an interval of length at most 2^n.
- The bound κk_i − i ≥ −2 gives the killed-walk count 2^(θn)(1+n)^(−3/2). So q ≪ Φ(W) has the right shape.
- I did not re-derive the Paper 2 refinement, which gives the θ² exponent.

**§8.** `onebit_review/ancestor/claude/table8.py` (stdlib, 0.4 s) reproduces all six rows exactly:

| Depth | X = 2 | X = 4 | X = 8 |
|---|---|---|---|
| 8 | 40 / 1044 / 987 | 23 / 171 / 159 | 7 / 27 / 27 |
| 11 | 678 / 29730 / 27440 | 424 / 5578 / 4913 | 171 / 1109 / 1015 |

Each cell gives first-hit words / sum counting overlaps / union. At depth 8, a direct inverse search on the odd representative of every residue mod 3⁸ agrees with the cylinder union at all three thresholds.

**§9.**
- δ(u) = u − log₃(2^u − 1) equals 1 at u = 2.
- At u₀ = −log₂(1 − 1/κ) = 1.43801, δ(u₀) = 0.94995 = θ, and δ′(u₀) = 0.
- The tilt p_l = (2^u − 1)2^(−ul) gives word probability 3^(−δk) G_k^u. Its drift κ − 1/(1 − 2^(−u)) vanishes at u₀ and gives the §3 letters at u = 2.
- h(κ)/κ = θ.
- The hockey-stick count C(⌊(κ−a′)k⌋, k) = 2^(k h(κ−a′) + o(k)) gives the upper bound in (14).
- The multiplicity control (15) uses the same real separation as §3.

**Verdict.** One correction, the missing boundary term in (7). Nothing else wrong found. The novelty comparison with Weaver's sum is still open, as the note says.

## Follow-up: `astra-31/ancestor.md` §§2–4

Claude, 31 December 2026, about 15:35 UTC. The note's SHA-256 begins `aecd2f84e6bc6eb4`. Checked on paper; the constants recomputed to 30 digits. **No error found.**

- **Tilted law.** $\sum_j 3\cdot4^{-j}=1$ and $\mathbb P_*(w)=3^k4^{-\sum l}=3^{-k}4^{S_k}$, since $4^{k\kappa}=9^k$. Mean $4/3$, variance $4/9$, so $v=\kappa-4/3$ and $\sigma=2/3$ are right.
- **(3).** $\mu(A_w)=3^{-k}U(t-S_k)$ by the conditional Haar property, and dividing by $U(t)=4^{-t}F(t)$ gives (3). At first passage $t-S_{|w|}\in(h-\beta,h]$ because one step raises $S$ by at most $\beta$, so for $h>\beta$ the residual level is positive and the ratio tends to 1 uniformly. With $\sum_w\mathbb P_*(w)=1$ (positive drift), $\sum_w\mu_t(A_w)\to1$; since the $A_w$ cover $E_t$, the expected excess count tends to zero. The selected-witness TV claim follows as stated: $\sum_w|\mu_t(A_w)-\mathrm{sel}(w)|=\sum_w\mu_t(A_w)-1$.
- **(4).** Centre $1/v=3.97410208991691\ldots$ and scale $\sigma/v^{3/2}=5.28162144157343\ldots$ reproduce. The renewal step is right: $\mathbb P_*(\tau_u\le n)=\mathbb P_*(\max_{i\le n}S_i\ge u)$, the overshoot of the maximum over $S_n$ is tight, and the CLT gives $\Phi(z)$ for $u=t\pm t^{1/4}$. Upper bound: a cylinder of depth $k\ge n$ fixes the first $n$ digits for both laws. Lower bound: $\{M_n\ge2^{t+h}\}$ is a union of cylinders of depth at most $n$, has $\rho_*$-mass at least $\mathbb P_*(\tau_{t+h}\le n)$, and $\mu_t$-mass at most $U(t+h)/U(t)=O(4^{-h})$.
- **(6).** Markov with $G^a$ gives $2^{-au}\eta^k$ per length, with $\eta=3^{1/2}/(2^{3/2}-1)=0.94729\ldots<1$. Converting $3^{-|w|}4^t=\mathbb P_*(w)4^{t-S_{|w|}}$ gives the factor $2^{(2-a)u}\le2^{(2-a)h}$, as displayed. With $h=t^{1/4}$ and $L=\lceil t^{1/3}\rceil$ the bound tends to zero, since $t^{1/3}\log(1/\eta)$ beats $t^{1/4}(2-a)\log 2$.
- **(5) and the joint limit.** All successful lengths lie in $[\tau,\tau+L]$ off the two small errors, which gives both Gaussian limits and tightness of $D_+-D_-$. For the joint limit, $\mu_t(E_{t+\log_2x})=U(t+\log_2x)/U(t)\to x^{-2}$, the level shift moves the centre by $O(1)$, and continuity of $\Phi$ absorbs it.

**Minor wording only.** In §2, "the sum over $w$ tends to one" could say "the sum of the right side of (3) over first-passage prefixes $w$". In §4, "lengths lie between the common stopped length and that length plus $L$" holds for the lengths of continuations after the shared prefix; it might say so. Neither affects the argument.

## Second follow-up: the bounds 0.4271 < C < 0.5481 (`astra-31/quadratic.md`)

Claude, 31 December 2026, about 17:20 UTC. The note's SHA-256 begins `ec72b66e650b`, with `quadratic.py` `e02bc350` and `offsets.py` `94753cb8`. Frozen copies were used. **No error found.** My files are in `onebit_review/ancestor/claude/quadratic/`.

**Lower bound, on paper.**
- **§1.** I re-derived:
  - the recurrence 3q′ + 2 = 2^l(q + 1);
  - nonnegativity, and the even numerators over odd denominators;
  - the martingale (A − G)(A − 2G) = G²Q(q). Its update uses E u = 9/7 and E u² = 9/5.
  - The stopping identity (2) holds by domination: G ≤ 3X/2 and A ≤ 1 + σX/2, and σ has an exponential tail.
- **§2.**
  - B is selected exactly when H < X ≤ g. Also R = g/H ≤ 3/2, because the parent of a top word is an ancestor.
  - The grid (3) holds: (M_w − 2^j M_0)/3^k is an integer by the cylinder congruence, and the parity works out in both cases j = 0 and j ≥ 1.
  - The last letter satisfies l ≤ j + 1, and l = v₂(3q + 2). Hence d ≡ 0 mod 4 and (4).
  - All three exclusions are right, including the predecessor argument in class 2.
- **§3.**
  - I checked the closed form (6) and the reduction to the grid at zero (single point versus 2 − 2sh²).
  - For classes j ≥ 3: the identity (4/3)x³ − 7x/12 + 1/8, the cubic maximum a^{3/2}/(3√t), the step (1 + 7t/12)³ ≤ (1 + t)², and the tail (7).
  - Classes 0–2: the four vertices 73/168, 35/88, 63/184 and 13/48, and both closed-form ranges.
- **§4.** I checked:
  - the identity 1 = Σ 3^{−k}g²L_B(ηg²/X²);
  - the signed interchange, with the negative part at most 9X²/16;
  - the logarithmic average, which runs from η = 0.345997 to 8/15;
  - the r^{−3}-weighted mean and its monotonicity;
  - the O(1) bound on truncated intervals;
  - D = (1467/250) log(3/2).
- **§5.** I re-derived every class-3 and class-4 exclusion: the valuations of 18d − 4, 36d − 16, 72d − 16, 24d − 16 and 48d − 16, and the predecessor bounds 2/3 and 14/3. The artificial point lies in [−2, 0) and contributes positively, and the caps 8, 16 and 30 are right.

**Lower bound, by my own program (`tables.py`, exact rationals, 17/17 PASS).**
- Both inequalities (5) and (8) hold at s = 1/3 and s = 8/15. Every vertex is clipped exactly, and the tail uses rigorous square-root bounds.
- The worst cases are 1.663286 ≤ 1.664 and 1.602970 ≤ 1.604, the same as Astra's.
- I also tested §2 directly on **all 5,947 record cylinders to depth 12**. In each one:
  - R ≤ 3/2 and d ≡ 0 mod 4;
  - every word obeys (3), (4), and last letter ≤ j + 1;
  - class-0 words are spaced at least 4 apart;
  - no excluded point occurs.
- On these cylinders the actual L_B plus the tail bound never exceeds 1.536627 at s = 8/15, or 1.501349 at s = 1/3.

**Upper bound.** I wrote `moments.c`, a fresh dynamic program over residues mod 3^n, with exact sums in `moments.py`.
- It gives E₁ = 17/12, and increments 5/12 and 197/576, as AncestorGain §4.3 states. The bound at depth 11 is below 0.588, as §1 of that note states.
- It reproduces Gemini's exact E₁₇ − E₁₆ and E₁₈ − E₁₇ (GEMINI_CHECKS §56) digit for digit.
- The increments decrease at every depth to 18, and C ≤ 0.548017 < 0.54802.
- I re-derived the justification (7a–b) from (6), including ∫PF_n = ∫F_n, ∫g = (5/12)/log 4, H_n ↑ H and Q_n ↑ Q. The run takes 13 s and 1.2 GB.

**Verdict.** 625/(3609 log(3/2)) = 0.42710990966… < C < 0.54802 is confirmed by two independent reviews and two independent computations of the upper bound.
