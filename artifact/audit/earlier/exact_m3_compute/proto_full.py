"""Pure-Python exact evaluation of every <=5-block prefix at B (closed form for s, then direct
simulation three(s) with Python integers, asserting the predicted tuple). Prints the summary
in m3cf format for compare.py."""
import sys, time
sys.path.insert(0, '/private/tmp/claude-501/s/794034561327/scratchpad/exact_m3/compute')
import proto
B = int(sys.argv[1]); t = time.time()
best, arg, hist, nleaf = proto.closed(B, check=True)
print(f"B {B} python-proto")
print(f"prefixes {nleaf}")
print(f"max {best}")
print("hist " + " ".join(f"{k}:{v}" for k, v in sorted(hist.items()) if k > B))
for s in arg:
    k0, l0, k1, l1, k2 = proto.three(s)
    print(f"rec {best} 0 {k0} {l0} {k1} {l1} {k2}")
print(f"time wall {time.time()-t:.1f} user 0 sys 0 maxrss 0")
