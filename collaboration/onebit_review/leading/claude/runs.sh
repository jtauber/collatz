#!/bin/bash
cd "$(dirname "$0")"
for c in "0.3 1 0" "0.3 1 3" "0.3 2 0" "1.3 1 0" "2.7 1 0"; do set -- $c; ./det_check $1 $2 40000 $3 > R_$1_$2_$3.txt; done
echo ALLDONE
