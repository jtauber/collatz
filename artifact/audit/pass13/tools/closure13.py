import os, re, sys
src = sys.argv[1]
roots = sys.argv[2].split(',')
mods = {}
for dp, dn, fn in os.walk(src):
    for f in fn:
        if f.endswith('.lean'):
            p = os.path.relpath(os.path.join(dp, f), src)
            m = p[:-5].replace('/', '.')
            imps = []
            for line in open(os.path.join(dp, f)):
                mm = re.match(r'^\s*import\s+(.*)$', line)
                if mm:
                    imps += mm.group(1).split()
            mods[m] = imps
local = set(mods)
order = []; vis = set()
def visit(m):
    if m in vis: return
    vis.add(m)
    for i in mods[m]:
        if i in local: visit(i)
    order.append(m)
for r in roots: visit(r)
ext = sorted({i for m in order for i in mods[m] if i not in local})
for m in order:
    print(m, 'local:' + ','.join(i for i in mods[m] if i in local), 'external:' + ','.join(i for i in mods[m] if i not in local))
print('EXTERNAL', ' '.join(ext))
print('COUNT', len(order))
