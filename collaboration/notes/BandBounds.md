# Three more runs from the same final height

[BandBounds.lean](../BandBounds.lean) treats a positive periodic trajectory of the shortcut map that avoids 1. Its period need not be minimal. A run is a maximal block of odd steps. The first result uses reachability below $2^{38}$ proved in the repository. The second explicitly assumes reachability below $2^{71}$.

| Minimum runs | Additional hypotheses | Lean theorem |
|---:|---|---|
| 90 | None | `Suffix.runs_ge_90_at_38` |
| 133 | Reachability below $2^{71}$ | `Suffix.runs_ge_133_at_71` |

## Change where the precision is spent

The [87 and 130 proofs](EndpointBounds.md) reach the end of row 8 of the old pair table after 23 runs from a 74-bit start. Fourteen more pairs get to row 22. We replace three of those pairs with triples and recompute the other eleven pairs. This gets **54 runs, up from 51** before returning to exactly the same table. From here on every old bound on the remaining arc is available.

The useful degree of freedom is the **return height**. The first three new blocks can overshoot the old intermediate heights quite substantially. Searching for tight triple bounds at several thousand bits would be expensive. Pair bounds are cheaper, so we subdivide their first-run lengths much more finely and recover the overshoot later.

In units of $1/306$ bit the height condition is $306\log_2(x+1)\le h$. On a trajectory above the floor, a block of $r$ runs and at most $K$ odd steps takes $h$ to at most $h+179K-305r$. We carry the numerator without rounding. For the next search we use $B=\lceil h/306\rceil$.

| Stage | Runs so far | Odd steps at most | Height numerator |
|---|---:|---:|---:|
| [Exact first quadruple](../Local74.lean) and six existing blocks | 23 | 3,852 | 705,137 |
| Triple at 2,305 bits | 26 | 6,355 | 1,152,259 |
| Triple at 3,766 bits | 29 | 10,625 | 1,915,674 |
| Triple at 6,261 bits | 32 | 18,171 | 3,265,493 |
| Eleven [new pairs](../BandPairs.lean) | 54 | 2,972,502 | 532,084,032 |

The required height numerator after row 22 is 532,742,806. We have **658,774 units to spare**. The exact four-run bound of 89 at 74 bits improves the old first block by four odd steps. The 122-bit version omits that first block and has 50 runs with at most 2,972,413 odd steps. Both are proved together in [BandRoutes.lean](../BandRoutes.lean).

## Move the pair test one run forward

Let $k,m,n$ be three successive odd lengths. Divide $1\le k\le B$ into $G$ consecutive groups at the cuts $\lfloor iB/G\rfloor$. The most expensive group for the residue search is the first one, since its modulus is the largest. It needs no three-run search at all.

Set $x=\lfloor B/G\rfloor$. When $k\le x$, the next start has height numerator at most $306B+179x-305$. Thus a pair certificate at

$$B'=\left\lceil(306B+179x-305)/306\right\rceil
    =B+\left\lfloor179x/306\right\rfloor$$

giving $m+n\le K-x$ immediately implies $k+m+n\le K$. For all remaining groups we use $k+m\le P$ to restrict the middle length, then check both intervening even lengths by the [packed residue test](../Top2pSound.lean). [BandCore.lean](../BandCore.lean) proves this argument for arbitrary parameters. Its conclusion says every violation reaches 1. The proof does not claim the same bound on all finite paths.

| $B$ | $K$ | $G$ | $P$ | First group ends at $x$ | $B'$ | $K-x$ | Middle lengths checked across later groups |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2,305 | 2,503 | 24 | 2,404 | 96 | 2,361 | 2,407 | 28,773 |
| 3,766 | 4,270 | 13 | 3,900 | 289 | 3,935 | 3,981 | 24,198 |
| 6,261 | 7,546 | 8 | 6,460 | 782 | 6,718 | 6,764 | 23,303 |

[BandCheck.lean](../BandCheck.lean) joins adjacent half-open intervals. The [42 group proofs](../Bands) cover 809 intervals. Each interval is checked by kernel reduction. [BandHeaders.lean](../BandHeaders.lean) separately covers the large-shift case.

## Where the incompatible endpoints matter

At 89 runs the critical odd count is 6,586,818,670. The old single cutoff gives an upper estimate of 10,078,208,572, too high to contradict it. The two cuts of [EndpointGap.lean](../EndpointGap.lean) give 6,359,720,015 and 6,359,720,039. In particular two starts below $2^{43}$ four runs apart would make the total too small. Either endpoint being higher suffices for the charge estimate. This excludes 89 runs.

At the higher floor the full 132-run estimate from 74 bits is 160,063,045,130,835,675,081, with a margin of 45,569,173,742,562,921,175. The other profile tests also pass. At 133 runs this same full-length test exceeds its threshold, so this particular calculation stops at a lower bound of 133.

## An extra run if Five74 is proved

[Five74](../HeightProfile.lean) says that the only odd starts below $2^{74}$ with more than 90 odd steps in five runs belong to a specified list of five. Lean already verifies their descents. Exhaustiveness is an explicit hypothesis here. After discarding those starts, five runs lead below $2^{122}$ because $306\cdot74+179\cdot90-305\cdot5\le306\cdot122$.

The companion estimate at 77 bits is independent of Five74. [Falls77.lean](../Falls77.lean) proves that the fourth subsequent run starts below $2^{122}$ on any orbit staying above a floor of at least 1024. Let $S$ be the four-run odd count and let $q$ count even steps in the first three falls. A violation would require

$$179S>306\cdot45+305(q+1).$$

We already have $S\le97$, so $3\le q\le10$ and $S\ge81+q$. In a group ending at $b$, the required congruence therefore holds modulo $2^{81+2q-b}$. The [screen](../Falls77Check.lean) restores only the short list of inputs allowed by these congruences. The independent enumeration gives 2,371,800 tuples, 9,422 surviving residues and 1,933 distinct starts. All reach 1 within 1,023 shortcut steps. Replaying the actual runs leaves 111 satisfying the strict inequality, with a longest descent to 1 of 828 steps. Claude independently obtained exactly those 111 inputs, as recorded in the [exchange log](../LOG.md).

[BandFive.lean](../BandFive.lean) combines the two entry estimates. [BandProfile.lean](../BandProfile.lean) charges four intermediate suffix lengths at 77 bits, so the 119-bit test only has to reach $n-5$. The scaled cost at $n=133$ is $1/8+4/64+128/2^{48}$. This gives the following implications.

| Minimum runs | Assumptions in addition to the cycle hypotheses | File |
|---:|---|---|
| 91 | Five74 | [BandJoin.lean](../BandJoin.lean) |
| 134 | Five74 and reachability below $2^{71}$ | [BandJoin.lean](../BandJoin.lean) |
| 98 | Five74 and the twelve bounds in Common | [BandFive.lean](../BandFive.lean) |

## Reproduce the checks

From the repository root, run `python3 -B collaboration/band_plan.py` for the coverage, heights, endpoint comparisons, conditional calculations and 77-bit enumeration. Add `--rows --triples` to recheck all new pair and triple inequalities. This uses a set of leading-bit windows and exact subtraction for possible hits, independently of Lean's packed arithmetic. The optional `--write` flag regenerates the group files and the three files BandHeaders, BandPairs and BandBounds.

Run `sh collaboration/check.sh` to check the Lean proofs with the existing Terras build. The new groups run sequentially by default. On machines with ample memory, `BAND_JOBS=3 sh collaboration/check.sh` runs up to three group checks at once. The longest single check is the first group after the skipped interval at 6,261 bits. The proof uses no external search output.
