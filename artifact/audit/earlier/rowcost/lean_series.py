"""Run the Lean row check (kernel and #eval) on successive table rows; stop a mode after a run exceeds
STOP seconds or times out.  usage: python3 -B lean_series.py OUT.jsonl STOP_S TIMEOUT_S B:H [B:H ...]"""
import json, sys
from run_lean import run

out, stop, timeout = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
rows = [tuple(map(int, s.split(":"))) for s in sys.argv[4:]]
active = {"kernel": True, "eval": True}
for B, H in rows:
    for mode in ("kernel", "eval"):
        if not active[mode]:
            continue
        rec = run(mode, B, H, timeout)
        with open(out, "a") as f:
            f.write(json.dumps(rec) + "\n")
        if rec["timed_out"] or rec.get("real", 0) > stop or rec["returncode"] != 0:
            active[mode] = False
    if not any(active.values()):
        break
