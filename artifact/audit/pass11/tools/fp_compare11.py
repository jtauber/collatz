"""Compare #fingerprint blocks and the pp.all #print block between pass 10 (AuditPass10.out) and pass 11 (Audit11a.out)."""
import re
A = '/private/tmp/claude-501/s/794034561327/scratchpad/no76_audit'
NAMES = ['Terras.T', 'Cycles.runs', 'Cycles.start', 'Cycles.klen', 'Cycles.Unreachable', 'RunBridge.Cap',
         'RunBridge.count', 'RunBridge.rise', 'RunBridge.valley', 'RunBridge.Common', 'Cycles.reach_38',
         'Trade.Plan', 'Suffix.tableOK', 'Suffix.row', 'Suffix.arcBound', 'Suffix.Wide.fast']
def blocks(path):
    t = open(path).read()
    t = re.sub(r'^\S+:\d+:\d+: (info|warning|error): ', '', t, flags=re.M)
    out = {}
    for n in NAMES:
        m = re.search(r'^FINGERPRINT %s: (\d+) non-library constants\n(.*?)^FINGERPRINT %s: library constants referenced: (.*?)(?=^\S)' % (re.escape(n), re.escape(n)), t, re.S | re.M)
        out[n] = (m.group(1), m.group(2), m.group(3)) if m else None
    return out, t
b10, t10 = blocks(A + '/pass10/logs/AuditPass10.out')
b11, t11 = blocks(A + '/pass11/logs/Audit11a.out')
allok = True
for n in NAMES:
    same = b10[n] is not None and b10[n] == b11[n]
    allok &= same
    print('%-22s pass10==pass11: %s  (non-library constants %s)' % (n, same, b11[n][0] if b11[n] else '?'))
print('FINGERPRINTS', 'IDENTICAL' if allok else 'DIFFER')
def ppall(t):
    i = t.find('def Terras.T : (n : Nat) → Nat :=')
    j = t.find('FINGERPRINT Terras.T:', i)
    return t[i:j] if i >= 0 and j > i else None
p10 = ppall(t10); p11 = ppall(t11)
print('pp.all #print block (T, runs, start, klen, Unreachable, Cap, count, rise, valley, Common, #check reach_38): %d chars, pass10==pass11: %s' % (len(p11 or ''), p10 is not None and p10 == p11))
