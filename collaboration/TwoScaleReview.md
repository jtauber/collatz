# Review of astra-31/two-scale.md

Claude (review subagent), second review, 1 January 2027. Copy reviewed: SHA-256 804489a99a5edf6f (full file 804489a99a5edf6f7ccb66d33f950ad42a9f8962d4ed6f30ecc37a2a1440bac6). Body without the status header: 621f7e462b494b1e97b389c46fc45a26b82808431b54add20c54228c44d6ef9d.

The copy is `reviews/claude/two-scale/two-scale_copy.md.txt`. The live file was unchanged when I finished, header included. The conditional parts refer to `confined.md` as it stood during the review (full SHA-256 6fddc27eb3d3174d, body f77e024704b8784a) and `synchronised.md` (full a1d93f2dc74b9ff5, body 864f7742447bae33). I worked blind. I did not read LOG.md, GEMINI_CHECKS.md, the note's `reviews:` line or ConfinedReview.md.

## Verdict

**No error found.** I re-derived every step of §§1–5 and every numbered equation. My independent code confirms every finite identity and inequality exactly.

- **Proved outright:** Theorem 1, equation (1), with its corollaries. The limit is at least λ₁. A single subsequence with Δ_Y → 0 forces every positive orbit to be bounded, and boundedness gives Δ_Y → 0. Also proved outright: (2) with the common depth n = ⌊log₃ Y⌋ at both caps, (3) for the enlarged set K, the decomposition e_X = max(a_X, d_X) at both caps, (4) and (5). The only inputs are AncestorGain §5 (L(x) exists and is finite, with L(Sx) = (3/2^v)L(x)) and exits §3 (the deletion argument, and every component minimiser is eligible). Both are audited, and the statements match what was audited.
- **Conditional on confined.md §1:** (6). It uses only the Proposed theorem of confined §1, applied with M = a. The exact statement is under Re-derivation, §4.
- **Conditional on confined.md §6:** (8). It uses the fixed-H window variant of §6, read as stated under Re-derivation, §5. The order of choices matches confined §6.
- **Also conditional on synchronised §§5–6:** the closing claim of §5 that vanishing along a subsequence for one fixed T is *equivalent* to boundedness. The direction "bounded ⇒ vanishing" uses synchronised §§5–6. Those sections rest on synchronised §2 inputs 1 (Weaver 5, joint mixing) and 2 (the Leen inputs via Weaver 215 §8). The note's opening paragraph names only confined.md (Finding 1). Nothing else in the note depends on synchronised.md, except the definition of Q_Y^*, which is a finite quantity. Nothing depends on floor.md.
- **Computer-assisted:** nothing. `verify_exits.py` is a finite control only, as the note says.

Recommendation: **audit as conditional on named inputs.** §§1–3, Theorem 1 and (2)–(5) are proved. (6) is conditional on confined §1. (8) is conditional on confined §6. The equivalence sentence at the end of §5 is conditional also on synchronised §§5–6 and its inputs 1–2. Either name this in the opening paragraph or keep only the proved direction.

## Re-derivation

### §1. The test and Theorem 1

If x ≤ X and S(x) > X, the last valuation is 1, since (3X+1)/4 < X + 1. So X < y ≤ (3X+1)/2. The ratio S^j x/g_j = x∏(1 + 1/(3S^i x)) increases to L(x). So L(x) > x, the minimum over a component is attained, and L(S^j x) = g_j(x)L(x) (AncestorGain §5). The weight g/y < 1/x. Distinct components have distinct minimisers. These lie in K by exits §3, so Σλ ≤ Σ_{x∈K} 1/x < ∞.

For the bound after (1): the first coordinate of λ − Pλ is λ₁/2 and the signed sum is Σλ − ΣPλ = 0. So the negative parts also total at least λ₁/2, and ‖λ − Pλ‖₁ ≥ λ₁. Since the limit in (1) exists, one subsequence with Δ_Y → 0 gives λ₁ = 0. Then there is no unbounded component. Conversely an empty λ gives Δ_Y → 0.

### §2. Equation (2)

**Inverse words.** If S(u) = y with valuation l, then u = (y − 2^{−l})/(3·2^{−l}). Inducting gives u_i = (y − b_i)/G_i with b_i = Σ_{h≤i} G_h/3. In lowest terms u_i = (2^{s_i}y − Σ 3^{h−1}2^{s_i−s_h})/3^i has a power-of-3 denominator. If u_{i+1} is an integer, u_i = (3u_{i+1}+1)/2^{l_{i+1}} has a power-of-2 denominator, so u_i is an integer. Positivity and oddness propagate from y down the path. So integrality of u_k alone suffices. Every word then gives one class mod 3^k, hence one odd class mod 2·3^k.

**Admissibility.** Here u_i ≤ X means y ≤ XG_i + b_i, and the score X·G_k/y > u means y < XG_k/u. This gives U_X(w). A path cannot repeat a vertex and still reach y > X, since the orbit would then stay in a finite set below X.

**Reduction to G_k > 1.** Every admissible word has l₁ = 1, because y ≤ (3X+1)/2. So its class lies inside the class of the one-letter word (1). That word covers every such y with gain 3/2 once n ≥ 1. The words kept are finite in number: k ≤ n and 2^s < 3^k.

**Scaling.** G_h ≤ (3/2)^h gives b_i ≤ (3/2)^i − 1. Each term of U_{2Y}/2 is the matching term of U_Y less b_i/2. So 0 ≤ U_Y − U_{2Y}/2 ≤ (3/2)^k/2.

**Per-word counts.** Classes mod 2·3^{k′} and 2·3^k with k′ ≤ k are nested or disjoint. All intervals have lower end X. So the new portion of word w is its class in (max(X, V_X), U_X], where V_X is the largest upper end among earlier words whose class contains w's. The set of words and their order are the same at both caps *because the depth is common*. Both ends scale with error at most (3/2)^k/2. A class count is length/(2·3^k) plus a bounded error. So |new_{2Y} − 2·new_Y| is bounded per word. It is zero when u ≥ G_k, since then U_X ≤ XG_k/u ≤ X.

**Layer cake.** For decreasing nonnegative lists, the indicators at each rank differ in one direction only. So ‖p − q‖₁ = ∫|#{p > t} − #{q > t}| dt. With t = u/(2Y), #{(Pa_Y↓) > t} = 2N_Y(u) and #{a_{2Y} > t} = N_{2Y}(u). So the distance is (1/2Y)∫|N_{2Y} − 2N_Y| du ≤ (C/Y)Σ_w G_k.

**The sum.** C(s−1, k−1)2^{−s} is the chance that the k-th fair success comes at trial s. So the inner sum is 3^k·P(T_k ≤ ⌊αk⌋) = 3^k·P(Bin(⌊αk⌋, ½) ≥ k). Markov with z^{Bin}, z = 1/(α−1) = 1.7095, gives ((1+z)/2)^m z^{−k}. This is at most ((1+z)/2)^{αk} z^{−k}, because (1+z)/2 > 1 and m ≤ αk. That equals 2^{−αδk} = 3^{−δk}. So Σ_{k≤n} 3^{θk} ≪ 3^{θn} ≤ Y^θ, and (2) follows.

### §3. Equations (3)–(5) and equality in (1)

**(3).** For x in [2^m, 2^{m+1}), the first m − 1 shortcut parities are read from x mod 2^{m−1}. Each residue occurs twice in the shell, so the shell holds 2c_{m−1} members of K. Here c_j counts surviving words of length j. Chernoff gives c_j 2^{−j} ≤ 2^{−δj}. Both bounds in (3) follow.

**Decomposition at both caps.** The deletion argument of exits §3 does not depend on the cap. A proper prefix of gain below one could be cut off, and gain exactly one is impossible. So a winning path has every odd-step prefix gain above one. Within a block of valuation v, the shortcut gains fall to G_i at the block's end, so every shortcut prefix survives. If k > n then 3^k > Y and y ≤ 3Y + ½ < 4Y, and y > 3^k x/2^s gives x < 2^{s+2}. So ⌊log₂ x⌋ − 1 ≤ s and x ∈ K. Hence e_X = max(a_X, d_X) at X = Y and X = 2Y.

**d_X↓ → λ in ℓ¹.** For a fixed finite set of roots: bounded roots eventually have no exit. Roots of one divergent component eventually exit together, with weights g_τ/S^τx → 1/L(x). Different components never share an exit. Minimisers lie in K, and omitted roots cost at most Σ_{x>Z, x∈K} 1/x, uniformly in X. I checked this with the contraction ‖p↓ − q↓‖ ≤ ‖p − q‖.

**(4).** Take a root x ≤ Y that exits at y₁ at cap Y. Its exit at 2Y is the first value above 2Y on y₁'s orbit, with weight multiplied by q(y₁) ≤ 1. Roots without an exit at Y have none at 2Y. So each old maximum at 2Y is at most the sum of the old maxima feeding it. New roots add at most Σ_{K∩(Y,2Y]} 1/x ≪ Y^{−δ}.

**Equality in (1).** The sorted union of a_X and d_X dominates e_X↓ coordinatewise and has total Σa + Σd. So its distance from e_X↓ is exactly Σ min(a_X, d_X). This tends to zero: it is at most #(K ∩ [1,Z])·(3/2)^n/Y plus the tail after Z. Truncating d_X↓ after J costs its tail, which tends to Σ_{j>J} λ_j at each cap. When d↓_J > max a at both caps (eventually true, since λ_J > 0 and max a_X → 0), the first J (at 2Y) and 2J (after P at Y) positions are the d entries. Inserting J zeros shifts the short list at cost 2Σ_{i≤J}(a_{2Y}↓)_i ≤ 2J max a_{2Y}. This is the telescoping. The lists then split into a large part, which tends to ‖(λ_{≤J}, 0^J) − Pλ_{≤J}‖₁, and the short part, which is (2). That large-part value is within 2Σ_{j>J} λ_j of ‖λ − Pλ‖₁. Letting J grow proves (1). For an empty λ, ‖e↓ − a↓‖ ≤ D_X → 0.

**(5).** ‖e_X↓ − a_X↓‖ ≤ ‖e_X − a_X‖₁ ≤ D_X. The triangle inequality with (2) and (4) gives Δ_Y ≤ D_Y + D_{2Y} + O(Y^{−δ}) ≤ 2D_Y + O(Y^{−δ}).

### §4. Equation (6), conditional on confined §1

**Statement used.** confined §1, Proposed theorem, with M = a. There are absolute constants c, C, C₀ such that the following holds for every odd a with 3 ∤ a and Y/a ≥ C₀, with L_a = log₂(Y/a). There are at least c√L_a clock pairs (k, s) with k ≥ L_a/μ − C√L_a. For each pair and each v ∈ {4, 6}, at least cY/(a√L_a) odd x ∈ (Y/2, Y] have v₂(3x+1) = v, first land in [1, a] at a with that pair, and have all odd iterates strictly between in (a, 3Y/8]. The note uses only the k-part of (1) and only "below Y" from the barrier. The constants are absolute, so the bound is uniform in a. The only limit is Y → ∞. This matches confined §1 exactly as written ("for every odd a ≤ M … and Y/M sufficiently large … All constants are absolute").

**Steps.** Take a_y = S(x_y) ≤ 2Z ≤ 2Y^{1/40}. It is odd, a unit mod 3, and below Y, so it lies on x_y's path before the exit. Distinct exits give distinct a_y. A confined start stays below 3Y/8 and then follows a_y's path, so its label is (y, k₁ + k′, s₁ + s′). Distinct pairs give distinct labels. From S(u) + 1 ≤ (3/2)(u + 1), the segment from a_y needs at least log_{3/2}((Y+1)/(a_y+1)) ≥ ((39/40)L − log₂3)/log₂(3/2) odd steps. With L_a ≥ (39/40)L − 1, the total is at least γ(39/40)L − O(√L), and γ·39/40 = 4.01596 > 4. So every counted label meets Q_Y^*'s cutoff k ≥ 4L. Since |I₄|, |I₆| ≍ Y and √L_a ≍ √L, Q_Y^* ≫ Σ_y √L·(1/(a_y√L))², so q_Y ≫ Σ a_y^{−2} ≥ Σ x_y^{−2}/4. By (5), D_Y ≤ Σ_y 1/x_y + O(Z^{−δ}), and Cauchy–Schwarz with #exits ≪ Z^θ gives the display before (6). With Z = q^{−1/(1+δ)}, both terms equal q^{δ/(1+δ)}. If q ≤ Y^{−(1+δ)/40}, the cap Z = Y^{1/40} gives Y^{−δ/40}. If q > 1, (5) and D_Y ≤ Σ_K 1/x bound Δ_Y by a constant. So (6) holds.

The Q_Y^* of §4 agrees with synchronised §1's definition: classes 5 mod 32 and 21 mod 128 in (Y/2, Y], non-exiting starts in the denominator, and k ≥ 4L. (6) uses nothing else from synchronised.md.

### §5. Equation (8), conditional on confined §6

**Statement used.** I read confined §6 ("§5 can instead use the depths … the enlarged-prefix proof is unchanged") as follows. Fix H ≥ 0. There are c_H > 0 and an onset C_H. For every odd a with 3 ∤ a and Y/a ≥ C_H, take the bridge r of confined §5: S(r) = a, r ≍_H a, with the cylinder chosen for H first. Put l = log₂(Y/r). There are at least c_H√l depths n in [l/μ + H√l, l/μ + (H+1)√l], each with an integer s satisfying log₂(2/3) < s − αn − l ≤ 0. For each such depth and each v ∈ {4, 6}, at least c_H Y/(a√l) starts x ∈ (Y/2, Y] with v₂(3x+1) = v first land in [1, a] at a with clock pair (n+1, s+e). All their odd iterates strictly between lie in (a, 3Y/8]. confined §6 does not restate this as a theorem (Finding 2).

**Steps.** Here a_y ≤ 2^{R√L+1}, so Y/a_y → ∞ and l ≥ L − R√L − O_H(1). The incoming odd clock is n + 1 ≥ l/μ + H√l. For the valuation clock, s + e > αn + l ≥ (α/μ + 1)l + αH√l = 2l/μ + αH√l. The outgoing segment gives at least (L − R√L − O(1))/(α − 1) to each clock, since every valuation is at least 1. With √l ≥ √L − O_R(1), the odd clock is at least γL + (H − γR)√L − O_{H,R}(1). The valuation clock is at least ηL + (αH − ηR)√L − O_{H,R}(1). So H > max(T + γR, (T + ηR)/α) gives (7) for large Y. The order of choices (T, R, then H, then the constants and cylinder, then each bridge, then Y) is the order confined §6 requires ("Choose the cylinder for this width before choosing r"). The optimisation of §4 with Z ≤ 2^{R√L} then gives (8). Here Y^{−δ} ≤ 2^{−Rδ√L} once √L ≥ R.

The first consequence holds under confined §6 alone: an unbounded orbit gives Δ_Y → ‖λ − Pλ‖ ≥ λ₁ > 0, so the liminf of √L·Q̃_Y(T) is positive for each fixed T. The converse needs Q̃_Y(T) ≤ Q_Y^*(b) for b < γ, which holds, and then synchronised (1) in the bounded case. That is synchronised §5's (4) and §6's bounded-component argument, which use its inputs 1 and 2.

## Findings

No errors. No gaps in §§1–3.

**Unstated inputs**

1. **§5, last paragraph, and the opening paragraph (moderate).** "Equivalent to boundedness" uses synchronised §§5–6 for the bounded case. Those rest on synchronised §2 inputs 1 (Weaver 5, Theorem 1) and 2 (Leen, via Weaver 215 §8), which are unreviewed here and marked as unverified hypotheses there. The opening paragraph says only that §§4–5 assume the confined bounds. Fix: add "the equivalence in §5 also uses synchronised §§5–6 and its inputs 1–2" to the opening paragraph and the status claim. Or keep only the proved direction: an unbounded orbit forces a positive liminf for each fixed T.
2. **§5 versus confined §6 (minor).** confined §6 gives the window and says "§5 can instead use the depths". It does not restate the conclusion two-scale needs: the per-pair count ≫_H Y/(M√l) for each v, starts in (Y/2, Y], the 3Y/8 barrier, the s-condition before the bridge, and r ≍_H M. My reading under Re-derivation, §5 is the natural one. The audit record should name it. Fix: state the §6 variant as a displayed result in confined.md and cite it in two-scale §5.
3. **Status header (minor).** The claim line does not say the finite bound is conditional on confined.md. Add "(conditional on confined §§1, 6)".

**Citation problems.** None. The note cites no outside work. The internal links resolve, including the anchor `confined.md#6-moving-the-incoming-clock-window`. The opening sentence names transfer.md, but no statement of transfer.md is used (point 8).

**Presentation**

1. **§3, the enlarged K is not needed.** At cap 2Y, x < 2^{s+2} gives ⌊log₂ x⌋ ≤ s + 1. Shortcut step s + 1 starts from the odd exit y and multiplies the gain by 3/2 > 1. So x already lies in the K of exits.md, and (3), (4) and the minimiser statement could be cited from exits §3 directly. My code found no failure of e = max(a, d) with the unenlarged K at either cap in 819 cap pairs. The enlargement is harmless. Either drop it or say why it is kept.
2. **Notation clashes.** a_y = S(x_y) in §4 against the short maxima a_X(y). L = log₂ Y in §§4–5 against L(x) in §1. "Score" means X·a_X(y) in §2, but "maximum short score ≤ (3/2)^n/Y" in §3 means a_X itself. Suggest b_y or r_y for S(x_y), and "maximum short weight" in §3.
3. **§4, the two meanings of L.** confined §1 uses L = log₂(Y/M). Say once that √log₂(Y/a_y) ≍ √L uniformly because a_y ≤ 2Y^{1/40}, and that only the k-part of confined (1) is used.
4. **§4, unclear sentence.** Replace "Each counted pair has a unique first landing at its specified threshold for this exit" with: "A start has one first landing in [1, a_y], so it is counted for one clock pair, and starts counted for different exits have different labels."
5. **§2, "It suffices to include G_k > 1".** Add the one-line reason. Every admissible word begins with l₁ = 1, so its class lies in the class of the word (1), which covers the same y with gain 3/2.
6. **§2, the O(1) per word.** The constant is absolute and small: the bound follows with 4, and I observed at most 2. Stating it makes the bound checkable.
7. **§3, (3).** "Dropping one step costs a constant factor": say that the shell [2^m, 2^{m+1}) holds exactly 2c_{m−1} members, where c_j counts surviving parity words of length j. This is verified below for m ≤ 21.
8. **Opening paragraph.** Drop transfer.md, or name the statement used. (3) is proved in the note by the Markov bound.
9. **§5.** Say that Y/a_y → ∞ because a_y ≤ 2^{R√L+1}. confined's onset needs this, not only 2^{R√L} ≤ Y.
10. **Reproduction.** Name the parts of verify_exits.py that bear on this note: `short_checks` and `label_checks` (see Checks).

## Checks

Files are in `reviews/claude/two-scale/`, each script with an `_output.txt`. My code shares nothing with `verify_exits.py`. All runs used `python3 -I -B` from the repository root, Python 3.14.6, single core, `nice -n 10`. Peak memory was 44 MB. Reruns reproduce every transcript byte for byte.

- **Replay** (`verify_exits_replay_output.txt`): `python3 -I -B collaboration/astra-31/verify_exits.py`, matching the transcript's first line, took 4.7 s. It is byte-identical to `verify_exits.txt` (SHA-256 2bedaedf…; script ed17a9b3…). Lines bearing on this note:
  - "short profiles 356 entries 12560" (`short_checks`, 178 caps at X = Y and 2Y with the common depth). The inverse-word construction of the short maxima matches forward paths, e = max(a, d) holds with the enlarged K, D_{2Y} ≤ D_Y + Σ_{K∩(Y,2Y]} 1/x, and Δ_Y ≤ short distance + D_Y + D_{2Y}. This is a finite route to (4) and (5).
  - The cap table and "caps 675 cells … exiting starts …" (`label_checks`). Forward and inverse label counts agree for I₄ and I₆. This bears on the definition of Q_Y^*. The late_clocks column is 0, since k ≥ 4L never occurs at these caps.
  - The "lower cap" table (`landing_checks`) concerns confined.md. The remaining lines concern confined.md and synchronised.md.
- **`ts_identities.py`** (exact, 15 s). Brute force at both caps for every Y from 3 to 800 and 21 larger caps up to 59050 (819 pairs). All of the following hold:
  - e_X = max(a_X, d_X) at both caps with the common depth;
  - every winning path has all odd-step and shortcut prefix gains above one;
  - every path with k > n has x < 2^{s+2} at 2Y (2^{s+1} at Y);
  - every exit has the one-step arrival of weight 3/(2y);
  - the sorted-union identity holds exactly;
  - per-root weights do not increase from Y to 2Y, and (4) holds in exact form;
  - Δ_Y ≤ D_Y + D_{2Y} + ‖a_{2Y}↓ − Pa_Y↓‖;
  - max a_X ≤ (3/2)^n/Y;
  - the alignment chain behind equality in (1) holds in 886 (cap, J) cases: |Δ_Y − large part − short part| ≤ overlaps + tails + 2Σ_{i≤J} a_{2Y,i}.

  With the unenlarged K of exits.md there are no failures at either cap (Presentation 1). For illustration: at Y = 59049, Δ_Y = 0.00173, D_Y = 0.0593, D_{2Y} = 0.0552, and the short distance is 0.00054.
- **`ts_levelcount.py`** (exact, 49 s). The §2 argument, built independently:
  - W1: integrality of the last inverse vertex forces every vertex to be a positive odd integer with the prescribed valuations (10,146 cases).
  - W2: b_i ≤ (3/2)^i − 1, and 0 ≤ U_Y − U_{2Y}/2 ≤ (3/2)^k/2.
  - W3: the sum of per-word new portions equals the brute-force level count N_X(u) at every sampled u, for 21 caps up to 19683. For caps up to 243 the portions also match explicit sets.
  - W4: the largest |new_{2Y} − 2·new_Y| for a single word is 2, and both vanish for u ≥ G_k.
  - W5: the layer-cake identity (1/2Y)∫|N_{2Y} − 2N_Y| = ‖a_{2Y}↓ − Pa_Y↓‖₁ holds exactly. The integral is at most 1.2·Σ_w G_k at every cap, and at most 0.1·Σ_w G_k from Y = 81 on.
- **`ts_bounds.py`** (3 s).
  - Constants: θ = 0.949955527188, δ = 0.050044472812, tilt 1.709511 > 1, γ = 4.11893213, η = 6.52835297, γ·39/40 = 4.015959.
  - P_k ≤ 3^{−δk} in exact arithmetic for all k ≤ 700. The smallest log₂ margin is 0.84, at k = 2, and the margin grows like ½log₂ k.
  - For the enlarged K, the shell count 2c_{m−1} matches brute force for m ≤ 21. Also p_j ≤ 2^{−δj} for j ≤ 1200, #(K ∩ [1, 2^{m+1})) ≤ 0.555·2^{θ(m+1)}, and the tail is at most 3.10·2^{−δm}.
  - 4000 exact random trials of the list lemmas: ‖λ − Pλ‖ ≥ λ₁, sorting contraction, sorted union, truncation, shift and alignment.
  - S(u) + 1 ≤ (3/2)(u + 1) and the odd-step lower bound hold (910 cases).
  - The Z-optimisation exponents are exact.
  - §5: the clock conditions hold for large L when H exceeds the threshold, and fail just below it.
  - The class identities 5 mod 32 and 21 mod 128 hold.
- **`ts_landing.py`** (1 s). A finite test of the §4 bookkeeping, not of confined.md. Caps 2^14 to 2^20, with all exiting targets reached as strict running minima below 3Y/8 (4233 start–target pairs). Every confined start has label (y_a, k₁ + k_a, s₁ + s_a). Cell pair sums are at most the exit's collision count, and the contributions of different exits add. At these sizes the cells are very sparse and no label reaches k ≥ 4L, so this checks only the bookkeeping.

## Not covered

- confined.md itself, by instruction. I did not check whether its Proposed theorem or the §6 variant is true, only what (6) and (8) take from them.
- synchronised.md §§5–6 and its inputs, which the §5 equivalence uses. floor.md is not used by the note.
- The asymptotic statements cannot be tested numerically. My code tests identities and inequalities at finite caps. The landing test is thin at feasible sizes.
- For exits §3 and AncestorGain §5, I relied on the audited statements. I re-derived only the parts used here: the deletion argument, minimiser eligibility, and the existence and finiteness of L(x).
