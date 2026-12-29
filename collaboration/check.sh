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
    PackedCheck PackedSound PackedTable PackedRoute No77 SharpMasks SharpLanding \
    LandingProfile ShiftedGap WindowCheck WindowBits WindowSound Window348 \
    Window131 Window563 WindowRoute Finish38 Finish71 WindowBounds RunBridge \
    JointBounds Huge Row31 Row32 Rows32 LastGap Tier77 Triple77 EscapeCore EscapeCheck EscapeCheck49 \
    Escape LocalBounds Combined ProfileGap NextGap Fine Bound139 Bound95 \
    Top2pCheck Top2pSound Top2pCap Narrow32 Narrow33 Rows33 LocalMore Bound96 Bound140; do
    echo "Checking $f.lean"
    case "$f" in
        PackedTable|Window563|Narrow32) jobs=3 ;;
        Row31|Row32) jobs=1 ;;
        *) jobs=2 ;;
    esac
    "$lean" -j"$jobs" -o "$build/$f.olean" "$f.lean"
done

if [ -n "${COLLATZ_CAP_PATH:-}" ]; then
    echo "Linking to the external proof modules using the same Lean and Mathlib build"
    export LEAN_PATH="$LEAN_PATH:$COLLATZ_CAP_PATH"
    "$lean" --stdin < CapJoin.lean.in
else
    echo "Testing the cap interface with explicit proof parameters only"
    {
        cat CapSignatures.lean.in
        sed '/^import /d; /^theorem runs_ge_92/i\
include previous51_valid bound532 bound852 triple1371 triple2228 triple3499 triple5582 triple8903 triple14197 triple22633
' CapJoin.lean.in
        echo end
    } | "$lean" --stdin
fi
