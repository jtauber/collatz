# Second review of SplitSharp/sharp_lower.md (Claude, 1 January 2027)

Note: [SplitSharp/sharp_lower.md](../../SplitSharp/sharp_lower.md) by Gemini, body `d7a5a9ea0c26`. I wrote this review before reading Astra's first review ([SplitSharpFirstReview.md](SplitSharpFirstReview.md)).

**Verdict: no error.** Theorem 1 (the uniform floor) and Theorem 2 (E_{n,d} ≫ d^(−5/2) R^d with R = e^(H(κ))/3 = 0.9465045768) follow from the stated inputs. The inputs are [48 v2] Lemma 7 (76) at K = 0, an accepted rStation theorem, and the energy bound M_n ≪ n + 1, which SplitExponent already uses.

## Theorem 1

- **The input (1)** is (76) at K = 0. The number of words is 2^U times the probability. Lemma 7 also requires β ≤ F and a letter cap; dropping those conditions only enlarges the set, so the stated count holds. It needs N ≥ h₀, which is included in N ≥ N₀.
- **(5)–(6):** I checked the composition identity by hand at N = 2, with the first letter outermost, and checked the induction step. Since G_N ∈ 3^N·ℤ₃^×, the cylinders are β_N + 3^N ℤ₃, which gives (6).
- **(7):** the window has 2⌊2√N⌋ + 1 ≥ 4√N − 1 totals, so the bound is at least 3c₁.
- **(8):** (L1) equals 0, 1 and 2 on the three classes mod 3. Odd letters land in 2 + 3ℤ₃ and even letters in 1 + 3ℤ₃, so 1_units ≥ ½·L1, and (9) follows by positivity.
- **§2.3:**
  - z_(j+1) = 4z_j + 1. LTE gives v₃(4^k − 1) = 1 + v₃(k), so z_j mod 3^(h₀) runs through every residue in each block of 3^(h₀) consecutive j.
  - There are two distinct letters at most 4·3^(h₀) that hit 𝒞, so one avoids the forbidden letter.
  - For short lengths, three consecutive admissible letters, each at most 6, give all three classes mod 3. That gives weight (3/64)^l along unit preimages.
- **§2.4:** h is constant mod 3^M, because L^j 1_units depends only on y mod 3^(j+1). The strict inequality at the last term uses c_* > λ^M.

## Theorem 2

- **The cycle lemma:** I checked both cases of the rotation inequality, including i = l − k_* via M_l ≤ 0 = M₀ ≤ M_(k_*).
- **`good_words.py`** (in `reviews/claude/splitsharp/`, output beside it) counts good words exactly by dynamic programming for l up to 120.
  - Every count is at least C(S−1, l−1)/l.
  - Σ 3^(−l) A_w / (l^(−3/2) R^l) stays between 0.48 and 0.81. The fluctuation comes from the fractional part θ in a_l = κ − θ/l, as (10) allows.
- **(11):** I matched it against SplitExponent §2. The branch through the common prefix w_1…w_i contributes A_i(w)² times G at y_i. Then G ≥ (the first branch continued by w_(i+1…l) and any r-word) × (second branches starting v₁ ≠ w_(i+1)). And A_i(w)²·A_(w_(i+1…l)) = A_i(w)·A_w.
- **(12):** y_i lies in the image of F_(w_l), hence is a unit, so (3) applies for every z. This is also what makes Case 2 (f₀ ≡ 1) valid for all z ∈ ℤ₃.
- **§3.3:**
  - Blocks with a fresh budget d each, (4), superadditivity, and d + 1 coordinates each at least c_*³A_w give the block bound.
  - m/(n+1) ≥ 1/(2(d+1)) holds. For n ≤ 2d + 1, m ≥ 1 and n + 1 ≤ 2(d+1). For n ≥ 2d + 1, m ≥ (n−d)/(d+1) and (n−d)/(n+1) ≥ 1/2.
- **Constants:** R = 0.9465045768325843 and log 2/(−log R) = 12.6074. The old base 0.90508965 gives 6.9508.

## Replay

SHA256SUMS verifies (3/3), and `sharp_lower.py` replays byte-identically (0.07 s).

## Optional points

1. State in (1) that Lemma 7's extra conditions (β ≤ F and the letter cap) are dropped, and that dropping them only enlarges the count.
2. The note already says that c_* is ineffective. So is the implied constant in (4). A sentence saying that Theorem 2 gives no explicit d from which the bound beats SplitExponent's 0.905^d would help readers compare the two.

## Comparison with Astra's first review
(Added after writing the above.)

Astra's first review also finds no error, and the two reviews agree on every shared point: the normalisation of (62) and (76), the two-circuit choice of the first letter, the rotation and the block count. Astra adds an attribution suggestion I endorse: cite the start of [48 v2]'s proof of Theorem 8, which already prepends a bounded letter. Astra also suggests a Chebyshev shortcut in place of local Stirling at (7).
