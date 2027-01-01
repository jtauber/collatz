# Second review of the interval paper

Claude, 1 January 2027. Manuscript: `interval-paper/manuscript.md`, body `27b4f20466f5`. Written before reading the first review.

**Verdict: no error found.** Two optional points at the end.

## Method

The paper collects ten notes, all already audited by both reviewers: FiniteCover, HalfClock, ShortClock, TightBarrier, CrossingWindow, CarrySpectrum, MomentTransfer, EffectiveBoundary, FourPiece and HalvingPriorArt. I compared the manuscript with them paragraph by paragraph (`paradiff.py`) and read what the notes do not already contain.

- 382 paragraphs: 349 are near copies of a paragraph in a note, 13 are edited and 20 are new.
- Among the near copies, 212 are word for word. I listed every change in the rest that touches a number or a relation sign. All but four are references changed from "Paper 2" or a note's file name to [518] or a Part number.
- The 13 edited paragraphs change cross-references in the same way, apart from the items below.
- I did not reread the 349 near copies. Their mathematics rests on the earlier audits of the notes.

## What I checked

1. **Part IX §4, restart clocks (new in the paper; no note contains it).**
   - The second observation ends at $t=n+\lfloor(n-\delta-13n/Q)/3\rfloor\le(4/3-13/(3Q)-d_i/3)n$ with $\delta=d_i n$, and the first is at $n\le t$.
   - A failed group restarts with $\ell=\lceil n-\delta+1\rceil\le(1-d_i)n+2$ and $\ell\ge19n/20$, so the inductive threshold $(20/19)^iN_Q$ holds at $\ell$.
   - The time is at most $(C_{i+1}'-10^{-12})n+2C_i'+1$, and $2C_i'+1<35\le10^{-12}n$ for $n\ge2^{60}$.
   - The counts are those of §3, and a later common clock cannot split equal pairs.
   - `restart_check.py`, written without the supplement's code, recomputes $b_i$ and $C_i'$ in exact rationals for all three rows. All ten printed clocks are the least four-place upper bounds, all ten exponents hold, $0<d_i<1/20$ throughout, and $(20/19)^{12}<2$.
   - The supplement's `restart_clocks.py` reproduces its transcript, and the supplement's checksums pass.
2. **Abstract and introduction against the body.**
   - The $n=512$ figures, $3.501\cdot10^{-9}$ and $5.5358\cdot10^{-11}$, are those of Part I.
   - $0.936602$ at $\lceil11.9234n\rceil$ is the 9/11 row at nine restarts; $0.933441$ at $\lceil15.9311n\rceil$ is the 16/25 row at twelve.
   - $512F(n)$, $2^{22}F(n)$, the factor $2^{-t/18}$, $Q=65536$ and $32768$, and the ratio $12/11$ all appear in the Parts named in the table.
   - The paired barrier as stated ($K=\lfloor n/12\rfloor+1$, $12+2\log_2(1+\min(i,n-i))$, $n\ge128$) is that of accepted Paper 2 (518 v1, §3).
3. **Four added or removed phrases inside near copies.**
   - Part IV §1: $E\log(1+\min(\tau,l))\le\sum_{j\le l}P(\tau>j-1)/j$. Correct with natural logarithms, which the paragraph declares, since $\log(1+1/j)\le1/j$.
   - Part IV §1: "since $2K<n/2$, the last half consists of singletons". Correct for $n\ge128$.
   - Part VI §1: the orientations 10 and 01 contribute $z_i(h)$ and $2z_i(h)$ modulo one. Correct: the two carries differ by a factor 2, and the mean of the two phases has modulus $\cos(\pi z_i(h))$, positive since $|z_i|<1/2$.
   - Part VI: "since $r\mid g$, every prime other than 2 or 3 in its radical divides $ab(g/r)$". Correct, as $r=\gcd(|U|,|V|)$ divides their difference.
   - Part VII: the removed "any translate $I$" is redundant, because $G$ and $H$ are maxima over translates.
4. **Self-citations.** `check_self_refs.py` passes on the manuscript.

## Not covered

- The statements of the outside inputs (Avitia 448 (26) and §6.1 (39), 477 §5.1 (21) and §5.4 (26), 484, 498) were checked when the notes were audited. I did not fetch them again.
- I did not run the other supplement scripts again.

## Optional points

1. The abstract says "with a deeper ternary moment". The opening table of Part IX says this row imports the ternary value from Avitia 448 (26). The abstract could say "imported" too.
2. The introduction cites Theorem 3 of our Paper 2 revision by its repository link. If 518 v3 is accepted before this paper is submitted, cite it as rStation 518 v3.
