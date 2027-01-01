"""Verify the frozen copies and the branch normalization used in §6.1."""
from hashlib import sha256
from pathlib import Path
import math
import re
from zipfile import ZipFile

here = Path(__file__).resolve().parent
old = here.parent/'visibility'
sent = here.parents[2]/'paper'/'submission'/'visibility'


def digest(b):
    return sha256(b).hexdigest()


def archive():
    with ZipFile(old/'visibility-review.zip') as z:
        manifest = z.read('visibility/SHA256SUMS')
        assert manifest == (old/'SHA256SUMS').read_bytes()
        rows = manifest.decode().splitlines()
        for row in rows:
            expected, path = row.split(maxsplit=1)
            assert digest(z.read('visibility/'+path)) == expected
        orig = z.read('visibility/manuscript.md').decode()
    before = (old/'manuscript.md').read_text()
    assert before == (sent/'manuscript.md').read_text()
    assert digest(before.encode()).startswith('82bfb731cfe8')
    assert len(orig.splitlines()) == len(before.splitlines())
    delta = [(a,b) for a,b in zip(orig.splitlines(),before.splitlines()) if a != b]
    assert len(delta) == 1 and all(x.startswith('[5] ') for x in delta[0])
    draft = (here/'manuscript.md').read_text()
    def displays(s):
        return re.findall(r'^\$\$\n.*?^\$\$',s,re.M|re.S)
    blocks = displays(draft)
    it = iter(blocks)
    assert all(x in it for x in displays(before))
    assert len(blocks) == len(displays(before))+4
    for start, stop in [('## 2.', '## 6.'), ('## 7.', '**Contributions.')]:
        section = before[before.index(start):before.index(stop)]
        assert section in draft
    print('Frozen archive',len(rows),'OK. Submitted v1 differs in [5] only.')
    print('Original displays',len(displays(before)), 'kept in order, 4 added.')
    print('Draft',digest(draft.encode()))


def branches():
    # For one residue at depth n the inverse image recurs with period
    # 2*3**(n-1). Sum the geometric tail of EACH letter separately for
    # the diagonal. Combining periodic copies before taking p powers is wrong.
    f = [1.]
    checks = 0
    for n in range(1, 7):
        q = 3**n
        period = 2*len(f)
        groups = [[] for _ in range(q)]
        for e in range(1,period+1):
            mul = pow(2,-e,q)
            for x,w in enumerate(f):
                groups[((3*x+1)*mul) % q].append(math.ldexp(3*w,-e))
        g = [math.fsum(row)/(1-2.**(-period)) for row in groups]
        assert abs(math.fsum(g)/q-1) < 1e-12
        for p in (1.75,1.99,2.,2.01,2.25):
            diag = [math.fsum(w**p for w in row)/(1-2.**(-period*p)) for row in groups]
            lam = 3**(p-1)/(2**p-1)
            old_moment = math.fsum(x**p for x in f)/len(f)
            assert abs(math.fsum(diag)/q-lam*old_moment) < 1e-12
            assert all(x**p+1e-13 >= b for x,b in zip(g,diag))
            checks += 1
        f = g
    print('Branch checks',checks,'at depths 1..6 on both sides of 2.')


if __name__ == '__main__':
    archive()
    branches()
