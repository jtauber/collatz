"""Compare two enumerator outputs (e.g. m3cf vs m3dfs): max, full histogram of totals > B,
and the multiset of (k0,l0,k1,l1,k2) tuples with total >= M-2."""
import sys
sys.path.insert(0, '/private/tmp/claude-501/s/794034561327/scratchpad/exact_m3/compute')
from verify import parse
a = {r['B']: r for r in parse(sys.argv[1])}
b = {r['B']: r for r in parse(sys.argv[2])}
for B in sorted(set(a) & set(b)):
    ra, rb = a[B], b[B]
    M = ra['max']
    ta = sorted(tuple(x[2:]) for x in ra['recs'] if x[0] >= M - 2)
    tb = sorted(tuple(x[2:]) for x in rb['recs'] if x[0] >= M - 2)
    ok = ra['max'] == rb['max'] and ra['hist'] == rb['hist'] and ta == tb and ra.get('prefixes') == rb.get('prefixes')
    print(B, 'max', ra['max'], rb['max'], 'hist_entries', sum(ra['hist'].values()), sum(rb['hist'].values()),
          'prefixes', ra.get('prefixes'), rb.get('prefixes'), 'AGREE' if ok else 'DISAGREE')
