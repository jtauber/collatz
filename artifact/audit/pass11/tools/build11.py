"""Pass 11 build scheduler (pass-10 build10.py adapted):
lean -o per module, no Lake, at most MAXP (<=4) processes under nice 10, dependency-ordered,
memory-guarded. Only the REBUILD modules of logs/classify.txt are compiled; the REUSE oleans
were copied byte-identically from pass10/build beforehand (sha256_reused_oleans.txt).
Special cases:
  * Pair36: env LEAN_NAT_MAX_SIZE=2147483647, -j1, and it runs alone or beside light jobs only
    (no other heavy module may run while it runs, and it waits for heavy ones to finish).
  * every other module: LEAN_NAT_MAX_SIZE removed from the environment (default limit).
  * heavy = Pair35A, Pair35B, Pair36, Five74.S00..S20 : -j1; light modules -j2.
Phase order: ScalePair -> Pair36 (+ light chain) -> Pair35A/B + shards -> assemblies."""
import os, sys, time, subprocess, re
A = '/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit'
P = A + '/pass11'
TERRAS = '/Users/jtauber/Development/AI/collatz/terras'
MAXP = int(os.environ.get('MAXP', '4'))
LEAN = os.path.expanduser('~/.elan/toolchains/leanprover--lean4---v4.38.0-rc2/bin/lean')
LP = [P + '/build', TERRAS + '/.lake/build/lib/lean']
pk = TERRAS + '/.lake/packages'
for d in sorted(os.listdir(pk)):
    p = os.path.join(pk, d, '.lake/build/lib/lean')
    if os.path.isdir(p): LP.append(p)
BASE = dict(os.environ, LEAN_PATH=':'.join(LP))
BASE.pop('LEAN_NAT_MAX_SIZE', None)
BIGNAT = dict(BASE, LEAN_NAT_MAX_SIZE='2147483647')
def env_for(m): return BIGNAT if m == 'Pair36' else BASE
def log(s):
    print('[%s] %s' % (time.strftime('%H:%M:%S'), s), flush=True)
deps = {}; order = []
for line in open(P + '/logs/closure_all.txt'):
    p = line.split()
    if p[0] in ('EXTERNAL', 'COUNT'): continue
    order.append(p[0]); deps[p[0]] = [x for x in p[1][6:].split(',') if x]
cls = {}
for line in open(P + '/logs/classify.txt'):
    p = line.split()
    if len(p) > 2 and p[1] in ('REUSE', 'REBUILD') and p[2] == '|': cls[p[0]] = p[1]
done = {m for m in order if cls[m] == 'REUSE'}
todo = [m for m in order if cls[m] == 'REBUILD']
if len(sys.argv) > 1: todo = [m for m in todo if m in set(sys.argv[1].split(','))]
def heavy(m): return m in ('Pair35A', 'Pair35B', 'Pair36') or m.startswith('Five74.S')
def jobs(m): return 1 if heavy(m) else 2
def est(m):  # GB, rough peak RSS guess (overridable via logs/EST: "prefix GB" lines)
    try:
        for line in open(P + '/logs/EST'):
            k, v = line.split()
            if m.startswith(k): return float(v)
    except FileNotFoundError: pass
    if m == 'Pair36': return 32
    if m in ('Pair35A', 'Pair35B'): return 16
    if m.startswith('Five74.S'): return 14
    if m in ('FiveTileSound', 'FiveTileCheck'): return 10
    return 6
def prio(m):
    if m == 'ScalePair': return 0
    if m == 'Pair36': return 1
    if not heavy(m): return 2
    if m in ('Pair35A', 'Pair35B'): return 3
    return 4
def avail_gb():
    out = subprocess.run(['vm_stat'], capture_output=True, text=True).stdout
    v = {}
    for line in out.splitlines():
        mm = re.match(r'(Pages [a-z ]+|"?[A-Za-z ]+"?):\s+(\d+)\.', line)
        if mm: v[mm.group(1).strip('"')] = int(mm.group(2))
    pages = v.get('Pages free', 0) + v.get('Pages inactive', 0) + v.get('Pages speculative', 0) + v.get('Pages purgeable', 0)
    return pages * 16384 / 2**30
def rss_gb(pid):
    out = subprocess.run(['ps', '-Ao', 'pid,ppid,rss'], capture_output=True, text=True).stdout
    tot = 0
    for line in out.splitlines()[1:]:
        a = line.split()
        if int(a[1]) == pid: tot += int(a[2])
    return tot / 2**20
SUM = P + '/logs/summary.tsv'
if not os.path.exists(SUM):
    open(SUM, 'w').write('module\texit\treal_s\tuser_s\tsys_s\tmaxrss_bytes\tpeak_footprint_bytes\twarnings\terrors\tjobs\tstart\tend\tnatmax\n')
for line in list(open(SUM))[1:]:
    p = line.split('\t')
    if p[1] == '0' and p[0] in todo:
        done.add(p[0]); log('already built %s' % p[0])
running = {}; failed = set(); blocked = set()
def launch(m):
    f = m.replace('.', '/')
    os.makedirs(os.path.dirname(P + '/build/' + f + '.olean'), exist_ok=True)
    out = open(P + '/logs/' + m + '.out', 'w'); err = open(P + '/logs/' + m + '.err', 'w')
    cmd = ['nice', '-n', '10', '/usr/bin/time', '-l', LEAN, '--root=' + P + '/src', '-j', str(jobs(m)),
           '-o', P + '/build/' + f + '.olean', '-i', P + '/build/' + f + '.ilean', P + '/src/' + f + '.lean']
    e = env_for(m)
    pr = subprocess.Popen(cmd, stdout=out, stderr=err, env=e, cwd=P)
    running[m] = (pr, time.strftime('%H:%M:%S'), out, err)
    log('compiling %s pid=%d (j%d, est %.0fGB, avail %.1fGB, LEAN_NAT_MAX_SIZE=%s)' % (
        m, pr.pid, jobs(m), est(m), avail_gb(), e.get('LEAN_NAT_MAX_SIZE', 'unset')))
def finish(m, rc):
    pr, start, out, err = running.pop(m); out.close(); err.close()
    end = time.strftime('%H:%M:%S')
    e = open(P + '/logs/' + m + '.err').read(); o = open(P + '/logs/' + m + '.out').read()
    def grab(pat):
        mm = re.findall(pat, e); return mm[-1] if mm else ''
    real = grab(r'([\d.]+) real'); user = grab(r'([\d.]+) user'); sys_ = grab(r'([\d.]+) sys')
    rss = grab(r'(\d+)\s+maximum resident set size'); foot = grab(r'(\d+)\s+peak memory footprint')
    warn = len(re.findall(r': warning', o)); errs = len(re.findall(r': error', o))
    nm = env_for(m).get('LEAN_NAT_MAX_SIZE', 'unset')
    open(SUM, 'a').write('\t'.join(map(str, [m, rc, real, user, sys_, rss, foot, warn, errs, jobs(m), start, end, nm])) + '\n')
    log('%s exit=%d real=%ss user=%ss maxrss=%.1fGB warnings=%d errors=%d' % (m, rc, real, user, int(rss or 0) / 2**30, warn, errs))
    if rc == 0: done.add(m)
    else: failed.add(m)
log('LEAN_PATH=' + BASE['LEAN_PATH'])
log(subprocess.run([LEAN, '--version'], capture_output=True, text=True).stdout.strip())
log('todo %d modules; done(reused) %d' % (len(todo), len(done)))
while True:
    for m in list(running):
        rc = running[m][0].poll()
        if rc is not None: finish(m, rc)
    pending = [m for m in todo if m not in done and m not in running and m not in failed and m not in blocked]
    for m in pending:
        if any(d in failed or d in blocked for d in deps[m]):
            blocked.add(m); log('BLOCKED %s (dependency failed)' % m)
    pending = [m for m in pending if m not in blocked]
    if not pending and not running: break
    ready = sorted([m for m in pending if all(d in done for d in deps[m])], key=lambda m: (prio(m), order.index(m)))
    # Pair36 rule: while Pair36 runs or is still to come, other heavy modules wait.
    p36_open = 'Pair36' in todo and 'Pair36' not in done and 'Pair36' not in failed
    if p36_open:
        ready = [m for m in ready if not heavy(m) or m == 'Pair36']
    if 'Pair36' in ready and any(heavy(r) for r in running):
        ready.remove('Pair36')
    try: maxp = int(open(P + '/logs/MAXP').read().strip())
    except Exception: maxp = MAXP
    maxp = min(maxp, 4)
    while ready and len(running) < maxp:
        m = ready[0]
        growth = sum(max(0.0, est(r) - rss_gb(running[r][0].pid)) for r in running)
        av = avail_gb() - growth
        if running and av < est(m) + 10:
            break
        ready.pop(0); launch(m)
    time.sleep(5)
log('DONE failed=%s blocked=%s' % (sorted(failed), sorted(blocked)))
print('PASS11 BUILD EXIT %d' % (1 if failed or blocked else 0), flush=True)
