#!/bin/bash
# Verify local NineRise modules against prebuilt dependencies. No Lake update.
set -euo pipefail
cd "$(dirname "$0")/../.."
dir=collaboration/NineRise
work=$(mktemp -d "${TMPDIR:-/tmp}/nine-check.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
mode=${1:---all}
case "$mode" in
  --search|--lean|--all) ;;
  *) echo "usage: $0 [--search|--lean|--all]" >&2; exit 2 ;;
esac
export LEAN_NUM_THREADS=1
if [ "$mode" != --lean ]; then
  cc=${CC:-cc}
  "$cc" -std=c11 -O3 -Wall -Wextra -Werror "$dir/replay.c" -o "$work/replay"
  "$cc" -std=c11 -O3 collaboration/ClaudeRiseCheck/rise7.c -o "$work/seven"
  DUMP=1 "$work/seven" 46 7 60 > "$work/starts"
  python3 -B "$dir/generate.py" < "$work/starts" > "$work/data.lean"
  cmp "$dir/SevenData.lean" "$work/data.lean"
  for cut in 0 3 5 6; do
    "$work/replay" "$cut" > "$work/$cut"
  done
  tail -n +2 "$work/starts" > "$work/seven-list"
  cmp "$work/seven-list" "$work/0"
  cmp "$work/0" "$work/3"
  cmp "$work/5" "$work/6"
  python3 -B - "$work" <<'PY'
from collections import Counter
from pathlib import Path
import re
import sys
sys.path.insert(0, "collaboration/astra-31")
from nine_verify import DATA, trace
work = Path(sys.argv[1])
xs = list(map(int, (work / "5").read_text().splitlines()))
source = Path("collaboration/NineRise/Prefix.lean").read_text()
listing = source.split("def xs : List ℕ :=", 1)[1].split("]", 1)[0]
if xs != [int(n) for n in re.findall(r"\d+", listing)] or xs != [r[0] for r in DATA]:
    raise SystemExit("nine-rise list mismatch")
for x, s7, s9, t in DATA:
    steps, hit = trace(x)
    if (steps[7][1], steps[9][1], hit) != (s7, s9, t):
        raise SystemExit(f"bad nine-rise replay for {x}")
def switches(x):
    before, changes = 1, 0
    for _ in range(46):
        bit = x % 2
        changes += bit != before
        before = bit
        x = (3*x+1)//2 if bit else x//2
    return changes
ys = list(map(int,(work / "starts").read_text().splitlines()[1:]))
cases = Counter(switches(y) < 6 for y in ys)
if cases != {True:336, False:2849}:
    raise SystemExit(f"unexpected seven-rise split {cases}")
print("Numerical replay passed: 3185 seven-rise starts (336 with <6 switches), 21 nine-rise starts")
PY
fi
if [ "$mode" != --search ]; then
  lean=${LEAN_BIN:-"${ELAN_HOME:-$HOME/.elan}/toolchains/leanprover--lean4---v4.38.0-rc2/bin/lean"}
  base=${COLLATZ_OLEANS:-"$PWD/collaboration/.work-lean"}
  if [ ! -x "$lean" ] || [ ! -f "$base/Five202/Complete.olean" ]; then
    echo "Expected Lean 4.38.0-rc2 and prebuilt Five202. Set LEAN_BIN and COLLATZ_OLEANS." >&2
    exit 1
  fi
  "$lean" --version
  export LEAN_PATH="$work:$base:$PWD/terras/.lake/build/lib/lean:$(printf '%s:' "$PWD"/terras/.lake/packages/*/.lake/build/lib/lean)"
  mkdir -p "$work/NineRise"
  for mod in Split Prefix Arcs Layers Compare Cycle SevenData Results Frontier; do
    echo "Checking $mod"
    "$lean" -j1 -R collaboration -o "$work/NineRise/$mod.olean" "$dir/$mod.lean" 2>&1 | tee "$work/$mod.log"
    if grep -Eq 'sorryAx|warning:|error:' "$work/$mod.log"; then exit 1; fi
  done
  echo "Lean replay passed. Exhaustive table proofs are still required."
fi
