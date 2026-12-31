"""Fixed-row (rowF) kernel series with LEAN_NAT_MAX_SIZE raised; stop after a run > STOP s or failure.
usage: kf_series.py OUT STOP TIMEOUT MODE B:H ..."""
import json, sys
from run_lean import run
out, stop, timeout, mode = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
for s in sys.argv[5:]:
    B, H = map(int, s.split(":"))
    rec = run(mode, B, H, timeout, envx={"LEAN_NAT_MAX_SIZE": str(2**34)})
    with open(out, "a") as f:
        f.write(json.dumps(rec) + "\n")
    if rec["timed_out"] or rec.get("real", 0) > stop or rec["returncode"] != 0:
        break
