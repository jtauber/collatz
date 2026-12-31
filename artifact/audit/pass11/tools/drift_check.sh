#!/bin/bash
# Re-hash the live COLLAB closure files and compare with the snapshot manifest; also list closure changes.
P11=/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass11
C=/Users/jtauber/Development/AI/collatz/collaboration
cd $C
echo "drift check at $(date '+%Y-%m-%d %H:%M:%S')"
shasum -a 256 -c $P11/sha256_snap94.txt 2>&1 | grep -v ': OK$' || true
echo "OK count: $(shasum -a 256 -c $P11/sha256_snap94.txt 2>/dev/null | grep -c ': OK$') / $(wc -l < $P11/sha256_snap94.txt)"
python3 /private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass10/tools/closure.py $C FurtherBounds,Five74,LateBounds > $P11/logs/closure_live_end.txt
if cmp -s <(grep -v '^COUNT' $P11/logs/closure_all.txt) <(grep -v '^COUNT' $P11/logs/closure_live_end.txt); then echo "live import closure identical to snapshot closure ($(tail -1 $P11/logs/closure_live_end.txt))"; else echo "live import closure DIFFERS:"; diff $P11/logs/closure_all.txt $P11/logs/closure_live_end.txt | head -20; fi
