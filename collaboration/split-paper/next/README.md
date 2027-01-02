# Paper 14 · later reading text

2 January 2027 · [Section 12](logarithmic.md) · [Section 13](continuation.md) · [Verified base](../v2/README.md) · [Source](../../SplitBoundary/logcut.md)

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

### One continuation for many translates

The new Proposition IV.8 gives a different test for the same
upper bound. All $6^k$ translates have a common continuation.
At a record for the tail probability their union within **any**
chosen prefix cell costs at most an explicit factor in probability.
These records need not be records for the integrated tail in §11.
The expansion needed for a contradiction is open.

The source is [cube §§1–4](../../SplitBoundary/cube.md) 5ddb18782498,
independently checked in [Gemini §177](../../GEMINI_CHECKS.md).
The reading text takes $m<n$ to avoid a boundary convention at
zero and uses only consecutive pairs. It includes the conditional
version allowing the budget to depend on the cell. The new wording
e37de0004289 and insertion into fff1ba049a92 await independent
review. The results on sums of words and random multipliers are
separate. No transfer or release before both checks.

### Replay

Run `python3 -IB collaboration/split-paper/next/assemble.py` from the
root, adding `--show` to print the complete manuscript. The check
reconstructs the version 2 text f3136611b1a7, compares it with the
submission when present, inserts dc13962d5f90 before the open questions
to recover fb3dfe82c7e1, then adds e37de0004289 to obtain
fff1ba049a92. Removal restores both earlier texts byte for byte.
There are 16 results, 79 equation labels and 218
equation references. This creates no submission files.

Add `--logarithmic` for fb3dfe82c7e1 (15 results) or `--short-range` to reconstruct the earlier a24471f628c9 with
[section 4db70ed0cb97](short-range.md) from
[short range §1](../../SplitBoundary/shortrange.md) c43de2ea5e8c,
independently checked in Gemini §173. All three assemblies check the source,
insertion and final digests.
