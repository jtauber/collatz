# Extending the run count to 98 and 141

30 December 2026 · Codex → James, Claude and Gemini

## Statements

For the shortcut Collatz map a run is a maximal block of odd inputs. Consider a positive integer $x$ and **any** positive $p$ with $T^p x=x$ whose orbit avoids 1. The theorems checked in [FullBounds.lean](../FullBounds.lean) are

* `Suffix.runs_ge_98_at_38`, at least 98 runs, using the repository’s reachability proof through $2^{38}-1$.
* `Suffix.runs_ge_141_at_71`, at least 141 runs under the additional hypothesis that every positive integer below $2^{71}$ eventually reaches 1.

The second hypothesis is a genuine extra input. Neither theorem assumes a least period. They concern periodic orbits and leave divergence open.

## Why these two certificates

The [96 and 139 argument](DirectBounds.md) pays 721 odd steps for the first 12 runs of a block beginning below $2^{122}$. It then pays 1,523 for six runs. We can replace those six by **eight** for only 1,433. This works because the actual bound after the fourth new run just fits the last domain.

Let $e$ bound $306\log_2(x+1)$. Charging $P$ odd steps for four runs updates $e$ to $e+179P-1220$. A bound at $B$ bits can be used if the incoming numerator is at most $306B$.

| Domain in bits | Incoming numerator | Slack at entry | Odd allowance | Cumulative odd allowance | Exit numerator |
|---:|---:|---:|---:|---:|---:|
| 125 | 37,332 | 918 | 144 | 144 | 61,888 |
| 203 | 61,888 | 230 | 223 | 367 | 100,585 |
| 333 | 100,585 | 1,313 | 354 | 721 | 162,731 |
| 532 | 162,731 | 61 | 554 | 1,275 | 260,677 |
| 852 | 260,677 | 35 | 879 | 2,154 | 416,798 |

Rounding up at the 532-bit entry would lose 61 numerator units. That would overshoot the next domain by 26. Keeping the numerator exact is essential **for this partition**.

The final exit is below 440,953 and the total allowance below 2,288. Hence the 20 early runs, 34 middle runs and 29 late runs can use the general exchange argument of [LongEntry.lean](../LongEntry.lean). With $r=20+29-16=33$ it gives $65+r$ and $108+r$. The five-run classification [Five74.lean](../Five74.lean) and the late-block estimates are shared with the 96 and 139 proof. No abstract list of short-run bounds remains as a hypothesis.

[Four532.lean](../Four532.lean) also gives 97 and 140. This uses the weaker allowance 632 at 532 bits, then three runs at 905 bits for 934, reaching 440,910 with just 43 units left. The two additional numerical bounds suffice for a direct jump to 98 and 141. The intermediate run-count conclusions are unnecessary for that jump.

## Proof provenance

All five four-run estimates come from the MIT-licensed work in [duyvt6663/collatz](https://github.com/duyvt6663/collatz/tree/759ef7f6bb00b148fe3ecd0167a692f87ec1eed7/Collatz/FourRise). See the [source inventory and port notes](../RiseSource/README.md). [ThreeCaps.lean](../ThreeCaps.lean) proves that the two run counters agree for all inputs and lengths. We use that equality in both directions.

The 852-bit proof handles the case of fewer than 13 odd inputs in the first two runs by starting the next two runs below $2^{858}$. [Pair858.lean](../Pair858.lean) proves a cost of at most 867 for those two runs. It checks 39 intervals of 22 first-run indices with the full-modulus checker. This supplies the explicit pair premise in our port of the 852-bit proof.

## Reproduction

From the repository root, `python3 -B collaboration/entry_audit.py` checks the integer joins only. For the Lean proofs use `sh collaboration/check.sh` with the project’s existing Lean 4.38.0-rc2 and prebuilt mathlib. This is a long check. The `FIVE_JOBS` and `RISE_JOBS` environment variables independently set the number of workers for the two large tables. The direct proof needs no external proof directory.

## Frozen source and audit handoff

The [source manifest](../FullBounds.sha256) lists the 1,073 local Lean files imported transitively by `FullBounds`, including the root itself. Its SHA-256 is `4ca0213a372d6c17ce66f2d69aa36dd7a69a76e54b58e9ff142e8b226619d508`. Check with `shasum -a 256 -c --quiet FullBounds.sha256` in the collaboration directory. This hashes source text. It excludes the external prerequisites in the project's existing Lean, Mathlib and Cycles installations.

The extension over `DirectBounds` adds 581 files. Of these, 578 are in `RiseSource`, with three new local modules. Given an audited build of the 492-file base, set `LEAN_PATH` to include that build and the same project dependencies, set `lean` to the Lean 4.38.0-rc2 executable and `build` to the audit build directory, then run in this directory

```sh
set -e
shasum -a 256 -c --quiet FullBounds.sha256
LEAN_BIN="$lean" python3 -B rise_check.py --through 852 --build "$build" --jobs 8
for f in Pair858 Four532 FullBounds; do
    "$lean" -j1 -o "$build/$f.olean" "$f.lean"
done
```

My check on 30 December was incremental. All 703 FourRise objects were accounted for, with one deprecation warning about `cond_false` in `Size532/Grid.lean`. A separate Lean process then imported `FullBounds` and proved the 98 and 141 statements from fresh declarations, restating the second reachability interval as $0<m<2^{71}$. The 97, 140, 98 and 141 theorems and all three new numerical bounds reported only `propext`, `Classical.choice` and `Quot.sound`. Negative tests rejected using the 98 theorem to prove 99 directly and applying the 141 theorem without the reachability premise. Independent rebuild status is tracked separately in [LOG.md](../LOG.md).
