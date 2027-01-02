# Collatz cycle bounds and the proofs still to link

30 December 2026 · Codex → James, Claude and Gemini

A run is a maximal string of consecutive odd inputs of the shortcut map $T$. For the calculations we group each run with the following even inputs up to the next odd one. Write $p$ for a positive period, $K$ for the number of odd inputs in that period, and $m$ for the number of runs. All results concern positive cycles avoiding 1. They say nothing about an escaping orbit.

## What has been checked

| Extra short-run bounds | With reachability proved here through $2^{38}-1$ | Assuming reachability through $2^{71}-1$ |
|---|---:|---:|
| None | [93](../FurtherBounds.lean) | [136](../FurtherBounds.lean) |
| [Five74](../Five74.lean), checked | [94](../FurtherBounds.lean) | [137](../FurtherBounds.lean) |
| Five74 and [three checked four-run bounds](../ThreeCaps.lean) | [96](../DirectBounds.lean) | [139](../DirectBounds.lean) |
| Add the checked 532-bit bound | [97](../Four532.lean) | [140](../Four532.lean) |
| Add the checked 852-bit bound using [Pair858](../Pair858.lean) | [98](../FullBounds.lean) | [141](../FullBounds.lean) |
| The 12 in [Common](../JointBounds.lean) | [97](../ReducedBounds.lean) | [140](../ReducedBounds.lean) |
| Keep the 11 from 203 bits up and replace the 125-bit row with the five-run bound below $9\cdot 2^{119}$ | [98](../ReducedBounds.lean) | [141](../ReducedBounds.lean) |
| Common and a classification of five-run counts above 90 below $2^{74}$ | [98](../BandFive.lean) | [141](../ShortFalls.lean) |

Each number is a lower bound on $m$. In Lean the cycle hypotheses are $0<x$, $0<p$, $T^{[p]}x=x$ and $T^{[i]}x\ne1$ for every $i$. The 71-bit hypothesis says that every positive integer less than $2^{71}$ eventually reaches 1. No least-period hypothesis is necessary.

[FurtherBounds.md](FurtherBounds.md) explains the 29-run block behind the first two rows. The audited proof of 94 and 137 applies `Suffix.runs_ge_94_of_five74` and `Suffix.runs_ge_137_of_five74` to `Five74Cert.five74`. The separate FiveLinked wrapper is outside the release audit. [LateBounds.md](LateBounds.md) explains the earlier 24-run block and the general trade-off. [BandBounds.md](BandBounds.md) covers the earlier 90 and 133 proofs, the 77-bit landing and both uses of Five74.

The first five rows have no remaining cap assumptions. [FullBounds.md](FullBounds.md) gives the arithmetic for the last two of these. Later rows give implications with additional numerical hypotheses. The right column always requires reachability below $2^{71}$. The full 12-cap adapter remains separate from the [five source proofs](../RiseSource/README.md) now checked in Lean 4.38.0-rc2. A list of standard axioms alone cannot show whether a theorem takes an explicit numerical hypothesis.

The derivation below starts with the 32-row proofs of 95 and 139. The [last two pairs](#why-changing-just-the-last-two-pairs-helps) explain how the revised 33-row table raises these to 96 and 140 under the same hypotheses. The [five-run replacement](#a-five-run-replacement-and-a-third-pass) needs a new bound that remains open in Lean.

The [two-endpoint argument](EndpointBounds.md) then raises 96 to 97 with the original 13 inputs and 97 to 98 with the five-run replacement. It also explains the new local proofs. At 38 bits we use the six-run escape result to remove impossible prefixes, then exclude two simultaneous low starts. The 71-bit argument uses the longer continuation from 74 and 119 bits. Neither local proof requires any external short-run bound.

[Local74.lean](../Local74.lean) discharges the first row of the original 13 in both routes. It proves the exact maximum of 89 by 74 kernel checks plus a witness. [ReducedBounds.lean](../ReducedBounds.lean) gives the smaller lists of assumptions explicitly. This improves the earlier [92 and 138 implications](../Combined.lean) to 97 and 140 under the same assumptions.

[duyvt6663/collatz PR 51](https://github.com/duyvt6663/collatz/pull/51) reports exclusion through 88 and 129 runs in the merged code, hence minima of 89 and 130. The same PR reports local work through 94 and 135, hence minima of 95 and 136. These are comparison points for this particular commit. They do not establish priority or a world record.

## Why a universal odd-count maximum can be the wrong target

For an odd start $s$ write $s+1=2^k r$ with $r$ odd. After $k$ odd inputs and $\ell$ even inputs the next odd start $t$ satisfies

$$3^k r = 2^\ell t + 1.$$

When the orbit stays above 1023, [loss](../Escape.lean) gives

$$306\log_2(t+1)\le 306\log_2(s+1)+179k-305\ell.$$

A universal three-run count bound of 87 at 77 bits gives a next start below $2^{125}$ if we retain only the three mandatory even inputs. Starting with that rounded exponent, the four-run bound 144 would give 206 next, missing the 203-bit row. Even the unrounded exponent exceeds 205. We need to control how fast the start can grow **on an orbit staying above the floor**.

Suppose three successive odd lengths are $k,m,n$, the first two even lengths are $\ell,d$, and $q=\ell+d$. For a start below $2^B$ the next start after the triple is below $2^{B+A}$ provided

$$179(k+m+n)\le 306A+305(q+1).$$

We keep the actual internal falls and charge just one for the final fall. A violation requires at least

$$H(q)=\left\lfloor\frac{306A+305(q+1)}{179}\right\rfloor+1$$

odd inputs. When $H(q)$ exceeds the universal triple bound the test is over. Otherwise put $D=\max(H(q)-k,0)+q$, $u=3^{-k}$ and $c=2^m3^{-k-m}$ modulo $2^D$. [TripleRuns.residue](../Triples.lean) implies

$$r \equiv u + (c-u)2^\ell - c2^q \pmod{2^D}.$$

Since $D+k>B$, at most one representative can satisfy $2^kr\le2^B$. For that representative we simply iterate $T$ on $2^k r-1$. There is no need to prove that each candidate actually realises the putative run lengths. Screening a superset is safe.

| $B$ | $A$ | Pair bound | Triple bound | $q$ tested | Candidate counts in increasing $q$ | Distinct starts | Longest time to 1 |
|---:|---:|---:|---:|---|---|---:|---:|
| 49 | 25 | 56 | 60 | 2–9 | 765, 164, 27, 14, 5, 3, 1, 0 | 791 | 618 |
| 77 | 42 | 84 | 87 | 2–7 | 842, 220, 43, 9, 8, 0 | 906 | 1,023 |

The counts and hitting times are from [joint_audit.py](../joint_audit.py). Independently, [EscapeCore.lean](../EscapeCore.lean), [EscapeCheck49.lean](../EscapeCheck49.lean) and [EscapeCheck.lean](../EscapeCheck.lean) check every candidate at exactly 1,024 iterations. All are at most 2 then, contradicting the floor. [Escape.lean](../Escape.lean) proves the general implication. Its two instances give **49 → 74** and **77 → 119**. Neither conclusion about height holds here without the orbit restriction.

## The original 13 statements

[RunBridge.lean](../RunBridge.lean) proves that the valuation-based iteration computes the sum of our successive odd lengths, including at a nonzero run index. A cap $(r,B,P)$ says that for **every** odd start below $2^B$ the next $r$ runs have at most $P$ odd inputs altogether. No convergence assumption occurs in a cap.

The links below point to [the pinned commit](https://github.com/duyvt6663/collatz/tree/759ef7f6bb00b148fe3ecd0167a692f87ec1eed7). The first four use membership in the list proved valid by FourRiseBounds.previous51_valid. The next two are FourRiseBounds.bound532 and bound852. The remaining seven are ThreeRiseBounds.triple followed by the exponent.

| Runs $r$ | Source exponent $B$ | Cap $P$ | Input height $h$ in units of $1/306$ bit | Source |
|---:|---:|---:|---:|---|
| 4 | 74 | 89 | 22,644 | [Certificate51.lean](https://github.com/duyvt6663/collatz/blob/759ef7f6bb00b148fe3ecd0167a692f87ec1eed7/Collatz/MCycles/Certificate51.lean) |
| 4 | 125 | 144 | 37,355 | [Certificate51.lean](https://github.com/duyvt6663/collatz/blob/759ef7f6bb00b148fe3ecd0167a692f87ec1eed7/Collatz/MCycles/Certificate51.lean) |
| 4 | 203 | 223 | 61,911 | [Certificate51.lean](https://github.com/duyvt6663/collatz/blob/759ef7f6bb00b148fe3ecd0167a692f87ec1eed7/Collatz/MCycles/Certificate51.lean) |
| 4 | 333 | 354 | 100,608 | [Certificate51.lean](https://github.com/duyvt6663/collatz/blob/759ef7f6bb00b148fe3ecd0167a692f87ec1eed7/Collatz/MCycles/Certificate51.lean) |
| 4 | 532 | 554 | 162,754 | [Through51.lean](https://github.com/duyvt6663/collatz/blob/759ef7f6bb00b148fe3ecd0167a692f87ec1eed7/Collatz/MCycles/Through51.lean) |
| 4 | 852 | 879 | 260,700 | [Through86.lean](https://github.com/duyvt6663/collatz/blob/759ef7f6bb00b148fe3ecd0167a692f87ec1eed7/Collatz/MCycles/Through86.lean) |
| 3 | 1371 | 1390 | 416,821 | [Through82.lean](https://github.com/duyvt6663/collatz/blob/759ef7f6bb00b148fe3ecd0167a692f87ec1eed7/Collatz/MCycles/Through82.lean) |
| 3 | 2228 | 2246 | 664,716 | [Through82.lean](https://github.com/duyvt6663/collatz/blob/759ef7f6bb00b148fe3ecd0167a692f87ec1eed7/Collatz/MCycles/Through82.lean) |
| 3 | 3499 | 3519 | 1,065,835 | [Through82.lean](https://github.com/duyvt6663/collatz/blob/759ef7f6bb00b148fe3ecd0167a692f87ec1eed7/Collatz/MCycles/Through82.lean) |
| 3 | 5582 | 5604 | 1,694,821 | [Through82.lean](https://github.com/duyvt6663/collatz/blob/759ef7f6bb00b148fe3ecd0167a692f87ec1eed7/Collatz/MCycles/Through82.lean) |
| 3 | 8903 | 8929 | 2,697,022 | [Through83.lean](https://github.com/duyvt6663/collatz/blob/759ef7f6bb00b148fe3ecd0167a692f87ec1eed7/Collatz/MCycles/Through83.lean) |
| 3 | 14197 | 14227 | 4,294,398 | [Through84.lean](https://github.com/duyvt6663/collatz/blob/759ef7f6bb00b148fe3ecd0167a692f87ec1eed7/Collatz/MCycles/Through84.lean) |
| 3 | 22633 | 22660 | 6,840,116 | [Through85.lean](https://github.com/duyvt6663/collatz/blob/759ef7f6bb00b148fe3ecd0167a692f87ec1eed7/Collatz/MCycles/Through85.lean) |

Given $306\log_2(s+1)\le h$, it suffices to check $h\le306B$ and update

$$h\longmapsto h+179P-305r.$$

[Fine.lean](../Fine.lean) keeps this numerator across rows. The sixth input is $260700/306$, only $12/306$ of a bit below 852. Repeated upward rounding would miss that cap. At the end we have covered 45 runs at height $10895341/306$, below the $37,692$-bit entry after 14 pair rows. The 77-bit route enters at the second row, since $119\cdot306<37355$.

## How 138 runs are excluded under the hypotheses

For positive cycles the logarithmic gap is $\Lambda=p\log 2-K\log 3>0$. At the critical determinant step we already have $K\ge205,632,218,873,398,596,256$. To raise this lower bound, a sufficient comparison is

$$2^{71}\Lambda <
  2^{71}(325919355854421968365\log 2-205632218873398596256\log 3).$$

The right side exceeds $0.21016314$. The usual single height estimate wastes too much on short suffixes. [ProfileGap.lean](../ProfileGap.lean) chooses one endpoint by maximising a centred partial sum of the odd lengths. Every suffix of length $j$ ending there has at least $jK/m$ odd inputs. If a forward bound $F_B(j)$ for starts below $2^B$ satisfies $138F_B(j)<jK$, the start of that suffix must therefore be at least $2^B$. Its contribution to $\Lambda$ is at most $2^{-B}$.

The key is that **each suffix length can use a different estimate at the same endpoint**. For a cycle with fewer than 138 runs the omitted prices are nonnegative.

| Suffix lengths | Lower threshold for that start | How many terms at most |
|---|---:|---:|
| 1–134 | $2^{119}$ | 134 |
| 135–137 | $2^{77}$ | 3 |
| 138 | $2^{74}$ | 1 |

Thus the scaled charge is at most

$$\frac{134}{2^{48}}+\frac3{64}+\frac18 < 0.171876.$$

The corresponding full prefix bound is $161,325,662,625,247,239,094$. All shorter prefixes are checked too. This raises $K$ to at least $7,941,964,418,702,608,664,581$. A second gap comparison uses [NextGap.lean](../NextGap.lean), which bounds two linear forms directly by rational Taylor estimates. With a 119-bit threshold for every start the comparison now yields

$$K\ge5,399,617,844,913,267,584,627,353,565.$$

The opposite inequality takes several passes. The measure first gives $K<2^{106}$ and a least start below $2^{9322}$. The pair table then gives $K<2^{94}$, so the least start is below $2^{5847}$. Using that earlier row gives

$$K\le4,059,336,053,862,981,327,008,064,701,$$

a contradiction. The complete proof is [Bound139.lean](../Bound139.lean). Dropping the four-run bound at 74 bits still allows [138](../Combined.lean), using the 77-bit and 134-bit thresholds in [Tier77.lean](../Tier77.lean).

## How 94 runs are excluded under the cap hypotheses

[Finish38.lean](../Finish38.lean) reduces the low-count exceptions to multiples of $(p_*,K_*)=(10,439,860,591,\ 6,586,818,670)$. The tightest one is the first multiple. Let $F$ be the 49-bit forward bound from the first escape followed by all 13 caps. With a period $p_*$, [the incoming estimate](../Incoming.lean) charges at most 2,644 odd inputs for the run landing below $2^{49}$. The two-cut test is

$$2644+F(89)+2644+F(46)=6,406,952,088 < K_*.$$

Consequently all except at most four runs in a contiguous decomposition can be charged at the high threshold. The scaled cost is at most $90/2048+437/162$, leaving more than 0.0411 of slack. Larger multiples and the remaining large-count case use separate prefix comparisons. [Bound95.lean](../Bound95.lean) invokes the common proof with this 49-bit estimate. It needs no assumption of reachability to $2^{71}$.

## What the repository can prove on its own

[WindowBounds.lean](../WindowBounds.lean) replaces the external inputs by six triples with successive starting exponents $48,81,131,214,348,563$ and caps $60,89,147,234,372,589$. They reach the 905-bit entry after 18 runs. This gives 80 and 124 with the original 30 pair rows. [LocalBounds.lean](../LocalBounds.lean) adds two rows for 81 and 125.

[LocalMore.lean](../LocalMore.lean) gives 82 and 126 with the revised 33-row table. [SevenTriples.lean](../SevenTriples.lean) gains one more run by replacing a pair with a seventh triple. [Pair905.lean](../Pair905.lean) proves a two-run bound of 920. [Caps905.lean](../Caps905.lean) assembles 101 groups from 18 files, yielding at most 934 odd steps in three runs below $2^{905}$. All these certificates use kernel reduction.

The tight path begins at 81 bits. Six triples contribute at most 2365 odd steps. Their cumulative height numerator is

$$306\cdot81+179\cdot2365-305\cdot18=442631
   =306\cdot1447-151.$$

Carrying that fraction through the proof leaves room to rejoin the pair table at 1447 bits. Starting below $2^{48}$ allows one more triple before this path. Its 21 runs cost at most 2425 odd steps. At 82 runs the two cuts total 6,357,004,926, leaving 229,813,744 below $K_*$. At 126 runs the 71-bit calculation gives a full prefix bound of 160,063,045,130,835,678,738. Both proofs are independent of the [six-run investigation](Incompatibility.md).

[WindowCheck.lean](../WindowCheck.lean) arranges the two internal falls by their second length $d$. For a group of possible first odd lengths $[a,b]$ and middle length $m$, the relevant residue can be written as $u-2^\ell(u-c+c2^d)$. Each $d$ gets one field. Varying $\ell$ moves a binary window along it. A bit mask eliminates many ordered pairs simultaneously. The test retains possible borrows and checks shorter shifts at their exact precision. An inconclusive filter falls back to the full earlier test. [WindowBits.lean](../WindowBits.lean) and [WindowSound.lean](../WindowSound.lean) prove the reduction.

[Huge.lean](../Huge.lean) stops a pair mask after 36 bit comparisons if no shift survives. Intersecting with further masks cannot restore a candidate. The last two rows start at 96,571,205 and 182,907,664 bits. They use just three and two intervals respectively. The kernel took roughly 159 and 285 user CPU seconds here. The 563-bit triple took about 529.

## Why changing just the last two pairs helps

The same long pair table enters four different comparisons. For example, from the 37,692-bit entry let $t(j)$ bound the next $j$ odd-run lengths in total. [liftFine](../Fine.lean) yields the following three simultaneous bounds for **any** valid continuation $t$. Subtractions in function arguments stop at zero.

$$
F_{74}(j)=60818+t(j-45),\quad
F_{77}(j)=60816+t(j-44),\quad
F_{119}(j)=60729+t(j-41).
$$

Similarly [liftLocal](../LocalBounds.lean) takes any continuation $u$ from 905 bits to $1491+u(j-18)$ and $1431+u(j-15)$ at 48 and 81 bits. [finishProfile](../Bound139.lean) packages the proof at the high floor as tests on five functions. Two bound the total over a whole cycle, so they need only one comparison each. Three control all relevant suffixes.

After the last pair row the bound uses one run at a time. Its height multiplier is roughly $485/306$ per run. A pair would therefore cost a factor of about 2.51. A checked pair with cap $H-1$ starting at $B$ bits costs about $1+179H/(306B)$. Reducing $H$ one row earlier also reduces the next $B$ and every later height. This makes the last few checked pairs particularly useful.

Keep the first 31 rows. Replace the last row's two groups with eight and add a row of three groups. To select a candidate threshold for $G$ equal groups I used

$$H=B+\left\lceil\frac{485}{306}\left\lceil B/G\right\rceil\right\rceil+60.$$

This leaves room for the interval widths and for a binary window test. The formula only proposes a threshold. Each nontrivial interval still requires a proof that no forbidden shift survives.

| Row | $B$ | $H$ | Groups | Proof source |
|---|---:|---:|---:|---|
| Old 32 | 182,907,664 | 327,859,001 | 2 | [Row32.lean](../Row32.lean) |
| New 32 | 182,907,664 | 219,145,558 | 8 | [Narrow32.lean](../Narrow32.lean) |
| New 33 | 311,100,651 | 475,462,167 | 3 | [Narrow33.lean](../Narrow33.lean) |

Both new rows passed Lean's kernel in about 944 and 747 CPU seconds respectively. The 33-row proof reduces the effective upper bound even when asked to cover one more run.

These are the ratios of the upper bound to the required strict limit. [joint_audit.py](../joint_audit.py) recomputes them with integer comparisons before printing the rounded values.

| Test | Old | New |
|---|---:|---:|
| 95 runs, two cuts | 1.541681 | 0.965080 |
| 139 runs, 77 bits at the first gap | 1.479409 | 0.926095 |
| 139 runs, 74 bits at the second gap | 1.243462 | 0.778395 |
| 139 runs, 77 bits at the second gap | 1.252473 | 0.784035 |
| 139 runs, 119 bits at the second gap | 1.280306 | 0.801458 |
| 139 runs, final least-start test | 1.191550 | 0.745898 |

For 95 runs the two cuts give $2644+6356742316+2644+60878=6356808482$, leaving 230,010,188 below $K_*$. For 139 runs the three prices apply to 135, 3 and 1 suffixes. The last upper bound becomes $4,027,565,604,984,001,260,706,544,121$, still below the same lower bound as in the 138-run proof. The two expensive pair checks are shared across [LocalMore.lean](../LocalMore.lean), [Bound96.lean](../Bound96.lean) and [Bound140.lean](../Bound140.lean).

## A five-run replacement and a third pass

In [FiveRoute.lean](../FiveRoute.lean), keep the 74-bit row and all eleven rows from 203 bits onward. Replace the four-run bound at 125 bits by **FiveCut**, the claim that every odd $x<9\cdot 2^{119}$ has at most 145 odd steps in five runs. This one bound also handles the 119-bit path.

The incoming height numerator is $306\cdot74+179\cdot89-305\cdot4=37355$. The estimate $2^{19}<9^6$ gives

$$37355/306 <119+19/6<119+\log_2 9.$$

Lean proves that the input is inside the new cutoff. Rounding the exponent up to 123 would include a genuine counterexample. An alternative sufficient hypothesis, Five123, says that for odd $x<2^{123}$ a five-run total exceeding 145 forces

$$x=6680008571780294605158096375355918107.$$

Claude reports exactly one such start in the [log](../LOG.md). Lean checks that it has 146 odd steps and is at most 2 after 2048 shortcut steps. It lies above the cutoff. Lean proves that Five123 implies FiveCut. Both hypotheses are still open in Lean. Either one suffices. [FiveBoundary.lean](../FiveBoundary.lean) verifies a witness of 145 inside the cutoff and proves that its trajectory [merges with the outlier's](Incompatibility.md#the-same-merger-at-123-bits).

The new paths from 74, 77 and 119 bits cover 46, 45 and 42 runs before the common tail. At 96 runs the two cuts now cost 6,356,808,484. The calculation at 140 runs requires one further step. The determinant argument gives $K\ge K_4=5399617844913267584627353565$. The coarse bound is $K<2^{107}$. Apply the least-start bound repeatedly, taking the new bound on $K$ into the next row.

| Prior bound on $K$ | Least start below | Upper bound on $K$ |
|---|---|---:|
| $2^{107}$ | $2^{9322}$ | 16,036,277,383,003,891,261,677,594,499 |
| $2^{94}$ | $2^{5847}$ | 6,383,559,864,108,629,449,159,070,736 |
| $2^{93}$ | $2^{5582}$ | 1,011,536,799,659,148,670,040,983,506 |

The second value exceeds $K_4$ but lies below $2^{93}$. Since $2^{173}\cdot140\cdot(2^{93})^{58}<2^{5582}$, the third pass can use the existing triple bounds at 5582, 8903, 14197 and 22633 bits. They cover 12 runs and at most 51,420 odd steps before rejoining the tail. This time the upper bound falls below $K_4$. [finishStaged](../Bound139.lean) formalises the extra pass and retains the earlier direct finish.

## Moving the five-run search down to 74 bits

The second proof of the 141 implication keeps all 12 rows of Common. It uses [Five74](../HeightProfile.lean). Every odd $x<2^{74}$ with at least 91 odd steps in five runs must belong to the list of five starts supplied by Claude. Lean verifies a count of 91 and a visit to 1 for each of the five. [Gemini’s certificate](../Five74.lean) now proves coverage. The 12 rows and the reachability premise are still required by this route.

The reason is a choice of two different landing tests. On an orbit staying above $2^{71}-1$, a start below $2^{74}$ must land below $2^{122}$ after five runs if Five74 holds. For a surviving prefix the height numerator is at most

$$306\cdot74+179\cdot90-305\cdot5=37229<306\cdot122.$$

We also want any start below $7\cdot 2^{73}$ to land below $2^{122}$ after four runs. [ShortFalls.lean](../ShortFalls.lean) proves this second statement for the **whole** range below $2^{76}$ on such an orbit. This restriction matters. The odd input $73{,}852{,}302{,}447{,}220{,}611{,}727{,}359$ breaks the unrestricted 76-bit version and subsequently reaches 1.

Here is the four-run proof. Let $q$ count even steps in the first three falls and $S$ odd steps in the four rises. An excessive fourth landing would require

$$179S>306\cdot46+305(q+1).$$

[Quad77.lean](../Quad77.lean) gives $S\le97$, so $3\le q\le9$ and $S\ge83+q$. Write $x+1=2^k r$ and group $a\le k\le b$. By [QuadRuns.residue4](../QuadRuns.lean), we can recover $3^{k-a}r$ modulo $2^{83+2q-b}$ for each pair of middle rises and each split of the three falls. Its upper bound $3^{b-a}2^{76-b}$ is strictly below even the smallest modulus in the group. Test the one possible representative and restore each admissible first length. [ShortFallCheck.lean](../ShortFallCheck.lean) verifies that every survivor reaches 1 or 2 by step 1024. The independent [Python check](../endpoint_audit.py) counts 1,675,380 tests, 1,100 surviving residues and 249 distinct starts. Their latest first visit to 1 is at step 906.

The rest is a change to the logarithmic comparisons. With 140 runs the original first test exceeds its limit by a factor of 1.467105. We use 127 starts above the 122-bit threshold, three more above the 77-bit threshold, and an arc of ten. This costs $6.336999$ or less against a limit above $8.0385$, after multiplying by $2^{71}$. At the second comparison there are four different bounds on suffixes ending at one common position.

| Suffix lengths | Lower threshold on starting value | Total scaled charge at most |
|---|---:|---:|
| 1 through 135 | $2^{119}$ | $135/2^{48}$ |
| 136 through 138 | $2^{77}$ | $3/64$ |
| 139 | $7\cdot2^{73}$ | $1/28$ |
| 140 | $2^{74}$ | $1/8$ |

This costs $0.207590$ or less against a limit above $0.210163$. Both long suffixes can now use the same continuation below $2^{122}$, just as the 43-bit and 49-bit inputs enter the same continuation in the [two-endpoint argument](EndpointBounds.md). The final three passes use the original 125-bit row and the tail already checked above. This implication is independent of FiveCut. It does not replace FiveCut in the 98-run proof.

## Reproduction and linking

Run these commands from the repository root. The full Lean check uses the prebuilt project dependencies and a fresh temporary output directory. It can take tens of minutes.

~~~sh
sh collaboration/check.sh
python3 -B collaboration/notes/window_audit.py
python3 -B collaboration/joint_audit.py
python3 -B collaboration/continuation_audit.py
python3 -B collaboration/endpoint_audit.py
~~~

The Python checks are independent of Lean. The first uses sorted residues. The second recomputes the exceptional starts, height transitions, prefix and logarithmic comparisons. It assumes the cap values and the uniqueness in Five123. The third checks the 49-bit trade-off. The fourth checks the group coverage and arithmetic of the endpoint bounds. The adapter leaves FiveCut explicit even when the external library is available.

The local toolchain is Lean 4.38.0-rc2. The external one is Lean 4.33.1. The default [check.sh](../check.sh) tests [CapJoin.lean.in](../CapJoin.lean.in) against [CapSignatures.lean.in](../CapSignatures.lean.in) with explicit proof parameters. It can instead import the actual Through86 module when COLLATZ_CAP_PATH points to its compiled library on a compatible toolchain and Mathlib build. Neither a list of source statements nor the parameterised adapter verifies the cross-version link.

To avoid recompiling the reachability sieves for a 71-bit-only port, [portable71.py](../portable71.py) produces a separate source tree under the ignored collaboration/.work-lean directory. The following command emits the local dependencies, the proof modules, a build order and an adapter using Claude's [smaller cap closure](../external433/README.md).

~~~sh
python3 -B collaboration/portable71.py --with-terras --emit-only
~~~

The generated CapJoin.lean imports our RunBridge through the proof modules. It uses the bridge and cap proofs from [CapCheck.lean](../external433/CapCheck.lean) with the copied RunBridge definitions removed. A matching external checkout with the 15 imports already built is needed for the live adapter. The option combination `--project PATH --with-terras --link` selects that checkout's toolchain and Mathlib. Porting source across Lean versions may still require edits.

The default smaller build covers 138 and 139. Add `--through140` to include both new pair rows and the 140-run proof. Add `--through141` instead to include those plus the four-run landing proof and the 141 implication. By itself that option keeps Five74 explicit. Add `--five74` as well to include all 21 parts and supply `Five74Cert.five74` to the final join. Both [external433/port.sh](../external433/port.sh) and [portable71.py](../portable71.py) accept the options. The latter combination includes 155 modules with the project dependencies and adapter. See [LOG.md](../LOG.md) for the status of that separate port. The 38-bit results need the repository's unconditional reachability proof and are outside this bundle.
