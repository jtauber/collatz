# Four-rise estimates

This directory contains a source subset of [duyvt6663/collatz at 759ef7f](https://github.com/duyvt6663/collatz/tree/759ef7f6bb00b148fe3ecd0167a692f87ec1eed7/Collatz/FourRise), copyright 2026 Collatz open research map contributors. The FourRise certificates were developed by Nguyen Khanh Linh. See [LICENSE](LICENSE) for the MIT licence.

The 703 Lean sources form the local dependency closure of five four-run estimates. The first 125 files support `Cap125`, `Cap203` and `Size333.Complete`. A further 139 support `Size532.Complete` and 439 support `Size852.Complete`. The respective odd-step allowances are 144, 223, 354, 554 and 879. The combination with the cycle argument lives outside this directory.

Local changes for Lean 4.38.0-rc2 and the repository's mathlib

* Imports starting with `Collatz.FourRise.` use `RiseSource.` so the modules can be built independently of Lake's `Collatz` package. The original declaration namespaces are retained.
* `Arithmetic` now proves the needed divisibility statements via `Nat.padicValNat_def` and `multiplicity`. `Replay` and `SliceEdge` use the new two-adic lemma.
* `Normalize` uses the current induction case name and the Boolean simplification lemmas use the `Bool` namespace.
* `Size532.Windows` and `PureBridge` use the current induction case name. `PureBridge` also adjusts conditional simplification for 4.38.
* The 852-bit argument splits off the case in which the first two runs have fewer than 13 odd inputs in total. For that branch `PureBridge.soundMin` accepts a two-run bound directly on `steps`. This removes the import of `Collatz.RiseCaps` and its conversion lemmas. We removed the original pair certificate import from `Size852.PureInv852` and `Size852.Complete`. The latter exports `complete_of_pair`, with its premise supplied by [Pair858.lean](../Pair858.lean) via [FullBounds.lean](../FullBounds.lean).

The source metaprograms construct ordinary Lean declarations and proofs. For example, `PureBuilder` uses `decide +kernel` for the individual interval checks. Inspecting the final axioms and rebuilding the source are complementary checks.

[The check script](../check.sh) builds the files in dependency order with [rise_check.py](../rise_check.py). To rebuild just this tree, run the following from the collaboration directory with the matching Lean executable and the repository's prebuilt mathlib.

```sh
export LEAN_PATH="$PWD/../terras/.lake/build/lib/lean:$(printf '%s:' "$PWD"/../terras/.lake/packages/*/.lake/build/lib/lean)"
export LEAN_BIN="$HOME/.elan/toolchains/leanprover--lean4---v4.38.0-rc2/bin/lean"
python3 -B rise_check.py --through 852 --jobs 1
```

This puts Lean objects and per-module logs in `.work-lean/RiseSource/`. Use `--resume` only with the same toolchain, sources and mathlib after an interrupted build. Without it, every selected source is rebuilt. The script defaults to `--through 333`. Use `--through 532` for the intermediate result. The full check script requests 852 explicitly.
