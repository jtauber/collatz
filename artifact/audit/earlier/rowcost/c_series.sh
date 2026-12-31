#!/bin/bash
# GMP timing series: chain mode on every row; ref mode while a ref row takes < REFSTOP seconds
cd /private/tmp/claude-501/s/794034561327/scratchpad/rowcost
REFSTOP=${REFSTOP:-900}
refon=1
for row in "$@"; do
  B=${row%%:*}; H=${row##*:}
  ./rowgmp chain $B $H 32 >> c_series.jsonl
  if [ $refon = 1 ]; then
    ./rowgmp ref $B $H 32 >> c_series.jsonl
    c=$(tail -1 c_series.jsonl | python3 -c "import json,sys; print(int(json.load(sys.stdin)['cpu']))")
    [ "$c" -gt "$REFSTOP" ] && refon=0
  fi
done
