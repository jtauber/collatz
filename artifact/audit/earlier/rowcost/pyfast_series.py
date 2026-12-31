"""Time the pure-Python faster variants on table rows. usage: pyfast_series.py OUT B:H ..."""
import json, sys, time
from pairs_fast import pairs_masked, pairs_chain
out = sys.argv[1]
for s in sys.argv[2:]:
    B, H = map(int, s.split(":"))
    rec = dict(B=B, H=H)
    for name, f in (("chain", pairs_chain), ("masked", pairs_masked)):
        c0 = time.process_time()
        f(B, H)
        rec[name] = round(time.process_time()-c0, 3)
    with open(out, "a") as fh:
        fh.write(json.dumps(rec) + "\n")
