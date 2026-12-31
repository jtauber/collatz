#!/bin/bash
# Runs the command block of first-drop/onebit/lean.md verbatim, on copies, in a
# private temp replica of the directory layout (tmp/collaboration/first-drop/onebit
# with tmp/terras a read-only symlink to the repository's terras/).
# The toolchain is put on PATH, as lean.md's "with Lean 4.38.0-rc2" requires.
# Also records what a bare `lean` gives in the real folder (elan proxy, no -o).
# Usage: bash lean_md_commands.sh <base-dir-for-private-temp-folder>
set -uo pipefail
repo="$(cd "$(dirname "$0")/../../../.." && pwd)"
src="$repo/collaboration/first-drop/onebit"
base="${1:?base dir}"
version="$(cat "$repo/terras/lean-toolchain")"
toolchain="${version//\//--}"
bin="$HOME/.elan/toolchains/${toolchain/:/---}/bin"
echo "== bare 'lean --version' via elan in $src"
(cd "$src" && "$HOME/.elan/bin/lean" --version 2>&1)
tmp="$(mktemp -d "$base/leanmd.XXXXXXXX")"
trap 'rm -rf -- "$tmp"' EXIT
mkdir -p "$tmp/collaboration/first-drop/onebit"
ln -s "$repo/terras" "$tmp/terras"
for f in WalkCode WalkDet WalkDrift Closure Meeting Chain Trace Erase70 WalkRatio; do
  cp "$src/$f.lean" "$tmp/collaboration/first-drop/onebit/"
done
cd "$tmp/collaboration/first-drop/onebit"
export PATH="$bin:$PATH"
export LEAN_NUM_THREADS=1
echo "== lean.md command block, lean = $(command -v lean)"
# --- verbatim from lean.md, with `nice -n 10` added ---
set -e
for f in WalkCode WalkDet WalkDrift Closure Meeting Chain Trace Erase70
do
  nice -n 10 lean -j1 "$f.lean"
done
LEAN_PATH="$(printf '%s:' ../../../terras/.lake/packages/*/.lake/build/lib/lean)" nice -n 10 lean -j1 WalkRatio.lean
# --- end ---
echo "== files left in the working copy (expect only the nine .lean files)"
ls
echo PASS
