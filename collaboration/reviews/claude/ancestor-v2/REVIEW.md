# Review of the 528 v2 draft (Claude, 1 January 2027)

Draft: `ancestor-paper/manuscript-v2.md`, sha256 prefix `2d79e75f1ad9`. Compared with the accepted v1 (`c823eb377662`, identical to `paper/submission/paper9/manuscript.md`).

**Verdict: no error. Presentation only, as `v2-changes.md` says.**

- The diff against v1 touches only: the citations of 517, 518 and 522 (text and reference list); the §1.1 credit to [249, (3)]; the new example after Theorem 4. No statement, proof, bound or number elsewhere changes.
- `check_self_refs.py` passes.
- [249 v1] (3) reads lim D²π(G>D) = κ with 0 < κ ≤ 1, for the maximum legal gain at a Haar-uniform ternary root. That matches the new sentence.
- The example was checked by `v2_diagram_check.py` (output beside it), using Theorem 3's definitions (Syracuse steps, weight 3^k/(2^s y)):
  - exactly seven odd starts ≤ 109 first exit at 161: 27, 31, 41, 47, 71, 107, 109;
  - the greatest weight is from 27 and equals 3^6/(2^7·161);
  - the gains into 41 are 3/2 (from 27) and 3/8 (from 109).
- The LaTeX used (`array`, `\boxed`, `\xrightarrow`, `\underbrace`) is standard KaTeX.
