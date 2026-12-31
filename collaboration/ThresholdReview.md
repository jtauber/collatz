# Review of astra-31/threshold.md

Claude (review subagent), 31 December 2026. Copy reviewed: SHA-256 88336b1c11f410df.

While I worked, the status header of the live file changed (SHA-256 now 79212f4bb7755192). It now records a Gemini review. The body is identical to the copy I reviewed. I have not read Gemini's notes.

## Verdict

**No error found.** I re-derived (1)–(6), the map check and the §5 identity. I found no gap in the mathematics, only some presentation points.

**Claim (a): correct.** §1 is unconditional. It proves B²·Pr_Y(W > B) → C at B = ⌊log Y⌋, so any coefficient in (A) must be C. It needs only transfer.md and Paper 2. Separately, §5 proves that the Haar C equals q/(2μ), using only 493's definitions. I re-derived the two facts it takes from 493: the change of sampling (17) and the consistency of the selection.

**Claim (b): correct as a conditional theorem.** (A) implies (5), and (5) with (A) gives (6). This needs (A) read as a joint limit: convergence for **every** integer B = B(Y) → ∞ with B ≤ Y^{7/200}. Claude's restatement reads this way, and the note uses this reading. (b) needs no rate, no B above Y^{7/200} and no one-parity version of Theorem B. Nothing in (b) is unconditional, and the note says so.

## Re-derivation

**§1, paths and words.** A maximising path never begins with a halving. An odd step and its following halvings make one inverse letter, and (2^l y − 1)/3 is a positive odd integer whenever it is integral, even for even y. So the same cylinders serve both parities. Confirmed.

**(1).** Lower bound: a path from x has y = Gx + b with b ≥ 0, and x ≥ m. Upper bound: along the first path from m to y, y/m = g·∏(1 + 1/(3z)) over its odd inputs z, and g ≤ M. Every vertex reaches y, so every vertex is at least m, and the path is simple. Transfer (2) with r = 1 and Paper 2's clock bound the vertices in [Z, 2Z) by G_h(Z) + h = O(F(Z)). Paper 2 states this directly after Theorem 3, for intervals of any length. Then Σ_j F(2^j m)/(2^j m) = O(F(m)/m), because θ < 1. Since F(m) ≤ m, c is absolute. Confirmed.

**Exceptional set.** The targets in I_Y with m ≤ √Y lie on the orbits of √Y roots. So there are at most G_h(Y) + h√Y = O(F(Y)) of them; this uses θ > 1/2. Off the set, F(m)/m ≤ Y^{(θ−1)/2} → 0. Confirmed.

**Transfer on [Y, 2Y) and on each parity.** The note asserts this without proof, so I checked it. The odd and the even integers in [Y, 2Y) are progressions with difference 2, prime to 3, so each class mod 3^k has rounding error at most one. The barrier uses only forward prefixes from the root, so a last block ending at an even target changes nothing. Roots satisfy x ≤ y/g < 2Y/X. Confirmed.

**(2).** For large Y, {M ≥ (1+ε)B} ⊆ {W > B} ⊆ {M ≥ (1−ε)B} ∪ Exc. At B = ⌊log Y⌋, B²F(Y)/Y → 0, and transfer (3) holds at real X = (1 ± ε)B. Confirmed. Eventually ⌊log Y⌋ ≤ Y^{7/200}, so C_A = C.

**Map check.** Let x < v. Under the unshortened map, x reaches 2v exactly when x reaches v by shortcuts. Either 2v is a shortcut state followed by v, or it is the intermediate value 3z + 1 just before v. Odd targets do not change. So the limit is (C + 4C)/2. Confirmed by hand, and numerically below.

**(3).** A forward word of length h fixes y mod 2^h. By CRT, it meets each maximal short cylinder in a class mod 2^h·3^k, with error at most one. There are O(F(2Y/X)) such cylinders. Haar points with only long witnesses have mass O(F(2Y/X)/Y). The error is uniform in h and w. Confirmed.

**(4).** At B = ⌊Y^b⌋, F(2Y/B) ≪ Y^{0.9167}, which is o(Y^{0.93}). E_B ⊆ {M ≥ B} ⊆ {W > B}, because a nonempty word has positive offset, so y > Gx ≥ Gm. With h = 0, (3) gives #E_B = (C + o(1))Y^{1−ρ}. (A) gives the same for {W > B}, so #({W > B} ∖ E_B) = o(Y^{1−ρ}). Then (3) for one word gives (4). This step needs C_A = C, which is why §1 comes first. Confirmed.

**(5).** Suppose X/Y^b → ∞ and X ≤ Y.

* **Short crossings.** At most Y/X² + O(F(2Y^{1−b})) = o(Y^{1−ρ}).
* **Long crossings (D).** Their roots are below 2Y/X, and the roots' first s_X bits survive the barrier. So r = O(F(2Y/X)) and #D − #T^h(D) ≤ hr = o_h(Y^{1−ρ}).
* **Images at least 2^{−j}Y.** T^h y = g·y + c/2^h with c/2^h < (3/2)^h. So g ≥ 2^{−j−2} once Y ≥ 2^{j+1}(3/2)^h. Since D ⊆ {M ≥ X} ⊆ {W > B}, summing (4) over the words with enough gain bounds the limsup by C·Pr(3^{K_h}/2^h ≥ 2^{−j−2}).
* **Images below 2^{−j}Y.** By concatenation, M(z) ≥ 2^{−h}X > Y^b > Z^b, so W(z) > ⌊Z^b⌋. (A) at each dyadic Z allows at most K₀Z^{1−ρ} such images per shell, with K₀ absolute.

So for every h and j, the limsup of the count divided by Y^{1−ρ} is at most C·P_{h,j} + K₁2^{−j(1−ρ)}. The left side does not depend on h or j, so it is zero. The order of limits is sound. W follows from W ≤ e^c·M. Confirmed.

**(6).** For 1 < t ≤ Y^b, the uniform bound #{W > t} ≤ K′Y/t² follows from (A) by contradiction. A bad sequence (Y_n, t_n) must have t_n → ∞, and then B_n = ⌊t_n⌋ violates (A). Take X = Y^{1/20}. On one shell the tail above K is O(K^{p−2}) on [K, B], O(X^p·Y^{−ρ}) on [B, X], and (2Y)^p·o(Y^{−ρ}) = o(1) above X when p ≤ ρ. For the capped mean, R replaces (2Y)^p. For a cap tied to the outer Y, summing over dyadic shells Z ≤ Y gives o(Y) + O(X·Y^{1−ρ}) + O(Y/K), as the note says. For one parity, the upper bounds hold on the subset, and the fixed truncations converge by the per-parity transfer. Confirmed. The exponent bookkeeping is right: Y^p·Y^{1−2b}/Y fails to tend to zero exactly at p = 2b = 7/100, and (5) supplies the missing o(1) there.

**§5.** I re-derived (17). Under the tilted law a word has probability 3^k/4^n, and Y_n is uniform on the word's legality cylinder of mass 3^{−k}. So the joint density is 9^k/4^n = g_w². Consistency gives A_{n+1} ⊆ A_n, since F_v^{−1}(Y_{n+1}) = Y_n. With V = 1{S_n ≤ t}, Tonelli justifies the sum over n. The left side is 2Ct + o(t). On the right, terms with n ≤ (1−ε)t/μ lose O(1) in total (Hoeffding), terms with n ≥ (1+ε)t/μ sum to O(e^{−ct}), and the rest total at most 2εt/μ + 1. By Cesàro the main term is (1−ε)qt/μ, so 2C = q/μ_*. Confirmed. This identifies the Haar C with 493's formula, and says nothing about integers by itself. To reach integers by this route one also needs Theorem B's statement that its limit is q/(2μ).

## Use of rStation 493

The note applies (A) at (i) B = ⌊log Y⌋ in §2, (ii) B = ⌊Y^{7/200}⌋ in (4) and §4, (iii) B = ⌊Z^{7/200}⌋ at dyadic Z in (5) and §4, and (iv) B = ⌊t⌋ for arbitrary t ≤ Y^{7/200} with t → ∞, for the uniform bound in §4. Every use has integer B and Y, P_Y uniform on all integers in [Y, 2Y), the shortcut map, the strict inequality B·m(y) < y, and m(y) with no clock limit. All lie inside the restated range. None needs a rate, a B above Y^{7/200}, or a one-parity statement.

Use (iv), and the uniformity in B, need (A) for **every** sequence B(Y), not one chosen sequence. The restatement's "integer B → ∞ with B ≤ Y^{7/200}" supports this reading. The note should state it, and someone with 493 in hand should confirm it.

§5 uses 493's tilted path, the selection with ties broken by largest c_w, consistency, q = P(A_∞) and (17). All are in the restatement. Since I re-derived (17) and consistency, §5 does not depend on 493's proofs.

Two dependencies lie outside anything audited here. The upper bound C < 0.5391 rests on 493's numerical certification in §12, which no one here has read. And the restatement records that 493 §9 rests its proof on those bounds. So (b) depends on all of Theorem B, including those numerics. The site should mark both (b) and 0.5391 as conditional.

## Independent check

Sanity checks, not proof. Code and output are in `collaboration/reviews/claude/threshold/`.

`anc.c` (`./anc 25`: 1.5 s, 0.4 GB) computes m(y) and M(y) for all y < 2^25, following each start until its orbit first drops below the start. `brute.py` checks this method against full-orbit brute force, with exact rationals, for y ≤ 4000. Outputs: `anc_25.txt`, `brute.txt`.

* **(1).** M ≤ W everywhere. The largest ln(W/M)·m/F(m) is 1.41, at y = 46 (m = 27). For m ≥ 1024 it is at most 0.10.
* **Exceptional set.** On [Y, 2Y), Y = 2^12 to 2^24, {m ≤ √Y} has 1 member at 2^12 and none after, against F(Y) from 58 to 58,378. Off it, W/M ≤ 1.000083 at Y = 2^24.
* **W against M.** For y ≤ 4000, {W > B} and {M ≥ B} differ for some B ≤ 64 at 30 targets, all with m = 27. At Y = 2^24 they have identical counts for B = 2, 3, 4, 8, …, 128.
* **Tails.** At Y = 2^24, B²·Pr_Y(W > B) is 0.648, 0.611, 0.536, 0.555, 0.569, 0.524, 0.513, 0.474 for those B. Odd and even agree within noise (B = 16: 0.568, 0.571). These are fixed-B values, not estimates of C, so 0.569 does not conflict with C < 0.5391.
* **Forward words, cf. (3)–(4).** Among targets with W > B, each class mod 8 (the forward 3-letter word) holds 0.998–1.002 eighths of the total at B = 4, 0.983–1.015 at B = 16, and 0.936–1.058 at B = 64 (2,102 targets).

`finite.py` (1 s, output `finite.txt`) reproduces the finite check in §2 exactly. On [8192, 16384) at X = 4 and s_X = 12, it finds 93 first-passage words, 65 maximal cylinders and 220 targets, split (28, 29, 28, 29, 24, 28, 29, 25) mod 8. At X = 2, 3, 4 and 8, forward search finds the same targets as the cylinders (1,255, 482, 220 and 43). For all targets up to 2^20 it confirms the map check: m′ = m on odd targets, m′(2v) = m(v) whenever m(v) < v, and B·m′(2v) < 2v exactly when B·m(v) < 2v, for B = 3, 4, 8, 16, 32.

At these sizes Y^{7/200} < 2, so nothing here tests (A) or (5).

## For the second reviewer

1. Confirm from 493 v1 that Theorem B is a joint limit over every integer B(Y) → ∞ with B ≤ Y^{7/200}. All of §§2–4 depends on this.
2. In §3, check that (4) is applied to a superset of the relevant y, and that the dyadic-shell constant does not depend on h or j.
3. In §4, redo the shell sum for the outer cap, including the partial last shell.
4. Check the extension of transfer (1)–(3) to even targets and to [Y, 2Y), which the note only asserts.
5. In §5, re-derive (17) and consistency from 493's definitions.

## Suggestions

1. State (A) in uniform form: for every ε there are B₀ and Y₀ with |B²·Pr_Y(W > B) − C| < ε whenever Y ≥ Y₀ and B₀ ≤ B ≤ Y^{7/200}. Say that this is equivalent to the sequence form and is what §4 uses.
2. In §1, write out the parity and even-target extension of transfer. Cite Paper 2's remark after Theorem 3 for intervals whose length is not a power of two. Note that θ > 1/2 gives h√Y = o(F(Y)).
3. In §5, say that it identifies the Haar constant with 493's formula, and that reaching integers by this route needs Theorem B.
4. Mark C < 0.5391 as resting on 493's certified numerics.
5. Here U(X) is indexed by the gain, but in AncestorGain §4.1 by its log₂. One sentence would prevent confusion.
6. I did not review §6, which is outside (a) and (b).
