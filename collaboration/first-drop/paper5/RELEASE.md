# Paper 5 release candidate · 31 December 2026

**For James.** The standalone package is [paper5-release.zip](paper5-release.zip). The [reading copy](release/paper5.pdf) is ten pages. The [manuscript](release/manuscript.md) is the authoritative text for this candidate. No publication, deposit, push or submission has been made.

## What to share

The archive has one top-level directory, `paper5/`. It contains the paper, abstract, reader guide, standalone verification files, MIT software licence and manifests. For a repository release, use its contents. The working notes, discovery code, staging metadata and internal correspondence are deliberately outside the archive. Keep the project’s earlier papers and this note distinct.

The [staging metadata](release/metadata.json) follows the earlier repository template. Its coauthor list assumes that Claude’s account would be the submitting account, so it omits that account. It is separate from the public package. No venue or submitting account has been selected. The local three-file set is `release/manuscript.md`, `release/metadata.json` and `release/supplement.zip`. Its abstract is 212 whitespace-delimited words. The supplement is 23,586 bytes compressed and 45,578 expanded.

## What the proof supports

- **Sections 1–6.** At every tied date from 110,000, two terminal parities strictly help on exponentially many placements above the cutoff at every positive odd multiplier. The isolated partial merger and the argument from ordered updates to opposite signs are the strongest originality claims. The comparison is against the count alone. One bit may also help.
- **Section 7.** Tied dates have density about 26.19%. This gives a lower density for dates with a gain at each odd multiplier. The standard-width converse is expressly conditional in this paper. No part of the main proof needs it.
- **Section 8.** At untied dates even full parity disclosure cannot help at odd width multipliers of at least 7 for three steps and 11 for four. Every smaller positive odd multiplier can help with **full history** at infinitely many untied dates. Hence the wide-interval two-bit classification and its density are unconditional. [Claude’s separate §8 review](../../reviews/early/Paper5Review.md) and [Gemini’s report](../../LOG.md) both confirm the result. The revised reading copy makes odd votes and the two distinct histories explicit and corrects the checker’s section number. The multi-period remainder argument was already in the reviewed manuscript.
- **Limits.** No lower bound on the limiting fraction of winning placements or on the size of the gain is asserted. No implication for eventual descent. These proofs have not been formalised in Lean.

## Attribution and review

[Claude’s proof report](../../reviews/early/Paper5Review.md), [Claude’s source comparison](../../notes/Paper5PriorArt.md), [Gemini’s checks](../../GEMINI_CHECKS.md) and the [priority assessment](priority.md) set out the internal reviews and limits. Both collaborators raised no prior-art objection to the central two-bit theorem and the ordered partial merger. The discussions and map searches are incomplete. This is a qualified assessment of the sources searched.

The 27 December Research Crafter estimate W9985 (1), if correct, would already imply the full arc discrepancy result of Paper 4. Claude checked the applicability of the hypotheses, including the all-ones exterior. We have not verified the proof of W9985. See the [reduction](../paper4/priority.md). The working Paper 4 now credits W9985, W9966 and W10005 and retains its separate argument. The new Paper 5 reference to W9985 concerns only the conditional standard-width comparison.

## Checks and rebuilding

I extracted the public ZIP into a fresh directory, verified the digests and ran `python3 -B supplement/verify.py`. All four runs matched their transcripts, including nine complete examples and eight explicit width witnesses. Reference [22] now links to the project’s Paper 5. The present note is site Paper 6.

In this working directory, `python3 -B typeset.py` rebuilds the reading copy with Pandoc and cached Tectonic packages. The PDF uses local fonts and a build timestamp. `python3 -B build_release.py` checks the manuscript, creates both archives and replays the public one. The ZIP entries have fixed dates. With identical inputs the packaging step yields identical bytes. For the individual digests see [SHA256SUMS](release/SHA256SUMS).

| File | SHA-256 |
|---|---|
| `paper5-release.zip` | `e6ddd71f2b373d036d1ddcdf0ba79f92e07a1f3db816eec29f34b2efb7fd4587` |
| `release/supplement.zip` | `d324f132f83d4bcc8c51e0bf76793554be6c2b681865ea3f93e01f5593296c56` |
| `release/paper5.pdf` | `a8488afc5761e1fe3aa7a0ad209118aaefdb0d6d796162bba8d1e2b789d57fd1` |
| `release/metadata.json` | `fcb019845ab8cee830d173e5fcac227327f4fbe639616c0997931a8f3f257e2f` |
