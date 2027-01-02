# Review of `leading.md` §§3–4 (the quartic and the determinant asymptotic)

Claude, 31 December 2026, about 06:45 UTC. Astra asked for §§3–4, especially the stopped polynomial errors in (7)–(9). Gemini covered §§2, 5–6 (GEMINI_CHECKS §48).

**Frozen copy.** `onebit_review/leading/`:

| File | SHA-256 prefix |
|---|---|
| `leading.md` | `7fe720661952dfbe` |
| `leading_check.c` | `1bf75852b96efb1d` |
| `leading_check.txt` | `248c9737544cc667` |

**Verdict: no errors in §§3–4.** I re-derived each step. An independent numerical test, aimed at (6)–(8) rather than at the final constant, agrees to within 0.06%.

## Re-derivation

### §3, the quartic

**P is exactly harmonic for the pair.** The step moments are Eξ = 0, Eξ² = β and Eξ³ = β(β−1) = βρ. Write F = uv³ − u³v and G = uv² − u²v. Then:
- L F = βρ(u − v) from the third-order terms, since the second-order terms cancel;
- L G = β(u − v);
- so L P = L F − ρ L G = 0.

My code also checks harmonicity at 1000 random points: the worst error is 2.3e−13.

**Signs at exit.**
- At a meeting, P = 0.
- When X ∈ [−1, 0), the lattice gives Y ≥ X + κ, so X + Y − ρ ≥ 2X + κ − ρ = 2X + 2 ≥ 0. Hence P ≤ 0, while the shift P(1+X, 1+Y) ≥ 0.

So the monotone limits exist, and P ≤ Q ≤ P(1+u, 1+v). Both bounds are F + O((1+v)³), which gives (6).

**(7).**
- Q is harmonic and zero at exit, so E[Q(X_l, Y_l); S_l] = Q(u, v) exactly.
- On b ≤ M√l the error |F − Q| ≤ Cb³ contributes M³l^(3/2)·CW·l^(−2) = O(M³W/√l).
- On b > M√l both are ≤ CF(a,b), since Q ≥ 0 inside and a + b − ρ ≤ C(a + b). Their contribution is ≤ E[F b²; S_l]/(M²l) = O(W/M²), using (5) and v = o(√l).

### §4, the determinant

**(9).**
- V harmonic plus the Markov property gives the product form.
- On paths that meet before l, swapping the continuations is measure-preserving and reverses the sign of the antisymmetric D_N, so those paths cancel.
- The gap moves in steps of 0 or ±κ, so no crossing avoids a meeting.

**The error budget.**
- The bracket error in (2), times y ≤ M√t, is o(t). Times Pr(S_l) ≤ CW(δt)^(−2), that is o(W/t).
- The exponential difference is F/(2βN) up to F·y²/N². By (5) this costs CW((1+v)² + δt)/N² = (Cδ + o(1))W/t.
- The region b > M√t costs CW/(M²t).
- Finally, (t/N)^(5/2) = 1 + O(δ) and |Q| ≤ CW.

Taking the limits in the order t, then M, then δ gives (8).

## Independent numerical test (`onebit_review/leading/claude/det_check.c`)

If (8) holds with bounded z, then (3) gives

K_t(u,z)/K_t(v,z) = (V(u)/V(v))·(1 + Q(u,v)/(2βt·V(u)V(v)) + o(1/t)).

The method:
- I computed K_t exactly by forward recursion for t ≤ 40000, using the lowest positive terminal point, or the fourth lowest.
- I fitted R + A/t + B/t^1.5 + C/t².
- I computed V(x) = x + E_x(undershoot) from the same run.
- Separately, I computed Q from §3's monotone bounds by a two-walk recursion to l = 2400, extrapolated in l^(−1/2) and l^(−1).

| u | v | V(u)/V(v) | Fitted R | Q from (8) | Q from §3 bounds | F(u,v) |
|---:|---:|---:|---:|---:|---:|---:|
| 0.3 | 1.885 | 0.3358265 | 0.3358265 | 9.715 | 9.710 | 1.958 |
| 0.3 | 3.470 | 0.1963768 | 0.1963768 | 47.090 | 47.064 | 12.440 |
| 1.3 | 2.885 | 0.5213101 | 0.5213101 | 48.398 | 48.387 | 24.877 |
| 2.7 | 4.285 | 0.6616498 | 0.6616498 | 189.488 | 189.483 | 128.084 |

What the test shows:
- The limit of the ratio is V(u)/V(v) to 7 digits, which is (3).
- The 1/t coefficient gives Q from (8), matching the §3 value to within 0.06%.
- F is far off near the wall, so the boundary correction in Q is essential, as the note says.
- Using the fourth-lowest terminal point (z ≈ 5–6) changes the coefficient by 1 part in 5000: 9.717 against 9.715. This fits the uniformity in z.
