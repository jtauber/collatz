"""Pass 13 build scheduler (pass-12 build12.py adapted): `lean --root=snap -j1 -o -i` per module,
no Lake, under nice 10 and /usr/bin/time -l, dependency-ordered, memory-guarded. Only REBUILD modules
of logs/classify.txt are compiled; REUSE oleans were copied from pass12/build (sha256_reused_oleans.txt).
LEAN_NAT_MAX_SIZE removed from the environment. Parallelism from logs/MAXP (default 8, cap 16).
Memory estimate per module: max peak RSS observed so far in its family (name with digits stripped)
x1.3 + 0.5 GB, else 6 GB. Launch only if summed RSS of running leans + est(new) <= logs/RSSCAP GB
(default 70) and (available memory - expected growth) >= est(new) + 12 GB."""
import os, sys, time, subprocess, re
P = '/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit/pass13'
TERRAS = '/Users/jtauber/Development/AI/collatz/terras'
LEAN = '/Users/jtauber/.elan/toolchains/leanprover--lean4---v4.38.0-rc2/bin/lean'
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
assert len(cls) == len(order) == 1073
done = {m for m in order if cls[m] == 'REUSE'}
todo = [m for m in order if cls[m] == 'REBUILD']
def readnum(fn, dflt):
    try: return float(open(P + '/logs/' + fn).read().strip())
    except Exception: return dflt
fam_peak = {}
def family(m): return re.sub(r'\d+', '#', m)
def est(m):
    f = family(m)
    if f in fam_peak: return fam_peak[f] * 1.3 + 0.5
    return 6.0
def avail_gb():
    out = subprocess.run(['vm_stat'], capture_output=True, text=True).stdout
    v = {}
    for line in out.splitlines():
        mm = re.match(r'(Pages [a-z ]+|"?[A-Za-z ]+"?):\s+(\d+)\.', line)
        if mm: v[mm.group(1).strip('"')] = int(mm.group(2))
    pages = v.get('Pages free', 0) + v.get('Pages inactive', 0) + v.get('Pages speculative', 0) + v.get('Pages purgeable', 0)
    return pages * 16384 / 2**30
def rss_all():
    out = subprocess.run(['ps', '-Ao', 'pid,ppid,rss'], capture_output=True, text=True).stdout
    return [tuple(map(int, l.split())) for l in out.splitlines()[1:]]
def rss_gb(pid, rows):
    kids = {pid}; tot = 0
    for _ in range(3):
        for a, b, r in rows:
            if b in kids and a not in kids: kids.add(a)
    for a, b, r in rows:
        if a in kids: tot += r
    return tot / 2**20
SUM = P + '/logs/summary.tsv'
if not os.path.exists(SUM):
    open(SUM, 'w').write('module\texit\treal_s\tuser_s\tsys_s\tmaxrss_bytes\tpeak_footprint_bytes\twarnings\terrors\tjobs\tstart\tend\n')
for line in list(open(SUM))[1:]:
    p = line.rstrip('\n').split('\t')
    if p[0] in todo and p[5]:
        f = family(p[0]); fam_peak[f] = max(fam_peak.get(f, 0), int(p[5]) / 2**30)
    if p[1] == '0' and p[0] in todo and os.path.exists(P + '/build/' + p[0].replace('.', '/') + '.olean'):
        done.add(p[0]); log('already built %s' % p[0])
running = {}; failed = set(); blocked = set(); maxseen = [0.0]
def launch(m):
    f = m.replace('.', '/')
    os.makedirs(os.path.dirname(P + '/build/' + f + '.olean'), exist_ok=True)
    out = open(P + '/logs/mod/' + m + '.out', 'w'); err = open(P + '/logs/mod/' + m + '.err', 'w')
    cmd = ['nice', '-n', '10', '/usr/bin/time', '-l', LEAN, '--root=' + P + '/snap', '-j', '1',
           '-o', P + '/build/' + f + '.olean', '-i', P + '/build/' + f + '.ilean', P + '/snap/' + f + '.lean']
    pr = subprocess.Popen(cmd, stdout=out, stderr=err, env=BASE, cwd=P, stdin=subprocess.DEVNULL)
    running[m] = (pr, time.strftime('%H:%M:%S'), out, err, est(m))
    log('compiling %s pid=%d (est %.1fGB, avail %.1fGB, running %d)' % (m, pr.pid, est(m), avail_gb(), len(running)))
def finish(m, rc):
    pr, start, out, err, e0 = running.pop(m); out.close(); err.close()
    end = time.strftime('%H:%M:%S')
    e = open(P + '/logs/mod/' + m + '.err').read(); o = open(P + '/logs/mod/' + m + '.out').read()
    def grab(pat):
        mm = re.findall(pat, e); return mm[-1] if mm else ''
    real = grab(r'([\d.]+) real'); user = grab(r'([\d.]+) user'); sys_ = grab(r'([\d.]+) sys')
    rss = grab(r'(\d+)\s+maximum resident set size'); foot = grab(r'(\d+)\s+peak memory footprint')
    warn = len(re.findall(r': warning', o)); errs = len(re.findall(r': error', o))
    open(SUM, 'a').write('\t'.join(map(str, [m, rc, real, user, sys_, rss, foot, warn, errs, 1, start, end])) + '\n')
    g = int(rss or 0) / 2**30
    fam = family(m); fam_peak[fam] = max(fam_peak.get(fam, 0), g)
    log('%s exit=%d real=%ss user=%ss sys=%ss maxrss=%.2fGB foot=%.2fGB warnings=%d errors=%d' % (
        m, rc, real, user, sys_, g, int(foot or 0) / 2**30, warn, errs))
    if rc == 0 and errs == 0: done.add(m)
    else: failed.add(m)
os.makedirs(P + '/logs/mod', exist_ok=True)
log('LEAN_PATH=' + BASE['LEAN_PATH'])
log(subprocess.run([LEAN, '--version'], capture_output=True, text=True).stdout.strip())
log('todo %d modules; done(reused or already built) %d' % (len(todo), len(done)))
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
    maxp = int(min(readnum('MAXP', 8), 16)); cap = readnum('RSSCAP', 70)
    rows = rss_all()
    cur = {r: rss_gb(running[r][0].pid, rows) for r in running}
    tot = sum(cur.values()); maxseen[0] = max(maxseen[0], tot)
    while ready and len(running) < maxp:
        m = ready[0]
        growth = sum(max(0.0, running[r][4] - cur.get(r, 0)) for r in running)
        av = avail_gb() - growth
        if running and (av < est(m) + 12 or tot + growth + est(m) > cap):
            if time.time() - last_note > 600:
                log('waiting for memory: avail-growth %.1fGB, running rss %.1fGB, est %.1fGB' % (av, tot, est(m))); last_note = time.time()
            break
        ready.pop(0); launch(m)
        cur[m] = 0.0
    time.sleep(3)
log('DONE failed=%s blocked=%s max summed RSS seen=%.1fGB' % (sorted(failed), sorted(blocked), maxseen[0]))
print('PASS13 BUILD EXIT %d' % (1 if failed or blocked else 0), flush=True)
