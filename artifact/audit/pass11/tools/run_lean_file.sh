#!/bin/bash
# run_lean_file.sh NAME FILE [BUILD_DIR]  -- elaborate an audit file (no -o) against pass11/build, nice 10, timed.
set -u
S=/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass11
TERRAS=/Users/jtauber/Development/AI/collatz/terras
BUILD=${3:-$S/build}
LP="$BUILD:$TERRAS/.lake/build/lib/lean"
for d in "$TERRAS"/.lake/packages/*/.lake/build/lib/lean; do LP="$LP:$d"; done
cd $S
unset LEAN_NAT_MAX_SIZE
t0=$(date +%H:%M:%S)
LEAN_PATH="$LP" nice -n 10 /usr/bin/time -l ~/.elan/toolchains/leanprover--lean4---v4.38.0-rc2/bin/lean -j 2 "$2" > "$S/logs/$1.out" 2> "$S/logs/$1.err"
rc=$?
echo "[$t0-$(date +%H:%M:%S)] $1 exit=$rc real=$(awk '/ real /{print $1}' $S/logs/$1.err | tail -1) maxrss=$(awk '/maximum resident/{print $1}' $S/logs/$1.err | tail -1) errors=$(grep -c ': error' $S/logs/$1.out)" | tee -a $S/logs/audit_runs.log
