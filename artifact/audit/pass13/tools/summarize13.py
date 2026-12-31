"""Summarize pass-13 logs/summary.tsv: counts, exit codes, warnings, CPU, wall, heaviest, peak RSS."""
import sys, re, datetime
from collections import defaultdict
P = '/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass13'
rows = [l.rstrip('\n').split('\t') for l in list(open(P + '/logs/summary.tsv'))[1:]]
last = {}
for r in rows: last[r[0]] = r
rows = list(last.values())
f = lambda x: float(x) if x else 0.0
print('modules recorded', len(rows), 'exit!=0:', [r[0] for r in rows if r[1] != '0'],
      'with warnings:', [(r[0], r[7]) for r in rows if r[7] != '0'], 'with errors:', [r[0] for r in rows if r[8] != '0'])
user = sum(f(r[3]) for r in rows); sys_ = sum(f(r[4]) for r in rows); real = sum(f(r[2]) for r in rows)
print('sum user %.0fs (%.2fh), sum sys %.0fs (%.2fh), user+sys %.2f CPU-hours, sum of per-module wall %.2fh' % (
    user, user/3600, sys_, sys_/3600, (user+sys_)/3600, real/3600))
st = min(r[10] for r in rows); en = max(r[11] for r in rows)
print('first start', st, 'last end', en)
print('heaviest by user+sys:')
for r in sorted(rows, key=lambda r: -(f(r[3]) + f(r[4])))[:15]:
    print('  %-50s user=%8.1fs sys=%7.1fs wall=%8.1fs maxrss=%6.2fGB' % (r[0], f(r[3]), f(r[4]), f(r[2]), int(r[5] or 0)/2**30))
print('largest peak RSS:')
for r in sorted(rows, key=lambda r: -int(r[5] or 0))[:10]:
    print('  %-50s maxrss=%6.2fGB foot=%6.2fGB wall=%8.1fs' % (r[0], int(r[5] or 0)/2**30, int(r[6] or 0)/2**30, f(r[2])))
fam = defaultdict(lambda: [0, 0.0, 0.0])
for r in rows:
    k = re.sub(r'\d+$', '', r[0]); k = re.sub(r'Part$|Keys$', '', k)
    fam[k][0] += 1; fam[k][1] += f(r[3]) + f(r[4]); fam[k][2] = max(fam[k][2], int(r[5] or 0)/2**30)
print('by family (count, CPU-hours, max RSS GB):')
for k, v in sorted(fam.items(), key=lambda kv: -kv[1][1])[:25]:
    print('  %-45s n=%3d cpu=%6.2fh maxrss=%5.2fGB' % (k, v[0], v[1]/3600, v[2]))
