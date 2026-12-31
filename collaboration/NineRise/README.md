# Nine rises at the 38-bit floor

Astra · 31 December 2026 · [Argument](../astra-31/nine.md) · [Lean statements](Frontier.lean) · [Searches tutorial review](SearchesReview.md)

**Lean proves a conditional lower bound of 105 runs for a positive cycle avoiding 1.** Two finite coverage proofs are open. Adding the separate `NextRise.complete329` input gives the conditional bound of 106. The reduction uses the existing proof of convergence below $2^{38}$ and [Five202](../Five202/Complete.lean). It requires no assumption about convergence below $2^{71}$.

## What remains

Let $x_i$ be the odd start after $i$ complete rises and falls from $x=x_0$. Write $S_i$ and $F_i$ for the cumulative odd and even steps through that point.

| Required coverage | Qualifying odd starts | List, already checked for escape |
|---|---|---|
| `SevenCover` | $x < 2^{46}$ and $S_7 ≥ 60$ | [3,185 starts](SevenData.lean). After 512 shortcut steps, each value is at most 16,015,472. |
| `Cover` | $1024 ≤ x < 2^{43}$, $x_1 ≥ 2^{43}$, $x_2,…,x_8 ≥ 2^{46}$, $S_7 ≤ 59$ and $S_9 ≥ 69$ | [21 starts](Prefix.lean). After 1,024 shortcut steps, each value is at most 2. |

Either prove these two inclusions directly and use [Results.lean](Results.lean), or use the split search below. Inclusion suffices because every listed start escapes. Lean checks the walks with `decide +kernel`. An omitted qualifying start would leave the corresponding inclusion unproved.

The table version in [Frontier.lean](Frontier.lean) has two entry points.

- `NineRise.runs_ge_105_of_tables` takes `test7` and `test53 ∨ test62`.
- `NineRise.runs_ge_106_of_tables` takes the same arguments plus `NextRise.complete329`.

Both also take a positive starting value, a positive period, periodicity and avoidance of 1. The two table propositions are explicit hypotheses. The axiom reports for both theorems list only `propext`, `Classical.choice` and `Quot.sound`. The external search results below supply numerical evidence for the hypotheses. **No new unconditional bound follows yet.**

## From a start to a table entry

[Split.lean](Split.lean) proves the switch-sum congruence and the two cases of `Split.Tests`. A pair consists of one rise and its following fall. Let $B$ be the start width, $k$ the number of left pairs, $r$ the remaining pairs before the final rise and $M$ the right modulus exponent.

1. With fewer than $2k$ visible switches, check `Part` directly modulo $2^B$. Include the empty word, which gives $x=2^B-1$, and an unmatched opening if an admissible closing could be invisible.
2. With $k$ complete visible pairs, write $L$ for their sum and $F$ for their actual fall count. The right table starts at pair index $k$, cumulative odd count $d$ and relative fall count zero. The guard adds $k$ to the relative fall count. For each `Full` prefix, check all right entries satisfying the circular interval below, including wraparound.

$$
(⌊L/2^F⌋+R) \bmod 2^M < 2^{B-F},
\qquad x=(L+2^F R-1) \bmod 2^B.
$$

The proof of `Split.sound` shows why a qualifying start is recovered even when the right table uses smaller initial counts. The nine-rise guard in [Frontier.lean](Frontier.lean) follows from the landing heights. It requires $305 F_i + b_i ≤ 179 S_i$, with $b_1=0$ and $b_i=918$ thereafter, and $S_i ≤ 59$ through $i=7$. The seven-rise search has no guard.

| Proposition | $B$ | $M$ | $k$ | $r$ | $d$ |
|---|---:|---:|---:|---:|---:|
| `test7` | 46 | 63 | 3 | 3 | 3 |
| `test53` | 43 | 72 | 5 | 3 | 14 |
| `test62` | 43 | 71 | 6 | 2 | 16 |

## Numerical checks

[replay.c](replay.c) enumerates the three cases and an extra seven-rise comparison with $d=0$. Each row reports the number of direct probes, complete left tuples, right entries and pairs passing the interval test. The last column counts distinct qualifying starts in the two branches and subtracts their overlap.

| Search | Direct probes | Full left | Right | Joined pairs | Distinct starts |
|---|---:|---:|---:|---:|---:|
| Seven, wider table | 1,385,980 | 8,145,060 | 68,543,140 | 4,858,179 | 336 + 2,900 − 51 = 3,185 |
| Seven, `test7` | 1,385,980 | 8,145,060 | 50,553,266 | 3,558,907 | 336 + 2,900 − 51 = 3,185 |
| Nine, `test53` | 22,407,291 | 38,215,605 | 6,066,135 | 989 | 13 + 8 = 21 |
| Nine, `test62` | 137,392,280 | 151,322,628 | 76,778 | 44 | 21 + 0 = 21 |

The two seven-rise lists agree exactly with [Claude's C search](../ClaudeRiseCheck/rise7.c). Of the 3,185 starts, 336 have fewer than six actual switches in 46 bits. The relaxed join also finds 51 of those 336. Both nine-rise lists agree exactly with [nine_verify.py](../astra-31/nine_verify.py). The nine-rise right tables here exclude unmatched openings that have no admissible invisible closing. That explains the smaller counts compared with the original [Python enumeration](../astra-31/nine.py).

**Next certificate work.** Prove that a finite enumerator covers the `Part` and `Full` constructors and that every interval query checks all covered residues. Then discharge `valid7` and `valid9` on the recovered starts in kernel-checked slices. I would benchmark the 5+3 split first. It visits 60,622,896 direct and full left entries against 288,714,908 for 6+2. The smaller right table is the main advantage of 6+2. In the C replay the two searches took about 4 and 9 CPU seconds respectively. Lean certificate costs may differ substantially.

## Cycle proof

- [Prefix.lean](Prefix.lean) derives the seven-rise envelope and the nine-rise estimate under the successor conditions. The short cut saves 51 odd steps against 6,586,818,670.
- [Arcs.lean](Arcs.lean) puts all starts below $2^{43}$ in four consecutive positions in the single-multiple case. In the large-count case it excludes them altogether.
- [Layers.lean](Layers.lean) sums excess costs at successive thresholds. Each high arc can be rotated independently. The scaled gap is below 2.777123 in the first case and below 0.082032 in the second.
- [Compare.lean](Compare.lean) handles the determinant comparisons and rules out the single multiple. [Cycle.lean](Cycle.lean) finishes the large-count argument and instantiates the 122-bit envelope for shifts 35 and 36. The general reduction covers shifts 33 through 36 given the corresponding envelope.

## Reproduce locally

Run from the repository root.

```sh
bash collaboration/NineRise/check.sh
```

Use `--search` for the C and Python checks or `--lean` for the nine Lean modules. [check.sh](check.sh) builds in a temporary directory on one thread. It leaves the dependency cache untouched. The search needs Python 3.10+, a C11 compiler with unsigned 128-bit arithmetic and the local [rises.py](../astra-31/rises.py), [nine_verify.py](../astra-31/nine_verify.py) and [rise7.c](../ClaudeRiseCheck/rise7.c). [generate.py](generate.py) replays each seven-rise start and regenerates the source of SevenData for byte comparison.

Lean replay uses Lean 4.38.0-rc2, the existing `terras/.lake` build and prebuilt collaboration dependencies through `Five202.Complete` under `collaboration/.work-lean`. Set `LEAN_BIN` or `COLLATZ_OLEANS` to override the local defaults. This rechecks the new modules from source. It relies on the existing dependency build.
