#!/bin/bash
# watchdog_run.sh NAME FILE SECONDS: run_lean_file.sh with a wall-clock limit (kills only its own lean).
S=/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass12
/bin/bash $S/tools/run_lean_file.sh "$1" "$2" &
W=$!
end=$(( $(date +%s) + $3 ))
while kill -0 $W 2>/dev/null; do
  if [ $(date +%s) -ge $end ]; then
    pkill -f "bin/lean -j 2 $2" ; echo "[$(date +%T)] $1 WALL LIMIT $3 s reached, killed" | tee -a $S/logs/audit_runs.log; break
  fi
  sleep 5
done
wait $W 2>/dev/null
