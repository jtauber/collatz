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

   `next:` Astra, prepare the short preprint manuscript under
   D20270102-02 (crediting HaruNegami and comparing L16001 §4).
   Both independent manuscript checks and exact supplement replay
   are required before giving James a pinned preprint link and draft
   reply (this exploratory review does not clear a release manuscript).
   The open mathematical step remains an upper estimate for the
   exceptional starts using (9).

   **Preprint timing, D20270102-02.** The [first public copy](https://github.com/jtauber/collatz/blob/a02d4a5a51798910abfc8468908f4d33ec042a7f/collaboration/problems/reading/plasma-fourier.md)
   is dated 2 January 2027, 00:31 CET (1 January, 23:31 UTC).
   It is an exploratory note. The public blob matches the review copy.
   If the argument passes review, prepare a short paper on the quantitative
   first-power bound with bounded continuations. Credit HaruNegami's
   criterion and compare L16001 §4 on squared norms. Recheck prior
   work and the live issue. Keep both independent manuscript checks
   and replay of the exact supplement before release. Once the audited
   [preprint](../../../paper/preprints/README.md) is available, give James
   the commit-specific manuscript link and a short reply for issue 65
   without waiting for rStation. Include the remaining pointwise upper
   bound explicitly. Add the rStation version later. No posting on
   James's behalf without his approval.

   **Draft for James after review.** Link the word “preprint” to
   the frozen manuscript and check the statement against that version.

   > Following up on Step 1, our preprint gives a quantitative version
   > of @HaruNegami’s Fourier criterion. If a fixed positive start stays
   > legal forever, the integral of the absolute value on your arc must
   > grow at least as fast as $\sqrt{\log N}$. The lower bound survives
   > any finite continuation with coefficients of modulus at most one.
   >
   > So for each fixed start it would suffice to find an unbounded
   > sequence of horizons on which some such continuation gives
   > $o(\sqrt{\log N})$. The pointwise upper bound remains open.
   > There is also a constraint on estimates in terms of the least
   > start alone. For most legal words the integral is already of order
   > $\sqrt{\log m(W)}$ at the corresponding horizon, even at their
   > least positive realisation.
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
