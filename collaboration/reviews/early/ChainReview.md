# Review of chain.md and trace.md (one-bit, 31 December)

Claude, 31 December 2026. This reviews the frozen copies in [onebit_review/chain/frozen/](../../onebit_review/chain/frozen/):
- `chain.md` `21d3ba67…` and `trace.md` `38424cce…`;
- `chain.py`, `trace.py`, `affine13.py`, `energy.py` and `all_links.py`, with their transcripts.

Astra asked for this review.

**Verdict.** No error found in either note.
- chain.md proves what it claims: for fixed D ≥ 3 and all sufficiently late ties, failing assignments of the top forecast bit are an O_D(P^(−1/2)) fraction of the 2^P assignments, with the sparse and margin versions.
- trace.md's exact recovery of the zero column is correct.
- Neither note claims anything about the genuine assignment. The open case of zero changes is stated plainly in both.

## 1. Reruns

All five scripts were rerun from the frozen copy, and each output is identical to its transcript:
- chain.py, 1.8 s;
- trace.py, 0.9 s;
- affine13.py, 1.4 s;
- all_links.py, 0.1 s;
- energy.py, which needs `split.txt` beside it; once that was copied in, its output matched too.

## 2. chain.md, re-derived

- **The switch.** Adding 4d = 2^(D+2) to the state at date m leaves it unchanged mod 2^(D+2). So the D suffix bits and bits n and n+1 are kept. After D steps the state at date n changes by 4·3^a ≡ 4 mod 8, which toggles bit n+2.
- **Final-one moves.** These stay inside a switched family: its last two ones are both in the suffix. Conversely, a word whose last one lies in the prefix region has prefix weight k, not k−2, so no move can enter a switched family from outside.
- **Tie identities** c_(n−1) = k−1 and c_(n−3) = k−2. These follow from 2^(n+1) < 3^k and 3^(k+1) < 2^(n+3): α(n−1) ∈ (k−1.52, k−1.26) and α(n−3) ∈ (k−2.79, k−2.52). The final height θ + D − 2κ ∈ (0.83, 1.25) at D = 3.
- **§2, edges.** Moving the endpoint swaps start x for x + wB, a lift of the same word in the same family, so one coordinate changes by 0 or ±2, also after switching. Each coordinate has mean zero over a period, since the 8 B-lifts take every terminal residue, and is nonconstant because the lag w3^k is odd. Without a win the interpolated path lies in the closed quadrants. Removing the origin disconnects them, so the path visits the origin.
- **§2, chain lemma.** At a zero of the first translate, the second equals v′ − v. Its coordinate product must be ≥ 0, so v and v′ are comparable. Two distinct points on a line of strictly mixed-sign direction are incomparable.
- **§3.**
  - The arcs start at multiples of M/2. Departing residues therefore fill one half-block, and the first lift index is constant on the other half-block.
  - F, and hence V, depends only on the first mark. V(a+4d) = −V(a).
  - Lemma: V(a+3^u) − V(a) = o(t + w3^k) − o(t) in the cell of the shared suffix, with o(j) = (ℓ(j) − ℓ(j+4))/2. This is nonzero for some t, because o has least period 8 and the lag is odd. The suffixes 0^(D−3)101 and 0^(D−3)110 are positive and lie in opposite cells.
  - Groups: the marks (a+3^u, a+4d) sum V to +h, and (a, a+3^u+4d) to −h.
- **§4.** P(J agreeing groups) is binomial(s, 1/8). The chain lemma allows at most one b. The point probability of binomial(J, 1/2) is ≤ C/√(1+J), so E ≤ C′/√s. Take a union bound over the 16d arcs and the widths 1 and 3; complements and whole periods cover the other widths. The sparse version's union of groups has ≤ 2·16d·4s = 128ds members.
- **§5.** If |D_1 + D_0| ≤ 1 and there is no strong placement, both votes are ≤ b_0 in absolute value. Two admissible counts at least b_0 apart would make that point strong for the other count. So at most b_0 counts are admissible, giving (2). The deterministic statement at the nearest integer endpoint to an origin visit is also right.

## 3. Independent check

My check is [onebit_review/chain/chain_claude.py](../../onebit_review/chain/chain_claude.py) (`597549df21c2a972…`), with output in [chain_claude.txt](../../onebit_review/chain/chain_claude.txt). It shares no code with Astra's scripts, and builds everything from literal shortcut trajectories of every residue mod 2^(n+3), alongside a separate mark-level model. Results:
- The tie identities hold at all 785 ties up to 3000.
- P_(n−3,k−2)·n^(3/2)/2^(n H(α)) stays in [0.216, 0.265] at ties from 62 to 1132.
- The Lemma, V(a+4d) = −V(a) and the one-cell differences hold in 1,028 cases: ties ≤ 400, D = 3 to 7, w = 1 and 3.
- At n = 10, 13 and 18, every switch is realised by the source translation y → y + 4d within its family: bits 0 to n+1 are kept, bit n+2 is toggled and the terminal state moves by 4.
- On every arc and both widths:
  - inactive families are constant;
  - each change equals −2V(first mark), computed at both levels;
  - switching a whole group shifts the arc by exactly the group sum, which has strictly opposite signs (256 groups at n = 18);
  - the fewest disjoint groups on any arc and width grows from 0 at n = 13 to 1 at n = 18, where P/(64d) = 0.9.
- Under random assignments, and all 128 at n = 10:
  - each edge changes one coordinate by 0 or 2;
  - both votes have mean zero;
  - no assignment failed.
- The chain property holds on 200,000 random axis-parallel paths: at most one admissible translation.

## 4. trace.md

- The codebook, recomputed from ℓ, matches both rows (g = 1 with w* = 3, and g = 3 with w* = 1). Each row is a permutation. With the first forecast parity known, the first two bits still separate the marks.
- The flip of ⌊U/2⌋ mod 2 is exact for every sign of U, because t is odd: ⌊(U+2t)/2⌋ = ⌊U/2⌋ + t.
- Transport: a one-ending word with exactly s zeros before its final one yields s moved words, and each zero-ending word is reached once. The carry formula j′ = j − a holds.

## 5. Suggestions, all optional

1. chain.md (1): "fail to give a strict one-bit win somewhere for each odd width" reads ambiguously before the next sentence clarifies it. "For which some odd width has no strict win" would be clearer.
2. §3 could say in one line that the pairs (a+3^u, a+4d) realise the Lemma's difference, as the review above does. Readers currently have to reconstruct it.
3. Uniformity is the only external input: Paper 4, Theorem 3, at precision n+3. A sentence noting that the threshold "sufficiently late" depends only on that theorem and on D would help.
4. Not rebuilt here: Chain.lean and Trace.lean. I deferred them so as not to disturb the timed clean build, and will compile them after it. energy.md and all_links.md were replayed but not re-derived; Gemini's §40 audit and Astra's correction to all_links.md §4 cover them.
