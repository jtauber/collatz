# Review of SplitRecovery.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 b19fec29fc652145.

## Verdict

I found no error. Scope: every step of §§2–7, including the truncation in §4, the uses of 480 (37), (39) and the bound after (42), §6 with h observed trits (also h = o(n)), the "Related calculation", the code description and the claims of §1. I re-derived each step and checked every constant. There are two small gaps, each closed by a sentence. I did not check the proofs in 480 of (30), (37), (39) or the bound after (42). I checked that the note uses exactly what 480 states, and it does. Recommendation: §§2–7 audited, as a proof conditional on those four inputs from 480, which this project has not checked. Every table entry is confirmed to all printed digits by two independent methods of my own.

The copy is `reviews/claude/split-recovery/SplitRecovery_copy.md.txt` (full SHA-256 b19fec29fc65214507a6668e710d52c2f93a7fc5dce7e705d34054600f1a7165). The live file was unchanged when I finished.

- **Proved, given the inputs:** the limit (4) of the centred posterior for every q_n → 2; 0 < s_* < 1; no fixed finite list has success tending to one; the entropy limit and the mutual-information formula; (B) uniformly in h; (A), including h = o(n); M_q(n) ~ DZ_n(q) and the extension of Paper 8 (4); s_* = inf a_j/(Dj) with a_2 < 2D; the limit of n·TV(L(K), Unif).
- **Reported from computation only:** the figures through depth 10. The two success columns have certified enclosures. The entropy column is floating point.
- **Left open:** the values of s_* and E H(R), and any rate.
- **Assumed:** 480 (29)–(30), (37), (39) and the bound after (42). Also used: 434 Lemma 3 and (13)–(14), and Paper 8 (audited).

## Re-derivation

**§2.** L_w f_{n−k} is the joint density of prefix w and the depth-n cell, so b_w is the posterior and Σ b_w² = P(K ≥ k | x) for k ≤ n. λ_q is 480's K(q), and P_q is its order-q escort: A_w^q 3^{−k} = λ_q^k P_q(w). Given a first posterior draw, P(K ≥ k) = b_k, decreasing from b_0 = 1. So K = max{k ≤ n : −log b_k ≤ V}. Rate q − 1 gives survival b_k^{q−1}, and averaging gives Σ b_w^q. Differencing gives λ_q^k I_{n−k}(q) for k < n and λ_q^n at n, which is 480 (37) with H_n = M_q. (x, K) and (x, L) differ only through V, so (1) holds.

**§3.** G_r(q) is 480's G_r(q), since f_{n,e} = L_e f_{n−1}. (2) follows by changing variables in each cylinder. For (3) the unnormalised error is Σ_{j<n} λ^j ‖G_{n−j}(q) − G‖_1 + λ^n. The last N terms cost at most CN max_j λ^j, the rest at most (CN^{−B} + ‖G(q) − G‖_1)Z_n. And max_j λ^j/Z_n → 0 whether λ < 1, λ > 1 or n|λ − 1| stays bounded. So M_q(n) ~ DZ_n(q) and the TV claim holds. At q = 2 the error is at most 1 + Σ_r ‖G_r − G‖_1. For the corollary, Z_n ~ λ^n/(λ − 1) when nδ → ∞, δ/(λ_{2+δ} − 1) → 1/μ, and D/μ = 2κ. This removes the bound on √n·δ in Paper 8 (4).

**§4, the limit.** X_b increases since f(F_e z) ≥ A_e f(z), and ∫X_b = f_b(F_{w_b}0)/A_{w_b}. As a forward word, w_b has first edge ξ_b. So ∫(X_b − X_{b−1}) is exactly 480's B_b, by W_b = B_b + W_{b−1} on the suffix. Thus (5) is 480's bound with α = (R−1)/4 = 1/4, and ∫X_∞ < ∞ almost surely. Π_∞ is proper: under the ordinary law the posterior mass of the sampled prefix, A_v f(Z′)/f(Z), tends to zero in probability (E log(3·2^{−e}) = log(3/4) < 0), and it decreases.

**§4, Cauchy property.** At F_{w_b}Y the posterior mass of (ξ_b, …, ξ_{a+1}) is X_a/X_b. Given a prefix v, the continuation posterior at F_v z′ is the posterior at z′. So R_b = p²R_a + (1 − p²)ρ with p ≥ X_a/X_∞, and sup_{b≥a} ‖R_b − R_a‖ ≤ 1 − (X_a/X_∞)² → 0.

**§4, the truncation.** Under (3), let v be the outer k − a letters and x′ = F_{w_a}Y. Averaging f∘F_{w_b} over the depth-r cylinder of Y gives f_{r+b}(F_{w_b}Y), so (6) is exact. Given that both draws have prefix v, the rest is the depth-(r+a) two-draw law at x′. So Π_n(x)(k+j) = p²Π_{r+a}(x′)(a+j) + (1 − p²)ρ(k+j). Next, 1 − p ≤ E_r(X_k − X_a)(Y)/f_r(Y). Markov in Haar with min(1, t) ≤ t^α, subadditivity and (5) give E_q m{E_r(X_k − X_a) > ε} ≪ ε^{−α}e^{−ca}, uniformly in k ≥ a, r ≥ 0 and q near 2. Truncating G/D transfers this to Y, and f_r(Y) → f(Y) > 0 in probability. After coupling w_a to P_2: numerator and denominator are martingales, since E_N(L_u f) = L_u f_{N−|u|}. Scheffé and differencing sums of squares then give Π_{r+a}(x′) → Π_∞(x′) in ℓ¹. Sending n → ∞ before a → ∞ is right.

**§5.** For (7), both draws follow w_a with probability (f/X_a)² and then split after j more letters. Branches: the exponents are e_0 + 2i, with preimages z_i = 4^i z_0 + (4^i − 1)/3. Since v_3(4^i − 1) = 1 + v_3(i), z ↦ 4z + 1 is one cycle modulo every 3^u, hence ergodic, and first preimages of uniform points are uniform. So R(j) > 0 for all j ≥ 0 almost surely. Top-d sums are 1-Lipschitz in ℓ¹ and translation invariant, so (8) and the list statement follow. Entropy: the likelihood ratio has second moment 1/((q−1)(3−q)), and Cauchy–Schwarz transfers (39) at h = n. Then |K′ − K| ≤ |K′ − L̂| + |L̂ − K|, the expected centred mass at j is P(K′ − K = j), and Jensen on −x log x gives summable tails. H(K) = log_2(n+1) + o(1) since b_j → D.

**§6.** The three facts about ∫max are right. For k ≥ h the h observed trits depend only on the first h letters. So that group is a set of multiples of one law ν_h, and it contributes its largest mass, O(max_j λ^j). For k < h the depth-n and depth-h components share the prefix law. Their projected residuals differ by at most ‖G_{n−k}(q) − G(q)‖_1 + ‖G_{h−k}(q) − G(q)‖_1, and the weighted sum is ≪ max_j λ^j. So M_q(n)S^L_{n,h}(q) = M_q(h)S^L_{h,h}(q) + O(max_{j≤n} λ_q^j). Dividing by M_q(n) and using (1) twice gives (B), for h → ∞ and for bounded h, hence uniformly. At q = 2, K = L and every error is O(1). With M_2(j) = Dj + O(1) and h → ∞, the O(1/n) term is o(h/n), so (A) holds for h = o(n).

**§7.** The components are T^k G_{n−k}. T is a positive L¹ contraction preserving integrals, so the replacement costs at most 1 + Σ_r ‖G_r − G‖_1. Subadditivity and Fekete give s_* = inf a_j/(Dj), and a_2 = 2D − ∫min(G, TG) < 2D. The cyclic recurrence follows by splitting off e = 1. The enclosure code rounds every step outward. For the TV limit, b_j/M − 1/(n+1) = (d_j − d̄)/M with d̄ = Σ_{i≤n} d_i/(n+1).

## Checks

All files are in `collaboration/reviews/claude/split-recovery/`, each with an `_output.txt`. My code shares nothing with `split_recovery.py`.

- `split_recovery_rerun_output.txt`: the author's script, rerun with `python3 -B` from `collaboration/` (1 s). All its checks passed, and the table matches its output.
- `pairs_bruteforce.py` (exact, 1.6 s) works from the definition. It enumerates every class word, with letter i modulo 2·3^{n−i} (1,889,568 words at depth 5). It pairs words by residue, and two letters in one class are equal with probability (2^P − 1)/(2^P + 1). This gives the joint law of (K, x mod 3^n) for n ≤ 5. It checks P(K = n) = 1/E_n, monotonicity in h, S_{n,n} < 1 and S_{n,1} = S_{n,0}. The last follows from 434's remark Q_{n,1} = ν_1 at the end of its §4. E_n agrees with 434's table.
- `orbit_transfer.py` uses a different recurrence, along x ↦ 4x on each unit coset, with masses instead of densities. It is exact to depth 6, and binary64 and 40-digit to depth 10.
- `crosscheck.py`: my two methods give identical rational joint laws for n ≤ 5, entry by entry. The author's depth-10 enclosures (width 1.2×10^{−23}) contain my values S(10,10) = 0.3503284510495297418 and S(10,5) = 0.2559288496627155396.
- The table: every entry, entropy included, matches mine to all printed digits. Exact values: S_{2,2} = 47/91, S_{3,3} = 163016395013263/347534027985105.
- `constants_check.py` (50 digits): λ_2 = 1; (log λ)′(2) = μ = 0.1744160479 = 480's χ; Σ P_q = 1; ∫Tg = ∫g; A_e^q/3 = λ_q P_q(e); TV(Exp(1), Exp(β))/|β − 1| → 1/e; the likelihood-ratio moments; the window fraction; δ/(λ_{2+δ} − 1) → 1/μ. Also v_3(4^i − 1) = 1 + v_3(i) for i ≤ 3000, one cycle modulo 3^u for u ≤ 8, and uniform first preimages. Also b_1 = 2/3, P(K = n − j) = b_j/M_2(n), the TV identity exactly for three values of D, and G_r(2) > 0 on every unit cell, all for n ≤ 6. All passed.
- `partial_law.py`: M_2(n)S_{n,h} − M_2(h)S_{h,h} lies in [0, 0.046], up to rounding, for all h ≤ n ≤ 10. This agrees with §6, though finite data cannot test O(1). n·TV(L(K), Unif) is 1.02 at n = 10 and rising toward about 1.58.

## Errors and gaps

No errors. Two small gaps:

1. **§6 with q ≠ 2.** It applies (8) and M_q(h) ~ DZ_h(q) at depth h and order q_n. Both were stated along sequences indexed by the depth. The proofs in §§3–4 work for any pairs with depth → ∞ and order → 2. One sentence should say so.
2. **§4, last paragraph.** The martingale limit is taken at the random depth r + a. This needs r independent of (w_a, Y) under (3) on {k ≥ a}. That holds and should be said.

A dependency, not a gap: (5) is not a numbered result of 480. It is one line inside the proof of (40), extended to nearby orders by Cauchy–Schwarz. The note needs exactly this line. (40) alone gives a finite ∫X_∞ by Fatou, but not the bound on ∫(X_k − X_a) uniform in q that the truncation uses. An audit should record that the argument rests on an unlabelled step of an unchecked proof.

## Presentation

- Symbols clash: b_w, b_k (posterior) against b_j = ∫G_j(2); L_w (operator) against the mark L; x (cell) against x = lim h/n; r (residual depth) against 480's order r; R (limit vector) against 480's R = 2; K against 480's K(u); B (exponent) against B = Σd_j and 480's B_t; D against 480's D_t.
- κ is never defined. It is lim s² m{f > s} (434 §2, Paper 8 (5)).
- A dictionary to 480 would help: λ_q = K(q), μ = χ, M_q(n) = H_n(q), f_{n,e} = L_e f_{n−1}, ∫X_b = W_b, ∫(X_b − X_{b−1}) = B_b, α = 1/4.
- §2: "(A) is relative even for h = o(n)". 480 (43) is also relative as h → ∞, so the contrast is only the factor s_*. (B) is only absolute for q ≠ 2.
- §2 cites [1, §3.1] for the experiment, which 434 defines in §1.1.
- The sources list 480 (33), which the text does not use directly. The text uses 480 (8) implicitly for M_2(j) = Dj + O(1), which §3 already gives.
- §5 refers forward to §7 for b_j.
- (A) needs h → ∞: for fixed h the constant is not s_*h. For example S_{n,1} = S_{n,0} = 1/M_2(n) exactly.
- §7: the enclosures have width about 10^{−23}, well below the stated 10^{−12}.

## Cited inputs

- **480 (29)–(30).** G_n(z) is the interaction of the branch vector, and ‖G_n(z) − G(z)‖_1 ≪_B (1+n)^{−B} on a closed complex disk about R. This matches §3, including uniformity in real q near 2.
- **480 (37).** The split law, with escort edges and a residual of density G_{n−l}/I_{n−l}. This matches (2).
- **480 (39), Theorem 5.** P(|L̂_h − min(h,l)| ≥ k | L = l) ≤ Ce^{−ck}, uniformly for r near R and 0 ≤ h, l ≤ n. The note uses it at h = n. This matches.
- **480, proof of (40), after (42).** First E_R B_t^{(R−1)/2} ≪ e^{−ct}, then exponent (R−1)/4 for nearby orders. Here B_t = (f_t − f_{t,e_1})(Z_w)/A_w. This matches (5).
- **480 (43)** has the same ratio for total variation, as §2 says. The hypotheses of 480 Theorem 3 hold at (2, 3, 1), with R = 2 and χ = μ.
- **434.** Theorem 1, Lemma 3 (D = 2μκ) and (13)–(14) are used as stated.
- **Paper 8 (audited).** Theorem 3 (4) assumes √n·δ bounded; the extension drops this. Its X_k (§7.2) and Z*_k = ∫X_k (§8) match the note's X_a.
- I did not check the proofs of 480 (30), (37), (39) or (40), including the step after (42). The author says the same of the decoding proof. CollisionPriorArt.md records that 480's rStation reviewer found no gap.

## Priority

Neither 434 nor 480 states the limiting posterior, the s_*h/n law, the finite-list shortfall or the entropy limit. I read 434 in full and §§1, 4 and 5 of 480. They bound the error of one rule (434 Theorem 1, 480 Theorem 5) or give the law of the split (434 (13), 480 (37)), not its posterior. 480 Theorem 2 gives a limit law for n minus the split, but only above the critical order, not at order two. 480 (43) and 434 Corollary 5 have the window ratio of (B), but for total variation. Neither paper uses the words "posterior" or "Bayes".

Later work: I ran rStation's public search for posterior, Bayes, exact recovery, conditional entropy and common prefix posterior. I read the abstracts of all 11 papers citing 434 or 480, up to paper 522 (31 December). None treats the posterior of the collision split. The nearest analogue is 474 (functor_vector, 28 December). For the joint affine law, it finds the least error probability in the last m bits asymptotic to √3·m/(2πt). The law and observable differ, but it is a similar linear law for an optimal rule, and the note could cite it. I did not search arXiv or the wider web.
