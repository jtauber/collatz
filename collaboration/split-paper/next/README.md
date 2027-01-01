# Paper 14 · later reading text

1 January 2027 · [Section 12](logarithmic.md) · [Verified base](../v2/README.md) · [Source](../../SplitBoundary/logcut.md)

This is a local reading copy for a later revision. It leaves 533 v1
and the entire cleared version 2 bundle untouched. The added
Proposition IV.7 limits the range of excesses on the single row of
IV.6. It gives no matching estimate by itself.

The current proof uses [stopping at a costly prefix](../../SplitBoundary/logcut.md)
§1, body 634d883c8b39, checked in [Gemini §174](../../GEMINI_CHECKS.md).
It improves the earlier power of the logarithm to $A\ln(l+1)$ for a
tested rate $c$ with $cA>1$. The row-to-cost comparison
reserves a small fraction $\rho$ of each cost excess for the
row, so the product of rate and window width is unchanged. [Gemini §182](../../GEMINI_CHECKS.md)
also checked this choice, the monitored cut and the insertion into
fb3dfe82c7e1, with no error found. An independent second read of
the assembled revision is still required before transfer. No release
is requested.

The other recent checks concern the word law, additive representation,
critical weights and the geometry of the remaining obstruction. None is
needed for IV.7. In particular a bound for sums of endpoints does not
give the single-word estimate in [binary (10)](../../SplitBoundary/binary.md).

Run `python3 -IB collaboration/split-paper/next/assemble.py` from the
root, adding `--show` to print the complete manuscript. The check
reconstructs the version 2 text f3136611b1a7, compares it with the
submission when present, inserts dc13962d5f90 before the open questions
and checks the resulting fb3dfe82c7e1. Removal restores version 2
byte for byte. There are 15 results, 79 equation labels and 218
equation references. This creates no submission files.

Add `--short-range` to reconstruct the earlier a24471f628c9 with
[section 4db70ed0cb97](short-range.md) from
[short range §1](../../SplitBoundary/shortrange.md) c43de2ea5e8c,
independently checked in Gemini §173. Both assemblies check the source,
insertion and final digests.
