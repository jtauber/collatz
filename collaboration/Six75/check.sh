#!/bin/bash
# Local, one worker. Register heavy replays in MACHINE.md before starting.
set -euo pipefail
cd "$(dirname "$0")/../.."
dir=collaboration/Six75
work=$(mktemp -d "${TMPDIR:-/tmp}/six-check.XXXXXXXX")
mode=${1:---all}
case "$mode" in
  --search|--lean|--all) ;;
  *) echo "Use --search, --lean or --all" >&2; exit 1 ;;
esac
echo "Build directory $work"
if [ "$mode" != --lean ]; then
  "${CXX:-c++}" -std=c++17 -O3 -Wall -Wextra -Werror "$dir/six.cpp" -o "$work/search"
  "$work/search" > "$work/six.txt"
  cmp "$dir/six.txt" "$work/six.txt"
  python3 -B "$dir/verify.py" > "$work/verify.txt"
  cmp "$dir/verify.txt" "$work/verify.txt"
  cat "$work/verify.txt"
  "${CXX:-c++}" -std=c++17 -O3 -Wall -Wextra -Werror -DRELAX "$dir/six.cpp" -o "$work/relaxed"
  "$work/relaxed" > "$work/relaxed.txt"
  head -1 "$work/relaxed.txt"
  tail -n +2 "$work/relaxed.txt" > "$work/alt"
  tail -n +2 "$work/six.txt" > "$work/original"
  cmp "$work/alt" "$work/original"
fi
if [ "$mode" != --search ]; then
  lean=${LEAN_BIN:-"${ELAN_HOME:-$HOME/.elan}/toolchains/leanprover--lean4---v4.38.0-rc2/bin/lean"}
  base=${COLLATZ_OLEANS:-"$PWD/collaboration/.work-lean"}
  test -x "$lean"
  test -f "$base/NineRise/Frontier.olean"
  test -f "$base/Five329/Cycle101.olean"
  "$lean" --version
  export LEAN_NUM_THREADS=1
  export LEAN_PATH="$work:$base:$PWD/terras/.lake/build/lib/lean:$(printf '%s:' "$PWD"/terras/.lake/packages/*/.lake/build/lib/lean)"
  mkdir -p "$work/Six75"
  for mod in Six Wide Frontier; do
    echo "Checking $mod"
    "$lean" -j1 -R collaboration -o "$work/Six75/$mod.olean" "$dir/$mod.lean" 2>&1 | tee "$work/$mod.log"
    if grep -Eq 'sorryAx|warning:|error:' "$work/$mod.log"; then exit 1; fi
  done
  echo "Conditional Lean proof passed. Table coverage is still required."
fi
