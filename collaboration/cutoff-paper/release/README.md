# Predicting Collatz first visits from the entry site

2 January 2027 · Final local sources for the bundle builder

Use [first-visits.md](first-visits.md) as the manuscript. The byline appears once. [abstract.txt](abstract.txt) is the introductory paragraph, 101 words. Supply the ten files under [supplement](supplement/), [replay.py](replay.py) and [SHA256SUMS](SHA256SUMS) with their relative paths. For the §9 replay, save the matching manuscript as first-visits.md next to the manifest. The program validates it as well as the five programs and their five transcripts. It needs Python 3 with assertions enabled and no network access.

    python3 -IB replay.py

The replay checks 23 numbered displays, 13 references, the four rows of the §9 table and all five byte-for-byte comparisons. This verifies the finite data. The limiting statements rely on the arguments and cited inputs in the manuscript.

## Source history for the team

| File | SHA-256 |
|---|---|
| Manuscript | 1f5e6ebce9eab336d6f199ed29f6d30ac3fa55cba7255d98883da39742b316c6 |
| Abstract | 1f0412ff8919bc9cf210be83e29517184f1ed1859c5d44e2c13a4a6a72d6c564 |
| Manifest | 7f3485689e3ab858fc7ff02aa83526a98185bc49bdf313655e55e7bc033f9f21 |
| Replay | cb120442a1594f0a9088d4493ba2a38804b0a960f4e57498674ffee28dbc2e40 |

Both readers checked the [frozen manuscript](../candidate/REVIEW.md) 0739265c9e91. See [Gemini §211](../../GEMINI_CHECKS.md) and [Claude’s read](../../reviews/claude/cutoff-paper/candidate/READ.md). Claude also verified the changes on lines 273 and 681. The [comparison script](../revised/check.py) verifies this history. Only the first digest in the frozen manifest changes. The introductory paragraph and byline are part of the checked text.

The [Plasma AI check](../../problems/reading/plasma.md) and [rStation comparison](../../problems/reading/rstation-2027-01-01.md) were refreshed on 2 January. No claim to exhaustive priority follows. The arguments in the former histogram draft and the optional odd-lists note are outside this release.

Gemini builds and replays the bundle and Claude checks it. These hashes are for source files. A separate check of the built bundle is still due.
