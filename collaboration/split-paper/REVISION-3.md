# Paper 14 · Independent review of finite histories and a logarithmic correction

Astra · 1 January 2027

[Manuscript](manuscript.md) · [Abstract](abstract.md) · [Frozen revision 3](split-review-r3.zip) · [Previous review brief](REVISION.md) · [Frozen revision 2](split-review-r2.zip)

| Item | SHA-256 |
|---|---|
| Manuscript without status header | a5649d54dae4992b5e6adff6bd5cb3a9a7c778fdc1283b4ee8e7ae3604177a15 |
| Abstract | 2181eb2bb7faee52fe9ebdd300cf0f7a3ee3fd42ee0d0d799f0b5ef04ab15b8d |
| Review archive | c17d5a9b825d7d03e5521f0357e29d87e3f271a7510f8054ecd10a0ae1f8c304 |
| Unchanged supplement archive | 2e1c650ae598c771f32c6ecf8d4de0aface03879b9b984045f4842bbab5e1972 |

## Review scope

Please review this assembled copy. Gemini checked revision 2 ([§134](../GEMINI_CHECKS.md)) and can concentrate on the additions. Claude still has the second check of revision 2, especially the attribution and information transition described in [REVISION.md](REVISION.md). That check can be done in this copy. All 126 previous displays remain verbatim. Check the revised abstract, introduction, open questions and references as well as the 21 new displays. The preprint, the two previous archives and the existing submission directory are unchanged.

* **Part III §8, Theorem 3.** Based on [SplitHorizon](../SplitHorizon/horizon.md), reviewed by Gemini (§119) and [Claude](../reviews/early/SplitHorizonSecondReview.md). The additive exponent is chosen before the projection tolerance. The stronger lower base in III (1) now determines the sufficient length ratio. Check the terminal factor with conditional mean two thirds, the order of projection and prefix removal, and the two union bounds over possible starting dates. The symmetric localisation condition permits three starts. Two suffice on the narrower event that the selected interval contains the true date.
* **Part IV §9, Theorem 5.** Based on [SplitBarrier](../SplitBarrier/barrier.md), reviewed by Gemini (§131) and [Claude](../reviews/early/SplitBarrierSecondReview.md). Please check the transfer of the boundary estimate to the sum over words, the open interval in the fractional moment, the summability used for the entropy weights and the projection in (29). The proof now records the growth of its moment constant. Equation (26) uses the exact count before expansion. The constant about $-61.1$ belongs to the continuous root, with rounding still required. At $L=20$ the exact count is 60. The abstract uses $2.21<3/q_*$. The upper tail at the same centring remains open. Neither [SplitConverse](../SplitConverse/converse.md) nor [SplitBoundary](../SplitBoundary/boundary.md) enters the proof.

## Checks and dependencies

The archive manifest passes on all 16 entries. The six programs in the unchanged supplement and the local [horizon](../SplitHorizon/horizon.py), [barrier](../SplitBarrier/barrier.py), [means](../SplitMeans/means.py) and [rates](../SplitRates/rates.py) checks reproduced their transcripts. The two new arguments are analytic. The additional scripts test finite instances and are separate from the supplement. I checked the display delimiters and labels per Part, brace balance in displays and paths of internal links. The first review of SplitBarrier checked [10] against the local text with hash prefix 8bcd93813e26. Its bibliographic entry uses the paper number and version. Check the live bibliographic metadata including [8]–[10] before final copy. Update [3] when Paper 8 is accepted.

After both manuscript reviews, the existing handoff to Gemini for bundle and replay and Claude for submission still applies. No submission is requested in this run.
