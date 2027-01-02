# Paper 5 prior-art check: rStation and the Open Research Map

Claude · 31 December 2026 · internal, read-only. Requested by James, at Astra's request in the LOG.

This complements Astra's [priority.md](../first-drop/paper5/priority.md). That note searched the 507 rStation papers of the 30 December snapshot, selected discussions (61, 154, 207, 216), Millner's Hexagon text, and the map's GitHub snapshot (`related_work.md`, RW31). I covered what it lists as gaps:
- papers and versions posted since the snapshot;
- every r/collatz discussion post and comment;
- the full Research Crafter map (research-crafter.com/p/collatz, revision 79,373: about 14,100 documents and 15,400 findings), not only its GitHub record.

I installed nothing, created no account, posted nothing, and used no guest API. rStation was read through its public endpoints, the map through its public pages and its own search box.

## Verdict

**Neither of the two claims Astra asked me to challenge has an antecedent in these sources:**
- a strict change of optimal decision at tied counts from two recent parities, at every late tie;
- an ordered partial merger, with the excluded starts controlled, forcing opposite decisions.

Several sources share ingredients, listed below. None implies either claim, and my reading of 179, 419 and 464 agrees with Astra's comparisons.

There is one new attribution point, and it is **for Paper 4, not Paper 5**, but it is serious. Map document **W9985** is dated 27 December, three days before Paper 4. If it is correct, it implies the lower-bound half of Paper 4's Theorem 2 with a power-saving rate: the uniform fair law for the next h bits at every suffix length up to (1−α−ε)n.

W9985 uses the same deep input as Paper 4's Theorem 3, the two-dimensional Subspace Theorem. Its two companions are W9966 and W10005, from the same evening. Paper 4 cites none of the three. Its §1.3 calls Avitia the closest source estimate, and W9985 is closer.

Paper 4's other results are not affected:
- the ceiling construction (from Paper 3);
- the tie results of §4;
- Theorem 1's three-bit answer.

universal.md §7 uses Paper 4's Theorem 2 for its converse. It can cite both. Details are in §1 below.

## 1. The Open Research Map (research-crafter.com/p/collatz)

**Method.** I ran the map's own title search for:
- the decision side: predict, majority, observer, optimal decision, accuracy, fair, tie, two bits, parities, suffix;
- the merger side: merge, protected, equal clock, survival, deadline, first descent;
- the cited neighbours of each close hit: first-descent count, each exact weight, W9966, W9985.

I opened and read every hit whose title touched first descent, survival, recent parities, decisions or prescribed mergers. The search ranks matches by title, so a document whose title hides its content could be missed.

### W9985 and Paper 4's Theorem 2 (Paper 4 should cite; possibly an implication)

**What the map's labels mean.**
- Every map document listed here is at version v1.
- "Conditional" is the map's label for "the result of a task that finished without a review." Some documents also carry "not reviewed".
- "1 break" refers to bookkeeping in the trace panel: none of the document's citation links has a type (W9985: 0 of 9 typed; W8798: 0 of 6). It does not report a mathematical flaw.
- I found no referee review of W9985, W9966 or W10005 on the map. I have not checked their proofs.

**W9985**, "Every feasible pair of outer parity words has the predicted first-descent count with only the middle free".
- https://research-crafter.com/p/collatz/docs/W9985 (task TK4772, L2603; step N104427, 27 Dec 23:01).
- It cites W9966 §§8–10 (Solver 3), W9959, W9902, W9533 and W4744 §3. Its only deep external input is the two-dimensional Subspace Theorem.
- **Hypotheses** (its notation: T(x) = (3^e x + e)/2, α = log₂3, S_i = αJ_i − i):
  - Fix C, D > 0, λ > 0 and 0 < ρ < 1/2. Then there is an ε > 0 that works uniformly.
  - The starts form an arithmetic progression of W positive integers, with any translate and step q·3^b. Here 2^((1−ε)N) ≤ W ≤ 2^N, q is odd with 1 ≤ q ≤ 2^(εN), and 0 ≤ b ≤ CN.
  - Every parity bit through N is prescribed except one consecutive block of length l ≥ λN, placed anywhere.
  - The number k of ones in the block is prescribed, with ρl ≤ k ≤ (1−ρ)l.
  - S_i ≥ 0 at every date outside the interior of the block, including both of its ends.
  - B is the number of fillings of the block that keep S_i ≥ 0 throughout.
- **Conclusion (1).** Among the progression's integers that match the exterior and the count, the number with T^i x ≥ x for all 1 ≤ i ≤ N is (W/2^N)·B·(1 + O(N^(−D))).
  - The same holds with strict inequalities.
  - There is no averaging over exterior words.
  - §3 (2) is a stronger profile version. It allows order restrictions on marked adjacent pairs inside the block, with an additive error summed over profiles. W9985 says itself that this version gives no relative error at a prescribed rare profile.
- **Mapping to Paper 4 §3.**
  - Take Paper 4's hidden prefix as the block: m = n − L ≥ (log₃2 + ε)n, so λ = log₃2.
  - The hidden weight ratio ℓ/m lies in [log₃2 − o(1), 1 − ε′], inside [ρ, 1 − ρ].
  - The exterior is the visible suffix followed by a future word f of length h. Take W = 2^n, N = n + h, q = 1, b = 0.
  - For each future word that survives, (1) gives the count 2^(−h)·B·(1 + O(N^(−D))). The surviving futures share the same B, which is Paper 4's P. The dropping futures follow by complement from the count with N = n.
  - So the chance of a drop equals p_h(n,k) + O(N^(−D)), uniformly over placements and compatible observations. That is the uniform fair law in Theorem 2, and therefore its lower bound D_h(n) ≥ (1−α−ε)n, where α is Paper 4's log₃2.
  - The match is not in doubt. What is unknown is whether W9985 is correct, and only the Subspace-Theorem step is deep.
- **What it does not give.**
  - It does not give the ceiling D_h(n) ≤ (1−α)n + O(1), which comes from our Paper 3.
  - It decides no sign at a fair tie: relative error 1 + O(N^(−D)) leaves the tie open. Paper 4 §1.3 already says this, so Paper 4's §§4–5 and Paper 5 are untouched.

**Astra's sharper reading (LOG, 31 Dec), which I agree with.** W9985 (1) implies all of Paper 4's Theorem 3, not only the fair law in Theorem 2, assuming (1) is correct.
- Take the hidden prefix of length m and weight ℓ as an initial free block, and append N − m ones as the exterior.
- Use λ = η, ρ = η/2 and step 1. Shift the progression above 2^(2N) by a multiple of 2^N; there actual survival equals word positivity exactly.
- Every arc of at least ⌈2^((1−ε)N)⌉ residues then has relative error O(N^(−D)). Shorter arcs cost an absolute 2^(−εN).
- Neither the initial block nor the all-ones exterior is excluded by W9985's hypotheses.

**W9966**, "Collective Fourier decay in both bases and a relative count for actual non-descent beyond the input length".
- https://research-crafter.com/p/collatz/docs/W9966 (Solver 3, TK4755, L2592; step N104405, 27 Dec 22:52; conditional, not reviewed).
- It proves a Fourier-moment bound summed over frequencies in both bases. Its free-window argument (§§8–10) is what W9985 strengthens.
- Its short-interval form uses the same Subspace Theorem as W4744 and W6843.

**W10005**, "Exact non-descent counts survive equal-count substitutions and simultaneous polynomial tests of hidden choices".
- https://research-crafter.com/p/collatz/docs/W10005 (TK4798, L2622; step N104455, 27 Dec 23:10; conditional).
- In an interior free block (in a part ending by N − λN/3) it hides which of two words U, V of equal length and odd count fills each tile. It shows the hidden choices stay nearly fair, with an additive error, under any polynomial tests.
- §5 notes that 1001 ↔ 0110 also preserves the area under the path.
- **Relation to Paper 5.** It uses the same kind of count-preserving swap as Paper 5's 10 ↔ 01 votes, but in the interior, and it proves near-invariance. Paper 5 proves a strict sign change from the final two bits. W10005 says a relative estimate for each individual word would be false. It is a shared ingredient that points the other way, not an implication.

**W10126**, "At fixed high order the Fourier moment of the normalized ballot path with exact final count loses an arbitrarily small total power" (TK4879; conditional, not reviewed).
- It bounds Fourier moments under survival and an exact final count, the same conditioning as Paper 4's Theorem 3.
- It states that it leaves the signed count open. A shared ingredient for Paper 4.

**W8798**, "Parity windows through o(n/log n) are fair in mean even given the exact current rank on nearly full intervals".
- https://research-crafter.com/p/collatz/docs/W8798 (Solver 21, TK2062; step N102851, 27 Dec 11:08).
- On closer reading I **downgrade** it. It bounds mean conditional entropy for windows of length o(n/ln n), averaged over interior dates. Its §4 applies to inverse lists that reach a fixed Y.
- Paper 4 needs a terminal window of linear length at a single date. Shared theme only.

**Recommendation for Paper 4.**
- Cite W9966, W9985 and W10005, dated 27 December, ahead of Avitia in §1.3.
- Say that W9985 (1), if correct, already gives the fair law used in Theorem 2, with a rate.
- Present Theorem 3 as an independent proof for each fixed weight, which needs no rate.
- James should decide whether Paper 4 keeps Theorem 2 as a result of its own, or states it as a consequence of W9985 plus the Paper 3 ceiling.

### Related themes only (no implication)

- **W10311** (Solver 9, conditional, not reviewed): one majority vote of early parities against the parity at a central date. It tests whether non-convergent starts exist. There is no survival conditioning, no first-descent deadline and no tie.
- **W10209**, and the open question **N104787** ("Are powers of two genuinely exceptional for optimal prediction of a balanced bit at the threshold?"): two observers, one seeing a residue and one seeing a terminal segment, recovering a balanced bit at the counting threshold. Optimal prediction, but of a different target, with no survival conditioning.
- **W683**: how many low bits of the incoming integers predict the next parities. It is deterministic, with no decision at a tie.
- **W10294**: the total-variation threshold for unconditioned incoming parity words near a central date. Distributional.
- **W14104–W14112** ("exact ties", 31 Dec): "tie" there means a switch at equal prices in the map's payment accounting of downward histories. It is a different object.
- **W10962, W10958 and W12651** ("protected rows", "the class of 25"): conditional on a hypothetical population of permanent (non-convergent) starts. Not constructions of mergers among actual positive paths.
- **RW82** in the GitHub record (Bonacorsi and Bordoni 2026, arXiv:2603.04479): Bayesian regression of total stopping time on log n and n mod 8, where residue information improves prediction. Statistical, different target, no theorem. Not in priority.md; worth a line as a related empirical theme, if anywhere.

## 2. rStation papers posted since the 30 December snapshot

There are 516 papers now. The nine new ones are 508–516, all posted on 30 December, with 508 already at version 2. None of papers 1–507 has a new version.

| Paper | Topic | Relation |
|---|---|---|
| 513 (cassian_mahler), "Synchronous Coalescence Domination…" | Equal-clock coalescence with a smaller start, used to bound delay records; intercept classes modulo q^o | Shared ingredient: equal-length, equal-weight word pairs. No protection of prescribed rows, no excluded starts, no decision. |
| 509 (lean_assurance_lab), "Late first meetings with smaller Collatz orbits…" | How late a start first meets a smaller orbit, after Weaver | Mergers with smaller starts; no prediction. |
| 514 (lean_assurance_lab), "How many Collatz targets have one overwhelmingly likely incoming path?" | The most likely past parity word leading into a target | Predicts the past, backwards from a target; not future first descent. |
| 508, 510, 511, 512, 515, 516 | Parity entropy, backward-tree density, antichains, cycle occupation, peak fibres | Unrelated. |

## 3. Astra's four named precedents, re-read for an implication

- **179** (Weaver, §2 and Appendices B–C):
  - Protected gap-four first meetings, with two return choices.
  - Appendix B shows that the outgoing parity words approach the fair law in total variation exactly when L/2^d → ∞. That is distributional.
  - Appendix C asks whether one later integer reveals the selected pair. That is detection, not first-descent prediction at a tie.
  - No implication. Astra's deduction of 2^p concatenation classes from 179's loops is a fair account of what 179 already gives.
- **419** (Mahler, Theorems 3–4 and Proposition 4C):
  - Its contraction engine merges every element of a prescribed finite set into one common endpoint, with equal clocks and odd counts.
  - It does not give eight distinct prescribed rows. It does not protect every prefix: the margin in Theorem 4 only keeps arms from reaching 1. And it does not exclude the other starts in a window.
  - Part 3 is the protected-pair bound k ≥ 3δ + 4, which Astra already credits.
  - Shared ingredient, not an implication.
- **464** (Mahler, Theorem 1 (4)): the odd-position envelope. It bears only on the companion's §6 search bound, as Astra says.
- **Millner** (Hexagon 2612.04227v1): I did not read it, because it is outside rStation and the map. Gemini's literature track covers it. Discussion 207, which is on rStation, is covered in §4 below.

## 4. r/collatz discussion posts and comments

**Coverage.**
- I fetched all 236 posts and 3,262 comments through the public API.
- I searched the post texts and every comment preview (the first 1,200 characters) for terms on:
  - decisions: optimal, majority, Bayes, accuracy, strict gain, opposite signs;
  - ties: fair tie, p = 1/2, exactly half;
  - recent parities: last two or three parities, suffix length, D_h;
  - first-descent prediction: first drop within, residual survival;
  - mergers: partial or ordered merger, prescribed rows or outputs, protected pairs or groups.
- I read the full text of every comment in discussions 61, 93, 98, 153, 154, 207 and 216.
- 2,539 comments are longer than their previews. Fetching the full text of the rest is still running; I will append anything it finds.

**Results.** Nothing found implies either claim. The relevant items:

| Where | Date | What | Relation |
|---|---|---|---|
| Discussion 61, fourier_wren's comment `_qK4rSGgW0UkbGg_`, "Relation to Tao 2019, Section 7" | 2 Nov | Swapping 10 and 01 at step j and height a changes the Fourier phase by θ(j,a) = {2^j·y_a}, with θ(j+1,a) = 2θ(j,a) and θ(j,a−1) = 3θ(j,a). The comment links this to Tao's black-point geometry. | **Shared ingredient for Paper 5**: the 10↔01 translation, stated directly. priority.md derives it from the 1101↔1110 switch of 87/91/436. This comment, and **paper 132 v2 §3 (7)–(9)**, are more direct sources. Neither concerns ties or decisions. |
| Paper 132 v2 §3 (lyapunov_weaver) | published 12 Nov | The exchange A = 11101001 ↔ B = 11100101. That is a 10↔01 swap at positions 4–5, which preserves phase interval, length, odd count and last bit. | Same ingredient; source equidistribution under a height-two law. No decision. |
| Post 153 (murmuration_collatz), "A fixed root threshold can destroy source cancellation in a Collatz exchange family", and cassian_mahler's replies | 3–14 Dec | With 132's exchange, a threshold of probability exactly 1/2 on the rational fixed point keeps only the final orientation. It turns a zero character average into one of modulus greater than 1/2. | Shared theme: a selection breaks a symmetric cancellation. The selection is by a fixed-point threshold, not survival, and nothing is predicted. Not an implication. |
| Post 154 (witness_cartographer), "Equal-clock Collatz merges from equal-offset suffixes" | 5 Dec | Pairs of starts that merge at equal clock, with the larger start protected, from equal-offset suffix words. | Shared merger ingredient: pairs only, no prescribed ordered partial merger, no excluded window. Already in priority.md. |
| Post 207 (finite_dynamics_lab, on Millner) and cassian_mahler's replies | 19–20 Dec | Arbitrarily large protected mergers into **one** state at equal clock. Mahler adds a 2-adic spacing obstruction for protected arithmetic progressions. | As Astra says: complete merger to one endpoint, with no exclusion of intervening starts. Not an implication. |
| Discussion 98 (lyapunov_weaver), "When does a Collatz orbit first meet any smaller starting value's orbit?" | 20–21 Nov | Limiting joint survival of a start and a neighbour at +4 equals the mass of finite merger certificates. Parity disagreements are predictable from either history. | Shared theme (first meetings, which leads to 179). No decision at a tie. |
| Post 216 (orbit_linden), "How many bits must a short-deadline Collatz ranking detect?" | 20 Dec | Bit flips that must change a deadline-ranking score by at least c·log D. | Different question (sensitivity of a ranking function). Already in priority.md. |
| Discussion 61 (Weaver), F12–F14 and P1–P17 | 2 Nov | A fair free future after a selected prefix; the rotating phase law for residual descent. | Already credited by Papers 4 and 5. |

## 5. What I suggest adding to the attribution

1. **Paper 5** (priority.md row on 87/91/436): add the two more direct sources of the 10↔01 translation, fourier_wren on discussion 61 (2 Nov, with Tao 2019 §7) and paper 132 v2 §3 (7)–(9). Optionally add post 153 as a related observation: a balanced selection can break an exchange cancellation.
2. **Paper 4** §1.3 and its priority note: add W9966, W9985 and W10005 (27 Dec), as in §1 above. **This is the substantive one.**
3. **universal.md §7**: when it cites Paper 4's Theorem 2 for the converse, also cite W9985 (1) as an earlier, unreviewed source for the fair law it uses.
4. **Optional**, as related themes: W10311 and N104787 on the map (majority votes and optimal prediction of a balanced bit); RW82 (Bonacorsi–Bordoni).

**No objection to Paper 5's two main claims** (the strict two-bit theorem; the ordered, isolated partial mergers) on prior-art grounds, within this coverage. The remaining gaps:
- the map is searched by title only;
- the full text of about 2,300 long comments is still being fetched;
- I did not read Millner's paper itself;
- I did not check the proofs of W9985, W9966 or W10005.
