"""Pass 11 spot check of the Five74 shards: parse every shard theorem's arguments, check the fixed
parameters, and recompute the (group, m1, m2) coverage that Five74.lean's omega case splits rely on."""
import re, glob, collections
S = '/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass11/src'
B, K, L, G, P2, P3, P4, FUEL = 74, 90, 10, 14, 84, 87, 89, 160
FIX = '1 0 74 90 10 14 84 87 89 160'
hdr = {}; m2s = collections.defaultdict(list); m1s = collections.defaultdict(list); bad = []; names = []
for f in sorted(glob.glob(S + '/Five74/S*.lean')):
    for line in open(f):
        m = re.match(r'theorem (\S+) : (\S+) RunBridge\.highFive ([\d ]+) = true := by decide \+kernel', line)
        if not line.startswith('theorem'): continue
        if not m: bad.append(('unparsed', f, line.strip()[:120])); continue
        nm, fn, args = m.group(1), m.group(2), list(map(int, m.group(3).split()))
        names.append(nm)
        if ' '.join(map(str, args[:10])) != FIX: bad.append(('fixed args', nm, args[:10]))
        rest = args[10:]
        if fn == 'groupFiveM1Header':
            i, m1 = rest; hdr[(i, m1)] = nm
            if nm != 'g%02d_h%d' % (i, m1): bad.append(('name', nm, rest))
        elif fn == 'groupFiveSliceM2':
            bl, i, m1, s, l = rest; m2s[(i, m1)].append((s, l, nm))
            if bl != 3 or nm != 'g%02d_m1_%d_m2_%d_%d' % (i, m1, s, l): bad.append(('name/batchLog', nm, rest))
        elif fn == 'groupFiveSlice':
            bl, i, s, l = rest; m1s[i].append((s, l, nm))
            if bl != 3 or nm != 'g%02d_m1_%d_%d' % (i, s, l): bad.append(('name/batchLog', nm, rest))
        else: bad.append(('function', nm, fn))
print('shard theorems parsed: %d (unique %d); headers %d; m2-slices %d; m1-slices %d' % (
    len(names), len(set(names)), len(hdr), sum(map(len, m2s.values())), sum(map(len, m1s.values()))))
print('irregularities:', bad if bad else 'none')
f74 = open(S + '/Five74.lean').read()
unused = [n for n in names if not re.search(r'\b%s\b' % re.escape(n), f74)]
print('shard theorems not referenced in Five74.lean:', unused if unused else 'none')
tot_gaps = 0
for i in range(G):
    a = i * B // G + 1; b = (i + 1) * B // G
    m1max = P2 - a
    via_m2 = sorted(m1 for (g, m1) in m2s if g == i)
    via_m1 = []
    gaps = []; overl = []
    for m1 in range(1, m1max + 1):
        c1 = [x for x in m1s[i] if x[0] <= m1 < x[0] + x[1]]
        c2 = (i, m1) in m2s
        if c1 and c2: overl.append(m1)
        if c1: via_m1.append(m1); continue
        if not c2: gaps.append(('m1', m1)); continue
        if (i, m1) not in hdr: gaps.append(('m1-header', m1))
        m2max = P3 - a - m1
        for m2 in range(1, m2max + 1):
            if not any(s <= m2 < s + l for s, l, _ in m2s[(i, m1)]): gaps.append(('m2', m1, m2))
    extra_hdr = [m1 for (g, m1) in hdr if g == i and (i, m1) not in m2s]
    beyond = [x for x in m1s[i] if x[0] + x[1] - 1 > m1max] + [(m1, s, l) for (g, m1) in m2s if g == i for s, l, _ in m2s[(g, m1)] if s + l - 1 > P3 - a - m1]
    tot_gaps += len(gaps)
    print('group %2d: a=%2d b=%2d  m1 in 1..%2d: %2d via m2-slices (m1=%s), %2d via m1-slices (%d slices); gaps=%s overlaps=%s headers-without-slices=%s slices-reaching-past-range=%d' % (
        i, a, b, m1max, len(via_m2), (str(via_m2[0]) + '..' + str(via_m2[-1])) if via_m2 else '-', len(via_m1), len(m1s[i]), gaps[:5] or 'none', overl or 'none', extra_hdr or 'none', len(beyond)))
print('TOTAL coverage gaps:', tot_gaps)
