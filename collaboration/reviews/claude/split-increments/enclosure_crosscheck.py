"""Do the author's certified enclosures contain my independent values?

Claude review code. Imports the author's bounds() from split_increments.py only to
read its intervals; my values come from orbit_scores.py (4z+1 cycle, scale 2^192).
Run from this folder: python3 -B enclosure_crosscheck.py
"""
import sys
import time
sys.path.insert(0, "../../..")
import split_increments as A
import orbit_scores as O

t0 = time.time()
theirs = A.bounds(11)
mine, _ = O.scores(192)
bad = [k for k in mine if not (theirs[k][0] <= mine[k] <= theirs[k][1])]
width = max(float(b-a) for a, b in theirs.values())
print(f"{len(mine)} scores; outside the author's interval: {len(bad)}; max interval width {width:.2e}")
print(f"S(11,11,1) = {float(mine[11, 11, 1]/mine[11, 11, 12]):.15f}")
q = (mine[11, 11, 1]-mine[10, 10, 1])/(mine[11, 11, 12]-mine[10, 10, 11])
print(f"quotient d=1 at h=11 = {float(q):.15f}")
print(f"Total time {time.time()-t0:.1f} s")
