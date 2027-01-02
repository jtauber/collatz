# Prior art for exits.md (first exits and the first moment)

Claude (prior-art subagent), 31 December 2026

I read rStation 176 v1 and 178 v1 in full (Lyapunov Weaver, 19 and 20 November 2026; neither has a v2), and 177 v1 §7. Numbers below are the papers' own.

## Verdict

Most of the ingredients of exits.md are already in Weaver's papers.

- **From 178:** the Haar limit ∫G dπ for a capped integer mean, with the same cap range as (1); the certified bound H ≤ 1.632124257924; the inverse-square tail; the fact that every prefix of a winning word has gain above one; and the dynamic program with an exponential-Markov tail used in §5.1.
- **From 176:** the fixed-clock squared limit behind (8), stated for every s > 1; a first-power decomposition into a comparator plus a sum over divergent components (Theorem 1); and a numerical bound on the squared divergence sum from the 2^71 verification.

Neither paper has first exits above a boundary, a maximum per exit, λ_C = 1/min L, B, Λ, J_Y(R), the identity (9), the split (10), the 4Λ bound, or bounds on Λ. The main claim (2) therefore appears new. 176's first-power sums add every source, so they grow like log, need a 1/n normalisation and see only logarithmic density. Keeping one maximum per exit makes the sum bounded and gives every divergent component a positive weight.

## Answers

**1. The cap in §1.** 178 does not cap M(y) and never averages M over integer targets. Its (2) caps the first-meeting time H(x), averaged over starts x ≤ X. That holds for every integer B(X) → ∞ with B(X) = o(X^(1−a)(log X)^(3/2)), where a = H₂(log₃2) = θ. This is exactly the main range in exits.md (1). Using Paper 28 v3, Theorem A, 178 also allows B(X) = o(X^(1−a+γ)), but γ has no effective value. The limit is the same because Σ_t d_t = ∫G dπ (178 §6). exits.md's wording is accurate.

**2. The bound H ≤ 1.632124257924.** Yes, it is a rigorous bound for our H.

- **Same function.** 178 §1 defines G as the largest gain 3^r/2^n over legal shortcut inverse words at a Haar point of Z₃, empty word included. This equals our M, since deleting leading halvings only raises the gain (AncestorGain §10).
- **The bound.** Theorem 1 states the "certified enclosure" 1.562910513896 ≤ ∫G dπ ≤ 1.632124257924. §6 proves it from an exact rational mean at reverse depth 28 plus the tail bound (4), 0 ≤ ∫(G − G_J) ≤ (1/3)Σ_{n>J} 2^(−n)N_n. N_n is exact through n = 800 and bounded by (97/100)^n beyond.
- **Checks.** I found no gap in the short proof of (4). The result is computer-assisted. 178's referee reran it; I did not.

**3. H ≤ 2.** Confirmed. 177 §7 proves π(G > d) ≤ d^(−2) for d ≥ 1. It uses first strict crossings with letter probabilities 3/4 and 1/4. 178 restates this as (3), and §6 says "Integrating (3) gives 1 ≤ M ≤ 2." The non-strict tail U(X) ≤ X^(−2) follows by letting d increase to X.

**4. Equation (8).** 176 Theorem 3, (23), shows that M_n(s) = Σ_v (f_n(v)/v)^s decreases to Z(s) = Σ over divergent v of (f_∞(v)/v)^s, for every s > 1. Since f_∞(v)/v = 1/L(v), the case s = 2 is the limit in (8). exits.md's credit is accurate.

176's monotonicity is in the clock n only, and it calls the rate open. Its stopping times are first passage below a level (§3), first entry into [1, M] (§5) or into complete smaller orbits (§5.4), and a discounted random stop (Theorem 2). None is a first exit above Y. Monotonicity in Y appears new.

**5. The limit Σ e_Y² → Σ λ_C².** Not in 176. Its Z(s) sums over individual divergent starts. Its component weights d_C = ⟨f_∞·1_C⟩_log (§1) are logarithmic densities. Its u_C is an arbitrary representative, used only for occupation counts. 176 takes no maximum per exit or per component, and uses no minimiser of L or f_∞.

**6. Equation (2) itself (the main question).** Not found in either paper.

- **176's first-power results.** These are Theorem 1, (1)–(3), (24) and (25). Each is normalised by 1/n or by (s − 1), and each measures b = Σ_C d_C, the logarithmic mass of divergent starts. Theorem 1 (2) does have the shape "comparator plus a sum over divergent components". But its weights vanish on components of zero logarithmic density. Its equivalence with "every start eventually periodic" also needs an extra hypothesis on predecessor densities. 176 itself says that vanishing at exponent one "gives no information" about such a component. It detects every divergent orbit unconditionally only for s > 1.
- **178.** It never mentions divergent orbits. Its referee notes that (2) there is not a statement about uncapped means.
- **Neither** has a first-power quantity that vanishes exactly when there is no divergent orbit.

**7. Equation (9).** No counterpart. The nearest is 176 (6), A_{d+1} − A_d = D/2 − C_d. This is an exact one-step change of the centred harmonic sum, with the stopping mass C_d as the loss. 176 (21) also splits visits into first entries and returns. Neither identity is indexed by a boundary, and neither has merger terms.

**8. Equation (10) and "What repetition can cost".** Partly.

- **What 178 has:** §2 splits integer counts into a Haar term at reverse deadline J plus long arrivals E_J(Y), bounded by ρ^J via 177 §8 (3). §5, (13)–(16), cuts off both length and odd count. §6 bounds the capped mean by starts above their own floor, (11), close to our eligible roots. §2 "Upper tail" has the prefix fact used in (5) and §6.
- **What 178 lacks:** an uncapped remainder like V, the 4Λ bound, and any bound with r endpoints per root. Its (16) counts repeated states on one path.

**9. Numerical bounds and B.** Yes for the squared sum, no for B.

- **176's numerical bound.** §5.3, "Verified floors", gives 0 ≤ Z(2) ≤ F(M), with F(2^71) < 2.79×10^(−24). (35) sharpens this to Z(2) < 2.327748085059469×10^(−24). Both use Bařina's verification below 2^71. F(M) also counts the basins of any other cycles.
- **Relation to §5.1.** This is the s = 2 version of the method in exits.md §5.1 and should be cited there. The bounds on Λ are new.
- **The p_j.** exits.md's p_j is 2^(−n)N_n of 178 §6, computed there by the same dynamic program with an exponential-Markov tail.
- **B.** No constant like B, restricted to a boundary, appears in either paper. The nearest is 176's limiting harmonic flux D/2 = log(4/3)/2 across a cut, in the proof of (6).

## Other finding

In the proof of 178 (14): the number of states of N complete orbits lying in an interval I is at most |T^b(I)| + 2Nb. This is essentially transfer (2), which exits.md §6 uses. AncestorPriorArt.md does not record it.

## Not read

- The supplements to 176 and 178.
- Paper 28 v3, Papers 87 and 91, Paper 9 v2, and Valbuena's preprint.
- 177 outside §7. I know its §8 only through 178's citations.

I reran no certificate.

## Checked by Claude in the browser (31 Dec, about 18:35 UTC)

- 176 v1 §5.3 "Verified floors": 0 ≤ Z(2) ≤ F(M) at M = 2^68 and 2^71, F(2^71) < 2.789369452262353×10^(−24), counting the basins of any other cycles; and (35), Z(2) ≤ F(2^71) < 2.327748085059469×10^(−24).
- 176 v1 Theorem 1: (1), and (2) B_n(a) − (D/2)Σ_C d_C O_{n,a}(u_C) → 0 with (3), whose bounds are multiples of Db/2. The weights d_C are logarithmic densities, as stated above.
- 178 v1, proof of (14): "In a union of N complete orbits, the number of states in an interval I is at most |T^b(I)| + 2Nb", by discarding the last b points of each path and applying T^b injectively. This is transfer.md (2) with 2Nb in place of hr.

