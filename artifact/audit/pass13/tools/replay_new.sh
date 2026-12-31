#!/bin/bash
# Extra check after pass 13: export the two new four-run caps, our 858-bit pair bound and the bridge
# from the pass-13 oleans, then replay every exported declaration with the toolchain's leanchecker
# (kernel only: no elaborator, no metaprograms, no trust in the oleans).
S=/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass13
TERRAS=/Users/jtauber/Development/AI/collatz/terras
BIN=/Users/jtauber/.elan/toolchains/leanprover--lean4---v4.38.0-rc2/bin
LP="$S/build:$TERRAS/.lake/build/lib/lean"
for d in "$TERRAS"/.lake/packages/*/.lake/build/lib/lean; do LP="$LP:$d"; done
unset LEAN_NAT_MAX_SIZE
export PATH="$BIN:$PATH"
cd $S
echo "[$(date +%T)] export start"
LEAN_PATH="$LP" nice -n 10 /usr/bin/time -l $BIN/leanexport FullBounds -- Trade.four532 Trade.four852 Trade.pair858_steps Pair858.upper Trade.count_steps Trade.toCap > $S/audit/exp/newcaps.export 2> $S/logs/replay13_export.err
rc=$?; sz=$(stat -f %z $S/audit/exp/newcaps.export); n=$(wc -l < $S/audit/exp/newcaps.export)
echo "[$(date +%T)] export exit=$rc size=$sz lines=$n"
if [ "$rc" -ne 0 ] || [ "$sz" -lt 1000000 ]; then echo "EXPORT FAILED OR TOO SMALL"; exit 2; fi
nice -n 10 /usr/bin/time -l $BIN/leanchecker --from-export $S/audit/exp/newcaps.export > $S/logs/replay13_check.out 2> $S/logs/replay13_check.err
echo "[$(date +%T)] leanchecker exit=$?"
cat $S/logs/replay13_check.out
grep -E "real|maximum resident" $S/logs/replay13_check.err
grep -o '"name":[0-9]*' /dev/null
echo "axiom decls in export: $(grep -c '"axiom"' $S/audit/exp/newcaps.export)"
