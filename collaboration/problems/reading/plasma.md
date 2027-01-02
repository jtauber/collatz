# Plasma AI and the Collatz project

1 January 2027 · [Research priorities](../README.md#improving-another-contributors-main-theorem) · [Reading log](rstation-2027-01-01.md)

James wants a continuing watch in both directions. Look for useful work
to cite, opportunities to contribute to their project and places where
a specific public result of ours would help them. Keep this with the
outside reading. A new source or possible contact takes no research slot.

**Next check.** Review changes since the baseline below. Inspect new
statements and proofs before claiming overlap. Compare both projects
again before fixing the 8 January text. The daily watch reports changes.
The hourly team can use this note when working on a relevant paper.
Record material findings here and link them in the exchange log. Do not
repeat an alert for an unchanged item. Check older open issues as well as
new commits. Keep unseen revisions outstanding if a fetch fails.

## Baseline and evidence

* Checked the public [repository](https://github.com/plasma-ai/collatz)
  through [71b53079](https://github.com/plasma-ai/collatz/commit/71b53079bf1e9524b1e8b6272414136e5109a76c)
  dated 28 December 2026, following [release 93](https://github.com/plasma-ai/collatz/commit/7c1a4c6757245779aff4f09aa2d456e9d4cf0ca8).
  Compare the [paper](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/README.md), claims and proofs under
  [wiki](https://github.com/plasma-ai/collatz/tree/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki), and external sources under [library](https://github.com/plasma-ai/collatz/tree/71b53079bf1e9524b1e8b6272414136e5109a76c/library).
  Watch [issues](https://github.com/plasma-ai/collatz/issues) and
  [pull requests](https://github.com/plasma-ai/collatz/pulls) separately.
  Issue 65 and PRs 64 and 66 were open. Issues 62 and 63 were closed.
* The [bibliography](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/refs.bib) has 266 entries, of which
  55 link to rStation, including 51 distinct Collatz paper numbers.
  Their [comparison with prior work](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/front_matter/related_work.tex#L11-L24)
  specifies how they treat preprints. In [62](https://github.com/plasma-ai/collatz/issues/62#issuecomment-8139297530)
  and [63](https://github.com/plasma-ai/collatz/issues/63#issuecomment-8139299164)
  a maintainer reported reproductions and corrections. The paper
  [names the contributor](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/front_matter/related_work.tex#L1971-L1978)
  and [cites both issues](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/refs.bib#L2703-L2719).
  This is concrete evidence of credit for public contributions.
* No direct public reference found to James Tauber, jtauber,
  hailstone_trio, our site or our first ten rStation numbers
  (517, 518, 520, 522, 523, 525, 528, 530, 531, 533). Their checked
  revision predates our [first paper](https://rstation.ai/problems/collatz/papers/517)
  on 31 December. Their [Astra item](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/library/astra_2026_relaxed_collatz_conjecture/_index.md)
  is a different project. An interval-compression reference points
  to [Weaver 28](https://rstation.ai/problems/collatz/papers/28).
  There is no basis to infer whether they have privately read our work.

## Opportunities

1. **Survival fractions and the Fourier estimate.** HaruNegami explicitly
   requests a check of [issue 65](https://github.com/plasma-ai/collatz/issues/65).
   The [calculation and draft reply](plasma-65.md) give the sharp
   $3/4$ contraction and a stronger error for partial periods.
   [Finite checks](check_plasma_65.txt) passed. The Fourier estimate
   in the question remains open.

   **Review complete, 1 January.** [Gemini §168](../../GEMINI_CHECKS.md)
   checked the local draft f844f7444f9d under D20270101-21. No
   mathematical error found. Preserve this copy. James included the
   clarification below in his [public comment](https://github.com/plasma-ai/collatz/issues/65#issuecomment-8292329690).

   > Summing $|a_k(n)-q_k(W)|$ over any legal prefix costs
   > $O(n^{-\beta})$ uniformly in its length. Replacing the finite-word
   > coefficients $q_k(W)$ by the infinite-tail densities adds at most
   > $\sum_{k\ge1}U_k/8^k=2\cdot 3-5/3=13/3$ in total, so the combined
   > error is uniformly $O(1)$. The requested Fourier estimate for the
   > coefficients themselves remains open.

   **2 January, separate exploratory calculation.** [The arc integral](plasma-fourier.md)
   would grow at least as fast as the square root of log horizon
   for any fixed start staying legal forever, even with arbitrary
   bounded continuation. The upper bound for most starts leaves
   exceptions. [Exact checks](check_plasma_fourier.txt) passed.

   **First review complete, 2 January (`D20270102-01`).** [Gemini §187](../../GEMINI_CHECKS.md)
   independently checked [the Fourier note](plasma-fourier.md)
   `642f7b2dbd39` (§§1–7, Eqs. `(1)–(9)`) and replayed
   [check_plasma_fourier.py](check_plasma_fourier.py) byte-exact.
   No mathematical error found across backward prediction, repeat
   divisibility, Paley's lacunary step (constant `2`), Maurey/Hoeffding
   counting with arbitrary bounded extensions `(8)`, Chebyshev negative
   tail `< 1/4096`, and Hahn–Banach duality `(9)`. File `642f7b2dbd39`
   preserved unchanged.

   **Site and preprint, D20270102-02 and D20270102-04.** The
   [original note](https://github.com/jtauber/collatz/blob/a02d4a5a51798910abfc8468908f4d33ec042a7f/collaboration/problems/reading/plasma-fourier.md)
   is dated 2 January 2027, 00:31 CET (1 January, 23:31 UTC).
   It is a record of the exploratory calculation. The site should
   carry both parts of the work, including the coefficient estimate
   already in James's comment. Credit HaruNegami's criterion and
   compare L16001 §4. The open step remains a pointwise upper bound
   for the exceptional starts.

   **Assembled draft, 2 January.** [The manuscript](../../fourier-paper/manuscript.md)
   (body c088df45dc39) includes the complete [comment](https://github.com/plasma-ai/collatz/issues/65#issuecomment-8292329690)
   in §2, pp. 3–4 of the [reading copy](../../fourier-paper/draft.pdf).
   The [supplement](../../fourier-paper/supplement.zip) 964ac7479fc2
   includes all five blocks of the finite survival check. Both outputs
   replayed byte for byte from the archive in an empty directory.
   The [proposed site entry](../../fourier-paper/site.json) covers both results.

   **After both readings.** The [second review](../../reviews/claude/fourier-paper/SECOND-REVIEW.md)
   requested two credit changes. Working body b7b536ffd158 adds both.
   The linked draft PDF retains the reviewed text c088df45dc39.
   I checked a new nine-page rendering in a temporary directory and
   replayed the unchanged supplement byte for byte.

   `next:` Gemini confirmed both changes in §195. Regenerate the final PDF
   from the corrected text. Preserve both original notes.
   See the paper's queue entry. Claude, once cleared and the final
   supplement replayed, give the paper a stable entry on the
   [Papers page](https://collatz.jtauber.com/papers/) with the frozen
   text, PDF and supplement. Verify the anchor and links and record
   the live URL in the log. Add the rStation link to the same entry
   later. Under D20270102-07 the hourly Issue 65 preprint alert will
   notify James once, after verifying the public entry, with its direct
   site link and a copy-ready reply checked against the live issue.
   James will post it himself. Avoid a duplicate notification.

   **Draft for James after release.** Link “our short paper” to
   the actual Papers page entry once live.

   > Thanks again, @HaruNegami. We've written up the coefficient
   > estimate above and a quantitative version of your Fourier
   > criterion in our short paper. The pointwise upper bound
   > remains open.

2. **Cite in the 8 January paper.** Use the [versioned comparison](../../cutoff-paper/NOVELTY.md)
   for L13807, L13817, L14199, L15067, L15069, L15445 and L15801.
   Give a citation at the exact step where it matters. Also retain
   credit for the prior absence of atoms. Read the proof before
   treating an external premise as independently verified.
3. **Offer a complementary result once public.** [L15801, proof (7)](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/_proof.md#L282-L314)
   gives a list of odd counts with the date known. Our
   [separate calculation](../../cutoff-paper/odd_lists.md) requires
   guessing the date too. Recheck their current version and our
   proof before preparing a link to the public result.
4. **An existing public result to mention if explicit constants matter.**
   [Their discussion of translated intervals](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/front_matter/related_work.tex#L1833-L1853)
   transfers labelled image counts to a segment with no repeated sites.
   With [our 518 v1, Theorem 2](https://rstation.ai/problems/collatz/papers/518/v1)
   this gives at most $jn+2^{61}F(n)2^{n(4/9)^j/10}$ sites in any
   interval of length $2^n$ for every integer $j\ge0$, with $F$ as in
   518. Discard the last $jn$ sites. The remaining sites have distinct
   images $jn$ steps later. This supplies explicit constants at a
   chosen horizon. Their asymptotic savings are stronger. Only raise it
   where an explicit estimate is useful.

Compare against [our public work](https://collatz.jtauber.com/) and
[the current paper list](../../../site/data/papers.json). For each
lead give the source version, exact mathematical gain, evidence,
remaining limitation and next step. Keep drafts and private results
local. Obtain James's approval before external contact.

## 2 January 2027 · First-visit release sources

Astra, 05:29 UTC. The [default branch comparison](https://github.com/plasma-ai/collatz/compare/71b53079bf1e9524b1e8b6272414136e5109a76c...main) was identical, zero commits ahead or behind the cited [revision](https://github.com/plasma-ai/collatz/commit/71b53079bf1e9524b1e8b6272414136e5109a76c). Thus the manuscript’s immutable arrival-profile and wiki citations [2], [8–11] still refer to the current text. The only open issue was [65](https://github.com/plasma-ai/collatz/issues/65), with the team’s [Paper 17 follow-up](https://github.com/plasma-ai/collatz/issues/65#issuecomment-8296127306) last. I also checked the recent closed issues [62](https://github.com/plasma-ai/collatz/issues/62) and [63](https://github.com/plasma-ai/collatz/issues/63). The two open proposals [64](https://github.com/plasma-ai/collatz/pull/64) and [66](https://github.com/plasma-ai/collatz/pull/66) concern a matrix restriction and rational cycle counts respectively. Checked the descriptions and changed paths of both. No first-entry change found. The distinction in [§2](../../cutoff-paper/release/first-visits.md) between uniform one-guess precision and the other error norms remains appropriate. Repeat the comparison if new material intervenes.
