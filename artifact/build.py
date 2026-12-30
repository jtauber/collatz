#!/usr/bin/env python3
"""Rebuild the proofs behind artifact/Statements.lean and check what they prove.

Compiles every module of `collaboration/` that Statements.lean imports, directly or
indirectly, with Lean's own compiler (`lean -o`), in dependency order. It runs no Lake and
nothing outside this repository except Lean itself and the prebuilt `terras/` library (see
README.md). Then it elaborates Statements.lean and checks that each theorem depends only on
`propext`, `Classical.choice` and `Quot.sound`.

    python3 artifact/build.py --dry-run          # list the modules and the expected cost
    python3 artifact/build.py                    # build and check (resumes if interrupted)
    python3 artifact/build.py --manifest         # write MANIFEST.sha256 for the sources used
    python3 artifact/build.py --check-manifest   # compare the sources with MANIFEST.sha256

Standard library only. Tested on macOS; on Linux it reads /proc/meminfo and GNU time.
"""
import argparse
import hashlib
import os
import platform
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
COLLAB = REPO / 'collaboration'
TERRAS = REPO / 'terras'
STATEMENTS = HERE / 'Statements.lean'
COSTS = HERE / 'costs.tsv'
MANIFEST = HERE / 'MANIFEST.sha256'
STANDARD = {'propext', 'Classical.choice', 'Quot.sound'}

# Modules that need more than Lean's default limits. LEAN_NAT_MAX_SIZE only raises the size
# at which the kernel refuses to build a numeral; it does not change what the kernel accepts.
ENV = {'Pair36': {'LEAN_NAT_MAX_SIZE': '2147483647'}}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def imports(path):
    found = []
    for line in path.read_text().splitlines():
        m = re.match(r'\s*import\s+(.*)$', line)
        if m:
            found += m.group(1).split()
    return found


def modules_in(root):
    """Module name -> source file, for every .lean file under root (hidden folders skipped)."""
    mods = {}
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if not d.startswith('.')]
        for f in fn:
            if f.endswith('.lean'):
                p = Path(dp) / f
                mods[str(p.relative_to(root))[:-5].replace(os.sep, '.')] = p
    return mods


def closure(roots, mods):
    """Dependency-ordered local modules reachable from roots, and the external imports."""
    order, seen, ext = [], set(), set()

    def visit(m):
        if m in seen:
            return
        seen.add(m)
        for i in imports(mods[m]):
            if i in mods:
                visit(i)
            else:
                ext.add(i)
        order.append(m)

    for r in roots:
        if r in mods:
            visit(r)
        else:
            ext.add(r)
    return order, sorted(ext)


def lean_binary():
    if os.environ.get('LEAN_BIN'):
        return Path(os.environ['LEAN_BIN'])
    name = (TERRAS / 'lean-toolchain').read_text().strip()
    name = name.replace('/', '--').replace(':', '---')
    home = Path(os.environ.get('ELAN_HOME', Path.home() / '.elan'))
    return home / 'toolchains' / name / 'bin' / 'lean'


def library_path(build):
    paths = [build, TERRAS / '.lake/build/lib/lean']
    pk = TERRAS / '.lake/packages'
    if pk.is_dir():
        paths += sorted(p / '.lake/build/lib/lean' for p in pk.iterdir()
                        if (p / '.lake/build/lib/lean').is_dir())
    return paths


def lean_libdir(lean):
    """Lean's own library (Init, Lean, Std). Lean finds it without LEAN_PATH, but the
    check for missing imports has to look there too."""
    out = subprocess.run([str(lean), '--print-libdir'], capture_output=True, text=True, check=True)
    return Path(out.stdout.strip())


def find_olean(module, paths):
    rel = module.replace('.', '/') + '.olean'
    return next((p / rel for p in paths if (p / rel).is_file()), None)


def memory_gb():
    if platform.system() == 'Darwin':
        return int(subprocess.run(['sysctl', '-n', 'hw.memsize'], capture_output=True,
                                  text=True).stdout) / 2**30
    for line in open('/proc/meminfo'):
        if line.startswith('MemTotal:'):
            return int(line.split()[1]) / 2**20
    return 16.0


def load_costs():
    """Module -> (user seconds, peak GB) measured in earlier builds."""
    costs = {}
    if COSTS.exists():
        for line in COSTS.read_text().splitlines()[1:]:
            m, user, peak, wall, *_ = line.split('\t')
            # Some early builds logged wall time only; use it as a stand-in for user time.
            costs[m] = (float(user or wall or 0), float(peak or 0))
    return costs


def timed(cmd):
    return (['/usr/bin/time', '-l'] if platform.system() == 'Darwin'
            else ['/usr/bin/time', '-v']) + cmd


def parse_time(err):
    def grab(pat, scale=1.0):
        m = re.findall(pat, err)
        return float(m[-1]) * scale if m else 0.0
    if platform.system() == 'Darwin':
        return (grab(r'([\d.]+) real'), grab(r'([\d.]+) user'),
                grab(r'(\d+)\s+maximum resident set size', 1 / 2**30))
    wall = re.findall(r'Elapsed \(wall clock\) time.*: ([\d:.]+)', err)
    secs = 0.0
    if wall:
        for part in wall[-1].split(':'):
            secs = secs * 60 + float(part)
    return (secs, grab(r'User time \(seconds\): ([\d.]+)'),
            grab(r'Maximum resident set size \(kbytes\): (\d+)', 1 / 2**20))


def stamp_of(m, mods, deps, stamps):
    h = hashlib.sha256(sha(mods[m]).encode())
    for d in deps[m]:
        h.update(stamps[d].encode())
    return h.hexdigest()


def build(args):
    lean = lean_binary()
    if not lean.is_file():
        sys.exit(f'Lean not found at {lean}. Install elan and the toolchain in '
                 'terras/lean-toolchain, or set LEAN_BIN.')
    build_dir = Path(args.build_dir).resolve()
    logs = build_dir / 'logs'
    mods = modules_in(COLLAB)
    order, ext = closure(imports(STATEMENTS), mods)
    paths = library_path(build_dir)
    missing = [e for e in ext if not find_olean(e, paths[1:] + [lean_libdir(lean)])]
    if missing:
        sys.exit('Build these first (see README.md, step 2):\n  cd terras && lake build ' +
                 ' '.join(missing))
    deps = {m: [i for i in imports(mods[m]) if i in mods] for m in order}
    costs = load_costs()
    budget = args.mem_gb or 0.8 * memory_gb()

    def est(m):
        return 1.15 * costs.get(m, (0, args.default_gb))[1] or args.default_gb

    known = [m for m in order if m in costs]
    print(f'{len(order)} modules from collaboration/, {len(ext)} external imports')
    print(f'recorded cost of {len(known)} of them: {sum(costs[m][0] for m in known)/3600:.1f} '
          f'CPU hours, peak {max((costs[m][1] for m in known), default=0):.0f} GB; '
          f'memory budget {budget:.0f} GB')
    big = [m for m in order if est(m) > budget]
    if big:
        print('Warning: these may need more memory than the budget and will run alone: ' +
              ', '.join(big))
    if args.dry_run:
        for m in order:
            u, g = costs.get(m, (None, None))
            print(f'  {m:28} ' + (f'{u:8.0f} s {g:6.1f} GB' if u is not None else '      (no record)'))
        return 0

    logs.mkdir(parents=True, exist_ok=True)
    stamps, done = {}, set()
    for m in order:  # resume: a module is current if its stamp matches source and dependencies
        st = build_dir / (m.replace('.', '/') + '.stamp')
        stamps[m] = stamp_of(m, mods, deps, stamps)
        if (st.exists() and st.read_text() == stamps[m]
                and (build_dir / (m.replace('.', '/') + '.olean')).exists()):
            done.add(m)
    todo = [m for m in order if m not in done]
    print(f'{len(done)} current from an earlier run, {len(todo)} to compile')
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, paths)))
    summary = logs / 'summary.tsv'
    if not summary.exists():
        summary.write_text('module\texit\treal_s\tuser_s\tpeak_gb\tstart\tend\n')
    running, failed = {}, set()
    t0 = time.time()
    while True:
        for m in list(running):
            pr, start, out, errf = running[m]
            if pr.poll() is None:
                continue
            out.close()
            errf.close()
            err = (logs / f'{m}.err').read_text(errors='replace')
            real, user, peak = parse_time(err)
            text = (logs / f'{m}.out').read_text(errors='replace')
            bad = pr.returncode != 0 or ': error' in text
            with summary.open('a') as f:
                f.write(f'{m}\t{pr.returncode}\t{real:.1f}\t{user:.1f}\t{peak:.2f}\t{start}\t'
                        f'{time.strftime("%H:%M:%S")}\n')
            del running[m]
            if bad:
                failed.add(m)
                print(f'FAIL {m} (exit {pr.returncode}); see {logs / (m + ".out")}', flush=True)
            else:
                (build_dir / (m.replace('.', '/') + '.stamp')).write_text(stamps[m])
                done.add(m)
                print(f'ok   {m}  {user:.0f} s user, {peak:.1f} GB  [{len(done)}/{len(order)}]',
                      flush=True)
        if failed and not running:
            break
        ready = [m for m in todo if m not in done and m not in running
                 and all(d in done for d in deps[m])]
        if not ready and not running:
            break
        if not failed:
            for m in ready:
                if len(running) >= args.jobs:
                    break
                load = sum(est(r) for r in running)
                if running and (load + est(m) > budget or est(m) > budget):
                    continue
                f = m.replace('.', '/')
                (build_dir / f).parent.mkdir(parents=True, exist_ok=True)
                cmd = timed([str(lean), f'--root={COLLAB}', '-j', str(args.lean_threads),
                             '-o', str(build_dir / f'{f}.olean'),
                             '-i', str(build_dir / f'{f}.ilean'), str(COLLAB / f'{f}.lean')])
                out = (logs / f'{m}.out').open('w')
                errf = (logs / f'{m}.err').open('w')
                pr = subprocess.Popen(cmd, stdout=out, stderr=errf,
                                      env=dict(env, **ENV.get(m, {})), cwd=COLLAB)
                running[m] = (pr, time.strftime('%H:%M:%S'), out, errf)
        time.sleep(1)
    if failed or len(done) < len(order):
        print(f'Stopped: {len(failed)} failed, {len(order) - len(done)} not built.')
        return 1
    print(f'All {len(order)} modules compiled in {(time.time() - t0)/3600:.2f} h of wall time.')
    return check_statements(lean, env, logs)


def check_statements(lean, env, logs):
    r = subprocess.run([str(lean), str(STATEMENTS)], capture_output=True, text=True, env=env,
                       cwd=COLLAB)
    out = r.stdout + r.stderr
    (logs / 'Statements.out').write_text(out)
    print(out)
    names = re.findall(r'^#print axioms (\S+)', STATEMENTS.read_text(), re.M)
    ok = r.returncode == 0 and ': error' not in out
    for n in names:
        m = re.search(r"'" + re.escape(n) + r"' depends on axioms: \[([^\]]*)\]", out)
        used = {a.strip() for a in m.group(1).split(',')} if m else None
        if used is None or not used <= STANDARD:
            ok = False
            print(f'NOT OK: {n} uses {used}')
    print('RESULT: ' + ('every theorem is proved, with only the standard axioms' if ok
                        else 'check FAILED'))
    return 0 if ok else 1


def source_files():
    """Every source file the statements depend on in this repository."""
    mods = modules_in(COLLAB)
    order, ext = closure(imports(STATEMENTS), mods)
    tmods = modules_in(TERRAS)
    torder, _ = closure([e for e in ext if e in tmods], tmods)
    files = [STATEMENTS] + [mods[m] for m in order] + [tmods[m] for m in torder]
    files += [TERRAS / n for n in ('lean-toolchain', 'lakefile.toml', 'lake-manifest.json')]
    return files


def manifest(check):
    lines = sorted(f'{sha(p)}  {p.relative_to(REPO)}' for p in source_files())
    if not check:
        MANIFEST.write_text('\n'.join(lines) + '\n')
        print(f'wrote {MANIFEST.relative_to(REPO)} ({len(lines)} files)')
        return 0
    want = set(MANIFEST.read_text().splitlines())
    have = set(lines)
    for line in sorted(want - have):
        print('changed or missing:', line.split('  ', 1)[1])
    for line in sorted(have - want):
        print('not in manifest:   ', line.split('  ', 1)[1])
    print('manifest matches' if want == have else 'manifest DIFFERS')
    return 0 if want == have else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--build-dir', default=str(HERE / '.build'))
    ap.add_argument('--jobs', type=int, default=4, help='modules compiled at once (default 4)')
    ap.add_argument('--lean-threads', type=int, default=1, help='threads per module (default 1, as the recorded costs were measured)')
    ap.add_argument('--mem-gb', type=float, default=0,
                    help='memory budget in GB (default: 80%% of physical memory)')
    ap.add_argument('--default-gb', type=float, default=8,
                    help='memory assumed for a module with no recorded cost (default 8)')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--manifest', action='store_true')
    ap.add_argument('--check-manifest', action='store_true')
    a = ap.parse_args()
    if a.manifest or a.check_manifest:
        return manifest(a.check_manifest)
    return build(a)


if __name__ == '__main__':
    sys.exit(main())
