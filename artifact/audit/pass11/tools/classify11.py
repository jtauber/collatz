"""Pass 11: classify every module in the closure of FurtherBounds+Five74(+LateBounds).
REUSE (olean copied byte-identically from pass10/build) iff
  * the pass-11 source (copy of snap94, sha in sha256_snap94.txt) is byte-identical to the
    source pass 10 compiled or reused (pass10/src), and
  * pass10/build holds an olean for it whose sha256 equals the end-of-pass-10 record
    (pass10/logs/sha256_all_oleans_final.txt), and pass 10 either built it with exit 0
    (pass10/logs/summary.tsv) or reused it (pass10/sha256_reused_oleans.txt), and
  * every local import is REUSE (closure condition, applied in topological order).
Everything else is REBUILD. Same toolchain (v4.38.0-rc2) in both passes."""
import os, hashlib, filecmp
A = '/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit'
P10 = A + '/pass10'; P11 = A + '/pass11'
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
olean10 = load(P10 + '/logs/sha256_all_oleans_final.txt', '.olean')
built10 = {}
for line in list(open(P10 + '/logs/summary.tsv'))[1:]:
    f = line.split('\t'); built10[f[0]] = f[1]
reused10 = set(load(P10 + '/sha256_reused_oleans.txt', '.olean'))
order = []; deps = {}
for line in open(P11 + '/logs/closure_all.txt'):
    p = line.split()
    if p[0] in ('EXTERNAL', 'COUNT'): continue
    order.append(p[0]); deps[p[0]] = [x for x in p[1][len('local:'):].split(',') if x]
status = {}
for m in order:
    f = m.replace('.', '/')
    why = []; ok = True
    src11 = P11 + '/src/' + f + '.lean'; src10 = P10 + '/src/' + f + '.lean'
    h11 = sha(src11)
    if h11 != s94.get(m): ok = False; why.append('pass11 src != snap94 record!')
    if not os.path.exists(src10): ok = False; why.append('not in pass10/src')
    else:
        same = filecmp.cmp(src11, src10, shallow=False)
        why.append('src==pass10/src' if same else 'src CHANGED vs pass10/src')
        ok = ok and same
        if built10.get(m) == '0': why.append('pass10-built rc=0')
        elif m in reused10: why.append('pass10-reused')
        else: ok = False; why.append('no pass10 olean record')
        ol = P10 + '/build/' + f + '.olean'
        if os.path.exists(ol) and olean10.get(m) == sha(ol): why.append('olean sha==pass10 final record')
        else: ok = False; why.append('olean missing or sha mismatch')
    bad = [d for d in deps[m] if status[d][0] != 'REUSE']
    if ok and bad: ok = False; why.append('dep rebuilt: ' + ','.join(bad[:4]))
    status[m] = ('REUSE' if ok else 'REBUILD', '; '.join(why))
for m in order: print(m, status[m][0], '|', status[m][1])
print('REUSE', ' '.join(m for m in order if status[m][0] == 'REUSE'))
print('REBUILD', ' '.join(m for m in order if status[m][0] == 'REBUILD'))
print('COUNTS reuse=%d rebuild=%d' % (sum(status[m][0] == 'REUSE' for m in order), sum(status[m][0] == 'REBUILD' for m in order)))
