"""Pass 12 build scheduler (pass-11 build11.py adapted):
lean -o/-i per module, no Lake, under nice 10 and /usr/bin/time -l, dependency-ordered,
memory-guarded. Only the REBUILD modules of logs/classify.txt are compiled; the REUSE oleans
were copied byte-identically from pass11/build beforehand (sha256_reused_oleans.txt).
LEAN_NAT_MAX_SIZE is removed from the environment for every module (no Pair36 here).
Parallelism: logs/MAXP (default 2, capped at 4); -j from logs/JOBS (default 2).
Launch rule: a new module starts only if (available memory - expected growth of running jobs)
>= est(new) + 12 GB, and the summed RSS of running lean processes stays under 90 GB."""
import os, sys, time, subprocess, re
A = '/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit'
P = A + '/pass12'
TERRAS = '/Users/jtauber/Development/AI/collatz/terras'
LEAN = os.path.expanduser('~/.elan/toolchains/leanprover--lean4---v4.38.0-rc2/bin/lean')
LP = [P + '/build', TERRAS + '/.lake/build/lib/lean']
pk = TERRAS + '/.lake/packages'
for d in sorted(os.listdir(pk)):
    p = os.path.join(pk, d, '.lake/build/lib/lean')
    if os.path.isdir(p): LP.append(p)
BASE = dict(os.environ, LEAN_PATH=':'.join(LP))
BASE.pop('LEAN_NAT_MAX_SIZE', None)
def log(s): print('[%s] %s' % (time.strftime('%H:%M:%S'), s), flush=True)
deps = {}; order = []
for line in open(P + '/logs/closure_all.txt'):
    p = line.split()
    if p[0] in ('EXTERNAL', 'COUNT'): continue
    order.append(p[0]); deps[p[0]] = [x for x in p[1][6:].split(',') if x]
cls = {}
for line in open(P + '/logs/classify.txt'):
    p = line.split()
    if len(p) > 2 and p[1] in ('REUSE', 'REBUILD') and p[2] == '|': cls[p[0]] = p[1]
assert len(cls) == len(order) == 492
done = {m for m in order if cls[m] == 'REUSE'}
todo = [m for m in order if cls[m] == 'REBUILD']
if len(sys.argv) > 1: todo = [m for m in todo if m in set(sys.argv[1].split(','))]
def readint(fn, dflt):
    try: return int(open(P + '/logs/' + fn).read().strip())
    except Exception: return dflt
def jobs(m): return readint('JOBS', 2)
def est(m):
    try:
        for line in open(P + '/logs/EST'):
            k, v = line.split()
            if m.startswith(k): return float(v)
    except FileNotFoundError: pass
    return 8.0
def avail_gb():
    out = subprocess.run(['vm_stat'], capture_output=True, text=True).stdout
    v = {}
    for line in out.splitlines():
        mm = re.match(r'(Pages [a-z ]+|"?[A-Za-z ]+"?):\s+(\d+)\.', line)
        if mm: v[mm.group(1).strip('"')] = int(mm.group(2))
    pages = v.get('Pages free', 0) + v.get('Pages inactive', 0) + v.get('Pages speculative', 0) + v.get('Pages purgeable', 0)
    return pages * 16384 / 2**30
def rss_gb(pid):  # RSS of the lean child of /usr/bin/time (pid = nice -> time -> lean chain)
    out = subprocess.run(['ps', '-Ao', 'pid,ppid,rss'], capture_output=True, text=True).stdout
    rows = [tuple(map(int, l.split())) for l in out.splitlines()[1:]]
    kids = {pid}; tot = 0
    for _ in range(3):
        for a, b, r in rows:
            if b in kids and a not in kids: kids.add(a)
    for a, b, r in rows:
        if a in kids: tot += r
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
    j = jobs(m)
    cmd = ['nice', '-n', '10', '/usr/bin/time', '-l', LEAN, '--root=' + P + '/src', '-j', str(j),
           '-o', P + '/build/' + f + '.olean', '-i', P + '/build/' + f + '.ilean', P + '/src/' + f + '.lean']
    pr = subprocess.Popen(cmd, stdout=out, stderr=err, env=BASE, cwd=P, stdin=subprocess.DEVNULL)
    running[m] = (pr, time.strftime('%H:%M:%S'), out, err, j)
    log('compiling %s pid=%d (j%d, est %.0fGB, avail %.1fGB, LEAN_NAT_MAX_SIZE=%s)' % (
        m, pr.pid, j, est(m), avail_gb(), BASE.get('LEAN_NAT_MAX_SIZE', 'unset')))
def finish(m, rc):
    pr, start, out, err, j = running.pop(m); out.close(); err.close()
    end = time.strftime('%H:%M:%S')
    e = open(P + '/logs/' + m + '.err').read(); o = open(P + '/logs/' + m + '.out').read()
    def grab(pat):
        mm = re.findall(pat, e); return mm[-1] if mm else ''
    real = grab(r'([\d.]+) real'); user = grab(r'([\d.]+) user'); sys_ = grab(r'([\d.]+) sys')
    rss = grab(r'(\d+)\s+maximum resident set size'); foot = grab(r'(\d+)\s+peak memory footprint')
    warn = len(re.findall(r': warning', o)); errs = len(re.findall(r': error', o))
    open(SUM, 'a').write('\t'.join(map(str, [m, rc, real, user, sys_, rss, foot, warn, errs, j, start, end, 'unset'])) + '\n')
    log('%s exit=%d real=%ss user=%ss maxrss=%.1fGB foot=%.1fGB warnings=%d errors=%d' % (
        m, rc, real, user, int(rss or 0) / 2**30, int(foot or 0) / 2**30, warn, errs))
    if rc == 0: done.add(m)
    else: failed.add(m)
log('LEAN_PATH=' + BASE['LEAN_PATH'])
log(subprocess.run([LEAN, '--version'], capture_output=True, text=True).stdout.strip())
log('todo %d modules; done(reused) %d' % (len(todo), len(done)))
last_note = 0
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
    ready = [m for m in pending if all(d in done for d in deps[m])]
    maxp = min(readint('MAXP', 2), 4)
    while ready and len(running) < maxp:
        m = ready[0]
        cur = {r: rss_gb(running[r][0].pid) for r in running}
        growth = sum(max(0.0, est(r) - cur[r]) for r in running)
        av = avail_gb() - growth
        if running and (av < est(m) + 12 or sum(cur.values()) + est(m) > 90):
            if time.time() - last_note > 600:
                log('waiting for memory: avail-growth %.1fGB, running rss %.1fGB' % (av, sum(cur.values()))); last_note = time.time()
            break
        ready.pop(0); launch(m)
    time.sleep(5)
log('DONE failed=%s blocked=%s' % (sorted(failed), sorted(blocked)))
print('PASS12 BUILD EXIT %d' % (1 if failed or blocked else 0), flush=True)
