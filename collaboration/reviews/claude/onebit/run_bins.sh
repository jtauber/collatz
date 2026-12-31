#!/bin/zsh
# Runs Claude's independent histogram computation (bins_claude.cpp) at every tied date 5..70.
# dfs: direct enumeration of all words (dates <= 43); mitm: split at a date chosen to differ
# from split.cpp's fixed cut.  Output: bins_claude_output.txt beside this script.
# Single-threaded; peak memory under 3 GB (prefix chunks of 1.2e8 entries; the largest
# suffix list, at n = 70, has 2.3e8 entries).  About ten minutes in all.
set -e
here=${0:A:h}
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
clang++ -O2 -std=c++17 "$here/bins_claude.cpp" -o "$work/bins"
out="$here/bins_claude_output.txt"
: > "$out"
for n in 5 10 13 18 21 24 29 32 37 40 43; do
  nice -n 10 "$work/bins" dfs $n >> "$out"
done
for pair in 5:3 10:5 13:7 18:10 21:12 24:15 29:16 32:19 37:20 40:22 43:25 48:26 51:28 56:32 59:32 62:33 67:36 70:39; do
  n=${pair%%:*}; m=${pair##*:}
  start=$SECONDS
  /usr/bin/time -l nice -n 10 "$work/bins" mitm $n $m 120000000 >> "$out" 2> "$work/err$n"
  peak=$(grep "peak memory footprint" "$work/err$n" | awk '{print $1}')
  echo "time $n mitm $m seconds $((SECONDS-start)) peak_bytes $peak" >> "$out"
done
echo done >> "$out"
