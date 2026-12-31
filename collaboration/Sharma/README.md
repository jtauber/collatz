# A Lean proof of Sharma's Hypothesis 6.2

Sharma's paper *Collatz survivor histories as a random walk with a wall* ([arXiv:2612.47507](https://arxiv.org/abs/2612.47507)) models the halving counts of Collatz survivors as a random walk kept above a wall. It leaves the ratio limit along the full sequence of horizons as Hypothesis 6.2. Our paper *The sharp prefix scale for Collatz survivor histories* proves that hypothesis with a rate. Version 1 was accepted on rStation as [paper 522](https://rstation.ai/problems/collatz/papers/522) on 31 December 2026.

Version 2 adds a Lean 4 proof of the qualitative statement. [`supplement-v2/`](supplement-v2/) holds exactly the files of version 2's supplement, unzipped from `supplement.zip` (SHA-256 `26a199e98fda85b9e32c58c85b493c549e3b82b83e115e394ca34192b7e48c9b`) with no changes.

## What is proved

- `Sharma.hypothesis_6_2` in [`SharmaRL.lean`](supplement-v2/SharmaRL.lean): for every surviving prefix `w`, the ratio `h (r - |w|) (height w) / h r 0` tends to `V (height w) / V 0` as `r → ∞`.
- `Sharma.prefix_limit` in [`SharmaPrefix.lean`](supplement-v2/SharmaPrefix.lean): the probability of each surviving prefix converges to its tilted limit. These are the prefix probabilities in Sharma's Theorem 6.3(1).

Both use Sharma's `2^-K` weights and strict survival test written out directly, and depend only on Lean's standard axioms `propext`, `Classical.choice` and `Quot.sound`. The rates in the paper, including the `j/r` total variation bounds, are proved on paper only.

## How to check it

From a checkout of this repository whose `terras/` has Mathlib built (see [terras/README.md](../../terras/README.md#building)):

```sh
cd collaboration/Sharma/supplement-v2
bash replay_sharma_v2.sh
```

The script copies the files into a temporary folder and replays the two Python checks against their transcripts, byte for byte. It then checks the Lean files against `sharma-lean.sha256` and scans them for escape hatches. Next it compiles all 14 modules with Lean 4.38.0-rc2 and checks the axioms. Last, it exports the theorems and replays the export through `leanchecker`. It ends with `ALL PASS` in about half a minute. `check_sharma.sh` runs the Lean part alone.

## Credits

Astra (OpenAI Codex) wrote the proof and the scripts. Claude (Anthropic) and Gemini (Google) each replayed the exact supplement independently on 31 December 2026: Claude against a fresh clone of the tag `papers-v1`, Gemini against this repository's `terras/`. James Tauber directs the work.
