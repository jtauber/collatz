#!/bin/bash
# run_lean_file13.sh NAME FILE [JOBS] -- elaborate an audit file (no -o) against pass13/build, nice 10, timed.
set -u
S=/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass13
TERRAS=/Users/jtauber/Development/AI/collatz/terras
LP="$S/build:$TERRAS/.lake/build/lib/lean"
for d in "$TERRAS"/.lake/packages/*/.lake/build/lib/lean; do LP="$LP:$d"; done
cd $S
unset LEAN_NAT_MAX_SIZE
t0=$(date +%H:%M:%S)
LEAN_PATH="$LP" nice -n 10 /usr/bin/time -l /Users/jtauber/.elan/toolchains/leanprover--lean4---v4.38.0-rc2/bin/lean -j ${3:-2} "$2" > "$S/logs/$1.out" 2> "$S/logs/$1.err"
rc=$?
echo "[$t0-$(date +%H:%M:%S)] $1 exit=$rc real=$(awk '/ real /{print $1}' $S/logs/$1.err | tail -1) user=$(awk '/ real /{print $3}' $S/logs/$1.err | tail -1) maxrss=$(awk '/maximum resident/{print $1}' $S/logs/$1.err | tail -1) errors=$(grep -c ': error' $S/logs/$1.out) warnings=$(grep -c ': warning' $S/logs/$1.out)" | tee -a $S/logs/audit_runs.log
