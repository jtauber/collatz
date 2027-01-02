# Review of astra-31/exits.md

Claude (review subagent), 31 December 2026. Copies reviewed: exits.md SHA-256 03f7c6e71c127fad, exits.py SHA-256 0745c38666353197.

During the review the live `astra-31/exits.md` changed to SHA-256 08958842ae8aa324. Only the status header differs (state, reviews, next). The body is identical, so this review applies to it.

## Verdict

**No error found.** I re-derived (5), (6) and (10) in full, then (1)–(4), (7)–(9), §5.1 and the end of §6. Every step holds, and every number reproduces exactly from independent code. Scope: the note proves P_Y → B + Λ, and J_Y(R) → Λ for every cap R → ∞ with R = o(Y), where Λ = Σ_C 1/L₀(C) counts each divergent component once. The interval 0.14550680 < B < 0.15297528 is rigorous. (10) is an exact reformulation of the ordinary first moment, not a bound on it. Nothing here shows Λ = 0, and the note does not claim it. Inputs: AncestorGain §§2 and 5; transfer (1), (2), (5), (6); Paper 2, Theorem 2. The note does not depend on threshold.md beyond one comparative remark in §1. The optional bound B < 0.150228 rests on Weaver 178, Theorem 1, and on AncestorGain §10's identification of the maxima; I checked neither. No gap affects the claims; the Suggestions are presentation points.

## Re-derivation

### (5), the split

Take a winning first-exit path x = x₀ → … → x_k = y. If a proper prefix had g_j(x) < 1, the start x_j ≤ Y would have the same first exit with gain g_k/g_j > g_k. Equality is impossible for j ≥ 1, and x_(k−1) alone gives 3/2. So every odd-step prefix gain exceeds 1. In a block of valuation v the shortcut gains run g_j·3/2, …, g_j·3/2^v = g_(j+1), all at least min(3g_j/2, g_(j+1)) > 1, so every shortcut prefix up to s survives. If k > n = ⌊log₃ Y⌋ then 3^k > Y, and y ≥ 3^k x/2^s with y < 2Y gives x < 2^(s+1). So ⌊log₂ x⌋ ≤ s and x ∈ K. Hence e = max(a, d); the other inequality is trivial.

### (6), removing the cap

Upper: (max(a, d) − R/y)₊ ≤ (a − R/y)₊ + d. If y·a_Y(y) ≥ X > 1, then y mod 3^n lies in {M_n ≥ X}, of Haar measure at most X^(−2). One class holds at most (Y+1)/(4·3^n) + 1 ≤ 2Y/3^n odd exits, since 3^n ≤ Y. Integrating with 1/y < 1/Y gives 2/R. Lower: (e − R/y)₊ ≥ d − min(d, R/y). Each positive d_Y(y) belongs to a different eligible root x ≤ Y, with weight at most 1/x, and R/y < R/Y. Splitting at Z = Y/R and using (3) gives −O(f(Z)/Z). This side uses only e ≥ d. The overlap satisfies min(a, d) ≤ (a − R/y)₊ + min(d, R/y), so it tends to zero. With (4) this gives the second limit of (2).

### (10), the uncapped mean

M = max(M_n, V) on [1, Y] holds: prefix deletion is now unconstrained, the block argument gives survival, and k > n gives x ≤ y·2^s/3^k < 2^s. V is attained because x < y and a cycle lowers gain. Take R = Y^(δ/2)(1 + log Y)^(3/4).

* Error in (1): R²f(Y)/Y is bounded, and with h = nJ(n) = O(log Y log log Y), (h+1)R^(1+δ)Y^(−δ) = Y^(−δ(1−δ)/2 + o(1)) → 0.
* The sandwich −min(V, R) ≤ (M − R)₊ − V ≤ (M_n − R)₊ holds on both sides.
* Upper error: a class mod 3^n holds at most N/3^n + 1 odd y ≤ Y, so at most (N + 3^n)X^(−2) ≤ 3N·X^(−2) have M_n ≥ X (3^n ≤ Y ≤ 2N). Integrating from R gives 3/R.
* Lower error: V(y) ≥ X needs an eligible root x ≤ Y/X, and (3) gives O(f(Y/X)) of them. Transfer (2) then bounds the number of such y by G_h(Y) + O(h·f(Y/X)). Integrating over [0, R], with the count at X = 1 on [0, 1], gives O(R·f(Y)/Y + h(R/Y)^δ) = O(1/R).

The closing paragraph is right: 4Λ follows from transfer (5) and (10) (components have disjoint last vertices), and in the upper bound each root contributes at most 2r/x, summable over K.

### §1, equation (1)

Integrating transfer (1) against dX/N over [1, R] gives R·G_h(Y)/Y and (h+1)N^(−1)∫(Y/X)^θ dX ≪ (h+1)(R/Y)^δ; the Haar tail beyond R costs 1/R. Paper 2, Theorem 2, gives G_h(Y) ≪ f(Y). The cap range and the error O((log Y)^(−1/2)) follow. The Theorem 3 variant follows from the form of Paper 2's (1.3), which I did not re-derive. The threshold.md remark is comparative only.

### §§2–3, first exits and (3)–(4)

A last valuation of 2 or more would give y ≤ (3z+1)/4 ≤ z ≤ Y. Even integers above 1 are never eligible, and K ∩ [2^m, 2^(m+1)) has exactly 2^m·p_m elements, so (3) follows from the ballot count. For (4): g_j/S^j x decreases strictly from 1/x, by the factor (1 + 1/(3S^j x))^(−1), to 1/L(x) on divergent orbits; bounded orbits stop exiting. For a finite root set, divergent roots of one component share an exit once Y exceeds the heights before they meet, and different components never share one. Dropping roots above Z costs at most Σ_(x∈K, x>Z) 1/x uniformly in Y, because a maximum over a union is at most the maximum over one part plus the sum over the rest. Each minimiser is eligible (g_j = L(S^j x₀)/L₀ > 1, plus the block argument). So the limit is Λ. A component counts once even if L₀ is attained twice. Λ < ∞ because minimisers are distinct elements of K.

### §4, the short-word limit and (7)

The ancestor at inverse depth i is (y − b_i)/g_i, so the barrier is y ≤ Y·g_i + b_i. At fixed depth, a word with some g_i < 1 fails it for all large Y, because 1 − g_i ≥ 1/(2·3^i) and b_i < (3/2)^i. So finitely many words matter and the cutoffs tend to c_w. Odd y in one class mod 3^m are spaced 2·3^m apart, which gives the factor 1/(2·3^m). From depth m to n: a word helps only if g_k > 3/2, it has at most 2Y/3^k representatives contributing g_k/Y each, and Σ_(|w|=k) 3^(−k)g_k^(3/2) = η^k with η ≈ 0.9473. For (7): a longer word with c ≥ u extends a length-m prefix w with c_w ≥ u, and its gain is at most g_m(w)·M(z′). The map z′ ↦ b_w + g_m·z′ takes Z₃ onto I_w and scales Haar measure by 3^(−m), so z′ is conditionally Haar. Summing g_m(M(z′) − 1) and using H − 1 ≤ 1 gives (7).

### §5, (8) and (9)

(8): each start contributes x^(−2) before admission, at most that at admission, and then a nonincreasing amount, with limit L(x)^(−2) or 0; x^(−2) dominates. The per-exit squared version needs only the tail Σ_(x>Z) x^(−2), not eligibility. (9): raising Y to Y+1 moves only the exit z = Y+1 (z odd). Old arrivals and the new root z travel together to v with factor q ≤ 1. So D_Y + b − D_(Y+1) = a + b + d − max(qc, d), which is the stated sum; with no exit it is a + b. The total loss converges to Σ_K 1/x − Λ.

### §5.1

k ≤ 63j/100 gives 3^k < 2^j, and E[1.7^k] = 1.35^j. The bounds decrease in m because D_(2^(m+1)−1) ≤ D_(2^m−1) + p_m and p_j ≤ (29/30)^j. Λ < 0.122351 uses the Lean theorem `reach_38` (`terras/Cycles/Reach38.lean`, outside the default build). Λ < 0.021859 assumes verification to 2^71, as stated.

## Independent check

Code and outputs: `collaboration/reviews/claude/exits/`. Python 3.14, single core, `nice -n 10`. Nothing from exits.py is reused, except that compare_author.py imports the reviewed copy `exits_copy.py` to read its enclosures. My route to B_m differs from exits.py. Every breakpoint is 3^i/2^s, so B_m = α log 3 + β log 2 with α, β rational. I compute α, β exactly in two ways, from cylinder atoms and by brute force over residues mod 3^m with the integer inverse map, then enclose log 2 and log 3 to 10^(−78). For example, B_12 = (1369559393 log 3 − 1448599519 log 2)/3439853568.

| Check | Note or exits.py | Independent | Time |
|---|---|---|---|
| exits.py, run on the copy | — | all assertions pass; output matches §7 | 1.5 s |
| P_Y, Σa_Y, D_Y, Y = 3^6…3^9 | 0.1463041625, 0.1439918832, 0.0600537781 at 19683 | identical to 10 digits at all four | 0.2 s |
| Same at Y = 59049 | — | 0.1477989446, 0.1443636554, 0.0559478304 | |
| (5) at every exit; (9) update and loss identity | (5): Y ≤ 256 and 3^6…3^9; (9): Y ≤ 256 | exact, every Y ≤ 5000 | 18.7 s |
| (6) sandwich | Y ≤ 256 and 3^6…3^9 | holds, Y = 3^6…3^10, R = 2…128 | |
| (10) identity and sandwich; #V > 0, mean M, mean V | 7 values of Y | exact at every odd y ≤ Y; all 21 numbers identical | 1.1 s |
| Eligible counts vs survival recursion | j ≤ 12 | j ≤ 16 | 0.5 s |
| §5.1 bounds, m = 38, 71 | < 0.122351, < 0.021859 | 0.1223507918, 0.0218583740 | |
| Words at depths 1–12 | 1, 2, 3, 7, 12, 30, 85, 173, 476, 961, 2652, 8045 | same | |
| B_m, m ≤ 12 | enclosures | exact values inside at every depth; tails agree to 2·10^(−19); my two methods agree exactly for m ≤ 10 | 1.0 s |
| Depth 12 interval | 0.14550680 < B < 0.15297528 | B_12 = 0.1455068063, B_12 + T_12 = 0.1529752700 | 0.8 s |
| Integer sums at fixed depth vs B_m, m = 1, 2, 4, 6 | — | differences ≤ 1.0·10^(−7) at Y = 10^7, falling like 1/Y | 2.6 s |
| Depth 17 interval | — | 0.1466935 < B < 0.1507014 (663,535 words) | 113 s, 0.8 GB |

## For the prior-art check

Statements of exits.md to compare with Weaver's rStation 178 and 176:

1. §1, (1) and its cap range, against 178 (2) (same H, capped time to meet a smaller orbit). Does 178 also cap M(y), and for which R?
2. §4, last paragraph, against 178 Theorem 1 (H ≤ 1.632124257924). Is it a rigorous bound on ∫M dμ for exactly this M: empty word included, Haar on Z₃, odd-map against shortcut words?
3. H ≤ 2 via U(X) ≤ X^(−2), already credited to 177 §7 and 178 (3).
4. (8), the sum over starts with limit Σ L(x)^(−2). The note credits the fixed-clock version to 176 §5.1, Theorem 3 (s = 2; f_∞(x)/x = 1/L(x)). Does 176 also stop at a first exit or prove monotonicity in Y?
5. §5, Σ_y e_Y(y)² → Σ_C λ_C². Does 176 take maxima per exit or per component, or use a component minimiser of L or f_∞?
6. (2) itself: P_Y → B + Λ, J_Y(R) → Λ, and the equivalence with no divergent orbits. Does 176 have a first-power (s = 1) or first-moment analogue? This is the main novelty question.
7. (9): does 176 have a per-step dissipation or merger-loss identity?
8. (10) and "What repetition can cost": does 178 split the first moment into a Haar term plus a long-path or eligible-root term, or give the lower bound 4Λ?
9. §5.1 and §4: does either paper bound a divergence excess numerically from a verification limit, or compute a boundary-restricted constant like B?

## For the second reviewer

* My code and exits.py are both Python with exact fractions; B_m in another language would add independence.
* For comparison: B_13…B_17 = 0.1458590269, 0.1461384296, 0.1463625547, 0.1465446103, 0.1466935686; B_m + T_m = 0.1525530562, 0.1519715772, 0.1515136174, 0.1511384728, 0.1507013355.
* Worth a second look: the conditional Haar claim in (7); finiteness of the fixed-depth word set at finite Y (Suggestion 3); the representative count in the upper error of (10), where 3^n can exceed N (the constant becomes 3, not 2).

## Suggestions

1. In (6), say the lower bound needs only e ≥ d; (5) is used for the upper bound.
2. In (5), write out the block argument for shortcut survival. At present it appears only for the minimiser in §3.
3. In §4, add that at fixed depth a word with some g_i < 1 fails y ≤ Y·g_i + b_i for all large Y, since 1 − g_i ≥ 1/(2·3^i) and b_i < (3/2)^i.
4. Remove clashing symbols: forward g_j(x) in §2 against inverse g_i in §4; n = ⌈log₂ Y⌉ in §1 against ⌊log₃ Y⌋ in §§3 and 6 (both occur in the proof of (10)); the scalars a, b, c, d in (9) against a_Y, d_Y and b_i; natural against binary logarithms in f and R.
5. In §2, say why Λ is finite: minimisers are distinct elements of K.
6. Say that (4) and (6) have no useful rate at accessible Y (δ ≈ 0.05): at Y = 59049, R = 128, the lower error bound in (6) is −0.37 against D_Y = 0.056.
7. Mark B < 0.150228 as conditional on 178 and on AncestorGain §10, whose comparison its status still lists as awaiting review. Depth 17 gives an unconditional B < 0.1507014 if that helps.
