#!/bin/sh
# Compile Astra's 2^71 bundle (portable71.py) with Lean 4.33.1 and Mathlib 0df444a, in a checkout
# of duyvt6663/collatz at 759ef7f made by README.md steps 1 and 2.
#
#   sh port.sh          after step 2: our 46 project dependencies and the collaboration modules,
#                       against Mathlib alone. It runs no Lake and none of that project's code.
#   sh port.sh --link   after step 3: also CapJoin, which imports their 13 built caps. It prints
#                       the axioms of CapJoin.runs_ge_138 and runs_ge_139, which take only the
#                       2^71 reach hypothesis. Add --through140 for the longer pair
#                       table or --through141 for 140 and the 141 implication with
#                       Five74 still explicit. Add --five74 to --through141 to
#                       compile the classification and remove this hypothesis.
#
# compat.py renames the few things Lean 4.33.1 and Mathlib 0df444a spell differently, in the
# emitted copy only, and the time limit per declaration is raised (4.33.1 is slower on some goals).
# The bundle goes to a fresh directory under collaboration/.work-lean, with one log per module.
# The run stops at the first module that fails and prints the end of its log.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
checkout=${CHECKOUT:-$HOME/Development/AI/duyvt-collatz}
link=0
extra=
five=
for arg in "$@"; do
    case "$arg" in
        --link) link=1 ;;
        --through140|--through141) extra="$arg" ;;
        --five74) five="$arg" ;;
        *) echo "usage: sh port.sh [--link] [--through140 | --through141 [--five74]]" >&2; exit 2 ;;
    esac
done
if [ -n "$five" ] && [ "$extra" != --through141 ]; then
    echo "--five74 requires --through141" >&2
    exit 2
fi

[ "$(git -C "$checkout" rev-parse HEAD)" = 759ef7f6bb00b148fe3ecd0167a692f87ec1eed7 ] ||
    { echo "$checkout is not at 759ef7f; see README.md step 1" >&2; exit 1; }
toolchain=$(sed 's|/|--|; s|:|---|' "$checkout/lean-toolchain")
lean="${ELAN_HOME:-$HOME/.elan}/toolchains/$toolchain/bin/lean"
[ -x "$lean" ] || { echo "no $lean; see README.md step 2" >&2; exit 1; }
[ -d "$checkout/.lake/packages/mathlib/.lake/build/lib/lean/Mathlib" ] ||
    { echo "Mathlib's cache is missing in $checkout; see README.md step 2" >&2; exit 1; }
if [ $link = 1 ] && [ ! -f "$checkout/.lake/build/lib/lean/Collatz/RiseCapsR3/Cap22633/Complete.olean" ]; then
    echo "their caps are not built yet; see README.md step 3" >&2; exit 1
fi

emitted=$(python3 -B "$here/../portable71.py" --with-terras --emit-only ${extra:+"$extra"} ${five:+"$five"})
out=$(printf '%s\n' "$emitted" | head -n 1)
printf '%s\n' "$emitted"
mkdir -p "$out/logs"
# Rename what Lean 4.38 has and 4.33.1 lacks, in this copy only; every change is printed.
python3 -B "$here/compat.py" "$out" > "$out/logs/compat.log"
cat "$out/logs/compat.log"

LEAN_PATH="$out"
for d in "$checkout"/.lake/packages/*/.lake/build/lib/lean; do LEAN_PATH="$LEAN_PATH:$d"; done
[ $link = 1 ] && LEAN_PATH="$LEAN_PATH:$checkout/.lake/build/lib/lean"
export LEAN_PATH

start=$(date +%s)
while read -r name; do
    if [ "$name" = CapJoin ] && [ $link = 0 ]; then
        break
    fi
    file=$(printf '%s' "$name" | tr . /)
    t=$(date +%s)
    if (cd "$out" && "$lean" -j4 -D maxHeartbeats=1000000 -o "$file.olean" "$file.lean") > "$out/logs/$name.log" 2>&1; then
        echo "ok   $name ($(( $(date +%s) - t )) s)"
    else
        echo "FAIL $name; the end of $out/logs/$name.log:"
        tail -n 40 "$out/logs/$name.log"
        exit 1
    fi
done < "$out/modules.txt"
echo "all compiled in $(( $(date +%s) - start )) s"
if [ $link = 1 ]; then
    grep -A1 "depends on axioms" "$out/logs/CapJoin.log" || cat "$out/logs/CapJoin.log"
fi
