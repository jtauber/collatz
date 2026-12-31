"""Least-squares fits of d(B) = M3(B) - B against log2 B over all B computed."""
import sys, math, json, glob
sys.path.insert(0, '/private/tmp/claude-501/s/794034561327/scratchpad/exact_m3/compute')
from verify import parse
M3 = {}
for fn in ['out/val_2_126.txt'] + sorted(glob.glob('out/cf_[0-9]*.txt')):
    for r in parse(fn):
        if r['B'] in M3: assert M3[r['B']] == r['max'], r['B']
        M3[r['B']] = r['max']
Bs = sorted(M3)
def lsq(pts):
    n = len(pts); sx = sum(x for x, _ in pts); sy = sum(y for _, y in pts)
    sxx = sum(x * x for x, _ in pts); sxy = sum(x * y for x, y in pts)
    b = (n * sxy - sx * sy) / (n * sxx - sx * sx); a = (sy - b * sx) / n
    res = [y - (a + b * x) for x, y in pts]
    return a, b, math.sqrt(sum(e * e for e in res) / n), max(abs(e) for e in res)
out = {}
for label, sel in [('all', Bs), ('B>=32', [B for B in Bs if B >= 32]), ('B>=64', [B for B in Bs if B >= 64]),
                   ('large only (127..131,218,352,564,906+)', [B for B in Bs if B >= 127])]:
    pts = [(math.log2(B), M3[B] - B) for B in sel]
    a, b, rms, mx = lsq(pts)
    # slope fixed at 2: intercept = mean(d - 2 log2 B)
    c = sum(y - 2 * x for x, y in pts) / len(pts)
    rms2 = math.sqrt(sum((y - 2 * x - c) ** 2 for x, y in pts) / len(pts))
    out[label] = dict(n=len(sel), a=a, b=b, rms=rms, maxabs=mx, c_slope2=c, rms_slope2=rms2)
    print(f"{label:40s} n={len(sel):3d}  d = {a:+.3f} + {b:.3f} log2 B  (rms {rms:.3f}, max|res| {mx:.2f});  slope 2: d = 2 log2 B {c:+.3f} (rms {rms2:.3f})")
print()
print("B, M3, d=M3-B, 2log2B-1 (heuristic log2(B^2/2)), d - (2log2B-1):")
for B in [B for B in Bs if B >= 120]:
    h = 2 * math.log2(B) - 1
    print(f"  {B:5d} {M3[B]:5d} {M3[B]-B:3d}  {h:6.2f}  {M3[B]-B-h:+.2f}")
json.dump(dict(M3={str(B): M3[B] for B in Bs}, fits=out), open('out/fit.json', 'w'), indent=1)
