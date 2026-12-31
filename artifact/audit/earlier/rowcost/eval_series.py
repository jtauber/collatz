"""#eval-only Lean series on table rows; stop after a run exceeds STOP s. usage: eval_series.py OUT STOP TIMEOUT B:H ..."""
import json, sys
from run_lean import run
out, stop, timeout = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
for s in sys.argv[4:]:
    B, H = map(int, s.split(":"))
    rec = run("eval", B, H, timeout)
    with open(out, "a") as f:
        f.write(json.dumps(rec) + "\n")
    if rec["timed_out"] or rec.get("real", 0) > stop or rec["returncode"] != 0:
        break
