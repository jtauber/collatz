#!/bin/bash
# kill any of this study's lean processes whose RSS exceeds LIMIT_KB; log peak RSS samples
LIMIT_KB=${1:-14680064}
LOG=/private/tmp/claude-501/s/794034561327/scratchpad/rowcost/memwatch.log
while true; do
  ps -Ao pid=,rss=,command= | grep -e 'rowcost/lean/' | grep -v grep | grep -v memwatch | while read pid rss cmd; do
    if [ "$rss" -gt "$LIMIT_KB" ]; then echo "$(date +%T) KILL $pid rss=${rss}KB $cmd" >> $LOG; kill -9 $pid; fi
  done
  sleep 1
done
