#!/bin/bash
# Poll every 5 minutes; exit when two consecutive polls find no process whose command line contains
# the pass-12 path (excluding this script's own pipeline), or when pass12/REPORT.md exists.
PAT="no76_audit/pass1""2"
R=/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass1"2"/REPORT.md
LOG=/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass13/logs/wait12.log
clean=0
while true; do
  n=$(ps -axo command | grep "$PAT" | grep -vc "grep")
  echo "$(date +%H:%M:%S) procs=$n report=$([ -f $R ] && echo yes || echo no)" >> $LOG
  if [ -f "$R" ]; then echo "REPORT.md exists" >> $LOG; exit 0; fi
  if [ "$n" = "0" ]; then clean=$((clean+1)); else clean=0; fi
  if [ $clean -ge 2 ]; then echo "two consecutive clean polls" >> $LOG; exit 0; fi
  sleep 300
done
