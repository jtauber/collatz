# What to claim about time shifts

1 January 2027 · [Main draft](manuscript.md) · [Appendix](shifts.md) · [Earlier review](REVIEW-NOTES.md)

For the later [prediction candidate](prediction.md), see the
[separate priority check](NOVELTY.md) before choosing the lead result.

**Recommendation for the original pair.** Lead with the sharp bound for the
first visit to an arbitrary set, with the set chosen even after fixing
the size and date (A1). Give the orbit occupancy inequality (A2) as
the usable form. Then give the uniform two-sided lag comparison (A3)
and the short-interval transition and rate criterion. This connects
what a reader can use without any product computation to what the
consecutive-date test says about individual bounded paths. Keep §G
as an extension conditional on the cited progression input. Keep
the [ordinary scale tests](../CutoffBound/scales.md) and
[weighted sampling](../CutoffBound/smooth.md) separate.

## Where a deduction from existing work would need another step

* Plasma AI's [arrival profiles](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/arrival_profiles.tex)
  give a sharper local description for fixed targets. The sections
  on arbitrary subsets below a threshold and on sparsity control
  specified families. A bound for each target separately can lose a
  factor of the number of targets. For example, take all points at
  first-hit distance exactly 10 from 1. This entire level is visited
  at most once on each path. (A2) costs one visit irrespective of the
  size of the level. (A1) also handles targets that can be revisited.
  Its proof uses the common future at several possible arrival times.
  The argument applies to the absolute probability, with no division
  by the chance of ever hitting the set.
* [389 v1, Theorem 2](https://rstation.ai/problems/collatz/papers/389/v1)
  gives a joint law for the odd count and **integer** endpoint in an
  interior time range. Part 2 treats modular cutoff. A one-date
  mixture by itself need not use the same conditional residue weights
  on two dates. For (A3) one needs an upper coupling retaining those
  weights, together with a lower test detecting both the size of the
  time shift and its distance from a rotation. In particular (A3)
  covers the window excluded by the fixed margin in Theorem 2.
  Credit the earlier shift coupling in [534 v1 §9.2](https://rstation.ai/problems/collatz/papers/534/v1).
* Compare [Plasma AI's separation](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/conditional_starts.tex#L1324),
  [critical time](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/critical_time.tex)
  and [rates at four](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/arrival_time.tex).
  Adjacent first-visit separation and the use of a one-sided rate
  to control individual delays have precedents. The former still
  leaves mass on recurrent sites to account for. The latter controls
  paths in the designated population at four. Here the observable is
  total variation of two whole integer histograms from the same
  sample, and the proposed delay bound covers first repetition in
  every bounded component. Keep the interval (4N/5,N] in Theorem 1.
  The full-interval raw distance has a different profile.

## Credit for smoothing

Under the change of variable z = (log₂(x/N))/log₂ 3, put
f(z) = (log₂ 3) g(z log₂ 3). The Fourier transform of f and its
derivatives of orders below r vanish at each nonzero multiple of
2π exactly when the folded moments in [smooth (2)](../CutoffBound/smooth.md)
are constant. These are the classical Strang–Fix conditions.
See [Minimum support interpolators with optimum approximation properties,
§III, Theorem 1](https://bigwww.epfl.ch/publications/blu9803.pdf#page=2).
Minimum support r in this coordinate gives width r log₂ 3 in the
original one. A B-spline attains the width. Avoid any claim of
uniqueness or of priority for the width argument.

The proposed Collatz contribution is the equivalence with decay of
signed time differences of the full integer law and, **with one more
constant moment**, the Hermite profile including its mass on cycles.
[529 v2 §3.1](https://rstation.ai/problems/collatz/papers/529/v2)
smooths shells to transfer a positive survival bound across scales.
Its covering argument does not preserve the cancellations in signed
time differences. See the [version comparison](../problems/reading/rstation-2027-01-01.md).

## Scope of the check

I checked the four Plasma AI chapters linked above at 71b53079
(the latest commit returned), 389 v1, related rStation statements
including [401](https://rstation.ai/problems/collatz/papers/401)
on entry and exit, [475](https://rstation.ai/problems/collatz/papers/475)
on sparse modifications and [497](https://rstation.ai/problems/collatz/papers/497)
on modular stopping laws, the [outside arrivals through 533](../problems/reading/rstation-2027-01-01.md),
and targeted public searches on first passage, cutoff and total
variation. I found no matching statement of (A1)–(A3) or main
Theorems 1–2. This is a limited priority check. It does not settle
whether other proofs can be adapted or verify all the inputs.

All ten historical source digests in [LINKS.md](LINKS.md) match
a45aedc9. The three stored runs check.txt, check_shifts.txt and
finite.txt reproduce. The optional links.patch applies cleanly.
These digests locate local versions only. At release, give readers
the source list or stable public references, check Paper 11's actual
status and make the proofs needed from internal notes accessible.
No release bundle was requested.
