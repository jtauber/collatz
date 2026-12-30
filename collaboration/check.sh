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
mkdir -p "$build/Triple905" "$build/Triple1444" "$build/Dual125" "$build/Exact74" "$build/Bands" "$build/LateParts"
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
    Top2pCheck Top2pSound Top2pCap Narrow32 Narrow33 Rows33 LocalMore Bound96 Bound140 \
    Pair905 \
    Triple905/P000 Triple905/P003 Triple905/P006 Triple905/P009 Triple905/P012 Triple905/P016 \
    Triple905/P020 Triple905/P024 Triple905/P028 Triple905/P033 Triple905/P038 Triple905/P043 \
    Triple905/P048 Triple905/P054 Triple905/P060 Triple905/P067 Triple905/P075 Triple905/P086 \
    Caps905 SevenTriples FiveRoute RunMerge FiveBoundary ContinuationCheck ContinuationSound \
    Continue0 Continue5 Continue11 Continue19 Continue29 Incompatibility Tradeoff BackwardExtension \
    QuadRuns QuadRectCheck QuadRectSound CapBridge Quad77Part0 Quad77Part1 Quad77Part2 \
    Quad77 Quad43Checks Quad43 ShortBlocks EndpointGap EndpointBounds HeightRestart \
    Triple1444/T000 Triple1444/T003 Triple1444/T006 Triple1444/T009 Triple1444/T012 \
    Triple1444/T015 Triple1444/T018 Triple1444/T021 Triple1444/T024 Triple1444/T028 \
    Triple1444/T032 Triple1444/T036 Triple1444/T040 Triple1444/T044 Triple1444/T048 \
    Triple1444/T053 Triple1444/T058 Triple1444/T063 Triple1444/T069 Triple1444/T075 \
    Triple1444/T082 Triple1444/T090 Triple1444/T100 Triple1444/T113 Triple1444/T128 \
    Caps1444 DualRoutes Dual74Part0 Dual74Part1 Dual74Part2 Dual74 \
    Dual125/Q00 Dual125/Q01 Dual125/Q02 Dual125/Q03 Dual125/Q04 Dual125/Q05 \
    Dual125/Q06 Dual125/Q07 Dual125/Q08 Dual125/Q09 Dual125/Q10 Dual125/Q11 \
    Dual125/Q12 Dual125/Q13 Dual125/Q14 Dual125/Q15 Dual125/Q16 Dual125/Q17 \
    DualBounds \
    Exact74/R00 Exact74/R01 Exact74/R02 Exact74/R03 Exact74/R04 Exact74/R05 \
    Exact74/R06 Exact74/R07 Exact74/R08 Exact74/R09 Exact74/R10 Exact74/R11 \
    Local74 ReducedBounds HeightProfile ShortFallCheck ShortFall0 ShortFall1 ShortFall2 \
    ShortFall3 ShortFalls Falls77Check Falls77 BandCheck BandCore BandPairs \
    BandHeaders BandRoutes BandProfile BandFive; do
    echo "Checking $f.lean"
    case "$f" in
        PackedTable|Window563|Narrow32) jobs=3 ;;
        Row31|Row32|Dual125/*|Exact74/*|Falls77Check|BandPairs|BandHeaders) jobs=1 ;;
        *) jobs=2 ;;
    esac
    "$lean" -j"$jobs" -o "$build/$f.olean" "$f.lean"
done

# Check each group in a separate process. The default limits peak memory.
# Start with the largest inputs so they overlap when BAND_JOBS is set.
printf '%s\n' Bands/B6261G*.lean Bands/B3766G*.lean Bands/B2305G*.lean |
    xargs -n 1 -P "${BAND_JOBS:-1}" sh -ec '
        echo "Checking $3"
        "$1" -j1 -o "$2/${3%.lean}.olean" "$3"
    ' band "$lean" "$build"
for f in BandBounds BandJoin RunPlan FixedEntries Transfer FiveTransfer NextGroups Wide; do
    echo "Checking $f.lean"
    "$lean" -j1 -o "$build/$f.olean" "$f.lean"
done

# These independent kernel checks use integers up to hundreds of millions of bits.
# Limit concurrency separately from the earlier, smaller certificates.
printf '%s\n' LateParts/L34*.lean LateParts/L33*.lean LateParts/L32*.lean \
    Late31.lean LateParts/L30*.lean LateParts/L29*.lean LateParts/L28*.lean |
    xargs -n 1 -P "${LATE_JOBS:-1}" sh -ec '
        echo "Checking $3"
        "$1" -j1 -o "$2/${3%.lean}.olean" "$3"
    ' late "$lean" "$build"
for f in Late28 Late29 Late30 Late32 Late33 Late34 LateBounds LateFive; do
    echo "Checking $f.lean"
    "$lean" -j1 -o "$build/$f.olean" "$f.lean"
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
