"""Summarize logs/summary.tsv of the pass-11 build into logs/build_summary.txt."""
import collections
P = '/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass11'
rows = [l.rstrip('\n').split('\t') for l in list(open(P + '/logs/summary.tsv'))[1:]]
def grp(m):
    if m.startswith('Five74.S'): return 'Five74.S*'
    return m
G = collections.OrderedDict()
for r in rows: G.setdefault(grp(r[0]), []).append(r)
out = []
nz = [r[0] for r in rows if r[1] != '0']
out.append('modules compiled: %d  nonzero exits: %d %s  warnings: %d  errors: %d' % (
    len(rows), len(nz), nz if nz else '', sum(int(r[7]) for r in rows), sum(int(r[8]) for r in rows)))
for k, rs in G.items():
    out.append('%-14s n=%2d  wall(sum)=%9.1fs  user(sum)=%9.1fs  peak maxrss=%5.1f GB  peak footprint=%5.1f GB  window %s-%s  j%s  LEAN_NAT_MAX_SIZE=%s' % (
        k, len(rs), sum(float(r[2]) for r in rs), sum(float(r[3]) for r in rs),
        max(int(r[5]) for r in rs) / 2**30, max(int(r[6] or 0) for r in rs) / 2**30,
        min(r[10] for r in rs), max(r[11] for r in rs), rs[0][9], rs[0][12]))
sh = [r for r in rows if r[0].startswith('Five74.S')]
if sh:
    out.append('Five74 shards: user %.0f s (%.2f h); per-shard user min %.0f / max %.0f s; maxrss min %.1f / max %.1f GB; footprint min %.1f / max %.1f GB' % (
        sum(float(r[3]) for r in sh), sum(float(r[3]) for r in sh) / 3600, min(float(r[3]) for r in sh), max(float(r[3]) for r in sh),
        min(int(r[5]) for r in sh) / 2**30, max(int(r[5]) for r in sh) / 2**30, min(int(r[6]) for r in sh) / 2**30, max(int(r[6]) for r in sh) / 2**30))
    for r in sh: out.append('   %s exit=%s real=%7.1fs user=%7.1fs maxrss=%5.2f GB footprint=%5.2f GB %s-%s' % (r[0], r[1], float(r[2]), float(r[3]), int(r[5]) / 2**30, int(r[6]) / 2**30, r[10], r[11]))
tw = sum(float(r[2]) for r in rows); tu = sum(float(r[3]) for r in rows)
pk = max(rows, key=lambda r: int(r[5])); lg = max(rows, key=lambda r: float(r[3]))
out.append('TOTAL summed wall %.0fs (%.2f h), summed user %.0fs (%.2f h); elapsed %s-%s' % (tw, tw / 3600, tu, tu / 3600, min(r[10] for r in rows), max(r[11] for r in rows)))
out.append('peak maxrss %.1f GB (%s); peak footprint %.1f GB (%s); longest user %s %.0fs' % (
    int(pk[5]) / 2**30, pk[0], max(int(r[6]) for r in rows) / 2**30, max(rows, key=lambda r: int(r[6]))[0], lg[0], float(lg[3])))
open(P + '/logs/build_summary.txt', 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
