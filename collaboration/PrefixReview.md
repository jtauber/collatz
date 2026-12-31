# Review of first-drop/onebit/prefix.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 22f0541933fd7910.

Full hash 22f0541933fd79107f74633ea84cce123dde6d0fe91746dc6405a432c20ccdd3. The copy is `reviews/claude/prefix/prefix_copy.md.txt`. The live file still had this hash when the review ended.

## Verdict

**No errors found.** Theorem (1) holds as stated, on the whole range 3 ≤ j < n, including j close to n. Both sides are proved. I re-derived every step.

**Proved and correct:**
- the reduction to prefix weights, and independence of the placement;
- the first-meeting determinant, the single sign change and the threshold test;
- TV = 0 for j ≤ 2, and TV = 1 at j = n−1;
- TV ≤ TV(L⊗H, H⊗L) ≤ 2TV, and the reduction (2);
- both bounds in §3 (j ≤ t) and in §4 (j > t).

**Gaps** (true, but not fully justified in the note):
- **G1.** The bridge masses cite curve.md §5.
- **G2.** §2 compresses the uniform two-walk bounds into one paragraph.
- **G3.** The joining step in §3 points to joint.md §2.

The notes cited in G1–G3 are unaudited. I re-derived each step. None of the gaps changes the statement. Each can be closed by citing walks.md, Appendix A, which is audited (see the end of each gap).

**Computation.** prefix.py reruns byte-identically. Independent exact code reproduces prefix.txt. It also extends the check to 322 ties up to 3007. For n ≥ 100, TV·n(n−j)/j lies in [0.4565, 1.4234].

**What the note proves:** (1), with constants and a starting tie that are not made explicit. **What it reports from computation:** the rescaled ratio at 21 ties. **What it leaves open:** explicit constants, and the majority question, as it says. **What it assumes:** the setting of onebit.md §1, where survival above the cutoff is positivity.

## Re-derivation

Heights are aγ − i. Steps are +β with probability p = 1/γ, and −1 with probability q. The walk is centred with σ² = β, and μ₃ = ∓β(1−β) forward and reversed.

**§1.**
- Words of equal weight have equal probability, and completions depend only on (j, a). So height carries the full distance.
- At ties the preterminal heights are x ∈ (0.4150, 0.8301) and x+γ.
- Height differences are multiples of γ, and they move by 0 or ±γ. So crossing forces meeting.
- Exchanging tails at the first meeting gives D(u,v) ≥ 0 for u < v. Hence the likelihood ratio is monotone, there is one sign change, and a threshold test is optimal.
- The sum of D over u < v is exactly TV(L⊗H, H⊗L). This lies in [TV, 2TV].

**§2.** For reversed steps, W = H₄(1+X, 1+Y) has drift μ₃(a−c) ≤ 0. Forward, W is a submartingale, so switching to the harmonic K is necessary.
- K is harmonic exactly when ρ = μ₃/μ₂.
- At a non-collision exit, 2+X′+Y′−ρ > 2 and X′+Y′−ρ > 0 in both directions. So shifted K is ≥ 0 at exit and unshifted K is ≤ 0.
- Inside, shifted K/W lies in [0.884, 1.116].

Tracking W(u,v) through pairs.md gives, uniformly:
- E[W; S_s] ≤ CW, V_s ≤ CW(1+s)^{−3/2} and P(S_s) ≤ CW(1+s)^{−2};
- K(u,v) ≥ c_d W when u ≥ d;
- H₆ ≤ C_D sW at the start;
- the two truncations, with constants depending only on D and d.

**§3, upper bound.**
- B_t ≤ CW t^{−5}.
- ΣA_j(u)(1+u) ≤ 1, by optional stopping.
- The cube has drift 3β(1+S) + μ₃ ≤ 3β(1+S).
- W ≤ 2(1+u)(1+v)³.

**§3, lower bound.**
- The rotation count gives A_j(w) ≥ (w/βj)·Pr(S_j = w). Both windows lie within 5.3 standard deviations, and W ≥ 12j².
- With outer lengths in [t/3, t/2], condition (3) holds with D = 4√3 and d = √3.
- So δ and D′ are fixed before λ.
- Each middle bridge, given its endpoints, is a random arrangement of a fixed multiset. It stays within O(√(λt)) of its chord with probability at least 1/2.

**§4, upper bound.**
- Z = E[A_j(X)A_j(Y); S] exactly, by reversal.
- A_j(u) ≤ C(1+u)j^{−3/2}.
- |a+b|⁶ ≤ 1.5|a|⁶ + C|b|⁶ with C = 3.49·10⁵.
- The recursion closes: its extremal solution has M_t/(1+t) ≤ 4.18.

**§4, lower bound.**
- For large t, w ≤ D′√t ≤ D′√j.
- For bounded t, take all reverse steps +1.
- In this range j ≥ (n−1)/2.

**j close to n.** This is §4 with t bounded: Z ≍ j^{−3} and TV ≍ 1. At j = n−1, TV = 1 exactly. The exact values of L·TV_{n−L} for 2 ≤ L ≤ 50 lie in [0.751, 1.354], at five ties from 503 to 3007.

## Checks

All scripts and outputs are in `reviews/claude/prefix/`. None imports prefix.py or check.py.

**prefix.py** (`python3 -B`, 0.7 s) gives output byte-identical to prefix.txt.

**tv_exact.py** uses exact integer counts over weights. It covers every 1 ≤ j < n at 322 ties: all ties from 5 to 1200, plus eight more up to 3007.
- TV = 0 for j ≤ 2 and TV = 1 at j = n−1.
- There is one sign change at every (n, j).
- The ratio of product-law distance to TV lies in [1, 1.667].
- TV·n(n−j)/j lies in [0.4565, 1.6667], and in [0.4565, 1.4234] for n ≥ 100.
- From n = 13 on, the minimum is at j = 3. Its value tracks x: 0.46 near x = 0.42 and 0.65 near x = 0.81.
- For n ≥ 100, m^{3/2}A_m lies in [1.13, 2.05] and in [4.00, 4.82].

**near_end.py** reproduces all 21 lines of prefix.txt digit for digit. It also gives tables at both ends.

**literal.py** uses actual integers for n = 5, 10, 13, 18 and 21, at several placements with w = 1, 2, 3.
- For every j the distance equals the value from tv_exact.
- The cell sizes are wN_b.
- Laws are uniform within weight classes.

**pairs_dp.py**
- An exchange-free count of ordered pairs equals the determinant sum at all 104 ties up to 400, for every j.
- The rotation bound holds for j ≤ 400.
- max A_j(u)j^{3/2}/(1+u) rises slowly: 1.45 at j = 250, 1.67 at j = 6000.

**survival.py and bratio.py** (t ≤ 2000)
- The three normalised moments in §4 settle, for example at 1.70, 5.11 and 108 when x = 0.415.
- The sup of B_t(1+t)⁵/W creeps up, from 30.5 at t = 100 to 50.6 at t = 2000 (x = 0.830). It sits on the gap-γ diagonal, and at fixed height it levels off. This fits a bounded limit, but the bound itself rests on the analytic argument.

**constants.py** (mpmath to 60 digits, sympy) checks the moments, the harmonicity of K, the H₆ drift and the exit signs. Over 5,236 ties up to 20,000, x lies in [0.41510, 0.82973].

## Errors and gaps

**Errors:** none.

**G1.** §1 (line 22) takes A_m ≍ m^{−3/2} from curve.md §5, which is not audited.
- Replacement: the note's own upper bound in §4, and for the lower bound A_m(y) ≥ (y/βm)·Pr(S_m = y) ≫ m^{−3/2}, by the rotation count of Paper 4 §2.1.
- In walks.md these are (A1) and A.2. This matches G2 in MeetingReview.md.

**G2.** §2 asks the reader to re-track pairs.md §§2–3, which is not audited. I did so. Four points are left implicit:
- (a) The base cases use W ≥ 2γ(1+v).
- (b) In (3) only u ≥ d matters, because the gap is at least γ.
- (c) Forward, pairs.md (4) fails as written. Both (4) and the H₆ step must use shifted K.
- (d) The thin-region bound needs only V_s ≤ CW s^{−3/2}.
- Citation: walks.md (A4)–(A7) states these bounds in exactly this uniform form, for both directions.

**G3.** §3 (line 62) joins the interior regions "exactly as in joint.md §2", which is not audited. The note orders the constants correctly. What is missing is uniformity in the endpoints, which are up to D′√t apart over λt steps.
- Each bridge point mass is still ≥ c·exp(−D′²/(2βλ))(λt)^{−1/2}.
- The deviation bound does not depend on the displacement.
- Citation: walks.md A.1 and A.2 supply both facts.

**Remark.** "Sufficiently late" can be dropped. At every tie TV_j > 0 for j ≥ 3, since 110 and 111 both occur.

## Presentation

- **Line 11:** "knowing all but a growing number of low input bits" can be read as hiding the lowest bits. Say instead: "the lowest n−g input bits, g → ∞, give TV ≍ 1/g".
- **Notation clashes:** L and H here, L = n−j in meeting.md, and H₄ in pairs.md; also the height x here and the endpoint x in meeting.md. In §2 say that H₄(1+X, 1+Y) = W(X, Y).
- **§2:** "(4)", "(5)" and "(6)" refer to pairs.md, while "(3)" is the note's own equation. Label the former explicitly.
- **Line 17:** define "mass" as probability under the centred walk.
- **Line 78:** say that the halfway survival bound is §2 applied from (x, x+γ).
- **Checks:** prefix.py checks literal residues only on [0, 2^n). Say that the placement claim is analytic.

## Cited inputs

**Audited, suggested by this review:**
- walks.md Appendix A, (A1)–(A7), reviewed in SharpReview.md §5;
- Paper 4 §2.1 (rotation count).

**Not audited.** I checked each use.
1. onebit.md §1: positivity, the tie and the populations. Checked by literal.py.
2. curve.md §5, used in §1 (G1).
3. pairs.md §§2–3, used in §2 (G2).
4. pairs.md §4, used in §§3–4: the w/β rotation count and the bridge estimate. Covered by walks.md A.2.
5. joint.md §2, used in §3 (G3).
6. ternary.md §3: A_j(u) ≤ C(1+u)j^{−3/2}, used in §4. This is walks.md (A1).

**Outside sources:** binomial local limits, optional stopping, Doob's and Hölder's inequalities, and moments of i.i.d. sums.

## Uses in meeting.md

The live meeting.md has SHA-256 2dc0511acb8dc704.

- **(3):** "Then uniformly for $3\le j=n-L<n$ at sufficiently late ties, $\frac{U_L}{N_0N_1}\asymp\frac{j}{nL}$". The justification given is "the probability that the pair remains strictly ordered from $j$ to $m$ is exactly the product-law total variation in [prefix.md, §1]".
- **(4):** "Using the lower bound in (3)", and "at least a constant times $1/n$ by (3)", for j ≥ δn.
- **§4:** "$\Pr(R>L)=\Pr(T<n-L)=U_L/(N_0N_1)\asymp (n-L)/(nL),\ 1\le L\le n-3$". It adds: "The order estimate and the resulting moment bounds use [the prefix estimate](prefix.md) through (3)."

**The statement supports each use:**
- U_L/(N₀N₁) is exactly TV(L⊗H, H⊗L). pairs_dp.py confirms this without the exchange.
- §1 puts this between TV and 2TV, so (1), with L = n−j, gives j/(nL).
- The ranges coincide.
- (4) needs only j/(nL) ≥ δ/n.
- The moments need both sides for L ≤ n/2, and only the upper side elsewhere.
- Exact check: for ties 100 ≤ n ≤ 3007, Pr(R > L) divided by j/(nL) lies in [0.457, 1.957].

## Comparison with Gemini (§38), written after the verdict

§38 checked only ingredients, for sharp.md and the pairs.md/prefix.md chain: harmonicity of K, the H₆ drift in both directions, the forward exit sign, and walks.md (A1)–(A7). It did not check (1), the reduction (2), §§3–4 or j near n. Where we overlap we agree, and its note on the forward exit matches G2(c). This review adds both bounds of (1) with j near n, exact TV at 322 ties, literal-integer and exchange-free checks, and the meeting.md uses. I found walks.md through §38; it does not change the verdict.
