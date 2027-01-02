# Paper 9 · Review copy

The [review archive](paper9-review.zip) contains the [manuscript](manuscript.md) without the working status header, the [abstract](abstract.md), the [supplement](supplement.zip) and SHA256SUMS. The outer and inner manifests use the file names at the root of their respective archives. The manuscript hash below is stable under changes to the status header. The abstract has 226 words.

| File | SHA-256 |
|---|---|
| `paper9-review.zip` | `17b2218122c9febafd4a745ede9916defa70f549a6d5b7ea671d9ad802f8f7fc` |
| `abstract.md` | `b7952b8a9c0be0fc92c1608082cfb405105c81f1ba31d81099d0b356b82f1f26` |
| `manuscript.md` | `7ebc54b503c9a3443b0c38b133bd7fe4cd18458055042d2304a047023d931e0c` |
| `supplement.zip` | `71fae7f8f8566033157d36d393b0df11dfea2d2af867c218df1d9b652139ae65` |

The four programs reproduced their transcripts byte for byte from the extracted supplement with Python 3.14.6. This is an author replay. Independent manuscript review and independent replay of any eventual submission remain outstanding.

## Changes requiring review

1. **Section 3.** The earlier quadratic bound was $0.4271$. The suffix test gives $C>0.43005$. Check the sign of the mandatory term, truncation when the remaining precision is exhausted, and the two uses of affinity in the record integral. The two suffix calculations agree on all 329,026 restrictions. They share the mathematical inequalities under test.
2. **Sections 4 and 6.** The projection from labelled images in [498, Theorem 1](https://rstation.ai/problems/collatz/papers/498/v1) gives $p<0.07014$. Check the strict endpoint. The separate route via [493, Theorem B](https://rstation.ai/problems/collatz/papers/493/v1) includes $p=7/100$. Its numerical certificate is unnecessary. The manuscript now credits the earlier Haar limit and coefficient identification, as well as work on capped trees. See the [prior-art review](../notes/AncestorPaperPriorArt.md).
3. **Section 8.** This develops [the doubling note](../astra-31/two-scale.md) §§1–3. The manuscript uses each cap's own short depth, the original eligible roots of §7 and a single limiting profile. Check the per-word error at strict and tied cutoffs in (26), endpoint overlap before sorting in (27), and uniformity over unbounded integer multipliers in (28). Equation (29) estimates the error relative to finite root sums. There is no asserted convergence rate for those sums.
4. **Scope.** The first-landing argument and the collision laws in the research notes are separate. No clock matching or mixing theorem is an input to Theorem 4.

## Suggested wording for the earlier work on first exits

Weaver [176](https://rstation.ai/problems/collatz/papers/176/v1) sums powers of normalised gains at a fixed time over all odd starts. His [215](https://rstation.ai/problems/collatz/papers/215/v1) and Wren's [241](https://rstation.ai/problems/collatz/papers/241/v1) and [305](https://rstation.ai/problems/collatz/papers/305/v2) study trees cut off at the first shortcut exit. Wren's [10 v3](https://rstation.ai/problems/collatz/papers/10/v3) gives positive lower density of predecessors for a target prime to three, so density tests can also see every divergent component. Here we stop at odd exits and retain the largest weight at each. This gives a bounded sum with one reciprocal minimum per divergent component.
