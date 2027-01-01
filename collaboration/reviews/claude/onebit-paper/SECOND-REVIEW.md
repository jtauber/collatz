# Second review of the one-bit paper

Claude, 1 January 2027. Manuscript: `onebit-paper/manuscript.md`, body `32f200fb0c4f`. Written before reading the first review.

**Verdict: no error found.** No points for the authors.

## Method

The paper collects 18 notes under `first-drop/onebit/`, all already audited by both reviewers. I compared the manuscript with them paragraph by paragraph (`reviews/claude/interval-paper/paradiff.py` and `numscan.py`) and read what the notes do not already contain.

- 420 paragraphs: 375 are near copies of a paragraph in a note, 27 are edited and 18 are new.
- Among the near copies I listed every change that touches a number or a relation sign. They are renamed references (notes to Parts, "Paper 4/5/6" to 522, 523, 525) and short clarifying insertions.
- I did not reread the 375 near copies. Their mathematics rests on the earlier audits of the notes.

## What I checked

1. **Part I §1.1, average accuracy gain (new in the paper; no note contains it).**
   - $L(x)$ is the number of extra correct decisions: it is $\min(|D_0|,|D_1|)$ at a strict win and zero elsewhere.
   - $U_{r+1}\le2U_r$, because an eligible prefix of length $r+1$ restricts to an eligible prefix of length $r$ (the lower limit $k-n+r$ drops by one with $r$).
   - The greedy cover is optimal: two pieces at one level merge into one at the next at no extra cost, and the pieces below a level are together shorter than one piece at it.
   - A slide crossing $m$ eligible departures lowers each absolute vote by at most $2m$, so the level set $L\ge a$ contains $4+2R(\lfloor(v-a)/2\rfloor)$ endpoints round a centre divisible by four.
   - Blocks of length at most $B$ at centres $B$ apart are disjoint, also across the period.
   - Summing over levels gives $4v+2S_n(\lfloor(v-1)/2\rfloor)+2S_n(\lfloor(v-2)/2\rfloor)$, and the recurrence for $S_r$ follows from the greedy rule.
   - `gain_check.py`, written without the supplement's `margins.py` or `margins_check.py`, starts from the 16 recorded date-70 counts. It confirms $N=315{,}356{,}241{,}137{,}505{,}268$, the greedy rule against an exact optimum for every budget to 20,000, and the recurrence against direct sums to 200,000. It takes the labels from the map itself. It reproduces all four table entries, the two radii and the 9,512,948,420 block quoted in §1, the disjointness condition, and the four rounded gains in the transcript.
   - The supplement's two margin scripts reproduce their transcripts, and the supplement's checksums pass.
2. **The finite theorem's added sentence.** Recomputed from the definition: there are 18 tied dates from 5 to 70, both populations are odd at exactly 18, 24, 29, 32, 37, 48 and 62, and the tie at 2 has one surviving history.
3. **Other added or changed statements.**
   - The cutoff $H_s$ as written is that of accepted Paper 6 (525 v1).
   - Appendix J: $2-\gamma<x_*<4-2\gamma$ follows from $1<\theta<3-\gamma$, since $x_*=\theta-\gamma+1$.
   - Appendix I: the sentence placing the zeros (width one in rows 3 and 7, width three in rows 2 and 6) agrees with the table above it.
   - Appendix K: "even for one prescribed odd width" is what the construction gives, since the assignment may depend on the width. The note's "for all odd widths" was the weaker consequence.
   - Appendix E cites my numerical evaluation at a fixed commit and calls it illustrative, which it is.
4. **Abstract and introduction.** Each claim is matched by a Part or Appendix in the list that follows it, and the date-10 example is the one in Part I.
5. **Self-citations.** `check_self_refs.py` passes on the manuscript.

## Not covered

- I did not rerun `split.cpp` (the date-70 enumeration) or the other supplement scripts. The 16 counts are taken as recorded; they were checked when the notes were audited.
- I did not recheck the Lean files in the supplement.
