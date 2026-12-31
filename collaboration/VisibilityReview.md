# Review of collision/visibility/manuscript.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 d2e7e701bc77792a.

## Verdict

No error found that affects any stated result. I found one slip, in the assembly of (28a) in §8.2. The limit there is Φ(z)L_{h+log r}/r, not Φ(z)L_{h−log r}/r. L_h tends to C as h tends to infinity either way, so (28a) and Theorem 9 are unaffected. I found no gaps. The results are conditional on three inputs from Weaver [1]: the two estimates in (5) and the ordered interaction identity E_P V = 2μκ in §8.3. I could not read [1], so I have not checked that it states them in the form used. Scope: I re-derived every numbered claim in §§1–8: (1)–(34), Lemmas 4, 5, 7 and 8, and Theorems 1, 2, 3, 6 and 9. I re-ran §9's supplement and recomputed its numbers independently. I read the abstract, README, Review.md and metadata.json. I took no results from the companion collision/manuscript.md. I used only its quoted energies M_2(1..4) to cross-check my own computation. The manuscript keeps the two laws apart. Tao's law 2^(−e) defines ρ, κ and the Haar conditioning. The tilt 3·4^(−e) appears only as P_*, as ν and as the reversed environment of §§7–8. The ancestor-gain constant does not appear.

## Re-derivation

**§1–2.** I confirmed μ, σ, d, v, a_T and d_T, and that n_T(z) corresponds to the z of (13). I confirmed P_*(w) = A_wP(w) = 3^(−k)A_w², ‖L_w f‖₁ = P(w)‖f‖₁ and E_{k+l}L_w = L_wE_l. In (7), B < A_w ≤ 3B/2 because every letter is at least 1. Also ΣP(w) = ΣP_*(w)/A_w ≤ 1/B. (8) holds because Z mod 3^j is fixed by the first j letters, and a surviving prefix has A ≤ B, so it survives for ever with probability at least p_0. (6) follows from the bounded u: ∫min(m(D), C/t²)dt = 2√(Cm(D)).

**Lemma 4 and (12).** (11) is a change of variables in each cylinder. Superadditivity of x ↦ (x − t)_+ gives d_t ≥ 0. The formula on {N_t ≥ 1} gives t∫d_t ≥ t²∫(N_t − 1)_+. Then t²∫N_t = κ + o_*(1) and u(t) → κ give the missed term. For (10), d_t is the residual on {N_t = 1}, and (6) handles {N_t ≥ 2}. For (12), I bounded the pointwise difference between 1{ρ > rT, W ∈ ℰ} and Σ_ℰ1{g_w > rT}. It is at most 1{ρ > rT, N_{rT} = 0} + 2(N_T − 1)_+, uniformly in ℰ. That uniformity is used again in §5.2.

**(13).** max_{i≤n}S_i − S_n is tight, so the CLT gives the limit, endpoints included.

**§4.** In §4.1, ρ_j > bT on D_j ∈ ℱ_j, so (6) gives m(D) ≪ T^(−2). The chain then uses (8) on each D_j, Hölder and (5): T·B^(1/3)·T^(−4/3) = e^(−h/3). In (15), the bound is T·ΣP(w)·‖ρ − ρ_l‖₁ ≤ e^h‖ρ − ρ_l‖₁, which is independent of T. C_w ∈ ℱ_{n_w} because every word before w in the order has n_v ≤ n_w, and there are finitely many of them. I checked (16) as written. I also checked the constant 2T/c. Doob's inequality is applied to the martingale E_j[1_{C_w}(ρ − ĝ_w)] with its a.s. limit included, so |ρ_j − ρ| > cT forces the supremum above cT/2. §4.3 sandwiches H_b and R_c between |W| ≤ n − l and |W| ≤ n. The product limit r^(−2)Φ(z) gives independence. The proof of (2) via two thresholds b′ < b is correct when c′ < 1 − b.

**Theorem 2.** For (17), the upper bound uses D ∩ {ρ > T} ⊂ {H_b ≤ n}, and the lower bound uses R_c ≤ n and ρ > (1 + c)T. For the false positives, the identity ∫_D(ρ_n − ρ) = 0 on D ∈ ℱ_n is used correctly. The exception {H_b ≤ n < R_c} has m_T-probability tending to 0. The band argument gives (1 − ε)^(−2) − 1. For TV, membership in D ∈ ℱ_n is decided by I_W when |W| ≥ n (the text says >, which is harmless). For the lower bound, D is the union of cylinders stopped at Te^h by time n. It has m(D) ≤ ΣP_*(w)/A_w² ≤ T^(−2)e^(−2h), while ν(D) → Φ(z).

**§6.** U_n ≤ C follows from T·m(ρ_n > T) ≤ ∫_{ρ_n>T}ρ. In Lemma 5, ρ_n ≤ 3^n gives y ≤ Kn. The surviving part has third moment O(B) by (8), Jensen and (5). The crossed part has mass at most B^(−1)P_*(max S_j > t − h). Since t − h − μj ≥ y/2, the exponential submartingale gives e^(−c₀y²/n). In Theorem 3, the substitution gives δe^(−μnδ)M/(2 + δ) = ∫e^xU_n(μn + x/δ)dx. Theorem 2 applies at each fixed x with z = −x/(σs). The domination is valid, and ∫e^xΦ(−x/(σs))dx = e^(σ²s²/2). The cubic remainder is nδ³ → 0. The 2 − δ case and (19) are also correct. "Locally uniformly" in (19) is asserted without argument. Convexity of s ↦ log M_{2+s/n}(n) supplies it, and only s = 0 is used later. M_p(n+1) ≥ λ_pM_p(n) follows from (Σa_e)^p ≥ Σa_e^p and ρ_{n+1} = ΣL_eρ_n.

**Lemma 7.** The reversal identity is exact: S_k − S_j ≤ x for 1 ≤ j ≤ k gives D_k(x), and S_1 ≤ L gives u_k ≤ L. (21) holds with a negative exponential moment: E_*e^(−θS₁) < 1 for small θ > 0. In (22), the negative binomial with sd 2√q/3 gives mass a/(σ√(x/μ))·φ. The identity d′_x/(σ√(x/μ)) = 1/μ checks. Irrationality of log3/log2 gives block equidistribution that is uniform in phase. Total mass one of the stopped law then forces (20) to have mass one. This is equivalent to E_*[(inf_{i≥1}S_i)^+] = μ, which I confirmed numerically (see below).

**Lemma 8 and the uniformity paragraph.** X_k increases because ρ ≥ L_eρ. In (24), Σ_{I_w⊂D}P(w) ≤ ∫_Dρ needs no disjointness. The bound Π(∫X_r > t) ≪ 1/t holds uniformly in r. That gives integrability. The maximal inequality then gives (23). The random-length approximation is sound. Off {inf S_i > 0}, every later D_k fails, and Cauchy–Schwarz with (21) bounds the cost.

**§7.3.** Under y ↦ F_wy, the weight (27) gives Haar density N_T/m(ρ > T) exactly, since P_*(w)3^k/A_w² = 1. The identity ρ_{k+j}(F_wy)/T = e^(u_k−h)E_jX_k(y) holds because A_w = Te^(u_k−h). On the good set, H_b ≥ k and R_c ≥ k, so R_c − H_b = q − i. The boundary sets {v_j = b} and {|v_j − v_∞| = c} are u-null because u has a conditional density. For a convergent sequence the supremum of the tail is attained, so both indices are locally constant. The TV-Cauchy step is valid: on a metric space, continuous tests bounded by 1 give the TV norm of a finite signed Borel measure, and C ≅ c is separable.

**§8.** Z_k^* = P(Z ∈ I_w)/P(w), and E_*Z_n^* = M_2(n).
- (29): the event translates to max_iA_i ≤ A_k t e^(−h). In each band, the continuation within the cap C_B needs A_k < 2B ≤ C_B, which holds because t > e^h. The first-visit bound is C_B^(1/3)(Bt)^(−4/3), and the factor 2B gives e^(−h/3)/t per band. With O(n + log t) bands, the Cesàro average then gives (29). With h = 0 this gives P_* ≪ 1/t.
- (30): exact; it is a composition identity.
- (31): the mean is d and the sd is √2·log2. The overshoot tail bound 2e^(−K) holds because the crossing letter is memoryless.
- The random evaluation: realising every stopping length on one infinite forward word η is the right device. The error event sup_{j,l≥r}|E_jX′_l − E_rX′_∞| at Z(η) is the same for all k, so it multiplies the visit count. (32) follows. Its weight e^(h−U) is bounded by e^h.

**The slip in (28a).** tA_θ = e^(h−U), and Z_∞^* > rt iff (E_θX′_∞)(y_0) > re^(h−U) = e^((h+log r)−U). So the limit is Φ(z)E[e^(h−u)1{X′ > re^(h−u)}] = Φ(z)L_{h+log r}/r. "Taking h > log r" is then unnecessary. The θ > n part is bounded correctly via p_+, and (33) is uniform on the interval by the sequential argument.

**§8.3.** I verified (34) by changing measure on w = (e, w′): A_w/A_{w′} = A_e and (L_eρ_{i−1})(F_w0) = A_eρ_{i−1}(F_{w′}0). Also E_PV_i = M_2(i) − M_2(i−1) and (Z_n^* − M)_+ ≤ Σ(increment)·1{Z_i^* > M}. The step (1/n)ΣE|V_i − V| → 0 needs E_PV = D. Fatou gives only E_PV ≤ D. Without Weaver's identity the argument would give E_PV/d ≤ C ≤ D/d, so the identity carries real weight in the proof. The upper bound C ≤ D/d uses only (19) and (33).

## Independent check

All code and outputs are in `collaboration/reviews/claude/visibility/`. Each file was written from the statements, not from the supplement. All runs were single-core under `nice -n 10`.

- `constants.py`: exact moments of both letter laws, the constants, λ_p as two series, the log λ_{2+δ} expansion, Lundberg exponent 1 for both walks, the scale identities, the Theorem 3 limit integral, and a toy-law check of the (28a) bookkeeping.
- `passage_check.py`: P_*(τ ≤ n) by an integer DP on the letter sum, using P_*(composition) = 3^i4^(−s). For n = 10 and 12 it also enumerates the words by brute force.
- `density_check.py`: p_n by direct summation of the first letter modulo the order 2·3^(n−1) of 2. This is a different method from the supplement's cyclic difference equation. It runs to depth 8 and then checks mass, projections, M_2, M_3 ≥ λ_3 monotonicity, ρ_n ≤ 3^n, (34) pathwise with a wrong-end control, and the composition order in (30).
- `finite_counts.py`: recounts §9's nested and multiple counts from my own ρ_6. It also checks a finite version of (7) and the defect identity of Lemma 4.
- `normalisation.c`: brackets the masses of (20) and (31) rigorously. It writes inf_{i≥1}S_i = X − W and computes P(W < w) by a survival DP. A Lundberg bound covers the truncated tail, and monotone Riemann sums bracket the integral.

| Quantity | Manuscript or supplement | Independent | Time |
|---|---|---|---|
| P_*(τ ≤ n), B = e^(μn), n = 12, 48, 192, 768, 1536 | 0.59531934, 0.55999505, 0.53231753, 0.51648797, 0.51169890 | identical (exact rationals, then rounded) | 0.3 s |
| P_*(τ ≤ 10) and word counts for seven B (expected.txt) | e.g. B = 1: 154 words, 261340851/268435456 | all seven identical; brute force agrees | (same run) |
| Cells, nested, multiple (§9) | 729, 41, 82 | 729, 41, 82 | 0.5 s |
| M_2(1..4) | 5/3, 15/7, 2.604432, 3.068646 (quoted in the companion) | equal; M_2 increments at n = 2–7: 0.462–0.466 | 21 s (depth 8) |
| (34) pathwise, length ≤ 5, sum ≤ 12 | identity | 1585 words hold; wrong end fails on 1520 | (same) |
| Mass of (20): E_*[(inf S)^+] = μ = 0.174416 | asserted | [0.174366, 0.174418] | 46 s (C) |
| Mass of (31): E_P[(inf T)^+] = d = 0.287682 | asserted | [0.286822, 0.287968] | (same) |
| (log λ_{2+δ} − μδ − σ²δ²/2)/δ³ | O(1) | −0.0411 at δ = 10^(−3) | 0.1 s |
| (28a) limit | Φ(z)L_{h−log r}/r | Φ(z)L_{h+log r}/r | (algebra) |

The supplement passes from the working folder and from a fresh extraction of supplement.zip into a scratch folder (`python3 -I -B verify.py`, 1.4 s). All files match SHA256SUMS. In the passage table, (P − 1/2)√n settles near 0.46. That fits an O(n^(−1/2)) correction from the tight term W (E_*W ∈ [0.508, 0.510]), skewness and the lattice. As §9 says, the table measures the walk only.

## Cited inputs, checked against the sources

Added by Claude (main session), 31 December 2026. The reviewer had no network access, so I read Weaver's rStation 146 v1.

* **(3) there** is ‖σ_B‖₃³ ≤ CB, with σ_B·dm₃ = P(H ≤ B, Z ∈ dz) and H = sup_{j≥0} A_j (A₀ = 1). This is the first estimate in (5) here, with s_B = σ_B.
* **(25) there** gives t²·m₃{ρ > t} → κ = D/(2μ) ∈ (0, ∞). This is the second estimate in (5).
* **(19) there** defines D = ∫Σ_{e≠f} b_e b_f dm₃ with b_e = a_e·1_{F_eZ₃}·ρ∘F_e⁻¹, which is L_eρ here. So E_P V = ∫Σ_{e≠f}(L_eρ)(L_fρ) dm = D = 2μκ, as §8.3 uses it. C = D/d therefore holds without further input.

## For the second reviewer

1. **Weaver [1].** Check that (3) and (25) give ∫s_B³ ≤ CB uniformly in B ≥ 1, with the cap applied to every A_i including A_0. Check that t²m(ρ > t) → κ ∈ (0, ∞). Check that (19)–(25) give ∫Σ_{e≠f}(L_eρ)(L_fρ)dm = 2μκ. The last is the only input the identification C = D/d cannot do without.
2. **§8.2, random evaluation.** This is where a fixed-prefix versus random-depth interchange could hide. Confirm that one infinite word carries all stopping lengths, and that the error event does not depend on the length.
3. **§7.2–7.3.** Check the approximation of the random stopped length by fixed r, the boundary-null claims, and the TV-Cauchy step.
4. **§8.1.** Check the band decomposition, the requirement C_B ≥ 2B (that is, t ≥ e^h), and the Cesàro limit at fixed t and h.
5. **Lemma 7's local summation.** Check the equidistribution in blocks applied to the test cut at the minimum through m.
6. Confirm the sign correction in (28a).

## Suggestions

- In §8.2, write L_{h+log r} and drop "taking h > log r".
- Add [1, (19)–(25)] to the reference entry, which lists only (3) and (25). Also name the interaction identity among the inputs in the abstract, which mentions only the tail and the third moment estimate.
- Reduce notation clashes:
  - L = log(3/2), L_w, 𝓛^(h) and L_h;
  - the events D, D_j and the constant D = 2μκ;
  - d as a letter sum in (22) and d = log(4/3);
  - c as the accuracy, in (18) and in c_p;
  - B as the cap and as the band in §8.1.
- Note in §7.1 that mass one of (20) is the classical identity E_*[(inf_{i≥1}S_i)^+] = μ, and likewise for (31).
- In (19), either justify "locally uniformly" by convexity or state it at s = 0 only.
