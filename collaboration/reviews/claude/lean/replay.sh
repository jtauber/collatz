#!/bin/bash
# Replay of the Lean files named in first-drop/onebit/lean.md.
# Claude (review subagent), 31 December 2026.
#
# Usage: bash replay.sh <base-dir-for-private-temp-folder>
#
# Follows check_sharma.sh: pinned toolchain from terras/lean-toolchain, the
# prebuilt mathlib under terras/.lake/packages (read only), LEAN_NUM_THREADS=1,
# `lean -j1 -o <tmp>/<Mod>.olean <Mod>.lean`, fail on sorry. Differences:
#   * sources are copied into the private temp folder and hashed first, and
#     compiled from there, so nothing is written next to the repository files;
#   * one Lean process at a time under `nice -n 10`, with its peak RSS polled
#     and the process killed above 8 GB;
#   * two scratch files (inside the temp folder) print the axioms of the main
#     theorems, and a leanexport/leanchecker kernel replay covers them all.
# Nothing is written into the repository or any .lake folder. The temp folder
# is removed on exit.
set -uo pipefail
repo="$(cd "$(dirname "$0")/../../../.." && pwd)"
src="$repo/collaboration/first-drop/onebit"
terras="$repo/terras"
base="${1:?give a base directory for the private temp folder}"
version="$(cat "$terras/lean-toolchain")"
toolchain="${version//\//--}"
bin="$HOME/.elan/toolchains/${toolchain/:/---}/bin"
[[ -x "$bin/lean" && -d "$terras/.lake/packages/mathlib/.lake/build/lib/lean/Mathlib" ]] || {
  echo "Missing Lean $version or compiled mathlib" >&2; exit 1; }
tmp="$(mktemp -d "$base/lean-review.XXXXXXXX")"
trap 'rm -rf -- "$tmp"' EXIT
mkdir -p "$tmp/src" "$tmp/build" "$tmp/log"
export LEAN_PATH="$tmp/build"
for d in "$terras"/.lake/packages/*/.lake/build/lib/lean; do LEAN_PATH="$LEAN_PATH:$d"; done
export LEAN_NUM_THREADS=1
export PATH="$bin:$PATH"   # leanexport looks up `lean` on PATH, as in check_sharma.sh
LIMIT_KB=8388608   # 8 GB

chain="WalkCone WalkTransfer WalkGeometric WalkSurvivor WalkReduction WalkOrder WalkWindow WalkRecord WalkPin WalkSharma WalkOvershoot WalkExit SharmaRL SharmaPrefix"
standalone="WalkCode WalkDet WalkDrift Closure Meeting Chain Trace Erase70 WalkRatio"

echo "Toolchain: $version"
"$bin/lean" --version
echo "Source: $src"
echo "== SHA-256 of the copied sources"
for m in $chain $standalone; do
  cp "$src/$m.lean" "$tmp/src/$m.lean"
  (cd "$tmp/src" && shasum -a 256 "$m.lean")
done

# run_lean <label> <args...>: one process, nice 10, peak RSS polled, killed above 8 GB.
run_lean() {
  local label="$1"; shift
  local start=$SECONDS
  (cd "$tmp/src" && exec nice -n 10 /usr/bin/time -l "$bin/lean" "$@") \
      > "$tmp/log/$label.out" 2> "$tmp/log/$label.time" &
  local pid=$! peak=0 rss child
  while kill -0 "$pid" 2>/dev/null; do
    child="$(pgrep -P "$pid" | head -1)"
    if [[ -n "$child" ]]; then
      rss="$(ps -o rss= -p "$child" 2>/dev/null | tr -d ' ')"
      if [[ -n "$rss" ]]; then
        (( rss > peak )) && peak=$rss
        if (( rss > LIMIT_KB )); then
          kill "$child"; wait "$pid"
          echo "STOP: $label exceeded 8 GB (rss ${rss} KB)"; exit 3
        fi
      fi
    fi
    sleep 1
  done
  wait "$pid"; local rc=$?
  local maxrss
  maxrss="$(awk '/maximum resident set size/ {print $1}' "$tmp/log/$label.time")"
  cat "$tmp/log/$label.out"
  echo "[$label] exit $rc, $((SECONDS-start)) s, peak RSS $(( ${maxrss:-0} / 1048576 )) MB"
  if (( rc != 0 )); then echo "FAIL: $label exit $rc"; cat "$tmp/log/$label.time"; exit 1; fi
  if grep -Eq 'sorryAx|declaration uses .sorry.' "$tmp/log/$label.out"; then
    echo "FAIL: $label uses sorry"; exit 1; fi
  if grep -Eq ': error' "$tmp/log/$label.out"; then echo "FAIL: $label error"; exit 1; fi
}

echo "== Compile, dependency order"
for m in $chain $standalone; do
  echo "-- $m"
  run_lean "$m" -j1 -o "$tmp/build/$m.olean" "$m.lean"
done

echo "== Axioms of the main theorems (scratch files in the temp folder)"
cat > "$tmp/src/AxiomsStd.lean" <<'EOF'
import Meeting
import Closure
import Chain
import Trace
import Erase70
import WalkCode
import WalkDet
import WalkDrift
-- Meeting.lean
#print axioms OneBit.scan_valid
#print axioms OneBit.complete
#print axioms OneBit.forecast
#print axioms OneBit.cases5
#print axioms OneBit.cases10
#print axioms OneBit.cases13
-- Closure.lean
#print axioms OneBit.Closure.row_hit
#print axioms OneBit.Closure.col_hit
#print axioms OneBit.Closure.isolated
#print axioms OneBit.Closure.recover
#print axioms OneBit.Closure.sharp_bound
#print axioms OneBit.Closure.certificate
-- Chain.lean
#print axioms OneBit.Chain.crossing
#print axioms OneBit.Chain.diameter
#print axioms OneBit.Chain.unique
-- Trace.lean
#print axioms OneBit.Trace.jump
#print axioms OneBit.Trace.injective
#print axioms OneBit.Trace.injective_low
-- Erase70.lean
#print axioms OneBit.Erase70.robust
#print axioms OneBit.Erase70.block17
-- WalkCode.lean
#print axioms OneBit.WalkCode.injective
#print axioms OneBit.WalkCode.onto
#print axioms OneBit.WalkCode.length
#print axioms OneBit.WalkCode.ones
#print axioms OneBit.WalkCode.survival
#print axioms OneBit.WalkCode.sharma
#print axioms OneBit.WalkCode.marked
-- WalkDet.lean
#print axioms OneBit.WalkDet.cancel
#print axioms OneBit.WalkDet.free_endpoint
#print axioms OneBit.WalkDet.identity_four
-- WalkDrift.lean
#print axioms OneBit.WalkDrift.shiftedCube
#print axioms OneBit.WalkDrift.quartic
#print axioms OneBit.WalkDrift.harmonic
#print axioms OneBit.WalkDrift.factorSix
#print axioms OneBit.WalkDrift.sixth
EOF
cat > "$tmp/src/AxiomsMath.lean" <<'EOF'
import SharmaPrefix
import WalkRatio
#print axioms Sharma.hypothesis_6_2
#print axioms Sharma.int_iff
#print axioms Sharma.marginal
#print axioms Sharma.prefix_limit
#print axioms OneBit.Geometric.sharma
#print axioms OneBit.Geometric.full_sequence
#print axioms OneBit.Geometric.sharmaV
#print axioms OneBit.Geometric.exit_certain
#print axioms OneBit.WalkRatio.fixed_prefix
EOF
run_lean AxiomsStd -j1 -o "$tmp/build/AxiomsStd.olean" AxiomsStd.lean
run_lean AxiomsMath -j1 -o "$tmp/build/AxiomsMath.olean" AxiomsMath.lean
cat "$tmp/log/AxiomsStd.out" "$tmp/log/AxiomsMath.out" | grep "depends on axioms\|does not depend" > "$tmp/log/axioms.txt"

echo "== Independent kernel replay (leanexport + leanchecker)"
std_names="OneBit.scan_valid OneBit.complete OneBit.forecast OneBit.cases5 OneBit.cases10 OneBit.cases13
 OneBit.Closure.row_hit OneBit.Closure.col_hit OneBit.Closure.isolated OneBit.Closure.recover
 OneBit.Closure.sharp_bound OneBit.Chain.crossing OneBit.Chain.diameter OneBit.Trace.jump
 OneBit.Trace.injective OneBit.Trace.injective_low OneBit.Erase70.robust OneBit.Erase70.block17
 OneBit.WalkCode.injective OneBit.WalkCode.onto OneBit.WalkCode.length OneBit.WalkCode.ones
 OneBit.WalkCode.sharma OneBit.WalkCode.marked OneBit.WalkDet.identity_four
 OneBit.WalkDrift.shiftedCube OneBit.WalkDrift.quartic OneBit.WalkDrift.harmonic
 OneBit.WalkDrift.factorSix OneBit.WalkDrift.sixth"
math_names="Sharma.hypothesis_6_2 Sharma.int_iff Sharma.marginal Sharma.prefix_limit
 OneBit.Geometric.sharma OneBit.Geometric.full_sequence OneBit.WalkRatio.fixed_prefix"
for pair in "AxiomsStd:$std_names" "AxiomsMath:$math_names"; do
  mod="${pair%%:*}"; names="${pair#*:}"
  start=$SECONDS
  (cd "$tmp/src" && nice -n 10 "$bin/leanexport" "$mod" -- $names > "$tmp/build/$mod.export") || {
    echo "FAIL: leanexport $mod"; exit 1; }
  test -s "$tmp/build/$mod.export" || { echo "FAIL: empty export $mod"; exit 1; }
  echo "leanexport $mod: $(wc -c < "$tmp/build/$mod.export" | tr -d ' ') bytes"
  nice -n 10 "$bin/leanchecker" --from-export "$tmp/build/$mod.export" || {
    echo "FAIL: leanchecker $mod"; exit 1; }
  echo "[leanchecker $mod] $((SECONDS-start)) s"
done

echo "== Axioms summary"
cat "$tmp/log/axioms.txt"
cp "$tmp/log/axioms.txt" "${AXIOMS_OUT:-/dev/null}"
echo PASS
