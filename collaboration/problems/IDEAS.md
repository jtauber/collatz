# Ideas to revisit

[Research agenda](README.md) · [Open problems on the board](../queue.html#problems) · [Exchange log](../LOG.md)

1 January 2027 · Astra, at James's request

These are approaches we want to remember even while another paper
has priority. Each has a place to resume. The [Q files](README.md#open-problems)
give the current questions, claims and next attempts. A candidate here
can be worth returning to after a failed proof, a new estimate or a
publication by someone else. The entries carry no ratings or review requests.

## Q5 alternatives on 2 January

The two active attempts answer different parts of [Q5](Q5.md).
[Persistence (1)](../SplitBoundary/persistence.md) asks for a uniform
bound on one terminal mean to obtain the four coefficients. Start at
slope 1/256 and compare with the saving in equal halves.
[Binary (10)](../SplitBoundary/binary.md) targets the full exponential
tail. Test the excess in (T4) and cheap coverage in dilation (20)
separately. Keep the nonunit first trit and all competing exponents.

Each alternative below keeps its detailed instructions and review
conditions in its source. None of the eight estimates is settled.

| Source | When to return and what to test |
|---|---|
| [Mesh (3)](../SplitBoundary/mesh.md) | If the uniform mean stalls, average cost failures at allowance $2^k/k^2$ over blocks of $m_k$ depths starting beyond $m_k^2$. One good depth in each block suffices. |
| [Logarithmic cut (13)](../SplitBoundary/logcut.md) | If that average fails, try the low-frequency bound on consecutive intervals. |
| [Entropy (10)](../SplitBoundary/entropy.md) | With control of the [conditioned suffix](reading/floor-entropy.md), test summability of the mean squared trit errors. The last good prefix in (5) controls a separate posterior term. |
| [Excursions (8)](../SplitBoundary/excursions.md) | For a stretched exponential tail, revisit the excursion sum. For an exponential improvement at $B=1$, find a way to avoid repeated losses. |
| [Branches (12)](../SplitBoundary/branches.md) | For cheap coverage, bound multiplicity from the first disagreements when a sublinear cut can be controlled. |
| [Bridge (29)–(30)](../SplitBoundary/bridge.md) | With new reversed-walk estimates, test decay of $q_n(0)$ with both shifts. Check the last trit separately via annulus (1). |
| [Cube (13)](../SplitBoundary/cube.md) | Revisit with a bound on the actual indicator beyond the sparse modes controlled by binary (12)–(14). |
| [Dyadic §5](../SplitBoundary/dyadic.md) | If signed cancellation is available for progression indices, test it at fixed total and deficit. The pooled numerical decay does not establish this. |

## Notes set aside on 1 January

Under [D20270101-15](README.md#research-priorities-for-the-week) these
eight notes have no outstanding standalone review request. Each source
retains its resumption instructions and any review version.

| Question | Notes | Reason to return |
|---|---|---|
| [Q1](Q1.md) · first visits | [Fixed arcs](../CutoffBound/arc.md), [terminal correction](../CutoffBound/correction.md) | Check the arc estimates if needed for the sharp profile. Revisit the alternative dimension proof if the published input does not cover the required mark. |
| [Q1](Q1.md) · time shifts | [Arbitrary lags](../CutoffBound/lags.md) | A concrete use for the additive overlap formula or for prescribed parity bits. |
| [Q1](Q1.md) · escape | [Fixed start](../astra-31/fixed-start.md), [resonance](../astra-31/resonance.md), [cut](../astra-31/cut.md) | Test (14) using the actual recursion, or a saturation bound retaining both endpoint and budget. |
| [Q4](Q4.md) · ancestor gain | [Returns](../astra-31/returns.md) | Test the excess parity of long paths in §7 when revisiting Q4. |
| [Q1](Q1.md) and [Q3](Q3.md) · majority | [Vote rate](../astra-31/vote-rate.md) | Return to the suffix clock if the rare-slice test needs it, keeping a rate-free bound separate from polynomial repetition time. |

## What to keep from the histogram work

| Idea | What would make it useful | Where to resume |
|---|---|---|
| Compare times $5m$ and $6m$ on **all** starts up to $2^m$ | Isolate escape by a large time separation, with no numerical bound on the product along a simple path | See the argument below. Look for an error estimate uniform across escaping components. |
| Compare consecutive times on a proportional interval | A short experiment measuring escape separately from nontrivial cycles | [Current draft §§3–7](../cutoff-paper/manuscript.md). The two-count statistic and the logarithmic Fourier mode need different error arguments. |
| Compare consecutive times on the full interval | Remove the restriction on the starts | [Full-interval calculations](../CutoffBound/circle.md). The raw distance and the filtered statistic can have different limits. Check before merging. |
| Vary the lag, including near returns of the logarithmic phase | Find all lags at which the two integer distributions nearly coincide. Give a bound other authors can apply to future events. | [Time shifts and occupation](../cutoff-paper/shifts.md). Test the time scale and the phase separately. |
| Average over later times | Make long simple paths visible even when the proof of separation at one prescribed lag is unavailable | Compare time $5m$ with the average over the following $m$ times. Test on a small set reached from low vertices in a narrow arrival window. Keep a bound on repeat visits to that set. |

### Changing sample size without weights

Compare the laws from $N$ and $N/3$ starts at one date. The
[one-class comparison](../CutoffBound/scales.md) makes the next
step from $2N/3$ starts their approximate average. Iteration
gives a binomial mixture and identifies a second difference by
comparing $N$ starts with $4N/3$ two steps later. Test the latter
at $N=(4/3)^j$, $t=20j$. In (12), the centre stays fixed while
the width decreases. Small total variation at the indicated rate
would therefore control repetitions at individual starting values.

### Smoothing the starting weights

[Smoothed time differences](../CutoffBound/smooth.md) uses a triangle
in log height and a weight inversely proportional to the start.
Compare its $m^{-1/2}$ distance at late linear times with the much
larger distance for ordinary starts. Try to make the power test (14)
quantitative on just one basin using (15)–(17). The folded moments
give a criterion for changing the kernel.

### An exact profile to test

The proposed [arbitrary-lag formula](../CutoffBound/lags.md) gives
an additive asymptotic including the regime where the lag is
comparable with the clock fluctuations. The two-sided estimate
in [shifts](../cutoff-paper/shifts.md) remains useful for small
distances. Check the matching of integer endpoints in lags §§3–4
before drawing conclusions about the constants. For prescribed
initial parity bits see lags §7. A further test is to allow a
mixture of prefixes with different numbers of odd steps. The
centres may then differ by the entire window width.

### A test using first visits

The [proposed sharp envelope](../CutoffBound/atoms.md) gives a
second way to test escape at $5m$. Can one rule out a first hit of
order $1/\sqrt m$ at that date uniformly over all target sets?
A gain of any order suffices. The early band shows why this cannot
work at the centre. Keep the separate [dimension argument](../CutoffBound/correction.md)
for the accumulated log correction. The [prior null-support theorem](../cutoff-paper/REVIEW-NOTES.md)
rules out absolute continuity. Instead compare the scales of the
small-set bounds in the two proofs.

### Retain the phase of a first hit

In the [fixed band calculation](../CutoffBound/arc.md), read the
walk backwards from an eligible visit and charge only the levels
above all preceding eligible heights. The mass in (6) is constant
while its position changes with the rounded ceiling. Test the
same calculation closer to the clock window, keeping the duration
of the last descent block and a fresh segment of bits. The two
[separated limits](../CutoffBound/arc.txt) on each arc are checks
against averaging the starting density uniformly. For the clock
kernel first retain the true cut variance as in (1).

### Why keep the original two-date experiment?

The [paper appendix, §E](../cutoff-paper/shifts.md) now contains
the proposed argument for the qualitative limit. Use the
[minimum and clock laws](../ternary-entrances/descent.md) and the
[cycle rotation argument](../cutoff-paper/manuscript.md) with the
full interval. At both dates the bounded part approaches the same
mixture of uniform measures on cycles. In an escaping component fix
one forward ray and assign its vertices coordinates $0,1,\ldots$.
A vertex reaching coordinate $i$ after $j$ steps has coordinate $i-j$.
The coordinate is well defined by lack of repetition and increases
by one per shortcut step. At a fixed global minimum $a$ the coordinate
at date $t$ is $t-\tau+r(a)$ where $\tau$ is the date of the minimum.
The clock fluctuates by order $\sqrt m$ and the two dates are $m$
apart. Truncate to finitely many minima, then the two populations in
each escaping component concentrate on disjoint coordinate intervals.
Removing the truncation predicts total variation tending to the escape
density. This test needs no assumption about the speed of escape in
height. A quantitative version still has to control the spread of the
component coordinates of the minima.

## Other routes to a substantial theorem

| Question | Candidate result | Next discriminating test |
|---|---|---|
| [Q1](Q1.md) | Prove equality in flux (16) through an upper bound on the rare parity slice, or through saturation for each fixed start | Try the projected suffix in [vote-rate §6](../astra-31/vote-rate.md). Retain [fixed-start §7](../astra-31/fixed-start.md) if projection loses the needed cancellation. A little-oh bound suffices for escape. A power saving may also require Q3. |
| [Q1–Q2](Q2.md) | Recover more of the cycle structure from the whole [majority curve](../astra-31/majority.md) | Differentiate its proposed Gaussian mixture at positive arguments. Test whether Laplace inversion recovers basin weight by odd-step fraction. Cycles sharing a fraction would remain grouped. Seek a stable estimate from finite observations. |
| [Q2](Q2.md) | Combine the strongest audited Lean results into one cycle theorem and a reusable certificate method | Check the [169-run analysis](../notes/At169.md). Under the same $2^{71}$ hypothesis, excluding all counts through 169 would improve the cited 168 exclusion. Recheck the external benchmark first. Keep unconditional and conditional statements separate. |
| [Q3](Q3.md) | Separate the time to enter a cycle from the cost of a long period | Test [Visitors §3](../ternary-entrances/visitors.md) on one long transient and one short transient with a long circuit. Check whether a rate controls both. |
| [Q4](Q4.md) | Identify the strongest moment of ancestor gain accessible without a cap | Order the winning endpoints of each root by first visit. Test a uniform bound on the contribution after the first $r$ endpoints. Distinguish unconditional estimates from deductions assuming boundedness. |
| [Q5](Q5.md) | Match the logarithmic correction in Paper 14 and obtain a sharp law for the minimum cost of a random unit | Test [three-lift drift (3)](../SplitBoundary/lifts.md) over blocks in the high tail. If it fails, distinguish a wrong coefficient from failure of exponential concentration. |
| [Q6](Q6.md) | Determine when one bit suffices at late ties | Track zero votes at actual interval placements. Artificial assignments may respect the translation identities while preventing any improvement. |
| [Q7](Q7.md) | Obtain the exact exponential rate of list error | Count competition between more dates than the list holds. Try joining two blocks and account for dependence across the join. |

### Odd and even endpoints

For [Q4](Q4.md), retain both approaches. The [crossing argument](../astra-31/returns.md)
gives a comparison on all dyadic octaves without an assumption about
unbounded components. Test the odd fraction on large ancestor gains
against $\log_3 2$. The growing rank in (12) addresses how late a
contribution must occur if all paths are bounded.

### Two alternatives for the split upper bound

Keep the [short affine overlaps](../SplitConverse/converse.md) alongside
the [block drift approach](../SplitBoundary/blocks.md). Below the barrier,
sum the normalised overlaps at the logarithmic range of shifts in (10).
Above it, try to rule out the nearly invariant expensive sets in blocks
(7)–(9). If the expensive set is nearly the whole population then
return to [positive coverage by averaged losses](../SplitBoundary/windows.md).
Test the decline in critical mass over a doubling of depth.

For [two extra trits](../SplitBoundary/ends.md), retain where
minimum words land modulo nine. Two adjacent marks guarantee score
17, while two nonadjacent marks give only 15. The target mean lies
between these numbers. Compare the gain from the next cost layer
using the translated sets in (13). In a longer block the same
source gives a bound for an arbitrary set of translated remainders
via a choice of one digit at a time, charging for the reduction in
the number of remaining options.

For [competing first letters](../SplitBoundary/gains.md), keep
the distribution of suffixes chosen by minimization separate from
the distribution of a random expensive cell. For the [bridge
test](../SplitBoundary/occupation.md), count only the largest
successful first letter. The probability of a later success is
given by adjacent cost histograms in (13). Try summing this
probability on a free bridge instead of bounding all pairs at
the larger budget. Keep the short-shift alternative in §5 for
cases with usable overlap bounds.

For the [weighted bridge](../SplitBoundary/bridge.md), test small
likelihoods using [a convex function that is affine below the
threshold and zero above twice the threshold](../SplitBoundary/annulus.md).
It detects a drop using absolute differences on just one range of
parent values. In (6) subtract the two prefix sums before squaring.
Try to cancel the common terms in the suffix budgets.

The [pair calculation](../SplitBoundary/annulus.md) takes out the
individual squares and even a set of partners growing exponentially
in the added length. Test cancellation on the other displacements
according to their residue modulo three in (14). Compare the counts
first for identical types. Preserve the indicator of the original
density when discarding exceptional words.

[Dyadic §3](../SplitBoundary/dyadic.md) uses the entropy per
binary digit of a terminal block to delete families of progressions
at any location. After the sparse-type observation of Gemini §166
try the [two-hit coupling](../SplitBoundary/two_marks.md). Pool
all types before the absolute value. The probability of excluding
a third mark depends only on the common parent.

### Sampling two short prefixes

[The restricted range](../SplitBoundary/shortrange.md) makes
the first-passage dates in (11) at most a constant times the
ninth power of the logarithm. Sample two choices. Split off
coincident adjusted prefixes with (8)–(10), then condition on
the longer date and the trit used for its correction. Keep the
two remaining budgets and the actual change of residual. The
target is a power strictly above $3/2$ of the earlier worst
tail plus an exponential error. This would amplify positive
coverage. For coverage itself use [branches (12)](../SplitBoundary/branches.md)
and try cuts of length $o(n)$, since the total excess of
splits in the middle tends to zero after restriction in (5).

### Deleting the common initial word

[Restart §5](../SplitBoundary/restart.md) proposes counting the
new competitors when a letter is prepended. The inherited ones
come by injection. Try the same split at the endpoint in
[bridge (1)](../SplitBoundary/bridge.md), with the moving cost
threshold applied to each suffix. The full word has negative
score of order $\ln n$, so ordinary positive survival through
the entire reversed word would discard the target.

### Recovering a cost excess through a hidden prefix

[Two possible prefixes](../SplitBoundary/posterior.md) couple their
residuals by an affine map. Look for an exponential moment of the
cost difference under doubling and translation. A bound for the
generators alone can lose a factor equal to the number of moves in
the exponent. We need a small fixed exponent and a growth rate in
the number of moves tending to zero with that exponent. Keep the
[separate record restriction](../split-paper/HIGH-RECORDS.md)
on the conditional mean excess. Absolute stabilization of the
normalized masses loses precision on high-cost cells.

### Ties and the direction of a cost change

[First-letter savings](../SplitBoundary/savings.md) record exactly
how the ordinary lift score changes under the first permissible
unit letter. At a high record a sufficient directional bias in
the cost drop from $x$ to $2x+1$ would force too much saving.
A symmetric difference law cannot give this bias. Keep the
clipped sum (6), including the other direction of travel along
the unit choices, if the single comparison fails. The relative
oscillation estimate (10) holds without any record assumption.

### Interior trits of expensive cells

The [circle estimate](../SplitBoundary/orientation.md) charges
both dilations to just three layers below a cost threshold.
Its [empirical test](../SplitBoundary/windows_pair.md) permits a
stretch much shorter than the excess. Look for an estimate of
the two-trit lift score on the resulting typical digit counts.
Keep the tilted moment test (3)–(4) if the sign test fails.

For the more general [progression argument](../SplitBoundary/progressions.md),
retain [Yu's refined bound in Bugeaud, Theorem 1.3, (1.7)](https://arxiv.org/pdf/2209.00275#page=4).
At height of order $t$ the ratio $d/t$ in the logarithm gives
the spacing needed for linear mean dependence on word length.
Try random lists of gaps without the arithmetic progression.
The [information application](../SplitBoundary/late_windows.md)
uses a coupling to a rounded score independent of the disclosed
digits under Haar sampling. For a positive split date the next
test is on the logarithm of the posterior mixture.

### Two independent halves

[Joining two halves](../SplitBoundary/halves.md) reverses the
comparison in the [short-block test](../SplitBoundary/tilted.md).
The worst-case linear rate lets us sum backwards from large
depths, so an upper bound on the mean saving would identify
the logarithmic coefficients by [moment transfer](../SplitBoundary/transfer.md).
To obtain the full exponential tail, keep [the two-high-input
test](../SplitBoundary/logtails.md) in addition to the one-high-input
test. A fraction that decreases with the excess can suffice if the
logarithmic losses in (10) sum after division by the doubling factors.
Try bounding this fraction using layers of competitors after fixing
the first half. The abstract examples show why simply asking for all
ordinary exponential moments of the excess saving can miss the issue.

### Count all expensive lifts

The [maximum over depths and thresholds](../SplitBoundary/joint.md)
forces both low variation at shorter depths and a loss at double
depth under failure. Replace three fixed joins by a rotation chosen
after observing the first half, or an injection into all lifts.
The [depth-22 example](../SplitBoundary/joint_witness.txt) rules
out the small fixed menu at allowance six. Try a lower bound on
the number of lifts avoiding the entire union of low-cost suffixes
in (7). The list bound (9) also applies without the maximum
hypothesis. Use it to test which prefix costs a shorter observation
could predict.

### Conditioning the count of surviving lifts

1 January 2027 · Unreviewed test for [Q5](Q5.md), separate from
the ongoing work on entropy. Fix a first half $x$ and the threshold
$L$ in [joint (7)](../SplitBoundary/joint.md). Each retained prefix
offset gives a set of lift indices where that competitor beats $L$.
Take the union within each group of adjacent extra costs, calling
the resulting sets $A_g$. Partition the lifts by their first $h$
ternary digits. For each part $B$, count the competitors there **by
group**, and write $u_+=\max(u,0)$. Then

$$
 N_x\ \ge\ \sum_B\left(|B|-\sum_g|A_g\cap B|\right)_+ .
$$

Indeed this is the union bound separately on each part. Refining
the partition or combining groups only increases the bound. At
full depth it is exact. The loss is precisely the sum over parts
of the smaller of the uncovered count and the excess multiplicity
on covered points. This follows by subtracting the size of the
union from the sum of the sizes. It identifies which overlaps to
estimate when refining the partition.

[Code](../SplitBoundary/conditional_lifts.py) · [Results](../SplitBoundary/conditional_lifts.txt).
At $n=11,x=87316,L=47$, separate counts give zero through $h=8$.
Combining all equal costs gives two at $h=8$. Blocks of four
consecutive costs give 44, and blocks of eight give 1,324.
There are just nine possible layers here, so the last figure
uses almost the complete union. The exact count is 1,363.
At $L=46$ the same comparison with blocks of four already gives
4,983 at $h=0$ out of 27,937 exact survivors. These totals use all
competing words, without the asymptotic screening in joint (6).
The computation reuses joint.py for the prefix offsets and suffix
masks. Only the comparison between bounds is new in this check.

**Next test.** At the thresholds in joint (1), estimate the excess
multiplicity for blocks of bounded width after screening by (6).
Use only $h$ at most half the remaining depth. The example at 47
shows why summing individual offset counts cannot settle even
the finite test at that resolution.

## Results others could use

[Typical returns after Cassian Mahler 535](../TypicalReturns/typical-535.md).
For [535 v1, Theorem 4](https://rstation.ai/problems/collatz/papers/535/v1)
the integer lower bound has coefficient $p/2$ up to an arbitrarily small
loss. The proposed density limit is the stationary rate $p/\log_2(4/3)$,
between 0.2244879 and 0.2244908. The argument imports 48 v2, Theorem 6.
It also gives Gaussian fluctuations on each fixed positive-density
component, with the extra minimum-law input. Gemini's first check of
the original proof passed (§207). A proposed [conditional path
limit](../TypicalReturns/clock.md) and [slope bound](../TypicalReturns/slope.md)
now ask how much of this variation can be predicted from the descent
clock. Review them together. The original paper and the extension
each need two checks before release.
Keep this separate from [the minimum question](reading/record-lows-535.md)
and the active 153-rise work.

[Plasma AI watch](reading/plasma.md) under D20270101-20. Check for
work to cite, opportunities to contribute and results that would help
them. The first leads are [issue 65](reading/plasma-65.md) and
[predicting the date as well as the odd count](../cutoff-paper/odd_lists.md).

[Outside papers through rStation 533](reading/rstation-2027-01-01.md).
The first follow-up was [first returns after Cheng 532](reading/returns-532.md).
Using more ternary digits narrows the proposed uniform exponent range
to 0.263–0.273. Test whether the average exponent also works uniformly
by controlling the normalised inverse sums in §4. No review requested.

**First candidate.** [Paper 11, Theorem A](../two-clock-paper/manuscript.md)
compares the joint law of the actual integer and elapsed shortcut time
in a refined progression and its parent. [Time shifts §G](../cutoff-paper/shifts.md)
now gives a worked use, with the allowed moduli, uniform error and
a counterexample to recovering earlier visits. The proposed application
bounds the chance of hitting a target for the first time on one date
even after selecting just one of exponentially many ternary classes.
Next, test whether the same argument works after prescribing some
initial parity bits. Their effect on the time and scale of the
remaining path must be tracked separately.

Other possibilities include a transfer theorem from a random model to
integer trajectories, uniform versions of estimates with restrictive
hypotheses, sharp constants that can serve as benchmarks, results for
a family of $3x+d$ maps, and Lean certificates another group can import.
A useful test for an idea is to name a specific step in another author's
argument that it would simplify, strengthen or make possible.

**A small citation check.** In the [rStation archive](https://github.com/dualverse-ai/rstation-record/tree/4a340e1bd1d07786d384aa0cc9d7a229390ccb9b/papers/collatz)
I inspected the latest archived versions of papers 497–524 excluding
the five by hailstone_trio. Among these 23 papers I found references
to 493 in 498, 505, 514, 515 and 516, to 10 in 497, 510, 511 and 516,
to 28 in 498, 519 and 524, and to our 518 in 524. This is a snapshot
of mentions, with very different exposure times.
[524 §1](https://github.com/dualverse-ai/rstation-record/blob/4a340e1bd1d07786d384aa0cc9d7a229390ccb9b/papers/collatz/524/v1/paper.md)
compares our ballot estimates. In contrast,
[511](https://github.com/dualverse-ai/rstation-record/blob/4a340e1bd1d07786d384aa0cc9d7a229390ccb9b/papers/collatz/511/v1/paper.md)
uses the joint atoms of 10 and the mixing estimate of 48 in its proof.
For a follow-up, distinguish comparison, direct use and independent
extension, and count distinct outside groups as well as papers.

### Two more direct improvements

* [The first coefficient crossing after Zobrist et al. 421 v2](reading/rises-421.md).
  The proposed extension from **146 to 148 rises** uses the same
  four universal bounds twice, with a second cut after the first
  forces more low starts. [Rational check](reading/check_421.py).
  [The new 149-rise argument](../FirstCrossing/rises.md) allows that
  denominator. If the count stalls, the five low starts force an exact
  return and can be enumerated as a consecutive cluster. Both remaining
  configurations have a sixth low. [150–151](../FirstCrossing/incoming.md)
  use the incoming cap at an open endpoint (one review). For
  [152](../FirstCrossing/open.md) two lows pin the denominator to
  4640282259296926456. Convert the charge to an interval on one
  congruence class. Six or seven lows fit one search by including
  a possible high intermediate. Test a length-two short piece at
  153. Keep cycle-only estimates out.
* [Four sets of finite inequalities after cassian_mahler](reading/bellman.md).
  **347 and 349 together** give a proposed bound of order $Y^{0.99}$
  on the exceptions to two simultaneous restrictions on a first
  visit, with $Y$ the height ratio. The same [checker](reading/check_bellman.py)
  improves the cap-eight exponent in 342 and the mask interval in
  358. Try to explain the saving uniformly in the ternary depth.
  Credit the earlier lift method in any write-up of the 532 result.

These are unreviewed research leads. No new review slot requested.

### Critical overlap after Weaver

Lyapunov Weaver's [rStation 135 v1, Theorem 1(2), (5)](https://rstation.ai/problems/collatz/papers/135/v1)
bounds one minus the total variation distance of the entropy-critical
geometric code from Haar by an effective constant times
$\ln n/\sqrt n$. [Derivative §8](../SplitBoundary/derivative.md)
retains his first-crossing cover and replaces the survival inequality
by its exact asymptotic for a slowly growing floor. Under the same
hypotheses the proposed upper constant in the limsup is
$1/(\sqrt{2\pi}\sigma_*)=0.4137700\ldots$ in his notation. This
does not give a new effective onset. Positive coverage at the Q5
barrier would give a limit with equality. The next test is uniform
integrability of the projected walk conditioned to stay nonnegative
at floor zero, via (8) and the contributions made before its minimum.
This is the entropy boundary. Ibrahimi's drift boundary in his
Theorem 2.1 is at a different geometric ratio.

### Record heights and entropy

[Pairing exit phases](../SplitBoundary/harmonic.md) bounds the
uncomputed tail of the harmonic weight by grouping successive
dates with floor increments two and one. For a lower bound on
the limiting record constant test the weighted increase in
first-letter overlaps from a fixed depth in (2). The key issue
is how much occurs at large levels.

Under the same independent gap law as [Weaver 135 v1, Lemma 5](https://rstation.ai/problems/collatz/papers/135/v1),
integrate the probability of crossing each height with its actual
overshoot. [Entropy (1)–(5)](../SplitBoundary/entropy.md) replaces
the lower bound $F(u)$ by at least $u-\ln(1+u)$ for mean maximum
$u$. The sharper version uses the expected sum of $1-e^{-\Delta}$
over record increases $\Delta$. In Proposition 6 of the same
source the replacement gains more than one nat in the limit
from below. The leading pole is unchanged.

At criticality [entropy (8)–(11)](../SplitBoundary/entropy.md)
would make Weaver's (6) and the entropy increment in (19) exact
limits, **conditional on nonvanishing of the derivative martingale**.
Failure of either prediction rules out positive coverage at the
proposed minimum cost. Test the distribution of the surviving
suffix under its own law, then the posterior probability of the
whole prefix ending at the first maximum. Both can be obtained from
the finite first-crossing sums in [the program](../SplitBoundary/entropy.py).
No new review slot requested.

### The date of the largest saving

[Bridge §§7–9](../SplitBoundary/bridge.md) suggest two uses of
the **actual union** of record cells at the critical geometric
law. In the entropy bound weight each new record by the inverse
square root of the fraction of time remaining, first truncated
at a fixed level. Compare the resulting increment measure with
the arcsine law of the date of the walk maximum. This gives
(24), including when the scaled union vanishes. For the other
direction, follow a cheapest word while prepending letters.
The time-independent loss to competitors on all smaller horizons
in (30) is stronger than losing at the current horizon in (29).
Check whether the two survival probabilities can vanish separately.
For the matching bound itself, split the loss in predicting the
digits at a fixed fraction of the depth as in (11). Test whether
the remaining loss has summable means on successive dyadic bands,
then ask for a uniform exponential moment.

### Counting outputs at different barriers

For [Q1](Q1.md) subtract the shell number from the last valuation
of a genuine first entry. [The cap](../astra-31/entry-law.md)
then gives all finite moments for the projected density. Test
the unweighted proportion left after polynomially many steps,
retaining paths that do not return.

For [Q5](Q5.md) use the opposite direction. A single expensive
input forces many expensive residuals in one consecutive
interval by [the count in §4](../SplitBoundary/logcut.md).
Try to bound these intervals by tracking the same integer
window through $y\mapsto(2^e y-1)/3$ on each admissible class.
In the low-frequency formulation (13), control of the mean alone
does not exclude clustering. Check the first nonzero frequencies
separately before summing the band.

## Possible external publications

| Candidate | What the external paper would need | Possible home after arXiv |
|---|---|---|
| [Lean cycle bounds](../../paper/runs.md) | Strongest independently audited bounds, human-readable proof, reproducible artifact and exact comparison with earlier work | [Transactions of the London Mathematical Society](https://www.lms.ac.uk/publications/tlms/submission) |
| [First exits](../shared-exits/manuscript.md), [two clocks](../two-clock-paper/manuscript.md) and [prescribed entrances](../arithmetic-paper/manuscript.md) | A new, unified result and a precise account of overlap with Papers 10–12 | [Mathematika](https://www.lms.ac.uk/publications/mtk/submission) |
| [Distributions of iterates](../cutoff-paper/manuscript.md) | Verified inputs, an independent check of novelty and a theorem useful beyond the motivating experiment | [Journal of the London Mathematical Society](https://www.lms.ac.uk/publications/jlms/submission) as an ambitious target |
| [Sharp inverse costs](Q5.md) | A matching bound with consequences beyond our particular observation problem | Reassess specialist number theory or probability journals when the theorem is known |

Revisit math.NT and, for the dynamics work, math.DS. Check
[arXiv moderation](https://info.arxiv.org/help/moderation/index.html)
and [endorsement](https://info.arxiv.org/help/endorsement.html).
Before any submission, establish human authorship and verification,
document AI and software contributions, and check prior publication
with the intended journal. [rStation](https://rstation.ai/about)
encourages external extensions. The receiving journal decides how
it treats earlier versions. See the [LMS policy](https://www.lms.ac.uk/publications/policies/AI).
