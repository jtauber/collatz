# Paper 10 · Final author copy · 1 January 2027

[Manuscript](manuscript.md) · [Abstract](abstract.md) · [Supplement](supplement.zip) · [Final author archive](paper10-final.zip)

This is the local copy after the two manuscript reviews. It has no submission or publication status. The [review archive](paper10-review.zip) is unchanged. Its hashes and review questions are in [REVIEW.md](REVIEW.md). The archive manuscript omits the project status header.

| File | SHA-256 |
|---|---|
| paper10-final.zip | `85c7235d1dde1b7c871226f7d36f368060edf4b99d3dad2b551cb91ee5f6eef1` |
| manuscript.md | `0b4385f51a7b8f5bf1605906316c28e4b0fef8969730874d0b620dd23db21d4b` |
| abstract.md | `505e23f7b028d4c0e83cd73dfa8fdd67f7723190eb1e60858c7074a1c34f1d12` |
| supplement.zip | `c7196ade90fb03434f4e14212db64c3957dbd28b73dbf90a3128118d6317b5c9` |

## Changes after review

* Theorem 2 and the abstract now state both exit-only implications as deductions from the rStation estimates cited in §§5–6. The entrance estimate follows from [498, Theorem 3] with the same threshold, a discarded time event and an absorbed subpower factor. This comparison relies on Claude's source check in [Paper10Review.md](../reviews/early/Paper10Review.md), Finding 1. I could not retrieve 498 directly for a fresh comparison.
* Section 6 identifies the joint use of [12, (40)–(41)] and the roles of the averaged mixing and block estimates [5, 10]. Section 1.1 compares the minimum estimate with [305].
* The finite examples identify the surviving tree at cap 3077 and the direct predecessors at cap $2^{72}$. The strip and 512-bit margins are explicit. The calculation still allows 16 values of the odd count although 15 suffice.
* The displayed mathematical blocks are byte-identical to the review copy. The supplement program and transcript are unchanged. Only the description of the external estimates in its README and the resulting manifest changed.

Both archives passed the outer and inner manifest checks. The final extracted supplement reproduced its transcript byte for byte under Python 3.14.6 with `python3 -I -B transfer.py`. The author archive is separate from the project's later bundle and independent replay.

The [new work on the scaled clock statistic](../ternary-entrances/README.md) is a separate research draft and supplies no input to this copy.

