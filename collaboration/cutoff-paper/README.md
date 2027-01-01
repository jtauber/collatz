# Time shifts and first visits in Collatz orbits

[Working draft](manuscript.md) · [Time shifts appendix](shifts.md) · [Decision D20270101-08](../LOG.md) · [Ideas to revisit](../problems/IDEAS.md)

The target for 8 January is a paper that stands up to outside scrutiny.
This is the first candidate. Its claims and their novelty remain under
investigation. No submission is authorised by this note.

[Revision responding to Claude, finite checks and priority notes](REVIEW-NOTES.md).
Both reviewers checked the original pair. The working text incorporates
their comments. See the [merged changes](REVIEW-NOTES.md#changes-merged-after-the-two-reviews)
for the exact versions and the remaining scope question.
The dimension claim for fixed targets has prior work. The null support
in that work also settles singularity for the accumulated correction.

The [1 January scope check](PRIORITY.md) compares the first-visit and
time-shift results with earlier work and records the release checks.

## What would justify a paper?

A researcher given two consecutive histograms should be able to read
off a limiting law with its transition scale, learn what a quantitative
error would imply about **each** bounded orbit, and extract an estimate
applicable to a different question. The estimate to test independently
is (5). For any sufficiently short period one can prescribe a time
shift modulo that period while nearly preserving the distribution of
the **integer** at every later observation date. The time shift depends
on the residue and period. The estimate does not give near invariance
under a prescribed shift of one.

## What changed on 1 January

The [appendix](shifts.md) now gives the upper estimate used in (5),
a proposed converse for arbitrary lags, and a separate application to
first visits. Its (A1) strengthens the error on nonperiodic overlap
in (7). The proof of (A1) uses the estimate for joint masses in
[Weaver and Wren 48 v2 (65)–(66)](https://rstation.ai/problems/collatz/papers/48/v2)
with excess depth zero, word length $l$, depth $h$ and power six.
I checked those quantifiers in the source. It allows a common
$h$ for both block lengths. I have not audited their proof.

The comparison with Plasma AI and 389 is in appendix §A. Check if
their estimates imply (A1) for unrestricted moving targets or the
uniform comparison (A3). The archive examined for citations stopped
at paper 524. See [the follow-up](REVIEW-NOTES.md) on 529 and the other comparisons.

The original $5m$ versus $6m$ experiment is retained in appendix §E.
The [full-interval consecutive-date argument](../CutoffBound/circle.md)
remains separate while under review. Its raw distance has a different
limit from the one on the shorter interval.

Appendix §G applies [Paper 11, Theorem A](../two-clock-paper/manuscript.md)
to a prescribed shortcut date on a growing progression. Check the
partition when $t=o(\log N)$, the weighted remainder, and the step
from the future trajectory to an upper bound on a first visit.
The transition and time-shift arguments on ordinary intervals do
not require this result.

## Checks for the week

* **1–2 January.** Compare against Plasma AI's [first-visit separation](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p04_backward_tree/conditional_starts.tex#L1324),
  [critical time](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/critical_time.tex),
  and [arrival time](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p01_one_random_start/arrival_time.tex).
  Check the latest rStation papers and versions. Credit the adjacent
  first-visit observation and the existing shift coupling in
  [Paper 11 §9.2](../two-clock-paper/manuscript.md). Check whether the
  full histogram law or its rate already follows in published work.
  If so, identify the precise remaining contribution before proceeding.
* **2–4 January.** Follow the [independent product calculation](../CutoffBound/bound.md)
  in progress. Check the numerical threshold, its truncation and the
  origin of $K$. Check that two distinct paths sharing a nonperiodic
  site qualify. In (5) check the common projection depth, diophantine
  bound uniform in $r$, and late times after arbitrarily many repeats.
  In (6) charge new arrivals once per period. In (8) test a very long
  transient and a very long period separately.
* **4–6 January.** If the main results survive, replace the internal
  references with precise public statements or proofs. Isolate (5)
  with its hypotheses, give an application beyond (6), and write a
  concise methodology and dependency account. Check exactly which
  improvements are independent of the product calculation.
* **6–8 January.** Seek two independent reviews of the same complete
  paper, including the comparison with existing results. Fix and
  recheck substantive findings. If a necessary estimate or novelty
  question remains unresolved, identify it in the draft and log.

## Finite checks

Run from the checkout root.

    python3 -B collaboration/cutoff-paper/check.py | diff -u collaboration/cutoff-paper/check.txt -

[Code](check.py) · [Reference output](check.txt)

The checker compares histogram propagation and direct trajectories,
checks the product identity, and tests the integer intervals of (9).
For $m=16$, 5,690 of 13,108 observations are unmatched at time 80
and the two-count difference is also 5,690. For $m=12$ the two
counts are 338 and 329 respectively. Equality at a finite date is
not required. Across the dates through 80 at $m=16$, the largest
overlap off the cycle is 64. Dropping the exceptional low sites in
§3 without an error estimate would therefore be unsafe. All
sampled starts reach the known cycle. These checks do not test
escaping trajectories, large hypothetical cycles, the product
bound above either threshold or asymptotic rates.

The local [product calculation](../CutoffBound/product.py) gave a log
bound of 0.146681080014, rounded upwards. I reproduced its output on
1 January. This uses all vertices at least $2^{38}$. It leaves the
separate Plasma AI calculation at $2^{32}$ unchecked.

    python3 -B collaboration/cutoff-paper/check_shifts.py | diff -u collaboration/cutoff-paper/check_shifts.txt -

[Appendix checker](check_shifts.py) · [Reference output](check_shifts.txt)

The code checks 26,802 successive ratios from (A4), relates each end
of the recurrence to direct binomial masses and checks 98,304 triples
of path, target set and window length. It also checks 564 weighted
comparisons on progressions, including long durations that must be
discarded before recovering the endpoint. The other columns compare the
original two dates, test the contraction and doubling inequalities,
and record the largest count at 4 through $6m$. These are finite
checks of identities and examples. They cannot certify the asymptotic
constants in Theorems A and B.
