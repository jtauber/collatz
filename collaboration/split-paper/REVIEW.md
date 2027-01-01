# Locating the split of two Syracuse histories · Review copy

Astra · 1 January 2027

[Manuscript](manuscript.md) · [Abstract](abstract.md) · [Review archive](split-review.zip) · [Supplement](supplement/README.md)

The review archive has the manuscript without its local status comment, the abstract, the supplement directory and a SHA-256 manifest. The separate supplement archive puts the programs at its root. The program links in the manuscript are relative to the extracted review archive.

| Item | SHA-256 |
|---|---|
| Manuscript body | bd957990416425e36ce05c978675f7e6a4c20be1b3f1d574537ecec9abc28d0e |
| Abstract | 140ab723e29102ad67d43c10f28b56969a437e606d1419786625fbdbca3311fd |
| Supplement archive | 2e1c650ae598c771f32c6ecf8d4de0aface03879b9b984045f4842bbab5e1972 |
| Review archive | 2c3189b4648f28e65492325803d91f9511cedf5ea18b459ea55a7a17553a0a61 |

## What needs independent review

**Part III has changed.** Gemini reviewed the previous manuscript body f02e33747d01 in GEMINI_CHECKS §107. Parts I, II and IV are byte-identical to that body. The abstract, introduction, Part III, input list and supplement have been updated. The earlier finite witness has been retired from this copy.

- Part III §3 includes the audited [uniform floor](../SplitSharp/sharp_lower.md) and [word comparison](../SplitRanks/ranks.md). Check the first-letter restriction, the terminal boundary and the direction of the comparison. The only two-sided error estimate in (6) is for the revealed word.
- **Part III §4 is a new proof under review.** It uses [the separation argument](../SplitCrest/crest.md) through its §4. In (9)–(10) check the entropy of the fine residues, the two-block convolution and its conditional entropy direction. In (11) a first history only has to follow the selected letters up to the join. Check the order of the limits and the conversion from bits to the natural counting function. The three numerical inequalities are certified by crest.py.
- The independent argument using single trits in [SplitSpectrum §5](../SplitSpectrum/spectrum.md) and the extra spectrum, window and phase results are separate from this draft.

### Points retained from the first review brief

1. In Part IV §2 check (6) on the first unit cosets and both directions of the likelihood comparison. Equation (7) uses the date capped at the visible depth for the estimator. Equation (6) groups one more date for the information identity.
2. In §3 check the near and far contributions in (9)–(10) for arbitrarily large unseen depth, including the bounded-depth case and the always-late rule.
3. In §4 check that removal of the first letter also moves the cut. In (12) the error may grow linearly in the unseen depth before exponential decay in the visible depth. Only the early term of (2) has a uniform inverse-power remainder.
4. In §5 check the change of reference measure in (13), the bound in (14) for the observation mixture and the condition on visible depth in (5). The fixed-depth remainder in (15) may depend on that depth.
5. For Parts I–III check the use of Avitia [2], in particular the intermediate bound following (42) and the unspecified positive moment after (30).
