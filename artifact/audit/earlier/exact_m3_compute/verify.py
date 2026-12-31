"""Parse m3cf/m3dfs output, recompute every recorded start from its tuple, re-simulate it
exactly with Python integers, and compare with M3exact.json where available.

Usage: python3 verify.py OUTFILE [OUTFILE...]   (prints one summary line per B; writes JSON via --json)
"""
import sys, json

REF = '/private/tmp/claude-501/s/794034561327/scratchpad/break_triples/M3exact.json'


def v2(x):
    return (x & -x).bit_length() - 1


def run(s):
    k = v2(s + 1)
    x = 3**k * ((s + 1) >> k) - 1
    l = v2(x)
    return k, l, x >> l


def three(s):
    k, l, t = run(s); m, d, v = run(t); n, e, _ = run(v)
    return k, l, m, d, n


def start_from_tuple(B, k0, l0, k1, l1):
    """unique s < 2^B whose parity vector begins 1^k0 0^l0 1^k1 0^l1 (then 1s past B)."""
    M = 1 << B
    u = pow(3, -1, M)
    h = k0 + k1; Q = k0 + l0 + k1; P = Q + l1
    sig = -1 + (pow(u, k0, M) << k0) * (1 - (1 << l0)) + (pow(u, h, M) << Q) * (1 - (1 << l1))
    return sig % M


def parse(fn):
    runs = []
    cur = None
    for line in open(fn):
        f = line.split()
        if not f:
            continue
        if f[0] == 'B':
            cur = dict(B=int(f[1]), recs=[], hist={}, meta=line.strip(), lines=[line.rstrip()])
            runs.append(cur)
            continue
        if cur is None:
            continue
        cur['lines'].append(line.rstrip())
        if f[0] == 'max':
            cur['max'] = int(f[1])
        elif f[0] == 'hist':
            cur['hist'] = {int(a): int(b) for a, b in (t.split(':') for t in f[1:])}
        elif f[0] == 'rec':
            cur['recs'].append(tuple(map(int, f[1:])))
        elif f[0] == 'prefixes':
            cur['prefixes'] = int(f[1])
        elif f[0] == 'time':
            cur['wall'] = float(f[2]); cur['user'] = float(f[4]); cur['maxrss'] = int(f[8])
        elif f[0] == 'slow':
            cur['slow'] = line.strip()
        elif f[0] == 'nodes':
            cur['nodes'] = int(f[1])
    return runs


def check(run_, ref=None):
    B = run_['B']; M = run_['max']; hist = run_['hist']
    out = dict(B=B, M3=M, M3_minus_B=M - B, counts={str(M - i): hist.get(M - i, 0) for i in range(3)})
    tops = []
    for r in run_['recs']:
        tot, typ, k0, l0, k1, l1, k2 = r
        if tot < M - 2:
            continue
        s = start_from_tuple(B, k0, l0, k1, l1)
        t3 = three(s)
        assert s % 2 == 1 and 0 < s < (1 << B), (B, r, s)
        assert t3 == (k0, l0, k1, l1, k2), (B, r, s, t3)
        assert sum(t3[0::2]) == tot
        tops.append((tot, s, t3))
    # every recorded start with tot >= M-2 is distinct and the per-level counts agree with the histogram
    for i in range(3):
        lev = [x for x in tops if x[0] == M - i]
        assert len(lev) == hist.get(M - i, 0), (B, M - i, len(lev), hist.get(M - i, 0))
        assert len(set(x[1] for x in lev)) == len(lev)
    out['argmax'] = sorted([[str(s), list(t3)] for (tot, s, t3) in tops if tot == M], key=lambda x: int(x[0]))
    out['level_m1'] = sorted([[str(s), list(t3)] for (tot, s, t3) in tops if tot == M - 1], key=lambda x: int(x[0]))
    out['level_m2'] = sorted([[str(s), list(t3)] for (tot, s, t3) in tops if tot == M - 2], key=lambda x: int(x[0]))
    out['hist_gt_B'] = {str(k): v for k, v in sorted(hist.items())}
    for key in ('prefixes', 'wall', 'user', 'maxrss', 'slow', 'nodes'):
        if key in run_:
            out[key] = run_[key]
    status = 'noref'
    if ref is not None and str(B) in ref:
        rr = ref[str(B)]
        rh = {int(a): b for a, b in rr['hist'].items()}
        ok = (M == rr['max'] and sorted(int(x[0]) for x in out['argmax']) == sorted(rr['argmax']) and rh == hist)
        status = 'REF-OK' if ok else 'REF-MISMATCH'
    out['status'] = status
    return out


if __name__ == '__main__':
    args = sys.argv[1:]
    jsonout = None
    if '--json' in args:
        i = args.index('--json'); jsonout = args[i + 1]; args = args[:i] + args[i + 2:]
    ref = json.load(open(REF))
    allout = []
    for fn in args:
        for r in parse(fn):
            o = check(r, ref)
            allout.append(o)
            am = ' '.join(f"{s}{tuple(t)}" for s, t in o['argmax'])
            print(f"B={o['B']} M3={o['M3']} (+{o['M3_minus_B']}) counts={o['counts']} {o['status']} argmax: {am}", flush=True)
    if jsonout:
        json.dump(allout, open(jsonout, 'w'), indent=1)
