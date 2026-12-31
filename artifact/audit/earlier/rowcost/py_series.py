"""Time the verbatim Python `pairs` on table rows; stop after a row exceeds STOP seconds.
usage: python3 -B py_series.py OUT.jsonl STOP_S B:H[:g] ..."""
import json, sys, time
from pairs_ref import pairs, pairs_timed
out, stop = sys.argv[1], float(sys.argv[2])
for s in sys.argv[3:]:
    parts = list(map(int, s.split(":")))
    B, H = parts[:2]; g = parts[2] if len(parts) > 2 else 32
    c0 = time.process_time(); w0 = time.perf_counter()
    pairs(B, H, g)
    cpu = time.process_time()-c0; wall = time.perf_counter()-w0
    rec = dict(B=B, H=H, g=g, cpu=round(cpu, 3), wall=round(wall, 3))
    if cpu < 60:
        ok, ph, st = pairs_timed(B, H, g)
        assert ok
        rec["phases"] = {k: round(v, 3) for k, v in ph.items()}
        rec["wmin"], rec["wmax"] = min(st["ws"]), max(st["ws"])
    with open(out, "a") as f:
        f.write(json.dumps(rec) + "\n")
    if cpu > stop:
        break
