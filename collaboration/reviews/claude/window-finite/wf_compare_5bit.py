"""Compare the draft's per-count E_a (suffix_certificate.txt, rounded up in
1e-12 units) with my independent upper bounds (wf_fourier_main.txt)."""
from decimal import Decimal
draft = {}
for line in open("../../../window-finite/suffix_certificate.txt"):
    parts = line.split()
    if len(parts) == 3 and parts[0].isdigit():
        draft[int(parts[0])] = Decimal(parts[1]) / Decimal(10**12)
mine = {}
for line in open("wf_fourier_main.txt"):
    if line.startswith("E "):
        _, a, P, e3, epi, amax = line.split()
        mine[int(a)] = Decimal(e3)
diffs = {a: draft[a] - mine[a] for a in draft}
print("per-a E_a: draft (rounded up, suffix_certificate.txt) minus mine, a = 39..86")
print("min diff %.4e at a=%d; max diff %.4e at a=%d; all positive: %s" % (
    min(diffs.values()), min(diffs, key=diffs.get), max(diffs.values()), max(diffs, key=diffs.get),
    all(d > 0 for d in diffs.values())))
print("mine minus 2^-16 for a=39..60: max %.3e" % max(mine[a] - Decimal(1)/Decimal(65536) for a in range(39, 61)))
