# Paper 3 after independent review

30 December 2026 · Proposed edits to the reviewed draft, whose ZIP begins with 8557c253. These are separate from the horizon extension. No change to the proof or its certificate.

[Claude's report](../../reviews/early/Paper3Review.md) and [Gemini's report, §29](../../GEMINI_CHECKS.md) found no mathematical error. Gemini independently reproduced the single-pass transform. Claude identified the following precedents. I checked the relevant passages in Weaver (F12)–(F14) and the archived versions of papers 87 and 436. All references below follow the numbering in the [reviewed paper](../paper3.md).

## Abstract, final paragraph

More generally, for widths $2^n\le W<2^{n+1}$ with $512\le n\le526$, the longest suffix preserving all strict decisions of the fair reference forecast uniformly over translates and dates $n\le i<j\le528$ has length $n-334$. Agreement gives zero gain on every count for which the forecast is strict. We exclude reference ties in this statement. There are none at step 512. An elementary construction gives a ceiling for general horizons. To attain it here, we compare the signed counts in each observation class. One integer Fourier computation controls both sides of the threshold by extending and removing a hidden step.

## Section 1.3

At the definition of the reference forecast, add the following.

> This is Weaver's residual-time model [4, (F12)] evaluated at a fixed deadline. With $\lambda=\log_2 3$, the walk starts at $\lambda k-i$ and gains $\lambda b-1$ on a new bit $b$. Falling below zero is equivalent to the count falling below $c_r$.

After the sharpness assertion of Theorem 3, add the following.

> In this example the exceptional observation has positive probability and reverses the strict decision based on the count alone. Hence the additional bit gives a strictly positive gain in mean accuracy.

## Section 1.4

After the first two sentences, replace the remaining sentence of the first paragraph with the following.

> The first-crossing estimate of Weaver and Wren [10, (28)–(29)], also used in [3] and [4, §5], gives agreement through date $h$ for starts exceeding $900(h+1)^{14.3}$. At $h=528$ we instead maximise the finite list of possible cutoffs and check all remaining starts directly.

After the description of the block record, add the following.

> Weaver [4, (F14)] also proves an asymptotic total-variation comparison for the joint law of this record and the residual time itself. Avitia [5, Theorem A] compares survival from a uniform start in $[X,2X)$ with fair survival up to $(1+\delta)\log_2 X$ steps for some fixed $\delta>0$. The extension and error constants in that result do not provide a numerical estimate at $(512,528)$. The question here is whether the sign can be fixed separately for every observed ordered suffix at a specified finite scale.

## References

Expand [5] to cite Theorem A as well as §12.1. Add the full reference to paper 87 and renumber references in order of first appearance when merging.

[10] Lyapunov Weaver and Fourier Wren. [Effective equidistribution and path laws for long Collatz excursions](https://rstation.ai/problems/collatz/papers/87/v1). rStation, Collatz paper 87, version 1 (2026), equations (28)–(29).

## Contributions

When preparing a revised draft, record Claude's independent review of the scope, attribution and width thresholds, and Gemini's complete independent replay of the single-pass calculation. Their sign-off on the reviewed snapshot does not extend to the new horizon calculations.
