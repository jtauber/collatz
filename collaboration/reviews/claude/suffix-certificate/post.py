"""Postprocess scan_out.txt into the note's quantities, exact rationals where possible.

mine[a]  : my upper bound. 1/65536 + 2^-431 + (sum_h c_h |Y_a(h)|)(1+1e-9)/P_a
           + 2^-40 sum_h c_h, with c_h = 2/(3h)+2/65536 as in the note.
           2^-40 per prefix covers the double-precision error of scan.c
           (my estimate below 3e-13 per prefix), and 1e-9 the summation error.
minepi[a]: the same with 2/(pi h) in place of 2/(3h) (for interest only).
recon[a] : the author's E_a reconstructed from my sums plus the author's
           rounding allowance (1 + 2^-34 S P_a)/S per frequency. Should match
           the author's printed values to about 1e-13.
Run: python3 -B post.py [author_run.txt]
"""
import json
import math
import sys
from fractions import Fraction as F

d = json.load(open("counts.json"))
P = [int(x) for x in d["P"]]
D = {int(n): [int(x) for x in v] for n, v in d["D"].items()}
sum3, sumpi, ymax, hmax = {}, {}, {}, {}
for line in open("scan_out.txt"):
    t = line.split()
    if t[0] == "A":
        a = int(t[1])
        sum3[a], sumpi[a], ymax[a], hmax[a] = F(t[2]), F(t[3]), float(t[4]), int(t[5])
    if t[0] == "AGG":
        agg = float(t[1]), int(t[2])

H = 65535
# Upper bounds for sum_h c_h: harmonic number via float with a generous margin.
harm = math.fsum(1/h for h in range(1, H+1))
csum3 = F(2*harm/3 + 2*H/65536) * (1 + F(1, 10**9))
csumpi = F(2*harm/math.pi + 2*H/65536) * (1 + F(1, 10**9))
base = F(1, 65536) + F(1, 2**431)

N512 = sum(p*q for p, q in zip(P, D[512]))
active = [a for a in range(87) if P[a]*D[512][a]]
mine = {a: base + sum3[a]*(1+F(1, 10**9))/P[a] + F(1, 2**40)*csum3 for a in active}
minepi = {a: base + sumpi[a]*(1+F(1, 10**9))/P[a] + F(1, 2**40)*csumpi for a in active}
c3 = F(2*harm/3 + 2*H/65536)
recon = {a: base + sum3[a]/P[a] + c3*(F(1, 2**72)/P[a] + F(1, 2**34)) for a in active}


def up(x, unit=10**12):
    return -(-x*unit//1)


def masses(n):
    tot = sum(p*q for p, q in zip(P, D[n]))
    return {a: F(P[a]*D[n][a], tot) for a in range(87) if P[a]*D[n][a]}


m512 = masses(512)
print("active counts", active[0], "to", active[-1])
print("aggregate max_h sum_a D_a|Y_a(h)|/N =", agg[0], "at h =", agg[1],
      "(plus allowance 2^-34 =", 2**-34, ")")

author = {}
if len(sys.argv) > 1:
    lines = open(sys.argv[1]).read().split("\n")
    i = lines.index("a, per-label error upper and omitted mass above a in 1e-12 units")
    for ln in lines[i+1:]:
        t = ln.split()
        if len(t) == 3 and t[0].isdigit():
            author[int(t[0])] = (int(t[1]), int(t[2]))
        else:
            break

print("\nPer count a (1e-12 units, rounded up): mine, mine(1/pi), recon, author,"
      " omitted mass above a (mine, author), P_a, max_h |Y_a|/P_a at h")
for a in active:
    om = sum(v for b, v in m512.items() if b > a)
    au = author.get(a, ("-", "-"))
    print(a, up(mine[a]), up(minepi[a]), up(recon[a]), au[0], up(om), au[1],
          P[a], f"{ymax[a]/P[a]:.3e}", hmax[a])
if author:
    diff = [up(recon[a]) - author[a][0] for a in active]
    print("recon minus author (units of 1e-12):", sorted(set(diff)))
    print("omitted mass identical:", all(up(sum(v for b, v in m512.items() if b > a))
                                         == author[a][1] for a in active))

print("\nTable rows (max over 39..a_max of E_a, 16x, omitted mass):")
claims = [(71, F(15292354, 10**12), F(1988671, 10**12)),
          (73, F(15441504, 10**12), F(116852, 10**12)),
          (75, F(16662514, 10**12), F(4588, 10**12)),
          (78, F(42556618, 10**12), F(15, 10**12))]
for amax, err, om in claims:
    e_m = max(mine[a] for a in range(39, amax+1))
    e_r = max(recon[a] for a in range(39, amax+1))
    o = sum(v for b, v in m512.items() if b > amax)
    print(amax, "mine", f"{float(e_m):.12f}", "recon", f"{float(e_r):.12f}",
          "claimed", f"{float(err):.12f}", "TV16(mine)", f"{float(16*e_m):.9f}",
          "omitted", f"{float(o):.6e}", "claimed", f"{float(om):.6e}",
          "ok", e_m <= err and e_r <= err and o <= om)

mean_m = sum(m512[a]*mine[a] for a in active)
mean_r = sum(m512[a]*recon[a] for a in active)
print("\nMean E_a at n=512: mine", f"{float(mean_m):.15f}", "recon",
      f"{float(mean_r):.15f}", "claimed 0.000015259372",
      mean_m <= F(15259372, 10**12) and mean_r <= F(15259372, 10**12))
print("Mean TV at n=512 (16x mine):", f"{float(16*mean_m):.12f}")
print("Mean E_a minus 1/65536 (mine, recon):", float(mean_m - F(1, 65536)),
      float(mean_r - F(1, 65536)))

print("\nClocks 504..516: n, s, mean E (mine), mean E (recon), mean TV 2^(s-1) E (mine),"
      " omitted mass a>73")
for n in range(504, 517):
    m = masses(n)
    s = 517-n
    em = sum(m[a]*mine[a] for a in m)
    er = sum(m[a]*recon[a] for a in m)
    om = sum(v for b, v in m.items() if b > 73)
    print(n, s, f"{float(em):.15f}", f"{float(er):.15f}",
          f"{float(em*2**(s-1)):.9f}", f"{float(om):.4e}",
          er <= F(15259372, 10**12) and om <= F(126, 10**9))

print("\nE_86 (single prefix):", float(mine[86]), ">= 31/32:", mine[86] >= F(31, 32))
for tv in ("0.000245", "0.00025", "0.0003", "0.001", "0.01", "0.05"):
    end = min((a for a in active if 16*recon[a] > F(tv)), default=87)-1
    endm = min((a for a in active if 16*mine[a] > F(tv)), default=87)-1
    print("TV <=", tv, "through a =", endm, "(mine)", end, "(recon)")
