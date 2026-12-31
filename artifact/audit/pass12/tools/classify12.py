"""Pass 12: classify every module of the DirectBounds closure (492 modules).
REUSE (olean+ilean copied byte-identically from pass11/build) iff
  * the pass-12 source (copy of snap96, verified against sha256_snap96.txt) is byte-identical
    to pass11/src/<M>.lean, and that pass-11 source still matches pass 11's snap94 record, and
  * pass 11 either reused it (pass11/sha256_reused_oleans.txt; current pass11/build olean sha
    must equal that record) or compiled it with exit 0 (last pass11/logs/summary.tsv row), and
  * every local import is REUSE (closure condition, applied in topological order).
Everything else is REBUILD. Same toolchain (v4.38.0-rc2) in both passes.
Must be run only after pass 11's build11.py has exited.
With --copy: copy REUSE oleans/ileans to pass12/build and write pass12/sha256_reused_oleans.txt."""
import os, sys, hashlib, filecmp, shutil
A = '/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit'
P11 = A + '/pass11'; P12 = A + '/pass12'
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()
def load(fn, ext):
    d = {}
    for line in open(fn):
        h, f = line.split()
        f = f[2:] if f.startswith('./') else f
        d[f[:-len(ext)].replace('/', '.')] = h
    return d
s94 = load(P11 + '/sha256_snap94.txt', '.lean')
reused11 = load(P11 + '/sha256_reused_oleans.txt', '.olean')
built11 = {}
for line in list(open(P11 + '/logs/summary.tsv'))[1:]:
    f = line.split('\t'); built11[f[0]] = f[1]
order = []; deps = {}
for line in open(P12 + '/logs/closure_all.txt'):
    p = line.split()
    if p[0] in ('EXTERNAL', 'COUNT'): continue
    order.append(p[0]); deps[p[0]] = [x for x in p[1][len('local:'):].split(',') if x]
status = {}; oleansha = {}
for m in order:
    f = m.replace('.', '/')
    why = []; ok = True
    s12 = P12 + '/src/' + f + '.lean'; s11 = P11 + '/src/' + f + '.lean'
    if not os.path.exists(s11):
        ok = False; why.append('new (not in pass11/src)')
    else:
        same = filecmp.cmp(s12, s11, shallow=False)
        why.append('src==pass11/src' if same else 'src CHANGED vs pass11/src')
        ok = ok and same
        if sha(s11) != s94.get(m): ok = False; why.append('pass11 src != snap94 record!')
        ol = P11 + '/build/' + f + '.olean'
        h = sha(ol) if os.path.exists(ol) else None
        if m in reused11:
            if h == reused11[m]: why.append('pass11-reused, olean sha==pass11 record')
            else: ok = False; why.append('pass11-reused but olean sha MISMATCH/missing')
        elif built11.get(m) == '0':
            why.append('pass11-built rc=0')
            if h is None: ok = False; why.append('olean missing')
        else:
            ok = False; why.append('no pass11 olean (rc=%s)' % built11.get(m))
        if not os.path.exists(P11 + '/build/' + f + '.ilean'): why.append('(no ilean)')
        oleansha[m] = h
    bad = [d for d in deps[m] if status[d][0] != 'REUSE']
    if ok and bad: ok = False; why.append('dep rebuilt: ' + ','.join(bad[:4]))
    status[m] = ('REUSE' if ok else 'REBUILD', '; '.join(why))
for m in order: print(m, status[m][0], '|', status[m][1])
print('REUSE', ' '.join(m for m in order if status[m][0] == 'REUSE'))
print('REBUILD', ' '.join(m for m in order if status[m][0] == 'REBUILD'))
print('COUNTS reuse=%d rebuild=%d' % (sum(status[m][0] == 'REUSE' for m in order), sum(status[m][0] == 'REBUILD' for m in order)))
if '--copy' in sys.argv:
    out = open(P12 + '/sha256_reused_oleans.txt', 'w')
    for m in order:
        if status[m][0] != 'REUSE': continue
        f = m.replace('.', '/')
        os.makedirs(os.path.dirname(P12 + '/build/' + f + '.olean') or P12 + '/build', exist_ok=True)
        for ext in ('.olean', '.ilean'):
            src = P11 + '/build/' + f + ext
            if os.path.exists(src): shutil.copyfile(src, P12 + '/build/' + f + ext)
        h = sha(P12 + '/build/' + f + '.olean')
        assert h == oleansha[m], m
        out.write('%s  ./%s.olean\n' % (h, f))
    out.close()
    print('copied', sum(status[m][0] == 'REUSE' for m in order), 'oleans; sha256 in pass12/sha256_reused_oleans.txt')
