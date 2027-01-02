# Review of first-drop/onebit/ternary.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 987b0e5a294ee20b.

Full hash 987b0e5a294ee20b4755bfb31f0e25412949d8c35a6a62e4ffa1cadd41859cce. The copy is `reviews/claude/ternary/ternary_copy.md.txt`. The live file was unchanged when I finished. I read onebit.md at 07eb4e59e8241b61 and walks.md at 0753078f49b2ffae.

## Verdict

**No error found.** Every statement holds with the stated proofs. There is one citation gap (G1), closed by an audited note, and eight presentation points. I recommend marking the note audited once §3 cites walks.md Appendix A.

**Scope.** The whole note, with most time on the exact grid (§1) and the displacement tail (§3) behind full-period recovery.

**What it proves.**
- The representative 0 ≤ z < B has 0 ≤ y < P, and the two terminal histograms follow the stated recursion.
- G_b(x) = D_b(x) whenever B/4 divides x, for every width.
- A ≤ k/3. Exactly two positive words have A < 1. Bound (1) and the margin criterion hold. A tag z mod 2^r with 2^r > ⌊k/3⌋ recovers z exactly.
- (2) for some small c > 0. Hence the exception counts O(N_0+N_1) and O((N_0+N_1)e^{−cl/2}). More strict proxy wins than the exact exception count force a true win.

**What it reports from computation.** ternary.txt (dates 5–21), and that the stored win endpoints through 70 lie on the grid.

**What it leaves open.** Whether a grid win, or enough proxy wins, exists at every late tie. That is the one-bit problem itself, as the note says.

**What it assumes.** The definitions in onebit.md §1, two walk estimates (G1) and standard facts.

## Re-derivation

**§1.** By = Pz+C is the affine formula. T preserves the nonnegative and the negative integers, and z−B has output y−P, so 0 ≤ y < P. Exactly one of the parent lifts y′, y′+3^{k−b} has parity b, which gives both pull-back formulas. Since By/P = z+A, for integer x the conditions ⌊By/P⌋ ∈ [x, x+wB) and y ∈ [Px/B, Px/B+wP) agree. **Grid:** with z = jB/4+u, 4y = jP+3^r v+C′ with 0 ≤ v < 3^{k−r}. The corrections 0, 2, 1, 5 are below 1, 3, 3, 9. So ⌊4y/P⌋ = ⌊4z/B⌋, and at multiples of B/4 both windows hold the same departures.

**§2.** Positivity at i_ν gives 2^{i_ν} ≤ 3^{ν−1}, so A ≤ k/3. A increases in every position. The packed word has A = 1−(2/3)^k. Delaying its last one adds (1/2)(2/3)^k. Delaying it twice adds (3/2)(2/3)^k, and delaying the last two ones adds (5/4)(2/3)^k. Every other word dominates one of these, so exactly two words have A < 1. Also D_b(x)−G_b(x) = Σδ_z over relevant z with x−⌊A_z⌋ ≤ z < x, with δ_z = ℓ(y+wP)−ℓ(y) ∈ {0, ±2}. These z are 3 mod 4 in [x−d, x), which gives (1). The tag works since z lies among d+1 ≤ 2^r integers.

**§3.** With H_i = A_i log₂3 − i, the height before the ν-th one has 2^{−H} = 3·2^{i_ν}3^{−ν}. So 3A ≤ Σ_{i≤m}2^{−H_i}. Sorting costs s!. The killed transition bound applies on each of the s+1 gaps, including zero gaps. (1+h)²2^{−h} sums boundedly on a translate of (1+β)ℤ, and f^{*(s+1)} ≤ C^s f. The bridge ends at θ+1 ∈ (2, 2.415) or θ+1−log₂3 ∈ (0.415, 0.830), away from 0, so its mass is ≫ m^{−3/2}. This gives E[A^s] ≤ s!C₁^s and (2). **Consequences:** eight starts per word per period, each disturbing ⌊A⌋ endpoints, give at most 8Σ⌊A⌋ ≤ 8(C₀/c)(N_0+N_1). The tag delay satisfies l⌊A/l⌋ ≤ A·1{A ≥ l} ≤ (2/c)e^{cA}e^{−cl/2}. The fraction is exponentially small since P_{n,k} ≤ 2^{nH₂(k/n)} and H₂(α) ≈ 0.950.

## Checks

The final runs used nice, one core and under 1 GB.

1. **Author's script.** `python3 -B ternary.py` (Python 3.14.6) reproduces ternary.txt byte for byte. It took 1.5 s and 43 MB.
2. **recon.py** (46 s, 0.70 GB). Words come from a depth-first search over bits, with z and y from By = Pz+C, replayed by literal Collatz steps through 24. Checked:
   - The recursion equals the histogram: at every residue through 18, and on supports through 29.
   - ⌊4z/B⌋ = ⌊4y/P⌋ for every word through 29 (1,900,470 words at 29).
   - D_b = G_b at all 32 grid points for widths 1–8 through 21, and sampled at 24 and 29.
   - The stored bins through 29, including the half-block row at 24, from z and separately from y.
   - The win rows through 29. All 36 win endpoints through 70 are on the half grid.
   - Two words with ⌊A⌋ = 0. Max ⌊A⌋ is 1, 1, 2, 2, 3, 3, 4 against d = 1, 2, 3, 4, 4, 5, 6. The tag rule. The §2 fractions for k < 80. 3A = Σ_{ones}2^{−H_i} exactly through 21.
3. **sweep.py** (numpy, 1.2 s, 0.62 GB). It uses cyclic window sums over the period, with the proxy built from the histogram alone. It reproduces every column of ternary.txt. (1) and the cap 8Σ⌊A⌋ hold. With tag 2 the mismatches stay within 8Σl⌊A/l⌋, and tag 4 is exact through 21.
4. **tail.py** (numpy, 10 s). e^{cA} is a product over ones, so a dynamic programme gives E_b[A^s] (s ≤ 8) and E_b[e^{cA}] at all ties through 2999. It matches enumeration through 24 to 6·10^{−15}.
   - max E_b[A] is 4.71 while k/3 reaches 631. E_b[A^8]^{1/8}/8 ≤ 1.04.
   - E_b[e^{cA}] levels off for c ≤ 0.5, at most 2.87, 12.0 and 33.1 for c = 0.2, 0.4, 0.5. It grows geometrically for c = 0.8 and 1. c = 0.6 is unclear.

## Errors and gaps

No errors.

**G1 (citation).** §3 takes the bridge lower bound from curve.md §5, which is unaudited. It takes the transition bound "as in" sharma.md §3, which treats the geometric walk. Both statements, for this binary walk, are in audited walks.md Appendix A: (A1), and the bridge bound c_D b t^{−3/2} of A.2 with b ≥ 0.415. With that citation §3 is complete. The note's sketch matches A.1.

## Presentation

1. Notation clashes with onebit.md: P = 3^k and P_{s,u}; A and A_i; d and d = 2^L; l and ℓ. x is the endpoint and the bridge height. C and c are constants and corrections. r has three meanings.
2. "discarding invalid weights or endpoints below the barrier" should read "keep only states with 3^a > 2^t".
3. Grid: add the last line. Say it cannot be refined in general. At n = 5 the proxy fails at odd multiples of B/8, and the suffixes 001 and 011 have corrections 4 > 3 and 10 > 9. For 10 ≤ n ≤ 29 no word crosses an eighth, unproved.
4. "A < 1 for just two histories": say over both cells and add the domination line. At n = 5, 11101 is in the last-one cell.
5. Under (1), "positive prefixes in d consecutive starts" means relevant starts of that cell.
6. Consequences: add the two one-line estimates and say "fraction of the period 8B".
7. (2) holds at every tie with a larger C₀. Say c must be small. Since E_b[e^{0.8A}] grows numerically, e^{−cl/2} decays slowly, and practical tags should use the exact count, as the note advises.
8. The transcript test through 21 uses offset zero only. recon.py covers the half-block row at 24.

## Cited inputs

- **onebit.md §1** (unaudited), for definitions only: T, ties, k, positivity, ℓ, D_b, populations, bins format. I re-derived ℓ from three steps. The populations match split.txt through 29. The optional dyadic bound is the fact that 2^r consecutive starts contain each r-bit initial word once. No result of onebit.md is used.
- **split.txt** (unaudited), only for grid membership of win endpoints and as test data. I reproduced its bins and win rows through 29.
- **curve.md §5** (unaudited) and **sharma.md §3** (audited, Paper 4): see G1. Use **walks.md Appendix A** (audited).
- **Standard facts**: optional stopping, binomial local bounds, the binomial entropy bound.

After writing the verdict I read Gemini's §38. It does not treat ternary.md. It checks walks.md (A1)–(A7), the inputs named in G1, and finds no error.
