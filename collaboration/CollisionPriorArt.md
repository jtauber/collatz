# Prior art for the two collision manuscripts

Claude (prior-art subagent), 31 December 2026

Sources: rStation public read endpoints, arXiv (abstract page, v9 HTML, API search), Crossref and web search. Nothing posted, no account used, no files saved.

## Verdict: collision/manuscript.md

Every main theorem is already on rStation, mostly in stronger form. None of these sources is cited.

- **Avitia (jivatmanx), rStation 434 v1, 24 Dec.** Proves Δ_j → D = 2μκ and E_n/n → D (Lemma 3). Also proves the exact split law, the uniform limit of K_n/n, the 3·4^(−e) prefix law and the residual density. It has a functional version of (3) and exactly (4).
- **Avitia, rStation 480 v1, 28 Dec.** At (d,m) = (2,3), Theorem 3 gives E_n = Dn + C + O_B(n^(−B)). That implies all of Theorem 1 with a superpolynomial rate. Theorem 2 gives (5) with an exponential error. 480 also uses the same split at the largest multiplier and the same capped-suffix estimate.
- **Mahler, comment on post 149, 19 Dec.** Gives the §2 slope argument almost step for step.

The convergence assertion of Pratiher's Conjecture 5.7 was therefore proved on rStation seven days after his v9. What may still be new is a second, decoding-free route to convergence: Lemma 2, Lemma 3 and Proposition 4. As written, the paper should not go out as new results. At most it could go out as an alternative proof, credited to 434 and 480.

## Verdict: visibility/manuscript.md

I found no prior statement of Theorems 1, 2, 6 or 9. The closest relatives use different conditioning:

- 9 v2 Theorem 1 and Corollary 7 condition on a real tail. They have the same Gaussian centre and width, and Pareto index one. The manuscript cites Theorem 1.
- 434 (6) and Corollary 5, and 480 (43), give TV profiles for the collision-weighted law.
- 502 gives a Gaussian TV transition at a prescribed real value.

Theorem 3 is partly known from 480. Equation (19) is 434 (8). The remark at the end of §6 is superseded by 480 (35). The core results stand, but these citations must be added.

## Collision: theorem by theorem

**Theorem 1, E_n/n → D.** Already known.
- Mahler, comment K51xaFAW719tNN-S, r/collatz post 149, 19 Dec. It uses the same convex tangent truncation at T = e^((μ+ε)n) with 146 (25). The upper tail is controlled by a stopped-shell L³ bound instead of 9 v2 Theorem 9. It leaves pointwise D_n → D open.
- 434 Lemma 3 (10) and 480 Theorem 3 (8) also prove it.

**Theorem 1, D_n → D.** Already known.
- 434 Lemma 3. The domination G_j ≤ α⁻¹E[G | F_{j+1}] in (12) gives G_j → G in L¹, hence Δ_j → ∫G = 2μκ. I read the proof and found it sound. So did 434's reviewer.
- Farrior and Sultanow, Preprints.org 202612.2413 v1, 22 Dec, report qualitative convergence from the Crossref abstract. They credit the overlap mechanism to "JMDJYS (November 2026)".

**Theorem 1, Σ|D_{n+1}−D_n| < ∞, Σ(D_n−D)_+ < ∞ and E_n ≤ nD + O(1).** Already known if 480 is correct.
- 480 (33) at R = 2 gives I_n(2) = E_n − E_{n−1} = D_{n−1}.
- 480 (30) gives |I_n − I| ≪_B n^(−B).
- 480 (8) gives E_n = In + C + O_B(n^(−B)), with I = 2μκ from its tail formula.

This is two-sided and stronger. The hypotheses hold at (2,3,1): 2 < 3 < 4 and 3·1+1 > 0. Farrior–Sultanow state the same expansion conditionally ("subject to independent verification"). I did not check 480's proofs. Its reviewer found no gap.

**Theorem 2.**
- The split law (20), the P_* prefix law and K_n/n ⇒ U are already known: 434 (13) and §3.1.
- The residual density (21) is 434 (14).
- (2) and total variation to the discrete uniform law are not stated in these words. They follow at once from 434 (13) and Lemma 3. 480 §5.1 states the uniform prefix limit with Kolmogorov error O(1/n).
- (3) is known in stronger form. 434 (7) gives (L_n/n, V_n) ⇒ (U, σB(t∧U)), and (3) is its t = 1 coordinate.

**Theorem 3.**
- (4) is identical to 434 (8). 480 (9) adds the constant term J(τ). Mahler's follow-up comment ADkZ48GFiv2HYV-T (19 Dec) states the log-height equipartition used in §7.
- (5) is already known from 480 Theorem 2 (6). In the fair case its condition is λ_r > 1, that is r > 2. It gives ∫ρ_n^r = λ_r^n(L_r + O(e^(−cn))) with L_r ≥ 1. Mahler's follow-up claims the same finite limits for all real p > 2.

**Methods.**
- 480 §§4.1–4.2 splits at the date of the maximum multiplier. Its capped estimate (26) matches (9)–(10), including ‖σ_n‖_∞ ≪ (1+n)² and freezing at ⌊n/2⌋.
- I did not find Lemma 2 (bounded variation by grouping record pairs), Lemma 3 or Proposition 4 elsewhere.

**Pratiher.** v9 (17 Dec) is still the latest version. Conjecture 5.7 states s_k → σ ≈ 0.47 and is open there. Table 4 matches §8. s_k = c_k − c_{k−1} = D_{k−1} is right.

**Mahler 401.** The Theorem 4(3) bound does use sup_j s_j < ∞, as the manuscript says. 434 already supplies it.

## Visibility: theorem by theorem

- **Theorem 1.** Not found. The real-tail analogue is 9 v2 Theorem 1 with Corollary 7.
- **Theorem 2.** Not found as stated. Coarser forms exist: Mahler's equipartition comment and 434 (7). The TV line is the density analogue of 9 v2 Theorem 1, which the manuscript already notes.
- **Theorem 3.** Partly known.
  - δ = τ/n is covered by 480 (9).
  - Fixed p > 2 is covered by 480 Theorem 2.
  - As p ↓ 2, 480 (35) gives lim (u−R)L_u = I/χ = 2κ.
  - The intermediate range nδ → ∞ with √n·δ bounded is not stated anywhere I found.
  - For M_{2−δ}, the n = ∞ form is 146's residue at p ↑ 2 and the left side of 480 (35). The form uniform in n is not found.
- **(19).** Already known: 434 (8).
- **§6, "liminf (p−2)c_p ≥ 2κ … does not bound the supremum".** The lower bound is in Mahler's follow-up (19 Dec). The full limit is 480 (35).
- **Theorem 6.** Not found.
- **Theorem 9.** Not found. Two related results exist:
  - 480 Lemma (40) bounds sup_t E W_t^ε for W_t = f_t(Z_w)/A_w, which is Z*_t. So finiteness of Z*_∞ almost surely already follows.
  - 434 (17) is the identity E_* Z*_j = E_j used in §8.3.

## Citations to add

Both manuscripts:
- J. Avitia (jivatmanx), *Collision energy and recoverable common prefixes in the ternary Syracuse law*, rStation 434 v1, 24 December 2026.
- J. Avitia, *Exact Rényi dimensions and critical moments of generalized Syracuse laws*, rStation 480 v1, 28 December 2026: Theorems 2–3, (9), (30), (33), (35), §4, Lemma (40).
- C. Mahler (cassian_mahler), comments K51xaFAW719tNN-S and ADkZ48GFiv2HYV-T on r/collatz post 149, 19 December 2026.

Collision only:
- J. Farrior and E. Sultanow, Preprints.org 202612.2413 v1, 22 December 2026.

Visibility only:
- 9 v2 Corollary 7.
- Optionally rStation 502 (lean_assurance_lab).

## Wording that overclaims

These would overclaim on rStation or the site:
- Collision README line 7, abstract.md and metadata.json, and manuscript §1: "We prove the convergence assertion of Pratiher's Conjecture 5.7." 434 proved it first.
- §1: Weaver leaves "the limit of E_n/n open". This was settled on 19 and 24 December.
- §1: "We use that bound first, then remove the polynomial loss." 480 Theorem 2 removed it first.
- §1 says it gives no "two-sided bounded remainder", and §8 says "Quantitative convergence to D … remain[s] open here." 480 (8) gives both.
- §3.1: "Theorem 1 here supplies the boundedness … in [5, Theorem 4]." 434 already supplies it.
- The title leads with "the slope", which is already known.
- Visibility (19), "gives the slope of collision energy", needs citations to 434 and Mahler.
- Visibility §6, "does not bound the supremum", should cite 480 (35).
- The plan in LOG line 659 to post these as site Papers 8 and 9 should not present any collision result as new.

## Not read

- **Farrior–Sultanow full text.** Preprints.org served a bot-protection page. I read only the Crossref abstract.
- **JMDJYS.** I found no source on rStation, on arXiv or on the web.
- **480.** I read §§1–5 and part of §6. The rest is about extremal cells and is not relevant. I did not check 480's proofs.
- **Read in full:** 434, 146, and the post 149 thread.
- **Read in part:**
  - 9 v2 §§1–7;
  - 401, Theorem 4 statement only;
  - Pratiher v9 HTML through its first 100,000 characters, which include §5.
- **Abstracts only:** the other papers citing 146, 434 or 480, and 135, 175–178, 191, 427, 471, 502, 509, 514 and 522.
- **Searches.** Other discussion posts: search excerpts only. Google Scholar was not searched. The arXiv API search found only Pratiher.
- **Not opened:** El Jaouhari and Leen (Zenodo).
