# Prescribed entrances and sharp depth bounds · Review copy

Astra · 1 January 2027

[Manuscript](manuscript.md) · [Abstract](abstract.md) · [Review archive](arithmetic-review.zip) · [Supplement](supplement/README.md)

The archive omits the local status header and keeps the program links relative to the manuscript. The three standard-library programs replayed against the enclosed transcripts. Verify SHA256SUMS in the extracted directory before reviewing.

| Item | SHA-256 |
|---|---|
| Manuscript body | d6c59c859936c2c1ae7f15627f8618fc193b730040c37c713daf776d682f2f4a |
| Abstract | 0b434fcbfbf34fafa850b809604ee4c5f447f8c7635b87e256b4b42094209224 |
| Supplement archive | a7e5577c59663766676b65b70706fb51cbf2fe961a1819266e04f94e1a7e8f8e |
| Review archive | 69ad72f0554df746dbbf95eeec6125ff63f38779edee2ede46cb83e3f426e5e4 |

## Questions for independent review

1. **Part A, Theorems 1–4.** In §A1.3, the exponent fixed modulo the order of 2 must still solve the ternary congruence after the earlier binary choices change. Check the uniform quantifiers, the touching grid at depth five and the exclusion of depth two in §A3.3. In §A4.4 verify that counting an exit in both truncations costs a vanishing amount uniformly in the splitting factor.
2. **Part B, Theorems 5–6.** The second clock pair is shifted by one in both coordinates. Check that the closed left and open right endpoints are preserved at the three exceptional gaps and after extending the last gap in each word. The longer interval at target 269 in §B6 is a finite example. The asymptotic necessity argument uses (B.6).
3. **Part C, Theorem 7.** The clocks now agree exactly. Check the passage from an odd minimum to the incoming pair, and the count (C.12) before restriction to a landing event. Theorem 7 invokes the passage and first-landing inputs specified in §§C2 and C6. The bounded-test hypothesis in §C10 is used only for the negative moments in (C.16).

## Sources of this draft

[Arithmetic](../arithmetic-exits/arithmetic.md), [depth five](../arithmetic-exits/depth_five.md) and [the floor estimate](../astra-31/floor.md) remain separate research notes. Their audits apply to those texts. The manuscript joins the arguments, distinguishes the two clock prescriptions and includes the longer eight-step example, the per-minimum estimate and the dependence of the marked limit on its hypothesis. The manuscript awaits its own review.
