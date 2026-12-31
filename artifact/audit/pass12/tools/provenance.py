"""Pass 12 provenance: compare RiseSource/*.lean (snapshot copy) with upstream git blobs
HEAD:Collatz/FourRise/<same path> of the read-only checkout (git show / ls-tree only)."""
import subprocess, os, re, sys, difflib, hashlib
U = '/Users/jtauber/Development/AI/duyvt-collatz'
REV = '759ef7f6bb00b148fe3ecd0167a692f87ec1eed7'
S = '/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass12/src/RiseSource'
OUT = '/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass12/audit/prov'
def git(*a):
    return subprocess.run(['git', '-C', U] + list(a), capture_output=True, check=True).stdout
head = git('rev-parse', 'HEAD').decode().strip()
print('HEAD', head, 'expected', REV, 'OK' if head == REV else 'MISMATCH')
tree = git('ls-tree', '-r', '--name-only', REV, 'Collatz/FourRise').decode().split('\n')
up = {p[len('Collatz/FourRise/'):] for p in tree if p.endswith('.lean')}
loc = set()
for dp, dn, fn in os.walk(S):
    for f in fn:
        if f.endswith('.lean'): loc.add(os.path.relpath(os.path.join(dp, f), S))
print('local files', len(loc), 'upstream FourRise .lean files', len(up), 'missing upstream:', sorted(loc - up))
res = {}
for p in sorted(loc):
    a = git('show', REV + ':Collatz/FourRise/' + p)
    w = open(os.path.join(U, 'Collatz/FourRise', p), 'rb').read()
    b = open(os.path.join(S, p), 'rb').read()
    wt = 'wt=blob' if w == a else 'wt=DIFFERS'
    if a == b: c = 'IDENTICAL'
    else:
        ar = re.sub(rb'(?m)^import Collatz\.FourRise\.', b'import RiseSource.', a)
        if ar == b: c = 'IMPORT_RENAME_ONLY'
        else:
            c = 'OTHER'
            d = difflib.unified_diff(ar.decode().splitlines(True), b.decode().splitlines(True),
                                     'upstream(import-renamed)/' + p, 'RiseSource/' + p, n=3)
            open(os.path.join(OUT, p.replace('/', '_') + '.diff'), 'w').writelines(d)
    res[p] = c
    print('%-45s %-20s %s up_sha=%s loc_sha=%s' % (p, c, wt, hashlib.sha256(a).hexdigest()[:16], hashlib.sha256(b).hexdigest()[:16]))
from collections import Counter
print('SUMMARY', dict(Counter(res.values())))
# upstream import closure of the three roots, within Collatz.FourRise
def imps(p):
    t = git('show', REV + ':Collatz/FourRise/' + p).decode()
    return re.findall(r'(?m)^\s*import\s+(\S+)', t)
vis = set(); ext = set()
def visit(m):
    if m in vis: return
    vis.add(m)
    for i in imps(m.replace('.', '/') + '.lean'):
        if i.startswith('Collatz.FourRise.'): visit(i[len('Collatz.FourRise.'):])
        else: ext.add(i)
for r in ['Cap125', 'Cap203', 'Size333.Complete']: visit(r)
cl = {m.replace('.', '/') + '.lean' for m in vis}
print('upstream closure size', len(cl), 'equals local set:', cl == loc, 'only-upstream:', sorted(cl - loc), 'only-local:', sorted(loc - cl))
print('upstream external imports of closure:', sorted(ext))
lic_up = git('show', REV + ':LICENSE'); lic_loc = open(S + '/LICENSE', 'rb').read()
print('LICENSE identical to upstream root LICENSE:', lic_up == lic_loc)
