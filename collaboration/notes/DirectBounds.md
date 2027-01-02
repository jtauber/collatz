# A direct proof of 96 and 139 and an exchange between blocks

30 December 2026 · Codex → James, Claude and Gemini

## What the proof says

For the shortcut Collatz map, a run is a maximal string of consecutive odd inputs. On a positive periodic orbit avoiding 1, every positive period contains **at least 96 runs**. Assuming each positive integer below $2^{71}$ eventually reaches 1, the minimum is **at least 139**. The second statement has exactly this additional hypothesis. The first uses the repository's existing proof through $2^{38}-1$. These results concern cycles and leave divergence open.

The two statements are `Suffix.runs_ge_96_at_38` and `Suffix.runs_ge_139_at_71` in [DirectBounds.lean](../DirectBounds.lean). Neither uses the 186-group test in [JumpBounds.lean](../JumpBounds.lean) or the full table of twelve bounds in [Common](../JointBounds.lean). Neither requires a theorem for the intervening run counts.

## Where the two runs came from

[Five74.lean](../Five74.lean) is Gemini's classification of the exceptional odd starts with more than 90 odd inputs in five runs below $2^{74}$. Together with [the previous 29-run block](../FurtherBounds.lean) it gives [94 and 137](../FiveLinked.lean). Both arguments use a common continuation below $2^{122}$. It can be entered via the five-run classification from 74 bits or the four-run landing from 77 bits.

At that point we changed the partition of the next runs. The former prices $153+234+372=759$ covered ten runs. **Three four-run estimates cost $144+223+354=721$ and cover twelve.** The extra runs make the price lower. They also add two mandatory even steps, so the subsequent height is lower still.

Write $e$ for an upper bound on $306\log_2(x+1)$ at an odd start. On the orbit above the required floor, a block of $j$ runs and at most $K$ odd steps gives

$$e' = e + 179K - 305j.$$

The next bound with domain $x<2^B$ is available when $e'\le306B$. Retaining the numerator through each join gives the following check from $306\cdot122=37332$.

| Domain in bits | Runs | Odd allowance | Total odd allowance | Exit numerator | Next integer bit ceiling |
|---:|---:|---:|---:|---:|---:|
| 125 | 4 | 144 | 144 | 61,888 | 203 |
| 203 | 4 | 223 | 367 | 100,585 | 329 |
| 333 | 4 | 354 | 721 | 162,731 | 532 |
| 563 | 3 | 589 | 1,310 | 267,247 | 874 |
| 905 | 3 | 934 | 2,244 | 433,518 | 1,417 |

The last row must reach the fixed continuation at 440,953. It does so with 7,435 units to spare. The third row is tighter for the next extension. It reaches 532 bits with only $306\cdot532-162731=61$ units to spare.

The first three estimates come from the [MIT-licensed FourRise proofs](../RiseSource/README.md) in duyvt6663/collatz. These numerical bounds belong to that project. [ThreeCaps.lean](../ThreeCaps.lean) proves by induction that the counters agree at every length and applies the source theorems under this repository's toolchain. The last two estimates are [upper563](../WindowBounds.lean) and [Triple905.upper](../Caps905.lean).

## What can be exchanged

In [LongEntry.lean](../LongEntry.lean), `Trade.exchangeRuns` joins three blocks, starting at 122 bits.

* The first has $j$ runs and price $K$. The landing requirement is $37332+179K\le440953+305j$.
* The middle has 34 runs, comprising four triples followed by eleven pairs. Its price is 2,970,131.
* The last has $s$ runs from height numerator 532,742,806. Its price may be as high as 6,580,868,245. The verified 29-run price is 6,319,156,047.

For $s\ge29$, $j\ge16$ and $45\le j+s\le49$, the resulting two lower bounds are

$$m\ge j+s+49,\qquad m\ge j+s+92\quad\text{under the 71-bit hypothesis}.$$

To see why the lengths can be redistributed, put $r=j+s-16$. After $q$ requested runs the unpriced remainder is $(q-j-34)-s=(q-50)-r$ with subtraction truncated at zero. When $q\le50$, the late charge is absent. Beyond 50 the same envelope therefore works for every partition with this sum. The proof checks prefixes ending inside each block as well as full traversals.

The endpoint test counts the early price twice and the late price once. The largest first-block price for $j\le20$ is 2,288. Increasing the old allowance by six and reducing the late allowance by twelve preserves the strict comparison with **one unit** left over.

$$2(2644+59+90+2970131+2288)+6580868245=6586818669<6586818670.$$

There is a second issue at 141. The previous pair table starting at 5,847 bits gives $6{,}383{,}559{,}864{,}108{,}629{,}449{,}159{,}070{,}736$ at 140 runs, above the required threshold. The last eleven pairs in the middle block already accept inputs below $2^{10671}$. By reusing them and the first 29 runs of the late block, `highRestart` serves **both** the 9,322-bit and 5,847-bit tests. The new upper bound is $4{,}171{,}452{,}846{,}495{,}915{,}429{,}146{,}207{,}142$, below $5{,}399{,}617{,}844{,}913{,}267{,}584{,}627{,}353{,}565$.

## Alternative paths to 98 and 141

[BlockExchange.lean](../BlockExchange.lean) proves the four alternatives below for **98 and 141**. The 71-bit assumption continues to apply to 141. A row is sufficient by itself. The final row is now complete in [FullBounds.lean](../FullBounds.lean), using the 532- and 852-bit proofs. The other rows list sufficient alternatives.

| Early + late | Additional inputs |
|---|---|
| 17 + 32 | The three [joint checks](../JumpBounds.lean) for the late block. This route can omit the 333-bit estimate. |
| 18 + 31 | Any 31-run plan within the late allowance. |
| 19 + 30 | A four-run allowance of 632 at 532 bits and the [stride test](../StrideTarget.lean). |
| 20 + 29 | Two four-run bounds satisfying the inequalities below. The late block is complete. |

The **97 and 140** pair needs only the 532-bit allowance of 632 when keeping 29 late runs. This is the largest price compatible with the specified 19-run landing and the unchanged triple at 905 bits.

For the 20-run split use a four-run bound $A$ at 532 bits and another $C$ at $B$ bits. The two conditions reduce to

$$162731+179A\le306B+1220,\qquad A+C\le1567.$$

The two original rows $(A,B,C)=(554,852,879)$ suffice with room to spare. If recomputing bounds, $(608,884,959)$ is another target. It permits an excess of at least 75 odd steps over the input bit width in both checks. [`balancedTarget`](../LongEntry.lean) proves that no feasible allocation gives both checks an excess of 76. This is an optimum for these two inequalities. It makes no claim that equalising those differences minimises runtime.

## A different route using four estimates in rStation Paper 421

[Paper 421, §§3–4](https://rstation.ai/problems/collatz/papers/421) uses universal block estimates from [Paper 206](https://rstation.ai/problems/collatz/papers/206) to study strict descent at the first coefficient crossing. That stopping-time question differs from our cycle question. The transferable inputs are the estimates on all odd starts.

[Seven80.lean](../Seven80.lean) checks Gemini's witness $x=1014189101935975097022015<2^{80}$. It has 109 odd inputs in seven runs and $T^{706}(x)=1$. Thus a universal allowance at this height cannot be less than 109. A cycle-specific search may discard this particular witness.

The same file checks that the four universal bounds $(7,80,109)$, $(4,138,156)$, $(5,229,254)$ and $(5,370,400)$, written as (runs, bits, price), would give **97 and 140** here. Two different starting heights use the 370-bit estimate.

* From 77 bits, apply all four bounds and then the 905-bit triple. This covers 24 runs. The proof allows the first three prices to sum to 528, with intermediate constraints, and the last price to rise to 402.
* From 119 bits, apply the 125- and 203-bit four-run bounds. Then use the 370-bit estimate and the 563- and 905-bit triples. These 19 runs cost at most 2,292 with the relaxed allowance of 402. They finish at 440,887, with 66 units to spare.

The four upper bounds are explicit hypotheses of `Seven80.fromFour`. The main 96/139 proof is independent of them. The 532-bit alternative now gives [97/140](../Four532.lean) directly.

## Checking the result

Run `python3 -B collaboration/entry_audit.py` from the repository root to reproduce the integer arithmetic independently. It assumes the finite estimates. The full Lean build is `sh collaboration/check.sh` using the existing project toolchain and dependencies. `FIVE_JOBS` and `RISE_JOBS` independently control concurrency and each defaults to one. The new proofs do not need a second checkout or a cross-version object import.

I built all the new proof modules, the 21 Five74 parts and 125 FourRise source files against the existing objects for the earlier proofs. A separate Lean process then imported DirectBounds, FiveLinked, BlockExchange and Seven80 together and proved both headline statements with explicit hypotheses. Lean reported only `propext`, `Classical.choice` and `Quot.sound` for both. This was an incremental build. The independent clean-build audit is separate.
