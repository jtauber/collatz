"""Assemble the 71-bit proof without Reach28, Reach38 or the large triple tables.

Run from anywhere with Python 3.9+. Sources go to a fresh subdirectory of
collaboration/.work-lean. No network, modifications to terras, or Lake required.
The default check uses an existing build of Cycles.Quads and its imports.
"""
from pathlib import Path
import argparse
import os
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
TERRAS = ROOT.parent / 'terras'


def before(s, marker):
    if s.count(marker) != 1:
        raise ValueError(f'expected one {marker!r}')
    return s.split(marker)[0]


def after(s, marker):
    before(s, marker)
    return s[s.index(marker):]


def local(name):
    return (ROOT / (name + '.lean')).read_text()


def adapter(through140=False, through141=False):
    # Claude's much smaller set of imports, with RunBridge imported from our
    # actual proof modules in place of the definitions copied for his audit.
    bridge = (ROOT / 'external433/CapCheck.lean').read_text()
    head = before(bridge, '/-! Run inside')
    proof = after(bridge, '/-! The bridge from')
    through140 = through140 or through141
    top = 'Bound140' if through140 else 'Bound139'
    result = f'import Combined\nimport {top}\n' + head + proof + """

namespace CapJoin
open Terras Cycles
theorem runs_ge_138 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 138 ≤ runs p x :=
  RunBridge.runs_ge_138_of_caps CapCheck.common hx hp hc hreach hnt

theorem runs_ge_139 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 139 ≤ runs p x :=
  RunBridge.runs_ge_139_of_caps CapCheck.common CapCheck.small hx hp hc hreach hnt

#check runs_ge_138
#check runs_ge_139
#print axioms runs_ge_138
#print axioms runs_ge_139
end CapJoin
"""
    if through140:
        extra = before(after(result, 'theorem runs_ge_139 '), '#check runs_ge_138')
        result = result.replace('end CapJoin', extra.replace('139','140') +
                                '#check runs_ge_140\n#print axioms runs_ge_140\nend CapJoin')
    if through141:
        extra = """
/-- The smaller five-run classification is an explicit hypothesis. -/
theorem runs_ge_141 (five : RunBridge.Five74)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x :=
  ShortFalls.runs_ge_141 CapCheck.common five hx hp hc hreach hnt

#check runs_ge_141
#print axioms runs_ge_141
end CapJoin"""
        result = 'import ShortFalls\n' + result.replace('end CapJoin', extra)
    return result


def sources(through140=False, through141=False):
    # Keep module names so kernel reductions and all proofs are unchanged.
    d = {name: local(name) for name in (
        'Charge Envelopes ExtraRows Tall Huge Budget Triples FullModulus '
        'TripleCheck TripleSound Grouped GroupSound PackedCheck PackedSound '
        'WindowCheck WindowBits WindowSound Triple77 EscapeCore EscapeCheck ProfileGap NextGap Fine Bound139'
    ).split()}
    a = after(local('Adaptive'), 'import Cycles.Quads')
    d['Adaptive'] = (before(a, 'private theorem r28_1 :') +
                     before(after(a, 'private theorem r38_1 :'), 'theorem runs_ge_64_at_38') +
                     'end Suffix\n')
    d['LongRows'] = before(local('LongRows'), 'theorem more28_1') + 'end Suffix\n'
    for i in range(23, 33):
        d[f'Row{i}'] = local(f'Row{i}')
    d['Rows32'] = (
        ''.join(f'import Row{i}\n' for i in range(23, 33)) +
        '\nnamespace Suffix\nset_option maxHeartbeats 15000000\nset_option maxRecDepth 10000\n' +
        before(after(local('Shared'), 'theorem sharedRows'), 'theorem runs_ge_74_at_38') +
        before(after(local('SinglePair'), 'theorem deepRows'), 'theorem one_shape_76') +
        'end Suffix\n' + after(local('Rows32'), 'namespace Suffix'))
    d['Tiered'] = ('import Envelopes\n' +
                   before(after(local('Tiered'), 'namespace Suffix'), '/-- A nontrivial cycle') +
                   'end Suffix\n').replace(' Real Finset TripleCheck',' Real Finset')
    d['LastGap'] = local('LastGap').replace('import No77','import Cycles.Quads')
    d['Tier77'] = 'import Budget\nimport Tiered\n' + local('Tier77')
    d['TripleMax'] = ('import TripleSound\nnamespace TripleCheck\nopen Cycles Terras\n' +
                      before(after(local('TripleMax'), 'def Upper'), 'def Exact') +
                      'end TripleCheck\n')
    d['WindowRoute'] = ('import WindowSound\nimport GroupSound\nnamespace WindowTriple\n' +
                        before(after(local('Window348'), 'theorem stitch'), 'theorem pair348') +
                        before(after(local('WindowRoute'), 'open Cycles Terras'), 'theorem tight131') +
                        'end WindowTriple\n')
    d['Escape'] = local('Escape').replace('import No77','import Envelopes')
    d['RunBridge'] = ('import Envelopes\nimport Triples\n' +
                      after(local('RunBridge'), 'import Mathlib.NumberTheory.Padics'))
    d['JointBounds'] = ('import RunBridge\nnamespace RunBridge\n' +
                        before(after(local('JointBounds'), 'def Common'), 'private theorem prefixes') +
                        'end RunBridge\n')
    a = local('Combined')
    a = (before(a, '  have w : Envelope') +
         '  have g := Escape.prepend77 hy hN hu e125\n'
         '  refine ⟨_,_,g,v,?_⟩\n  unfold Pass77\n  decide +kernel\n\n' +
         after(a, 'theorem runs_ge_138_of_caps'))
    d['Combined'] = (a.replace('∃ g v w,', '∃ g v,')
                     .replace(' ∧ Envelope y 81 w','')
                     .replace('Pass38 91 (fun j => 48+g (j-1)) w ∧ ', '')
                     .replace('⟨g,v,_,G,V,_,_,test⟩','⟨g,v,G,V,test⟩')
                     .replace('#print axioms runs_ge_92_of_caps\n','')
                     .replace('/-! The 77-bit start is shared. The 48-bit case adds just one\n'
                              'single run. Both results now depend on exactly the same 12 caps. -/',
                              '/-! The 71-bit proof using the twelve published cap statements. -/'))
    if through140 or through141:
        for name in ('Narrow32','Narrow33','Rows33','Bound140'):
            d[name] = local(name)
    if through141:
        for name in (
            'Witnesses Top2pCheck Top2pSound Top2pCap QuadRuns QuadRectCheck QuadRectSound CapBridge '
            'Quad77Part0 Quad77Part1 Quad77Part2 Quad77 ShortFallCheck ShortFall0 '
            'ShortFall1 ShortFall2 ShortFall3 ShortFalls'
        ).split():
            d[name] = local(name)
        # Supply the witness and tier_gap directly in the trimmed import graph.
        d['Top2pCap'] = d['Top2pCap'].replace('import RunBridge', 'import RunBridge\nimport Witnesses')
        d['HeightProfile'] = local('HeightProfile').replace('import FiveRoute', 'import Bound140\nimport Tiered')
    d['CapJoin'] = adapter(through140, through141)
    return d


def imports(s):
    return re.findall(r'^(?:public )?import ([\w.]+)', s, re.M)


def arrange(src, target):
    ordered = {}
    def visit(name):
        if name in ordered or name.split('.')[0] in ('Mathlib','Collatz','Init','Lean','Std'):
            return
        if name.startswith(('Cycles.Reach','Cycles.Sieve')):
            raise ValueError(name)
        text = src.get(name)
        if text is None:
            text = (TERRAS / (name.replace('.', '/') + '.lean')).read_text()
        for dep in imports(text):
            visit(dep)
        ordered[name] = text
    visit(target)
    return ordered


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--with-terras', action='store_true',
                        help='include the local dependency closure down to Mathlib')
    parser.add_argument('--emit-only', action='store_true')
    parser.add_argument('--through140', action='store_true',
                        help='also build the finer pair rows and the 140-run theorem')
    parser.add_argument('--through141', action='store_true',
                        help='include 140 and the 141 implication with Five74 explicit')
    parser.add_argument('--link', action='store_true', help='also import the actual external caps')
    parser.add_argument('--project', type=Path, default=TERRAS,
                        help='source of lean-toolchain and prebuilt Mathlib. For a different '
                             'project use --with-terras to rebuild all local dependencies')
    options = parser.parse_args()
    project = options.project.resolve()
    if project != TERRAS and not options.with_terras:
        parser.error('a different project requires --with-terras')
    src = sources(options.through140, options.through141)
    ordered = arrange(src, 'CapJoin')
    names = [name for name in ordered if name in src or options.with_terras]
    cache = ROOT / '.work-lean'
    cache.mkdir(exist_ok=True)
    if cache.is_symlink():
        raise ValueError(cache)
    out = Path(tempfile.mkdtemp(prefix='floor71-', dir=cache))
    print(out, flush=True)
    for name in names:
        path = out / (name.replace('.', '/') + '.lean')
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_text(ordered[name])
    if options.with_terras:
        for path in ('Musson/LICENSE','Musson/README.md'):
            shutil.copyfile(TERRAS / path, out / path)
        if (ROOT.parent / 'LICENSE').exists():
            shutil.copyfile(ROOT.parent / 'LICENSE', out / 'LICENSE')
    print(len(src), 'collaboration modules including the adapter,',
          len(ordered)-len(src), 'project dependencies, no reachability imports', flush=True)
    (out / 'modules.txt').write_text('\n'.join(names)+'\n')
    if options.emit_only:
        return
    version = (project / 'lean-toolchain').read_text().strip().replace('/', '--').replace(':','---')
    elan = Path(os.environ.get('ELAN_HOME',Path.home()/'.elan'))
    lean = os.environ.get('LEAN_BIN', str(elan / 'toolchains' / version / 'bin/lean'))
    paths = [out]
    if not options.with_terras:
        paths.append(TERRAS / '.lake/build/lib/lean')
    paths.extend(sorted((project / '.lake/packages').glob('*/.lake/build/lib/lean')))
    if options.link:
        paths.append(os.environ.get('COLLATZ_CAP_PATH', project / '.lake/build/lib/lean'))
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, paths)))
    for name in names:
        if name == 'CapJoin' and not options.link:
            break
        file = name.replace('.', '/')
        print('Checking', name, flush=True)
        subprocess.run([lean, '-j2', '-o', file+'.olean', file+'.lean'],
                       cwd=out, env=env, check=True)


if __name__ == '__main__':
    main()
