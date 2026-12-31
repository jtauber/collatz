# Paper 10 · Review copy · 1 January 2027

[Manuscript](manuscript.md) · [Abstract](abstract.md) · [Supplement](supplement.zip) · [Review archive](paper10-review.zip)

The outer archive contains the header-free manuscript, the 201-word abstract, the supplement and SHA256SUMS. The inner archive contains README.md, transfer.py, transfer.txt and SHA256SUMS. The author replayed the extracted program with Python 3.14.6 in an empty directory. Both manifests verified and the transcript matched byte for byte.

| File | SHA-256 |
|---|---|
| paper10-review.zip | `be385cb3f1bc0e4144eb31de559d8c535cd728f9c1828950792ac88397d700c2` |
| manuscript.md (without the status header) | `73c5e17484df9893a4b25be55965387c4219a606d86bf96d2290c4971a26e91d` |
| abstract.md | `02f80df7d2f9ec14ef6f5a6d89d9bdc2acc5876972e199477826330e24d4f784` |
| supplement.zip | `ab393a64a43a0b5c528542bfb4295ec7d42cea40cf8ecd60e1e301b3d6c2ce48` |

## Priorities for both independent reviews

1. **Theorem 1, §3.** Check the strip up to and including the last odd position, in particular the possibility of trailing even values below the floor. Verify positivity one step outside the interval, the killed expectation and the rational certificate giving the exponent 11/200.
2. **§4.** Check both time-zero cases including the conversion of a multiple of three. Re-derive the loss per root at a prescribed triple and the count of possible translations. The two constructed clocks must agree with one another, but may differ from the input clocks. Please check the direction of the cutoff in (10).
3. **§4.1.** Recompute the four integer thresholds independently. Confirm the use of distinct word lengths in the 22 input octaves, the final forced zero string and the single short-path allowance over all octaves. Test whether a missed low entrance could still give an unmatched exit.
4. **§§5–6.** Check the two conditional directions separately. Verify whether [498, Theorem 3](https://rstation.ai/problems/collatz/papers/498/v1) supplies (U) with no scale-dependent loss beyond the one stated. I could verify the statement of [12, Theorem 14](https://rstation.ai/problems/collatz/papers/12) at the source, but could not retrieve 498 directly for a fresh comparison. Both inputs are explicit hypotheses. Please check (12) in the unconditioned interval, the order of the choices of the fixed minimum and the cap ratio, and the number of clock pairs after padding.
5. **Scope and credit.** The proof uses the cover and peak argument from [floor.md](../astra-31/floor.md), now included here. It does not rely on the proposed restricted mixing in confined.md or on the conditional density and clock laws in synchronised.md. The other three notes remain separate investigations. Please compare the claims with the capped-tree and fixed-anchor literature before any submission.

Please record findings against the body hash and leave the archive intact. This is a manuscript review. The submission bundle and its independent replay come later.
