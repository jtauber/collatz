import sys
sys.path.insert(0, '.')
import proto, json
ref = json.load(open('/private/tmp/claude-501/s/794034561327/scratchpad/break_triples/M3exact.json'))
# full per-prefix tuple check (three(s) == closed-form tuple) at these B
for B in map(int, sys.argv[1:]):
    best, arg, hist, nleaf = proto.closed(B, check=True)
    h = {t: c for t, c in hist.items() if t > B}
    r = ref[str(B)]; rh = {int(a): b for a, b in r['hist'].items()}
    ok = best == r['max'] and arg == sorted(r['argmax']) and h == rh
    print(B, best, nleaf, 'per-prefix-check-passed', 'OK' if ok else 'MISMATCH', flush=True)
