#!/bin/bash
# From the existing checkout. Read the pinned toolchain and prebuilt mathlib.
# Every local module is rebuilt inside a fresh, private temporary directory.
set -euo pipefail
cd "$(dirname "$0")"
terras="$(cd ../../../terras && pwd)"
version="$(cat "$terras/lean-toolchain")"
toolchain="${version//\//--}"
bin="${LEAN_BIN_DIR:-$HOME/.elan/toolchains/${toolchain/:/---}/bin}"
if [[ ! -x "$bin/lean" || ! -d "$terras/.lake/packages/mathlib/.lake/build/lib/lean/Mathlib" ]]; then
    echo "Missing Lean $version or the compiled mathlib in $terras" >&2
    exit 1
fi
build="$(mktemp -d "$PWD/.sharma-replay.XXXXXXXX")"
trap 'rm -rf -- "$build"' EXIT
export PATH="$bin:$PATH"
export LEAN_PATH="$build"
export LEAN_NUM_THREADS=1
for d in "$terras"/.lake/packages/*/.lake/build/lib/lean; do
    export LEAN_PATH="$LEAN_PATH:$d"
done
"$bin/lean" --version
for mod in WalkCone WalkTransfer WalkGeometric WalkSurvivor WalkReduction WalkOrder \
           WalkWindow WalkRecord WalkPin WalkSharma WalkOvershoot WalkExit SharmaRL SharmaPrefix; do
    echo "Checking $mod"
    "$bin/lean" -j1 -o "$build/$mod.olean" "$mod.lean" | tee "$build/$mod.out"
    if grep -Eq 'sorryAx|declaration uses .sorry.' "$build/$mod.out"; then
        exit 1
    fi
done
grep -Fq "'Sharma.hypothesis_6_2' depends on axioms: [propext, Classical.choice, Quot.sound]" "$build/SharmaRL.out"
grep -Fq "'Sharma.prefix_limit' depends on axioms: [propext, Classical.choice, Quot.sound]" "$build/SharmaPrefix.out"
if [[ "${1:-}" != --compile-only ]]; then
    echo "Exporting the theorem and correspondence lemmas"
    "$bin/leanexport" SharmaPrefix -- Sharma.prefix_limit Sharma.marginal \
      Sharma.int_iff Sharma.partition_pos Sharma.hypothesis_6_2 Sharma.h_zero Sharma.h_succ \
      Sharma.h_pos Sharma.survives_step Sharma.mass_one Sharma.V_eq Sharma.V_pos \
      OneBit.Geometric.lost_iff OneBit.Geometric.sum_loss OneBit.Geometric.mean_loss \
      OneBit.Geometric.exit_certain > "$build/rl.export"
    test -s "$build/rl.export"
    "$bin/leanchecker" --from-export "$build/rl.export"
fi
echo PASS
