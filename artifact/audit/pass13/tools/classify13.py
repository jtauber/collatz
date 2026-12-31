"""Pass 13: classify every module of the FullBounds closure (1,073 modules).
REUSE (olean+ilean copied byte-identically from pass12/build) iff
  * P/snap/<M>.lean is byte-identical to pass12/src/<M>.lean, and
  * sha256(pass12/build/<M>.olean) equals the entry for <M> in pass12/logs/sha256_all_oleans_final.txt
    (pass 12's final record), and that record agrees with pass12/sha256_reused_oleans.txt or
    pass12/sha256_built_oleans.txt, and if built, pass12 summary.tsv has exit 0 / 0 warnings / 0 errors,
  * every local import is REUSE (applied in topological order).
Everything else is REBUILD. Same toolchain (v4.38.0-rc2) in both passes.
With --copy: copy REUSE oleans/ileans to pass13/build and write pass13/sha256_reused_oleans.txt."""
import os, sys, hashlib, filecmp, shutil
A = '/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit'
P12 = A + '/pass12'; P = A + '/pass13'
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()
def load(fn):
    d = {}
    for line in open(fn):
        h, f = line.split()
        f = f[2:] if f.startswith('./') else f
        d[f[:-len('.olean')].replace('/', '.')] = h
    return d
final = load(P12 + '/logs/sha256_all_oleans_final.txt')
reused12 = load(P12 + '/sha256_reused_oleans.txt')
built12 = load(P12 + '/sha256_built_oleans.txt')
summ = {}
for line in list(open(P12 + '/logs/summary.tsv'))[1:]:
    f = line.rstrip('\n').split('\t'); summ[f[0]] = (f[1], f[7], f[8])
assert not (set(reused12) & set(built12))
assert set(final) == set(reused12) | set(built12), 'final record != reused+built'
order = []; deps = {}
for line in open(P + '/logs/closure_all.txt'):
    p = line.split()
    if p[0] in ('EXTERNAL', 'COUNT'): continue
    order.append(p[0]); deps[p[0]] = [x for x in p[1][len('local:'):].split(',') if x]
assert len(order) == 1073
status = {}; oleansha = {}
for m in order:
    f = m.replace('.', '/')
    why = []; ok = True
    s13 = P + '/snap/' + f + '.lean'; s12 = P12 + '/src/' + f + '.lean'
    if not os.path.exists(s12):
        ok = False; why.append('new (not in pass12/src)')
    else:
        same = filecmp.cmp(s13, s12, shallow=False)
        why.append('src==pass12/src' if same else 'src CHANGED vs pass12/src'); ok = ok and same
        ol = P12 + '/build/' + f + '.olean'
        h = sha(ol) if os.path.exists(ol) else None
        oleansha[m] = h
        if m not in final: ok = False; why.append('not in pass12 final record')
        elif h != final[m]: ok = False; why.append('olean sha != pass12 final record')
        else: why.append('olean sha==pass12 final record')
        if m in reused12:
            why.append('pass12-reused' + ('' if reused12[m] == final.get(m) else ' (reused-record MISMATCH)'))
            ok = ok and reused12[m] == final.get(m)
        elif m in built12:
            rc = summ.get(m)
            why.append('pass12-built %s' % (rc,))
            ok = ok and built12[m] == final.get(m) and rc == ('0', '0', '0')
        else:
            ok = False; why.append('neither reused nor built in pass12')
        if not os.path.exists(P12 + '/build/' + f + '.ilean'): why.append('(no ilean)')
    bad = [d for d in deps[m] if status[d][0] != 'REUSE']
    if ok and bad: ok = False; why.append('dep rebuilt: ' + ','.join(bad[:4]))
    status[m] = ('REUSE' if ok else 'REBUILD', '; '.join(why))
for m in order: print(m, status[m][0], '|', status[m][1])
print('COUNTS reuse=%d rebuild=%d' % (sum(status[m][0] == 'REUSE' for m in order), sum(status[m][0] == 'REBUILD' for m in order)))
if '--copy' in sys.argv:
    out = open(P + '/sha256_reused_oleans.txt', 'w')
    for m in order:
        if status[m][0] != 'REUSE': continue
        f = m.replace('.', '/')
        os.makedirs(os.path.dirname(P + '/build/' + f + '.olean') or P + '/build', exist_ok=True)
        for ext in ('.olean', '.ilean'):
            src = P12 + '/build/' + f + ext
            if os.path.exists(src): shutil.copyfile(src, P + '/build/' + f + ext)
        h = sha(P + '/build/' + f + '.olean')
        assert h == oleansha[m] == final[m], m
        out.write('%s  ./%s.olean\n' % (h, f))
    out.close()
    print('copied', sum(status[m][0] == 'REUSE' for m in order), 'oleans; sha256 in pass13/sha256_reused_oleans.txt')
