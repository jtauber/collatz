#!/bin/bash
cd /private/tmp/claude-501/s/794034561327/scratchpad/rowcost
python3 -B -c "
import time, json
from pairs_ref import pairs
for B,H in [(2016905,2116830),(3255179,3416437),(774288,812666)]:
    c0=time.process_time(); pairs(B,H); print(json.dumps(dict(impl='python_repeat',B=B,H=H,cpu=round(time.process_time()-c0,3))), flush=True)
"
./rowgmp ref 92851931 97450926 32
./rowgmp ref 241861206 253840647 32
./rowgmp chain 241861206 253840647 32
python3 -B run_lean.py kernelF 5253680 5513920 600
python3 -B run_lean.py kernelF 297243 311988 600
python3 -B run_lean.py kernelF 774288 812666 600
python3 -B run_lean.py kernelC 774288 812666 600
python3 -B run_lean.py kernelC 297243 311988 600
