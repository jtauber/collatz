"""Collect verified results into results.json (data file for the team)."""
import sys, json, re, os
sys.path.insert(0, '/private/tmp/claude-501/s/794034561327/scratchpad/exact_m3/compute')
from verify import parse, check
REF = json.load(open('/private/tmp/claude-501/s/794034561327/scratchpad/break_triples/M3exact.json'))
res = dict(method='m3cf.c closed-form 2-adic evaluation of every <=5-block B-prefix (exact; no pruning)',
           definitions='T(n)=n/2 or (3n+1)/2; odd s; pattern 1^k0 0^l0 1^k1 0^l1 1^k2 0...; M3(B)=max k0+k1+k2 over odd s<2^B',
           large={}, small_M3={})
for B in [127, 128, 129, 130, 131, 218, 352, 564, 906, 1448]:
    fn = f'out/cf_{B}.txt'
    if not os.path.exists(fn) or 'max' not in open(fn).read():
        continue
    r = parse(fn)[0]; o = check(r, REF)
    err = open(f'out/cf_{B}.err').read()
    m = re.search(r'(\d+)\s+maximum resident set size', err)
    o['peak_rss_bytes'] = int(m.group(1)) if m else None
    o['threads'] = int(r['meta'].split()[7])
    res['large'][str(B)] = o
for r in parse('out/val_2_126.txt'):
    o = check(r, REF)
    res['small_M3'][str(r['B'])] = dict(M3=o['M3'], status=o['status'], argmax=o['argmax'], counts=o['counts'])
json.dump(res, open('results.json', 'w'), indent=1)
print('wrote results.json with large B =', list(res['large']), 'and', len(res['small_M3']), 'small B',
      'all small REF-OK' if all(v['status'] == 'REF-OK' for v in res['small_M3'].values()) else 'SMALL MISMATCH')
