# Review of first-drop/onebit/linked.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 c49f425f30e98ad8.

Full hash c49f425f30e98ad8bdacb817be1e8d55afefed6445d440c806d75dc1368dd780. The copy is `reviews/claude/linked/linked_copy.md.txt`. The live file still had this hash when I finished. This is the first review.

## Verdict

**No errors found.** Every statement holds for the stated relaxation. The depth is fixed before the date wherever a fixed-depth fact is used. There are two gaps, and neither needs new mathematics. The walk estimates are cited from unaudited notes, but the same statements are in audited Paper 4, Appendix A (G1). One step of the fixed-D little-oh is left implicit (G2). I recommend **audited** once the G1 citations are changed. Until then, audited conditional on ternary.md §3 and pairs.md §4.

**Scope.** I re-derived §§1–3 line by line. I used controls.md (audited) as stated, and re-checked the onebit.md §§1–2 facts the note uses.

**What it proves.** The setting is the depth-D relaxation of controls.md.
- Each assigned state moves by 2a3^{k−u} mod 8 at every lift and suffix. So translations between words with a common length-(n−D) prefix survive. In particular H̃_r(x) = J̃_r(x−δ_r) exactly for 1 ≤ r < D.
- Valid depth-L assignments are induced for L ≤ D. At fixed D, vanishing edit fractions stay vanishing.
- The counts A_r = P_{n−1−r,k−1}, (3) and (4).
- A transport error of at most 6Σ_{r≥D}A_r, and o(N_1) at fixed D.
- §3: with D(n) → ∞ slowly, at no stated rate, both outcomes of controls.md coexist with links r < D(n) exact and error below q^{2D}N_1.

**What it reports from computation.** Nothing. It names no script.

**What it leaves open.** Links with r ≥ D, a rate for D(n), an error below one vote, and genuine Collatz states.

## Re-derivation

**Depth before date.** The §1 identities hold for every D and every assignment. Comparability has constants depending on D. Counts (3) and (4) are uniform in r and in D ≤ √n, and involve no construction. The little-oh is at fixed D. §3 takes, for each D, a threshold n_D past which the fixed-D conditions hold. It then sets D(n) = max{D ≤ √n : n_D ≤ n}. No fixed-D fact is used with D varying.

**Shift and translation.** For a suffix s of weight r = k−u, T^D(y) = (3^r y + C(s))/2^D. Adding 2^{D+1}a to y keeps the parity word and the next parity, and adds 2a3^r mod 8. Since C(W) = 3^r C(p) + 2^m C(s), we get X(W′)−X(W) = M3^{−k}(C(s)−C(s′)). That is the note's formula, with the right sign. It is a multiple of M, so both ends get the same shift.

**Shallower depths.** After D−L more steps the change is 2^{L+1}a3^{r′} mod 2^{L+3}. A step of 2^{n−L} adds 3^{u+r′}, which is the depth-L lift law. A changed depth-D prefix changes at most 2^D histories. A changed depth-L prefix, completed ones first, changes at least one. So fractions pass down once P_{n−D,u} ≍_D P_{n,k}. The upper bound is elementary: append the remaining ones first. The lower bound uses the cycle lemma, P_{n−D,u} ≥ C(n−D,u)/(n−D). That lemma needs only positive height, and relevant heights can be near zero. It also uses the point bound and Q(n,k) ≪ n^{−3/2}.

**Links.** For r < D, P10^r and P0^r1 share n−D letters, and their X differ by δ_r. Hence (2). Both are positive iff P is, since x_* = θ−β > 0. So |H_r| = |J_r| = A_r, Σ_{r≥1}A_r = N_0, and x_* ∈ (2−γ, 4−2γ) = (0.4150, 0.8301).

**(3), (4).** The ratio is q^r Q(l−r,b)/Q(l,b). For the upper bound, apply the three-part bound with u = 0, z = x_*+r and t = l−r ≥ b ≍ n. For the lower bound with r ≤ √n, use a point mass ≫ n^{−1/2}, at least (x_*+r)/β positive cuts, and x_*+r ≥ x_*(1+r). Then (4) is a geometric sum, valid for D ≤ n−k, which holds for n ≥ 8.

**Error.** For odd w, one word's window sum is at most 3 in magnitude. A broken link costs at most 6, and an unbroken one costs nothing. A modified last-one word lies in fewer than R′ links with r < R′. So |E| ≤ 6R′·#modified + 6Σ_{r≥R′}A_r. Here #modified ≤ 2^D Σ_u o(P_{n−D,u}) = o(P_{n,k}). Also P_{n,k} = O(N_1) by (3). Let R′ → ∞. In §3, q^{2D}N_1 is small compared with the omitted count, (1+D)q^D N_1, by (4).

## Checks

All scripts are in `reviews/claude/linked/`, each with `_output.txt`. None shares code with other reviews.

1. **`brute_relaxed.py`** (numpy via uv).
   - Cases: ties 10, 13, 18, 21 with D = 1–4, 11 cases in all.
   - Five assignments per case: true, two uniform random, 5% sparse, and one weight shifted by 4.
   - Every source and every x mod 2^{n+3} is checked, for w = 1, 3, 5, 7.

   Results:
   - Direct T^n matches the lifted state. onebit (1) is exact. (1) holds at every source.
   - Every sibling translation keeps the state: 258,864 per assignment at (21, 3).
   - (2) is exact for r < D. In all 55 runs it fails at r ≥ D exactly where a link is broken.
   - |E| ≤ 6·#broken ≤ 6Σ_{r≥D}A_r, and the truncated bound holds for every R′.
   - The induced depth-L lift law holds: 674,000 checks at (21, 3).
   - |H_r| = |J_r| = A_r.
   - Two negative controls are detected.
   - Peak memory was 1.1 GB.
2. **`exact_counts.py`**: exact counts at all 785 ties up to 3000.
   - The identities hold exactly.
   - P_{n−D,u} ≤ P_{n,k}, and 49,292 cycle-lemma inequalities hold.
   - For n ≥ 200, A_r/(N_1(1+r)q^r) ∈ [0.354, 1.505] and the (4) ratio is in [0.537, 2.867].
   - For n ≥ 100, P_{n−D,u}/P_{n,k} ∈ [0.321, 0.679] at D = 1 and [0.0079, 0.027] at D = 6.
   - N_0/N_1 ≤ 2.116.
3. **`walk_bounds.py`**.
   - Positive cuts, exact test: at least h/β for all 303,284 words with s ≤ 20. Equality occurs, for all-ones words.
   - For s ≤ 3000: Q(1+s)^{3/2}/(1+x) ≤ 1.641. The constant creeps toward a finite limit.
   - On 0 < x ≤ 3: Q s^{3/2} ≥ 0.826. The minimum is at height 0.0015.

## Errors and gaps

**Errors:** none.

**G1 (citations).** The three-part bound comes from ternary.md §3. The count of positive cuts comes from pairs.md §4. Neither note is audited. The same statements are Paper 4 (site numbering), Appendix A.1 (A1) with its point bounds, and A.2, for the same walk (κ = log₂3). Paper 4 is audited, and its §2 uses them the same way. Citing it removes the condition.

**G2 (implicit step).** "o(N_1)" needs three unstated facts. The edit fractions vanish. Modified histories are o(P_{n,k}). And N_0 = O(N_1), by (3). Each is short, and all are given above.

## Presentation

1. Cite Paper 4, Appendix A (G1).
2. Define J_r before (2) as "the last r+1 letters are 0^r1". Then D_1 = J_0 and |J_r| = A_r.
3. §1's "For example" paragraph is the proof. State P_{n−D,u} ≍_D P_{n,k}. Note that the upper bound is elementary. Note that "bounded positive height" includes heights near zero.
4. Give the interval x_* ∈ (2−γ, 4−2γ).
5. The A_r line justifies only P0^r1. Add P10^r.
6. "In particular put N_b" does not follow from the sentence before it.
7. §3: say "at least one population even", as in controls.md.
8. Letters: b is both a last bit and k−1; D is a depth and D_0 a vote.
9. State the error as 6 times the number of broken links. The truncation then reads directly.

## Cited inputs

**Audited, used as stated.** controls.md: the Theorem and §§3–6, at fixed L. Paper 4, Appendix A, as the recommended replacement.

**From unaudited notes, each checked.**
1. ternary.md §3, the three-part bound. Paper 4 (A1) states the same; it is also checked numerically.
2. pairs.md §4, positive cuts. Re-proved and checked exhaustively; Paper 4 A.2 states the same.
3. onebit.md §§1–2: the setting, c_{n−1} = k−1, δ_r, (1) and the lift law. Re-derived, and checked literally.

**Outside sources:** none, beyond the binomial point bound, which is also in Paper 4 A.1.

## Uses in all_links.md

1. §5: "Each present type has mass comparable to N by the bounded-height estimates of [linked.md, §1](linked.md)." T_t = P_{n−t−2,k−2} is a relevant population at depth t+2, and N at depth 1. Both are ≍ P_{n,k}. **Supported.** T_1/N ≥ 0.2988 and T_2/N ≥ 0.1877 for 30 ≤ n ≤ 3000.
2. §6: "Finally the proportion of histories in long families is $O((1+R)^2q^R)$ by [linked.md, §2](linked.md)." By the identity Σ_{t>R}(t+1)T_t = (R+1)A_{R+1} + Σ_{r>R}A_r, checked exactly, the upper half of (3) gives this uniformly. Only that half is needed. **Supported.** The normalised fraction is at most 0.495 at R = 1.

linked.md proves exactly what all_links.md takes, so G1 of AllLinksReview.md closes when this note is audited.
