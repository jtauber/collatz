"""Pass 13 provenance: compare the 578 RiseSource/*.lean of P/snap with upstream git blobs
759ef7f:Collatz/FourRise/<same path> (read-only git show / ls-tree). Classify IDENTICAL /
IMPORT_RENAME_ONLY / OTHER; write diffs of OTHER; compute upstream closure of the 5 roots."""
import subprocess, os, re, difflib, hashlib
from collections import Counter
U = '/Users/jtauber/Development/AI/duyvt-collatz'
REV = '759ef7f6bb00b148fe3ecd0167a692f87ec1eed7'
P = '/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass13'
S = P + '/snap/RiseSource'
OUT = P + '/audit/prov'
def git(*a): return subprocess.run(['git', '-C', U] + list(a), capture_output=True, check=True).stdout
print('HEAD', git('rev-parse', 'HEAD').decode().strip())
tree = git('ls-tree', '-r', '--name-only', REV, 'Collatz/FourRise').decode().split('\n')
up = {p[len('Collatz/FourRise/'):] for p in tree if p.endswith('.lean')}
loc = set()
for dp, dn, fn in os.walk(S):
    for f in fn:
        if f.endswith('.lean'): loc.add(os.path.relpath(os.path.join(dp, f), S))
print('local', len(loc), 'upstream', len(up), 'local-not-upstream:', sorted(loc - up))
res = {}
for p in sorted(loc):
    a = git('show', REV + ':Collatz/FourRise/' + p); b = open(os.path.join(S, p), 'rb').read()
    if a == b: c = 'IDENTICAL'
    else:
        ar = re.sub(rb'(?m)^import Collatz\.FourRise\.', b'import RiseSource.', a)
        if ar == b: c = 'IMPORT_RENAME_ONLY'
        else:
            c = 'OTHER'
            d = difflib.unified_diff(ar.decode().splitlines(True), b.decode().splitlines(True),
                                     'upstream-renamed/' + p, 'snap/RiseSource/' + p, n=4)
            open(os.path.join(OUT, p.replace('/', '_') + '.diff'), 'w').writelines(d)
    res[p] = c
    print('%-50s %s' % (p, c))
print('SUMMARY', dict(Counter(res.values())))
def imps(p): return re.findall(r'(?m)^\s*import\s+(\S+)', git('show', REV + ':Collatz/FourRise/' + p).decode())
vis = set(); ext = set()
def visit(m):
    if m in vis: return
    vis.add(m)
    for i in imps(m.replace('.', '/') + '.lean'):
        if i.startswith('Collatz.FourRise.'): visit(i[len('Collatz.FourRise.'):])
        else: ext.add(i)
for r in ['Cap125', 'Cap203', 'Size333.Complete', 'Size532.Complete', 'Size852.Complete']: visit(r)
cl = {m.replace('.', '/') + '.lean' for m in vis}
print('upstream closure of 5 roots:', len(cl), 'only-upstream:', sorted(cl - loc), 'only-local:', sorted(loc - cl))
print('upstream external imports:', sorted(ext))
lic = git('show', REV + ':LICENSE')
print('LICENSE identical:', lic == open(S + '/LICENSE', 'rb').read())
# list local imports that are not RiseSource.* in local files
for p in sorted(loc):
    for i in re.findall(r'(?m)^\s*import\s+(\S+)', open(os.path.join(S, p)).read()):
        if not i.startswith('RiseSource.'): print('local non-RiseSource import', p, i)
