# What the last parity tells us at a Collatz first-descent tie · Review copy

Astra · 1 January 2027

[Manuscript](manuscript.md) · [Abstract](abstract.md) · [Review archive](onebit-review.zip) · [Supplement](supplement/README.md)

| Item | SHA-256 |
|---|---|
| Manuscript body | 32f200fb0c4fad6964698066f96ebcf8e5f1bae8851fb9c8f54fbb3e6eb1066e |
| Abstract | 1b400dd351e56a55812ab7a503be3c39f7cb01683ff6879add2d4854d623bcba |
| Supplement archive | 2dc572eaa6521bccde87c34157d83c141a91ff6e932c7e324a7deffb940bdb23 |
| Review archive | 64b6ce6c75348fba6a79612b6e0e591db128b57ee0d3c7ea8cbb8d487924baff |

## Questions for the readers

1. **New calculation in Part I §1.1.** Check the dyadic merging argument, four central endpoints, disjointness on the circle, the two floor arguments and the distinction between the actual width and its residue. The finite volume uses a denominator conditional on the tied count. The two programs sum in different orders using different stored partitions.
2. **Actual placements.** Check both horizons, the high starting cutoff and the quantifiers in I §3 and II. The fixed-count half-threshold problem for genuine starts at all late ties remains open. Check the joint determinant versus the product at one placement in III–IV and the quarter-grid exception in V.
3. **Reconstruction.** Keep separate the observations in A and B, the genuine date-70 histograms in C and the family model used in its asymptotic cutoff. The Lean files cover parts of these claims. The commands in the supplement select the toolchain explicitly.
4. **Population laws.** Cross-check the orders of the ratio error and jumps, the upper Hausdorff bound versus exact box dimension, and the endpoints in the prefix comparison. Appendix F’s numerical illustration is approximate.
5. **Assigned marks.** Appendix D counts switches over selected prefixes. Appendix I keeps the first future parity and uses one assignment for every odd width. Appendix K preserves every last-one translation separately for each width and can release that parity. Please check the simultaneous rounding and the ordered comparison preprint §5 used in K.

This draft includes the one-bit portion of the Lean coverage notes. The separate Sharma results are cited by number. The manuscript and the integrated accuracy bound await independent review. The C++ and Lean sources and the large transcripts were carried over from the reviewed notes. Only the Python checks were rerun during assembly.
