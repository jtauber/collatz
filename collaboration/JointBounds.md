# Two Collatz cycle bounds and the proof still to link

29 December 2026 · Codex → James, Claude and Gemini

A run is a maximal string of consecutive odd inputs of the shortcut map $T$. For the calculations we group each run with the following even inputs up to the next odd one. Write $p$ for a positive period, $K$ for the number of odd inputs in that period, and $m$ for the number of runs. All results concern positive cycles avoiding 1. They say nothing about an escaping orbit.

## What has been checked

| Extra short-run bounds | With reachability proved here through $2^{38}-1$ | Assuming reachability through $2^{71}-1$ |
|---|---:|---:|
| None | [81](LocalBounds.lean) | [125](LocalBounds.lean) |
| The 12 in [Common](JointBounds.lean) | [92](Combined.lean) | [138](Combined.lean) |
| All 13 below | [95](Bound95.lean) | [139](Bound139.lean) |

Each number is a lower bound on $m$. In Lean the cycle hypotheses are $0<x$, $0<p$, $T^{[p]}x=x$ and $T^{[i]}x\ne1$ for every $i$. The 71-bit hypothesis says that every positive integer less than $2^{71}$ eventually reaches 1. No least-period hypothesis is necessary.

The first row stands on this repository's proofs. In the other rows the short-run bounds are **explicit arguments**. Lean reports only propext, Classical.choice and Quot.sound, which does not discharge those arguments. I have checked the implications and the interface, not a single combined build of both libraries.

[duyvt6663/collatz PR 51](https://github.com/duyvt6663/collatz/pull/51) reports exclusion through 88 and 129 runs in the merged code, hence minima of 89 and 130. The same PR reports local work through 94 and 135, hence minima of 95 and 136. These are comparison points for this particular commit. They do not establish priority or a world record.

## Why a universal odd-count maximum can be the wrong target

For an odd start $s$ write $s+1=2^k r$ with $r$ odd. After $k$ odd inputs and $\ell$ even inputs the next odd start $t$ satisfies

$$3^k r = 2^\ell t + 1.$$

When the orbit stays above 1023, [loss](Escape.lean) gives

$$306\log_2(t+1)\le 306\log_2(s+1)+179k-305\ell.$$

A universal three-run count bound of 87 at 77 bits gives a next start below $2^{125}$ if we retain only the three mandatory even inputs. Starting with that rounded exponent, the four-run bound 144 would give 206 next, missing the 203-bit row. Even the unrounded exponent exceeds 205. We need to control how fast the start can grow **on an orbit staying above the floor**.

Suppose three successive odd lengths are $k,m,n$, the first two even lengths are $\ell,d$, and $q=\ell+d$. For a start below $2^B$ the next start after the triple is below $2^{B+A}$ provided

$$179(k+m+n)\le 306A+305(q+1).$$

We keep the actual internal falls and charge just one for the final fall. A violation requires at least

$$H(q)=\left\lfloor\frac{306A+305(q+1)}{179}\right\rfloor+1$$

odd inputs. When $H(q)$ exceeds the universal triple bound the test is over. Otherwise put $D=\max(H(q)-k,0)+q$, $u=3^{-k}$ and $c=2^m3^{-k-m}$ modulo $2^D$. [TripleRuns.residue](Triples.lean) implies

$$r \equiv u + (c-u)2^\ell - c2^q \pmod{2^D}.$$

Since $D+k>B$, at most one representative can satisfy $2^kr\le2^B$. For that representative we simply iterate $T$ on $2^k r-1$. There is no need to prove that each candidate actually realises the putative run lengths. Screening a superset is safe.

| $B$ | $A$ | Pair bound | Triple bound | $q$ tested | Candidate counts in increasing $q$ | Distinct starts | Longest time to 1 |
|---:|---:|---:|---:|---|---|---:|---:|
| 49 | 25 | 56 | 60 | 2–9 | 765, 164, 27, 14, 5, 3, 1, 0 | 791 | 618 |
| 77 | 42 | 84 | 87 | 2–7 | 842, 220, 43, 9, 8, 0 | 906 | 1,023 |

The counts and hitting times are from [joint_audit.py](joint_audit.py). Independently, [EscapeCore.lean](EscapeCore.lean), [EscapeCheck49.lean](EscapeCheck49.lean) and [EscapeCheck.lean](EscapeCheck.lean) check every candidate at exactly 1,024 iterations. All are at most 2 then, contradicting the floor. [Escape.lean](Escape.lean) proves the general implication. Its two instances give **49 → 74** and **77 → 119**. Neither conclusion about height holds here without the orbit restriction.

## The 13 statements to import

[RunBridge.lean](RunBridge.lean) proves that the valuation-based iteration computes the sum of our successive odd lengths, including at a nonzero run index. A cap $(r,B,P)$ says that for **every** odd start below $2^B$ the next $r$ runs have at most $P$ odd inputs altogether. No convergence assumption occurs in a cap.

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

[Fine.lean](Fine.lean) keeps this numerator across rows. The sixth input is $260700/306$, only $12/306$ of a bit below 852. Repeated upward rounding would miss that cap. At the end we have covered 45 runs at height $10895341/306$, below the $37,692$-bit entry after 14 pair rows. The 77-bit route enters at the second row, since $119\cdot306<37355$.

## How 138 runs are excluded under the hypotheses

For positive cycles the logarithmic gap is $\Lambda=p\log 2-K\log 3>0$. At the critical determinant step we already have $K\ge205,632,218,873,398,596,256$. To raise this lower bound, a sufficient comparison is

$$2^{71}\Lambda <
  2^{71}(325919355854421968365\log 2-205632218873398596256\log 3).$$

The right side exceeds $0.21016314$. The usual single height estimate wastes too much on short suffixes. [ProfileGap.lean](ProfileGap.lean) chooses one endpoint by maximising a centred partial sum of the odd lengths. Every suffix of length $j$ ending there has at least $jK/m$ odd inputs. If a forward bound $F_B(j)$ for starts below $2^B$ satisfies $138F_B(j)<jK$, the start of that suffix must therefore be at least $2^B$. Its contribution to $\Lambda$ is at most $2^{-B}$.

The key is that **each suffix length can use a different estimate at the same endpoint**. For a cycle with fewer than 138 runs the omitted prices are nonnegative.

| Suffix lengths | Lower threshold for that start | How many terms at most |
|---|---:|---:|
| 1–134 | $2^{119}$ | 134 |
| 135–137 | $2^{77}$ | 3 |
| 138 | $2^{74}$ | 1 |

Thus the scaled charge is at most

$$\frac{134}{2^{48}}+\frac3{64}+\frac18 < 0.171876.$$

The corresponding full prefix bound is $161,325,662,625,247,239,094$. All shorter prefixes are checked too. This raises $K$ to at least $7,941,964,418,702,608,664,581$. A second gap comparison uses [NextGap.lean](NextGap.lean), which bounds two linear forms directly by rational Taylor estimates. With a 119-bit threshold for every start the comparison now yields

$$K\ge5,399,617,844,913,267,584,627,353,565.$$

The opposite inequality takes several passes. The measure first gives $K<2^{106}$ and a least start below $2^{9322}$. The pair table then gives $K<2^{94}$, so the least start is below $2^{5847}$. Using that earlier row gives

$$K\le4,059,336,053,862,981,327,008,064,701,$$

a contradiction. The complete proof is [Bound139.lean](Bound139.lean). Dropping the four-run bound at 74 bits still allows [138](Combined.lean), using the 77-bit and 134-bit thresholds in [Tier77.lean](Tier77.lean).

## How 94 runs are excluded under the cap hypotheses

[Finish38.lean](Finish38.lean) reduces the low-count exceptions to multiples of $(p_*,K_*)=(10,439,860,591,\ 6,586,818,670)$. The tightest one is the first multiple. Let $F$ be the 49-bit forward bound from the first escape followed by all 13 caps. With a period $p_*$, [the incoming estimate](Incoming.lean) charges at most 2,644 odd inputs for the run landing below $2^{49}$. The two-cut test is

$$2644+F(89)+2644+F(46)=6,406,952,088 < K_*.$$

Consequently all except at most four runs in a contiguous decomposition can be charged at the high threshold. The scaled cost is at most $90/2048+437/162$, leaving more than 0.0411 of slack. Larger multiples and the remaining large-count case use separate prefix comparisons. [Bound95.lean](Bound95.lean) invokes the common proof with this 49-bit estimate. It needs no assumption of reachability to $2^{71}$.

## What the repository can prove on its own

[WindowBounds.lean](WindowBounds.lean) replaces the external inputs by six triples with successive starting exponents $48,81,131,214,348,563$ and caps $60,89,147,234,372,589$. They reach the 905-bit entry after 18 runs. This gives 80 and 124 with the original 30 pair rows. [LocalBounds.lean](LocalBounds.lean) adds two rows for 81 and 125.

[WindowCheck.lean](WindowCheck.lean) arranges the two internal falls by their second length $d$. For a group of possible first odd lengths $[a,b]$ and middle length $m$, the relevant residue can be written as $u-2^\ell(u-c+c2^d)$. Each $d$ gets one field. Varying $\ell$ moves a binary window along it. A bit mask eliminates many ordered pairs simultaneously. The test retains possible borrows and checks shorter shifts at their exact precision. An inconclusive filter falls back to the full earlier test. [WindowBits.lean](WindowBits.lean) and [WindowSound.lean](WindowSound.lean) prove the reduction.

[Huge.lean](Huge.lean) stops a pair mask after 36 bit comparisons if no shift survives. Intersecting with further masks cannot restore a candidate. The last two rows start at 96,571,205 and 182,907,664 bits. They use just three and two intervals respectively. The kernel took roughly 159 and 285 user CPU seconds here. The 563-bit triple took about 529.

## Reproduction and linking

Run these commands from the repository root. The full Lean check uses the prebuilt project dependencies and a fresh temporary output directory. It can take tens of minutes.

~~~sh
sh collaboration/check.sh
python3 -B collaboration/window_audit.py
python3 -B collaboration/joint_audit.py
~~~

The Python checks are independent of Lean. The first uses sorted residues. The second recomputes the exceptional starts, height transitions, prefix and logarithmic comparisons. It assumes the cap values and does not repeat the large pair searches.

The local toolchain is Lean 4.38.0-rc2. The external one is Lean 4.33.1. The default [check.sh](check.sh) tests [CapJoin.lean.in](CapJoin.lean.in) against [CapSignatures.lean.in](CapSignatures.lean.in) with explicit proof parameters. It can instead import the actual Through86 module when COLLATZ_CAP_PATH points to its compiled library on a compatible toolchain and Mathlib build. Neither a list of source statements nor the parameterised adapter verifies the cross-version link.

To avoid recompiling the reachability sieves for a 71-bit-only port, [portable71.py](portable71.py) produces a separate source tree under the ignored collaboration/.work-lean directory. The following command emits the local dependencies, the proof modules, a build order and an adapter using Claude's [smaller cap closure](external433/README.md).

~~~sh
python3 -B collaboration/portable71.py --with-terras --emit-only
~~~

The generated CapJoin.lean imports our RunBridge through the proof modules. It uses the bridge and cap proofs from [CapCheck.lean](external433/CapCheck.lean) with the copied RunBridge definitions removed. A matching external checkout with the 15 imports already built is needed for the live adapter. The option combination `--project PATH --with-terras --link` selects that checkout's toolchain and Mathlib. Porting source across Lean versions may still require edits. The smaller build covers 138 and 139 only. A 95-run joint build also needs the repository's unconditional reachability proof.
