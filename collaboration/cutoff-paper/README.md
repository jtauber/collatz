# Time shifts and first visits in Collatz orbits

**2 January · first-visit candidate.** [Revised text](revised/first-visits.md)
1f5e6ebce9ea addresses the three wording points in [Claude’s
read](../reviews/claude/cutoff-paper/candidate/READ.md). The independently
read [frozen text](candidate/REVIEW.md) 0739265c9e91 is unchanged.
Both full readings passed on that version, including [Gemini §211](../GEMINI_CHECKS.md).
Only lines 273 and 681 differ. Section 4 now states the floor bound
explicitly. Section 8 identifies display (22) of [7] and gives the
pointers for tightness of the minimum and proportional intervals.
Run `python3 -IB collaboration/cutoff-paper/revised/check.py` for the
digest, self-reference and numerical checks with the original supplement.
Refresh the [comparison](../problems/reading/plasma.md) and intervening
work before release, and check the final text and bundle separately.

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

## Proposed strengthening for 8 January

**1 January, second route.** [Predicting the time of a first visit
from its exact location](prediction.md) is a separate candidate for
the main argument. The proposed estimate lets the reader choose a
different clock and guess at every entry point. It gives the same
sharp constant for one date and an alternative proof for several
dates with a shared target. Section 6 applies it to the collision
estimate of [rStation 265](https://rstation.ai/problems/collatz/papers/265/v1)
when the anchor can vary with the octave. The [priority check](NOVELTY.md)
derives both bounds from earlier work and retains the visitor
density in the upper bound. Treat this as a corollary. The result
about outgoing records in 265 has additional hypotheses.

The [source comparison](prediction.md#7-what-can-be-cited-and-what-remains-to-check)
includes the relevant clock and site results of Freund and Plasma
AI. The new estimate controls the largest probability at each
site at the inverse square-root scale. I checked the quantifiers
in Weaver and Wren 48 v2 (62), (65)–(66) for both powers six and
twelve. Their theorem is an input. Its proof has not been audited
here. [Finite checks](check_prediction.py) and [output](check_prediction.txt)
are separate from the existing supplement.

[Gemini §§158 and 162](../GEMINI_CHECKS.md) cover the windows proof
and optimiser and the separate prediction candidate respectively.
For assembly, the [comparison with prior work](NOVELTY.md) recommends
leading with (1), (2) and the shared target in (12). Give one proof of
the shared result and keep (G) only with its additional inputs stated.
Leave the fixed-target specialisation of atoms (14) to
[prior work](../CutoffBound/fixed_targets.md). The new
[odd-count list argument](odd_lists.md) tests the difference from
Plasma AI's known-date result. It needs independent checking before use.

A separate [clock profile and optimal lists](profile.md) extends
prediction to an explicit ordering of guesses, with a proposed error
estimate from one guess through the square-root range and beyond.
The new step uses near equality in the disjoint shift bound.
[Gemini §178](../GEMINI_CHECKS.md) found no error in fb89219788de,
including the zero margin and the uniform estimate for small lists.
Keep the extension separate for Claude's second check in the
assembled reading. Credit the absolute accuracy for macroscopic
lists alone to the existing joint law and a lattice calculation.

How much of a sample can first hit **one chosen set** in a prescribed
window? The [working proof](../CutoffBound/first_windows.md) proposes
an answer even when the window crosses the typical time of the
minimum. A single day, two adjacent days and a growing window make
the change from phase dependence to a normal law visible. The late
case would recover the density of escaping orbits. This does not
establish that the density is zero or rule out other cycles.

Work on the existing [first-visit card](../CutoffBound/atoms.md)
under D20270101-15. Keep the reviewed manuscript and appendix intact.
The following is a proposed schedule. The older checks below still
apply to any material carried into the candidate.

| Date in January | Work | Condition for inclusion |
|---|---|---|
| 1–2 | Gemini has been asked to check (G), (R) and (W) independently. Astra checks the literature on optimising over moving sets and compares the cited projection and clock hypotheses with their use in the proof. | Resolve the simultaneous cuts, enlarged band, sign at a phase jump and order of limits. Record which inputs were used as stated. |
| 3–4 | Astra prepares a separate candidate around the strongest result that survives. Include a construction and the exact finite algorithm with comparisons against enumeration. | State the gain over prior work explicitly. If (G) fails, retain verified early windows. If (W) fails too, assess the sharp one-date result on its own. |
| 5 | Fix the candidate text, references, code and transcripts together. | Replace internal dependencies with public statements or proofs. Give both readers the same versions. |
| 6–7 | Seek independent complete readings by Claude and Gemini. Reconcile and recheck changes. | Both readers must cover all included claims. Earlier reviews of the old text or parts of the proof do not suffice. |
| 8 | Assess the checked version for release. | If the strengthening is unresolved, keep the previously reviewed pair separate and describe the remaining gap. No automatic submission. |

The full late one-date profile in atoms §§5–6 is optional. The
growing-window proof avoids the distribution of the accumulated
correction. Keep the time-shift results and the histogram criterion
only where they serve the argument. Show the finite gap between the
explicit construction and the exact optimum, even when it is large.

## One target for two dates

2 January · Working comparison for [prediction (12)](prediction.md).
The [calculation](compare_targets.py) and [transcript](compare_targets.txt)
are separate from the reviewed proofs and await independent checking.

Of the first 131,072 starts, 7,382 first reach the best set in the
family below on date 33 or 34. The unrestricted optimum is 12,204.
The predicted endpoint for two dates improves on the one-date choice
by 573 starts even after optimising the delay for each.

| Starts | Dates | End 1 | End 2/3 | Unrestricted | Gap from better band |
|---:|:---:|---:|---:|---:|---:|
| 512 | 17–18 | 22 | 22 | 79 | 57 |
| 4,096 | 23–24 | 188 | 286 | 510 | 224 |
| 32,768 | 29–30 | 1,566 | 1,815 | 3,413 | 1,598 |
| 131,072 | 33–34 | 6,809 | 7,382 | 12,204 | 4,822 |

**Family tested.** Put $N=2^m$, $t=2m$ and
$R=\lfloor (3/2)^m 2^{\lfloor t^{1/4}\rfloor}\rfloor$.
For $R/2^{16}<y\le R$ divide $2^m y/E$ by powers of three to
obtain $r(y)\in(1/3,1]$. Set $r=0$ outside the band. The two
choices $E=1,2/3$ are the multiplicative phases of $0,1-\log_2 3$.
Neither folded phase can equal 1 here, by the factor of two in the
numerator. Use the same target $T^{-d}\{y:r(y)>q\}$ for both dates.
Vary $1/3\le q\le1$ and $0\le d\le\lfloor\sqrt t\rfloor$.
The fixed band thickness, rounded height and unrestricted choice of
delay in that range are finite test parameters. The comparisons give
no estimate for the rate in (12).

**Counting all cuts.** For a start $x$ put $r_j=r(T^j x)$.
The first hit of the pullback is at $i$ exactly when

$$
\max_{d\le j<d+i} r_j\le q<r_{d+i}.
$$

For each of $i=t-1,t$, add one at the left endpoint and subtract
one at the right whenever this interval is nonempty. Use rank zero
for an earlier maximum outside the band. Summing in order over
distinct rational cuts handles ties and yields the counts at all
widths. Maximise their sum with a single $d,q$. At $m=17$ the
winning $E=2/3$ has $d=0$ and $q=123142144/129140163$, giving
4,505 and 2,877 hits. For $E=1$, delay one raises 6,244 to 6,809.

The script builds each winning inverse image and replays its first
hits from time zero. It checks all 1,346 cut and delay choices for
$m=3,\ldots,7$ with $R=N$. It also checks the [unrestricted
optimiser](../CutoffBound/first_windows.py) against all 4,240 subsets
of the two dates' endpoint sets for $m=3,4,5$ combined. Removing
other target sites can only eliminate earlier obstructions. Run
from the checkout root with assertions enabled.

    python3 -IB collaboration/cutoff-paper/compare_targets.py | diff -u collaboration/cutoff-paper/compare_targets.txt -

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

Appendix §G applies [534 v1, Theorem A](https://rstation.ai/problems/collatz/papers/534/v1)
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
  [534 v1 §9.2](https://rstation.ai/problems/collatz/papers/534/v1). Check whether the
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
