#!/bin/sh
# Use the repository's existing Lean build. No Lake update, compilation of
# project sources, or persistent output files are needed.
set -eu
cd "$(dirname "$0")"
toolchain=$(tr '/' '-' < ../terras/lean-toolchain | sed 's/:/---/; s/leanprover-lean4/leanprover--lean4/')
lean=${LEAN_BIN:-"${ELAN_HOME:-$HOME/.elan}/toolchains/$toolchain/bin/lean"}
if [ ! -x "$lean" ]; then
    echo "Set LEAN_BIN to the Lean executable for $(cat ../terras/lean-toolchain)." >&2
    exit 1
fi
build=$(mktemp -d "$PWD/.check.XXXXXXXX")
trap 'rm -rf "$build"' EXIT
export LEAN_PATH="$build:$PWD/../terras/.lake/build/lib/lean:$(printf '%s:' "$PWD"/../terras/.lake/packages/*/.lake/build/lib/lean)"
for f in Shapes Adaptive Q21 Budget Barrier FullModulus Triples TripleCheck \
    TripleSound TripleTables Triple81 Witnesses TripleMax Charge Envelopes \
    LongRows Mixed TwoCuts FewerShapes Tiered Pinned DescentCheck Descent \
    DescentTable LastRun Reverse Incoming ExtraRows Row23 Row24 Row25 \
    Seventy Frontier Row26 Row27 Grouped GroupSound GroupTable TripleRoute \
    HigherFloor Shared SecondPass ThreeShapes Row28 Tall Row29 SinglePair \
    SeventyFive Deep WordFilter BitLanding NextCase TwoLandings Row30 No76 Case77 \
    PackedCheck PackedSound PackedTable PackedRoute No77 SharpMasks SharpLanding; do
    echo "Checking $f.lean"
    if [ "$f" = PackedTable ]; then
        "$lean" -j3 -o "$build/$f.olean" "$f.lean"
    else
        "$lean" -o "$build/$f.olean" "$f.lean"
    fi
done
