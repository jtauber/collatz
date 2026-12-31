"""Sixteen-bit supplement (window-sixteen.md): combine my exact masses with my
independent capped E_a bounds from wf_fourier_528.txt.  Exact rationals."""
from fractions import Fraction as Fr
from decimal import Decimal

E = {}
for line in open("wf_fourier_528.txt"):
    if line.startswith("E "):
        _, a, P, e3, ecap, amax = line.split()
        E[int(a)] = Fr(Decimal(ecap)) + Fr(1, 10**15)
m = {}
for line in open("wf_masses.txt"):
    n, a, P, PD, N = map(int, line.split())
    if n == 512:
        m[a] = Fr(PD, N)
up = lambda x: -(-x * 10**12 // 1)
w73 = max(E[a] for a in range(39, 74))
print("max E_a for 39<=a<=73: %d e-12 (draft 0.000000351468): %s" % (up(w73), w73 <= Fr(351468, 10**12)))
print("relative 2^16 E = %.7f (draft < 0.023034), TV 2^15 E = %.7f (draft < 0.011517)"
      % (float(2**16 * w73), float(2**15 * w73)))
print("per-observation missing-bit bound 1/2 + 2^15 E = %.7f (draft 0.511517)" % float(Fr(1, 2) + 2**15 * w73))
mean = sum(m[a] * E[a] for a in m)
print("mean word error %d e-12 (draft 0.000000238518): %s" % (up(mean), mean <= Fr(238518, 10**12)))
print("mean TV 2^15*mean = %.7f (draft < 0.007816); missing-bit mean 1/2+2^15*mean = %.7f (draft < 0.507816)"
      % (float(2**15 * mean), float(Fr(1, 2) + 2**15 * mean)))
tot = Fr(0)
for a, ma in m.items():
    d = 2**16 * E[a]
    tot += ma * (Fr(16) if d >= 1 else min(Fr(16), d * d / (2 * (1 - d * d) * Fr(693, 1000))))
print("16 - H(V|O) <= %.9f (draft < 0.000176339): %s" % (float(tot), tot < Fr(176339, 10**9)))
