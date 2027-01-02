# Review of synchronised.md

Claude (review subagent), 1 January 2027. Copy reviewed: SHA-256 68cbeee48c68877f.

## Verdict

I found no mathematical error and no gap that needs new mathematics. I re-derived every section, all displays (1)–(10), the §4 table, the §8 table and its certificate, and the Verification paragraph. I took Astra's four requests first: the factor d_U in (4), the order of limits, the fixed-target hypotheses, and the removal of the cutoff in (9). Each is handled correctly.

The frozen copy is `reviews/claude/synchronised/synchronised_copy.md.txt` (full SHA-256 68cbeee48c68877f0cc77de8dfc8605d1fdf1aa3ad155991bf98c5b71a10703d). While I worked, the live file changed in one line: the `next:` header now says the review is running. The body is identical, so the change does not matter.

- **Proved outright:** (2), (3) and the climb bound of §3; the §4 identities; the counting reductions in §5 and at the end of §6; the early-exit bound of §9; the weight facts used for (8).
- **Proved given input 1 alone** (paper 5 v3, Theorem 1, which rests on Tao's published estimates): (4) for U equal to all integers. With the end of §6 this gives limsup √L·Q_Y(b) ≤ C for every b. The note does not say this separately (Finding 4).
- **Proved given inputs 1 and 2:** (4) for every fixed union U, and the upper half of (1).
- **Proved given inputs 2 and 3:** the lower half of (1), the equality of all cutoffs b < γ, (6), and (7)–(8) for 0 < b < γ.
- **Proved given input 2 alone:** (7)–(8) for 0 < b < 1/(α−1), then (9) and (10).
- **The equivalence with boundedness** also needs input 4 (Wren, paper 10 v3, Theorem 1).
- **Computer-assisted:** only the §8 enclosures for b_0, b_4 and b_6, their product, and the interval after (10). My independent method confirms them with intervals about 10^6 times narrower.
- **Status of the inputs:** inputs 1 and 4 are theorems of accepted rStation papers. Inputs 2 and 3 are not proved. They are claims of Leen's unrefereed Zenodo preprint, which papers 215 and 265 import. 215 §9 itself calls its §8 laws conditional. Input 2 includes tightness of the global minimum in natural density. That is stronger than Tao's published theorem, which gives logarithmic density and any f → ∞.
- **Left open:** whether any d_D > 0, which is the divergence question itself. Also open: rates, the values of c and C, and anything at a finite cap.

**Recommendation:** audit as conditional. (1), (6), (7) and (8) are conditional on inputs 2 and 3. (9) and (10) are conditional on input 2 only. Before a card goes up, someone should check in Leen's own text that the progression clause holds in natural density (Finding 2).

## Re-derivation

**§1.** Odd x has v_2(3x+1) = 4 exactly when x ≡ 5 mod 32, and = 6 exactly when x ≡ 21 mod 128. γ = 1/μ + 1/(α−1) = 4.1189321310. If all orbits are bounded, Σd_D² = 0 and the upper bound forces the limit 0. If D diverges, input 4 gives d_D > 0: S(x) of an odd x in D is odd and prime to 3, and its predecessors lie in D. Then the lower bound gives a positive liminf. Repeated starts cost O_r(1/Y).

**§2.** I checked each input against its source.
- Input 1 matches paper 5 v3, Theorem 1 (its (6)–(7)). It holds uniformly for 1 ≤ m ≤ n, which §5 needs twice.
- Input 2 matches the "Imported results" paragraph of 215 §8: a tight minimum law, the same frequencies on every fixed progression, and height tightness up to τ_* with drift D log 2 > 0.
- Input 3 matches 265, "The clock of a visitor": density h_v exists; the fraction with first hit by μ log z + uσ√log z is h_vΦ(u); the centre μ log z with μ = 2/log(4/3) is the note's 2 log₂z/(2−α); σ does not depend on v; and both bounded and escaping anchors are covered.
- Input 4 matches paper 10 v3, Theorem 1: π_a(x) ≥ c·x/a for 3 ∤ a, with absolute c. For odd a the shortcut and ordinary predecessor sets agree.
- Discussion 111 and paper 241 §5.1 are about what the note says they are.

The density paragraph is right. Membership in a union of components depends only on the minimum, so tightness gives its density as a sum of masses, the same on each progression. This rests on input 2.

**§3.** (2): on a simple segment, vertices in [2^m, 2^{m+1}) outside the last m positions have distinct T^m-images. At most O(2^{H₂(.6)m}) of them have more than .6m odd steps. The rest have images below 2·3^{.6m} + (3/2)^m. The exponents 0.971, 0.951 and 0.585 are all below 1, so the shell sums converge. AncestorGain §5 gives the same argument for injective orbits. (3) is the log of T^t z = z·3^g·2^{−t}·Π(1 + 1/(3u)). A first-hit segment is always simple. From (3), (2/μ − 1)/α = 1/μ, so g = L/μ + O(√L). S(u) + 1 ≤ (3u+3)/2 gives the climb bound.

The peak input is right. The progressions 53 mod 54 and 1 mod 6 have step twice an odd number, so all binary digits above the first are fair, and every prefix refinement is again a fixed progression. Before J = ⌈L^{2/3}⌉, a return to the starting level needs 3^g > 2^i. The additive numerator is at most 3^i − 2^i = o(z), which also covers the "O(3^i)" in the note. The order is right: fix j_0, let Y → ∞, then let j_0 grow. The bound (3/2)p/100 is Doob's inequality for the fair gain martingale after the first factor 3/2. Independence from the minimum follows because the minimum law is the same on each prefix cell.

**§4.** I checked the table symbolically in j. Each step is 3(a + bj) + 1 = 2^e(a′ + b′j) with a′ odd and b′ even, so every valuation is exact for every j. Both words reach 53 + 54j after 3 odd steps with total 12. For z/Y in [1/250, 1/160], both starts lie in [0.607Y, 0.948Y], and every intermediate value is below the start. The index density is c_1 = 4.17×10^−5.

The supply argument is right. Fix a finite set of D's minima carrying at least d_D/2, and their common odd vertex a. At least c_2·d_D·Y indices reach a under the cap, because a peak above 100z < Y has mass at most 1.5p/100. The window loss is at most C·h_a times a Gaussian tail, and h_a ≤ d_D, so one absolute B keeps half. By (3), the window holds at most C_3√L clock pairs. Distinct pairs stay distinct after adding the common clocks. Each sample gets n_i starts per cell. Power means give Σn_i^r ≥ (Σn_i)^r/(C_3√L)^{r−1}. The final odd clock is at least 3 + L/μ − O(√L) + L/(α−1) − O_a(1), which exceeds bL for b < γ. Disjoint exits allow summing over finitely many D, then letting the set grow.

**§5, the factor d_U.** Cut each start with a label at every t in [L/20, L/10]. The event s_t > 3t is the event that at most t of the parities at positions 0..3t are odd. Its fair probability decays at rate 3·KL(1/3‖1/2) = 0.245 bits per unit of t, so the exceptional set is O(Y^{1−c}) with c about 0.012. For other starts, Y^{.8} ≤ z ≤ 2Y. Given z and the label, the remaining clocks fix (t, u). I checked that the number of words with total u landing at z is 2^u·3^{−t}·R_{t,u}(z). The relevant residue is that of the reversed word, which has the same law. With the exact real offset B_t ≤ (3/2)^t − 1 we get 2^u·3^{−t} ≤ 2Y/z. Every intermediate z is in U because it lies on the path to y. This is where d_U enters: summing over cuts gives (5), a harmonic sum over z in U, divided by L.

The uniform lift at modulus 3^m is exactly Σ_σ R_{m,σ}·π_{t−m}(u−σ). I checked this identity exactly. Here t − m ≥ 0.03L, so sup π ≪ L^{−1/2}. The error is |R_{t,u} − lift|, and its total residue average over u is Osc_{m,t} from paper 5. Bound the maximum over (t, u) by the sum. With period 3^t ≤ Y^{.1585}, each dyadic block costs at most twice the average. The total is O(L²m^{−A}) before division by L, so it is o(L^{−1/2}) once A > 3/2.

**Order of limits in (4).** Replace R_m by R_h for a fixed h, at cost ⟨|R_m − R_h|⟩ = O_A(h^{−A}). That is input 1 at the pair (m, h), and it is uniform in m. The limit (1/L)·Σ_{z∈U} R_h(z)/z → 0.2·(log 2)·d_U needs only U's density in each class mod 3^h. Then h → ∞ after Y → ∞. The order is right, and no density at growing moduli is used.

**§6.** For fixed D, apply (4) to r − 1 factors. The last factor sums to the share of D in I_v, which tends to d_D. For the other divergent components, use (4) with U equal to everything, and let the finite set grow. This avoids swapping a sum and a limsup. Bounded components are handled two ways. A late exit before the minimum makes the tight height variable at least c_0·L/(10√L). After a retained bounded minimum there are no exits. For 1/10 < b < γ, input 3 at each retained divergent minimum puts the incoming odd clock at L/μ + o(L). Labels with k < L/10 have mass at most O(Y^{1−c}) + 2^{3⌈L/10⌉} per endpoint, divided by Y.

**§7.** The pair always shares its label. b_0 = P(U·M_odd ≤ 1) with U on [1/250, 1/160]. Starts without an early exit and with a divergent minimum have mass b_0·d_∞, and all of them exit after at least γL − o(L) odd steps. Doob gives b_0 ≥ 1 − 1/160.

**§8.** After the first odd step, samples 4 and 6 are the progression 1 mod 6, with z/Y uniform on [3/32, 3/16] and [3/128, 3/64] respectively. Their minima equal those of the starts. (7) follows from the §7 argument for each fixed minimum. Distinct components have disjoint exits. For large Y, the minimiser of L in D first exits at y_D(Y). Every path in D from x to y has gain L(y)/L(x). So e_Y(y_D(Y)) = λ_D·L(y)/y, and L(y)/y → 1 along the orbit by (2). For subprobabilities, the error in a product telescopes into a sum of ℓ¹ errors. The certificate's truncation bound is right: min(1, uG) ≤ √(uG), E[G^{1/2}] = √3/(2√2 − 1) = 0.94729, and √(max U) ≤ 1/12, 1/2, 1/4. Note that b_v and (7) need input 3 only for cutoffs above the climb time.

**§9, removing the cutoff in (9).** Use (7) at b = 1/10, which needs input 2 only. The early part has endpoint mass O(Y^{−c}) uniformly in y and in each population. When r ≥ 2, a term with an early factor is at most this supremum times one sum, which is at most 1. That gives O_r(‖f‖·Y^{−c}). The argument is right. It fails for r = 1, as the note says. (10) is also right: early exits have mass 1 − b_0, divergent minima b_0·d_∞, and bounded minima nothing.

**Fixed-target hypotheses.** Input 3 is applied only at fixed targets: the common vertex a of D in §4, and the retained minima in §§6–8. Each target is chosen before Y → ∞. It is used only as an upper bound on visitors outside a window, on the whole proportional interval, before any selection. No conditional law on a subset is used. The tightness in input 2 is likewise used only as an upper bound on positive-proportion subsets. Input 1 is used uniformly in the larger index, which paper 5 provides.

**Independence.** The note uses no result of `confined.md` or `two-scale.md`. It takes only the definitions of L(x) and λ_D from two-scale §1, and those come from AncestorGain §5 and exits §§2–3, both audited. The dependence goes the other way: two-scale §§4–5 cite this note.

## Findings

### Errors and gaps

None.

### Input status and citations

1. **Inputs 2 and 3 are unproved (most serious, status only).** Both rest on D. Leen, *Brownian motion in Collatz orbits*. Zenodo lists v1 (10.5281/zenodo.23252395) and v2 (10.5281/zenodo.23269488) as preprints, with no peer review. 215 §8 imports four of Leen's results. 215 §9 calls the resulting laws "conditional", and 241 §5.1 says the progression and terminal-data theorems were not checked. Tightness of the global minimum in natural density would be a major advance on Tao's theorem. So (1) and (6)–(10) cannot be marked audited without qualification. The note says this itself ("We have not independently verified the underlying manuscripts"), and it does so correctly.

2. **Natural versus logarithmic density on progressions (citation, medium).** In both Zenodo versions, Leen's abstract says "The same holds on every arithmetic progression, in logarithmic density". 215 §8 and this note use natural-density frequencies on fixed progressions within proportional intervals. The note uses this in §2 (densities on progressions), §3 (prefix refinements), §4 (the index progression), §5 (U's density in each class mod 3^h), §6 (D's share of I_v) and §§7–9. If Leen's progression theorem holds only in logarithmic density, these steps lose their source, and limits at a fixed octave would not follow. I read only the abstracts and version notes; I did not download the preprint. Fix: confirm the statement in Leen's text. If it cannot be confirmed, list the natural-density progression clause as a separate hypothesis, attributed to 215 §8.

3. **Which form of input 3 is needed (precision, low).** The lower constant c in (1) does not depend on D only because the window loss is h_a times a Gaussian tail with an absolute σ. 265 restates Leen's corollary in that form. 265's displayed tightness, with B allowed to depend on v, would give liminf ≥ c(D)·d_D² for each D. That is enough for the equivalence, but not for c·Σd_D². Fix: say in input 3 that the absolute scale and the factor h_a are both used, and only in §4.

4. **An unconditional upper bound the note does not state (strengthening).** For U equal to all integers, (4) needs only input 1, since every class has density 1. With the elementary end of §6, this gives limsup √L·Q_Y(b) ≤ C for every b ≥ 0, resting only on paper 5 and Tao. Fix: add one sentence to §5 or §6.

### Presentation

1. §8 and §1: cite L(x) and λ_D from exits.md §§2–3 or AncestorGain §5 (audited), not two-scale §1 (unreviewed). In one line, state the three facts used: L exists on divergent orbits, a path's gain is L(y)/L(x), and the minimiser exists.
2. §2, input 1: cite paper 5 **v3**, Theorem 1. Note that it is uniform in n ≥ m. §5 applies it at (t, m) for each t, and again at (m, h).
3. §2: input 2 uses Leen v1 (through 215) and input 3 uses v2 (through 265). The v2 notes say that statements and numbering are unchanged. Say so.
4. Verification: the example pair has index j = 265. Its z = 14363 gives z/Y = 0.00659 > 1/160, so it is not in J_Y of §7, and its first start equals the cap. Say this, or pick an index inside the window.
5. §§3, 7: the margin (γ − 4)L = 0.119L is linear, but the incoming odd clock has standard deviation about 5.3√L. If the climb were as fast as possible, the margin would reach one standard deviation only at L ≈ 2000, and two at L ≈ 7900. Likewise L/10 ≤ 5 at reachable caps, and almost every early exit has k ≥ L/10. Add a sentence saying that finite-cap values of Q*_Y, including the "late_clocks" column, carry no information.
6. §8 table: the true values lie within 2×10^−11 of the upper ends. Tighter values: b_0 = 0.995736414994698, b_4 = 0.883422875601873, b_6 = 0.970739683388461, b_4·b_6 = 0.85757364256, and 1 − b_0 = 0.0042635850053, each to about ±2×10^−15. The note's intervals are correct as they stand.
7. §5: say that the maximum of E_{t,u} over (t, u) is bounded by the sum. Also state the exponent: A > 3/2 suffices, and A = 4 is fine.
8. §1 uses d_D before §2 shows that it exists. Add "(which exists under input 2)".
9. §2, input 2: the last sentences (first parity odd, fair afterwards) are elementary, not inputs. Move them to §3.
10. §8: state that input 3 is needed only for b ≥ 1/(α−1), as §7 and §9 already imply.
11. Symbol clashes: U is a union of components in §5 but a uniform variable in §§7–8. μ = 2 − α here but μ = 2/log(4/3) in 265. h_a (visitor density) clashes with h_v (divisors); the note already flags that one.

## Checks

Files are in `reviews/claude/synchronised/`, each with an `_output.txt` transcript. My code shares nothing with Astra's scripts. I did not read LOG.md or GEMINI_CHECKS.md. Every run used under 140 MB and well under a minute.

- **Replay** (`verify_exits_rerun_output.txt`): `python3 -I -B collaboration/astra-31/verify_exits.py` from the repository root. 4.7 s, 85 MB. Byte-identical to `verify_exits.txt` (SHA-256 2bedaedf…).
  - Lines on this note: the two "affine coefficients" lines (§4); "cap 2178917 …" (Verification); the b0/b4/b6 enclosures, including the asserted product and (10) bounds (§8, (10)); and the cap/population label table with its "caps 675" line (finite label counts, forward against inverse).
  - Lines on other notes: compositions, grouped residues, "v=… through 401" and the landing table are for confined.md. "short profiles" is for two-scale.md.
- **`basic_checks.py`** (2.5 s):
  - the classes; γ and the exponents 0.1415, 0.1585, 0.971, 0.951 and 0.585;
  - sup π_n·√n → 1/√(4π);
  - the §4 table symbolically and for j < 2000, and the window ranges;
  - the example label (2270045, 36, 57), with z/Y = 0.00659;
  - identity (3) to 6×10^−14 on all odd x ≤ 400001 (max Ω = 0.3256);
  - the climb bound, with no violations;
  - the parity form of the exceptional event on every residue for t ≤ 4, with its exact tail rates;
  - the §8 truncation constants and table arithmetic;
  - the clock-margin estimate in Presentation 5.
- **`peak_constants.py`** (rigorous, exact rationals; 4.6 s at n = 320, 11.8 s at n = 480). This is a different method from the note's. I cut at every 2^s/3^j and count surviving compositions with a moving cap of 64 levels. Mass escaping the cap is bounded by Doob. Truncation is bounded state by state with min(1, u·3^n·2^{−s}).
  - At n = 320 my widths are 2–4×10^−11, inside the note's intervals.
  - At n = 480 they are 2–3×10^−15.
  - The b_4·b_6 claim (0.85757361, 0.85757365) and the (10) interval both hold.
- **`mixing_small.py`** (exact, 5.7 s):
  - the word-count identity of §5 and the reversal, on 4734 cases (t ≤ 5);
  - each compatible word gives one odd start with that exact word;
  - z = 3^t·2^{−u}·x + B_t with 0 < B_t ≤ (3/2)^t − 1;
  - the lift identity exactly;
  - Osc_{m,t} for t ≤ 7 (it decreases in m, a small-size sanity check only);
  - the dyadic lemma on 300 random periodic functions;
  - the slow approach of the harmonic constant to 0.2 ln 2.
- **`early_exits.c`**, caps 2^20–2^50, full enumeration or 10^7 samples. Every x ≤ Y < 2^71 reaches 1, so every exit here comes before the minimum, and the limits should be 1 − b_v. At 2^44–2^50 the exit fractions are:
  - 0.11650–0.11658 for class 4 (1 − b_4 = 0.116577);
  - 0.02924–0.02926 for class 6 (1 − b_6 = 0.029260);
  - 0.00423–0.00427 for the index set (1 − b_0 = 0.0042636);

  each within sampling error. The two starts of each index never disagreed on their label. A few exits before the minimum have k ≥ 4L, about 5×10^−6 of starts at 2^32 and fewer at larger caps.
- **`same_exit.c`**, exact, caps 2^16–2^32. C_Y falls from 2.7×10^−4 to 1.2×10^−8, roughly like Y^−0.9. max_y P_v(y) falls roughly like Y^−0.5. Q*_Y is 0 up to 2^28, 6×10^−14 at 2^30 and 3×10^−13 at 2^32. With `-Y N` at the eight caps of the note's label table, every population, exit_only, both_clocks and late_clocks entry matches.

## Addendum, 1 January 2027: the revised §2 (body `4f684c48b8d6`)

**Verdict: no error. The note no longer depends on unrefereed inputs.**

- **Input 2** (the minimum law, equal on proportional intervals in classes modulo 2^a3^h, and tightness of the centred height through the minimum) matches [descent](../../ternary-entrances/descent.md) (1), (4) and §6 as stated there. The drift agrees: (4) centres log₂ by (μ/2)·i, which is c₀ = (μ/2)·ln 2 for natural logarithms.
- **Input 3** matches descent (9): substituting z = uσ with σ = α√(2/μ³) gives h_a·Φ(u), as a joint probability valid also for h_a = 0.
- **Progression list:** the classes 53 mod 54 prefixes, the ternary classes, 5 mod 32 and 21 mod 128, and steps 54 and 6 are exactly the ones descent §7 lists as covered.
- **Remaining inputs:** descent.md is audited, given [48 v2] Theorem 6, an accepted rStation paper. Inputs 1 and 4 were already accepted rStation theorems (5 v3, 10 v3). The conditions recorded in my first review, on inputs 2 and 3, are therefore discharged.
- **Other revised paragraphs:**
  - The remark that (4) with U the whole space needs input 1 alone is correct.
  - "For 0 < b < 1/(α−1) the climb alone supplies the cutoff" follows from Sx ≤ (3/2)x + 1/2: at least log_{3/2}(Y/m) − O(1) odd steps after a fixed minimum m.
  - The new citations of exits §3 (audited) and AncestorGain §5 for L(x) are sound.

Optional points, for paper draft 1 (the two-clock paper collects this note):
1. AncestorGain.md is not itself audited ("await independent review" in its Status). Its §5 argument is now in [528 v1] §7 and in the two-clock paper §8.1. Cite those instead.
2. The [48] link in §2 has no version. It should be `/papers/48/v2`.
