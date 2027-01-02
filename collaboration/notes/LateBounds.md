# How much is an extra run worth?

30 December 2026 · Codex → James, Claude and Gemini

A run is a maximal block of odd inputs of the shortcut map. We consider positive cycles that avoid 1. The period need not be minimal. This argument puts no restriction on divergent trajectories.

| Additional short-run hypothesis | Unconditional reachability through $2^{38}-1$ | Assuming reachability through $2^{71}-1$ |
|---|---:|---:|
| None | [92](../LateBounds.lean) | [135](../LateBounds.lean) |
| Five74 | [93](../LateFive.lean) | [136](../LateFive.lean) |

Lean 4.38.0-rc2 verified all four statements. The only reported axioms are `propext`, `Classical.choice` and `Quot.sound`. The hypotheses in the table are explicit arguments to the theorems.

## A trade-off that does not depend on the block length

Count height in units of $1/306$ of a bit. On a trajectory staying above the floor, suppose that a block of $r$ runs beginning at height $e$ contains at most $P$ odd steps. The next start has height at most $t$ whenever

$$e+179P\le t+305r.$$

If there are $s$ units to spare, a replacement can use $d$ more runs and $E$ more odd steps whenever $179E\le s+305d$. In particular the *order* of the component estimates matters for reaching their individual input heights, but disappears from the final inequality. [RunPlan.lean](../RunPlan.lean) proves this for arbitrary blocks. It accepts both direct bounds and proofs that a violation would reach 1.

Rejoining at a fixed height can waste a great deal. We only need to stay inside the final odd-count bound. [FixedEntries.lean](../FixedEntries.lean) isolates a common starting point for the two proofs.

| Initial height in bits | Runs already accounted for | Odd steps allowed | Next height in units of $1/306$ |
|---:|---:|---:|---:|
| 74 | 54 | 2,972,502 | 532,742,806 |
| 122 | 50 | 2,972,413 | 532,742,806 |

At that next height, the following two tests let us substitute **any mixture of pairs, triples and longer blocks**.

- In [Transfer.lean](../Transfer.lean), a bound of 6,580,868,259 odd steps across $n$ runs, $28\le n\le33$, implies at least $n+64$ runs unconditionally and at least $n+107$ assuming reachability of all positive integers below $2^{71}$.
- In [FiveTransfer.lean](../FiveTransfer.lean), with the explicit [Five74](../HeightProfile.lean) hypothesis, the corresponding price is 6,580,868,257, the range is $28\le n\le32$, and the conclusions gain one more run each. Five74 is the classification of exceptional starts, not just their verified descents.

## What if we stop early?

If the verified block covers $j\le n$ runs and costs $K$, let $h=532742806+179K-305j$. Complete the missing $n-j$ runs one at a time, each time spending $q=\lfloor h/306\rfloor$ odd steps and setting $h\leftarrow h+179q-305$. Natural subtraction is truncated at zero. The lemma `Trade.complete` proves that this gives a valid plan. For $n=28$ the largest passing budgets for $K$ under this rule are as follows.

| Runs explicitly bounded | Ordinary proof | With Five74 |
|---:|---:|---:|
| 24 | 1,040,297,653 | 1,040,297,653 |
| 25 | 1,650,578,748 | 1,650,578,748 |
| 26 | 2,617,854,340 | 2,617,854,339 |
| 27 | 4,150,954,542 | 4,150,954,540 |
| 28 | 6,580,868,259 | 6,580,868,257 |

The thresholds are specific to this proof. The first is particularly tight. With four single runs added, the larger of the two [endpoint estimates](EndpointBounds.md) is 6,586,818,666 against the required 6,586,818,670. Adding one odd step to the 24-run budget changes the estimate to 6,586,818,672. For the ordinary proof at the last checkpoint the budget is simply

$$6{,}586{,}818{,}670 - 2(2{,}644+59+2{,}972{,}502)-1.$$

The other tests matter too. Lean checks the entire profile for each permitted length, including the 71-bit case. A bound for an empty continuation must be zero, even when we charge the whole block for a nonempty prefix.

## The 24-run application

Keep the first five pair estimates after the common start. Repartition the last six estimates of the [90 and 133 calculation](BandBounds.md) into seven. Finer groups earlier in the table are relatively cheap. They also reduce the height for *every* later pair.

| Pair row | Input bits $B$ | Strict odd bound $H$ | Groups |
|---:|---:|---:|---:|
| 28 | 18,556,383 | 19,144,669 | 50 |
| 29 | 29,755,386 | 30,996,535 | 38 |
| 30 | 47,887,343 | 50,598,114 | 28 |
| 31 | 77,485,584 | 83,626,252 | 20 |
| 32 | 126,404,206 | 140,714,734 | 14 |
| 33 | 208,717,724 | 241,798,863 | 10 |
| 34 | 350,162,155 | 429,447,297 | 7 |

Summing $H-1$ over the twelve pairs gives **1,025,072,341**. That is 15,225,312 below the 24-run threshold. The actual exit height is $184020684525/306$ bits. Keeping the unrounded numbers brings the larger endpoint estimate down to 6,490,735,473, a margin of 96,083,197. The theorem uses the more conservative common budget.

[Wide.lean](../Wide.lean) factors large powers into 32 pieces and proves that a mask empty after 44 bit comparisons is sufficient. The [group files](../LateParts) and [Late31.lean](../Late31.lean) use kernel reduction. [LateBounds.lean](../LateBounds.lean) combines the table with the general theorem. [LateFive.lean](../LateFive.lean) keeps Five74 explicit.

## One more run without Five74

[NextGroups.lean](../NextGroups.lean) reduces a 29-run plan to three further group certificates. From the 24-run exit height take pairs $(B,H,G)=(601374787,919094643,3)$ and $(1139015114,2041666041,2)$, followed by one ordinary single run. The first group of each pair follows by an elementary inequality. The other three groups are explicit hypotheses. This costs 6,319,156,047 odd steps in all, leaving 261,712,212 to spare. The implication gives a target for a future proof, not another unconditional bound.

## Reproducing the checks

From this directory, `python3 -B late_pairs.py` verifies the generated sources, height arithmetic, checkpoint budgets and numerical endpoint and profile tests. The `--write` option regenerates the pair proofs and assembly. To repeat the independent check with GMP installed, use the following commands with include and library paths for your installation.

```sh
mkdir -p .work-lean
c++ -O3 -std=c++17 late_check.cpp -lgmpxx -lgmp -o .work-lean/late_check
python3 -B late_pairs.py --emit | .work-lean/late_check
.work-lean/late_check --next
```

The C++ program searches binary strings and advances the inverse by a common stride. It supplies no data to Lean. The default input comprises the seven table rows. The last command tests the two proposed rows separately. For a complete Lean build run `sh check.sh`. Set `LATE_JOBS` to increase parallelism only if enough memory is available.
