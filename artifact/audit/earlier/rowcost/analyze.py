"""Collect all measurements, fit, and extrapolate the per-row and per-table cost.

Model: a row costs r(B) * M(B), where M(B) is the measured time of ONE B-bit x B-bit multiplication in the same
arithmetic (mulbench: CPython / GMP / Lean runtime BigNat), and r is a slowly varying "multiplication count".
Extrapolate M with its asymptotic exponent (Karatsuba 1.585..1.65 for CPython and Lean; GMP FFT 1.05..1.15),
and r from the largest measured rows.  Table total = row(Bmax) / (1 - 1.614^-alpha) (rows grow x1.614).
"""
import json, math, os, glob
from collections import defaultdict

os.chdir(os.path.dirname(os.path.abspath(__file__)))
J = lambda f: [json.loads(l) for l in open(f) if l.strip().startswith("{")]
LEAN_BASE_CPU, LEAN_BASE_RSS = 1.05, 491.0

S = defaultdict(dict)        # S[impl][B] = list of (cpu seconds, rss MB or None)
def add(impl, B, t, rss=None):
    S[impl].setdefault(B, []).append((t, rss))

# Python verbatim
for B, t in [(16803, 0.011), (27129, 0.022), (43794, 0.048), (70690, 0.103)]:   # pairs_ref.py run
    add("py_verbatim", B, t)
for r in J("ext_g32.jsonl"):
    add("py_verbatim", r["B"], r["cpu"])
for r in J("py_series.jsonl"):
    add("py_verbatim", r["B"], r["cpu"])
for r in J("repeats.jsonl"):
    if r.get("impl") == "python_repeat":
        add("py_verbatim", r["B"], r["cpu"])
    elif r.get("mode") in ("ref", "chain"):
        add("gmp_" + r["mode"], r["B"], r["cpu"])
    elif r.get("mode") in ("kernelF", "kernelC") and r.get("returncode") == 0:
        add("lean_" + r["mode"], r["B"], r["user"] + r["sys"] - LEAN_BASE_CPU, r["maxrss_MB"])
for r in J("pyfast.jsonl"):
    add("py_chain", r["B"], r["chain"]); add("py_masked", r["B"], r["masked"])
# GMP
for r in J("c_series.jsonl"):
    add("gmp_" + r["mode"], r["B"], r["cpu"])
for r in J("big_rows2.jsonl"):
    add("gmp_chain", r["B"], r["chain"]["cpu"])
    if "ref" in r:
        add("gmp_ref", r["B"], r["ref"]["cpu"])
if os.path.exists("refm.jsonl"):
    for r in J("refm.jsonl"):
        add("gmp_refm", r["B"], r["cpu"])
if os.path.exists("ref_1e9.json") and os.path.getsize("ref_1e9.json") > 0:
    for r in J("ref_1e9.json"):
        add("gmp_ref", r["B"], r["cpu"])
# Lean
for r in J("lean_series.jsonl") + J("eval_series.jsonl"):
    if r["returncode"] != 0:
        continue
    impl = "lean_kernel_verbatim" if r["mode"] == "kernel" else "lean_eval"
    add(impl, r["B"], r["user"] + r["sys"] - LEAN_BASE_CPU, r["maxrss_MB"])
add("lean_kernelF", 297243, 0.71 + 0.57 - LEAN_BASE_CPU, 591.4)     # direct runs (stdout)
add("lean_kernelF", 774288, 1.40 + 0.57 - LEAN_BASE_CPU, 810.1)
for f, impl in (("kf_series.jsonl", "lean_kernelF"), ("kc_series.jsonl", "lean_kernelC")):
    for r in J(f):
        if r["returncode"] == 0:
            add(impl, r["B"], r["user"] + r["sys"] - LEAN_BASE_CPU, r["maxrss_MB"])

# multiplication microbenchmark
MB = defaultdict(list)
for r in J("mulbench.jsonl") + J("mulbench_lean.txt"):
    MB[r["impl"]].append((r["nbits"], r["mul_s"]))
for k in MB:
    MB[k].sort()
ARITH = {"py_verbatim": "python", "py_chain": "python", "py_masked": "python", "gmp_ref": "gmp", "gmp_refm": "gmp", "gmp_chain": "gmp",
         "lean_kernel_verbatim": "lean_runtime", "lean_eval": "lean_runtime", "lean_kernelF": "lean_runtime",
         "lean_kernelC": "lean_runtime"}
EXP = {"python": (1.585, 1.60, 1.65), "lean_runtime": (1.585, 1.60, 1.65), "gmp": (1.05, 1.09, 1.15)}


def M(arith, B, which=1):
    """multiplication time at B bits: log-log interpolation inside the measured range, power law beyond."""
    pts = MB[arith]
    if B <= pts[-1][0]:
        for (n0, t0), (n1, t1) in zip(pts, pts[1:]):
            if B <= n1:
                s = math.log(t1/t0)/math.log(n1/n0)
                return t0*(B/n0)**s
        return pts[0][1]
    n1, t1 = pts[-1]
    return t1*(B/n1)**EXP[arith][which]


def med(v):
    v = sorted(v)
    return v[len(v)//2] if len(v) % 2 else 0.5*(v[len(v)//2-1]+v[len(v)//2])


def series(impl):
    out = []
    for B in sorted(S[impl]):
        ts = [t for t, _ in S[impl][B]]
        rs = [m for _, m in S[impl][B] if m is not None]
        out.append((B, med(ts), min(ts), max(ts), max(rs) if rs else None))
    return out


def local_exponent(pts, k=3):
    pts = [(B, t) for B, t, *_ in pts if t >= 1.0][-k:]
    if len(pts) < 2:
        return None
    xs = [math.log(B) for B, _ in pts]; ys = [math.log(t) for _, t in pts]
    xm, ym = sum(xs)/len(xs), sum(ys)/len(ys)
    return sum((x-xm)*(y-ym) for x, y in zip(xs, ys))/sum((x-xm)**2 for x in xs)


TARGETS = [1e7, 1e8, 1e9, 1e10]
GROWTH = 1.614
report = {"series": {}, "extrapolation": {}}
for impl in ["py_verbatim", "py_masked", "py_chain", "gmp_ref", "gmp_refm", "gmp_chain", "lean_kernel_verbatim", "lean_kernelF",
             "lean_kernelC", "lean_eval"]:
    pts = series(impl)
    if not pts:
        continue
    ar = ARITH[impl]
    ratios = [(B, t/M(ar, B)) for B, t, *_ in pts if t >= 1.0]
    alpha = local_exponent(pts)
    report["series"][impl] = dict(points=[dict(B=B, t=round(t, 4), tmin=round(lo, 4), tmax=round(hi, 4),
                                               rss_MB=rss, r_mults=round(t/M(ar, B), 1)) for B, t, lo, hi, rss in pts],
                                  local_exponent=alpha and round(alpha, 3))
    if impl == "lean_kernel_verbatim" or not ratios:
        continue
    r_last = med([r for _, r in ratios[-3:]])
    r_lo, r_hi = min(r for _, r in ratios[-3:]), max(r for _, r in ratios[-3:])
    ex = {}
    for Bt in TARGETS:
        lo = 0.75*r_lo*M(ar, Bt, 0)          # +-25% machine noise on top of the spread of r and exponent
        mid = r_last*M(ar, Bt, 1)
        hi = 1.25*r_hi*M(ar, Bt, 2)
        a_eff = EXP[ar][1]
        ex[f"{Bt:.0e}"] = dict(row_s=round(mid), row_lo_s=round(lo), row_hi_s=round(hi),
                               table_s=round(mid/(1-GROWTH**-a_eff)))
    report["extrapolation"][impl] = dict(r_mults=round(r_last, 1), r_range=[round(r_lo, 1), round(r_hi, 1)], **ex)

# memory of Lean kernel runs: bytes retained per bit of B (above the 491 MB baseline)
mem = {}
for impl in ("lean_kernel_verbatim", "lean_kernelF", "lean_kernelC"):
    pts = [(B, rss) for B, t, lo, hi, rss in series(impl) if rss and rss > LEAN_BASE_RSS + 100]
    mem[impl] = [(B, rss, round((rss-LEAN_BASE_RSS)*2**20/B, 1)) for B, rss in pts]
report["lean_memory_bytes_per_bit"] = mem
report["mulbench"] = {k: v for k, v in MB.items()}
report["gvary"] = J("gvary.jsonl")
json.dump(report, open("report.json", "w"), indent=1)


def fmt(s):
    if s < 120: return f"{s:.0f} s"
    if s < 7200: return f"{s/60:.0f} min"
    if s < 2*86400: return f"{s/3600:.1f} h"
    return f"{s/86400:.0f} d"


print("== measured (median CPU s; Lean = net of the 1.05 s startup) ==")
for impl, d in report["series"].items():
    print(impl, "local exponent", d["local_exponent"])
    for p in d["points"]:
        print(f"   B={p['B']:>11,d}  t={p['t']:>10.3f}  [{p['tmin']:.3f},{p['tmax']:.3f}]  rss={p['rss_MB']}  r={p['r_mults']}")
print("\n== extrapolation: one row (central [low, high]) and whole table (central) ==")
for impl, d in report["extrapolation"].items():
    print(impl, "r =", d["r_mults"], d["r_range"])
    for Bt in TARGETS:
        e = d[f"{Bt:.0e}"]
        print(f"   B={Bt:.0e}: row {fmt(e['row_s'])} [{fmt(e['row_lo_s'])}, {fmt(e['row_hi_s'])}]   table {fmt(e['table_s'])}")
print("\n== Lean kernel memory (B, peak RSS MB, bytes per bit of B) ==")
for k, v in mem.items():
    print(k, v)
print("\n== mulbench (bits, seconds per multiplication) ==")
for k, v in MB.items():
    print(k, v)


# ---- markdown table of measurements
cols = [("py_verbatim", "Python verbatim"), ("py_chain", "Python chain"), ("gmp_ref", "GMP verbatim"), ("gmp_refm", "GMP masked-z"),
        ("gmp_chain", "GMP chain"), ("lean_kernel_verbatim", "Lean kernel verbatim"), ("lean_kernelF", "Lean kernel lg-fix"),
        ("lean_kernelC", "Lean kernel chain"), ("lean_eval", "Lean #eval")]
Hof = {}
for f in ("ext_g32.jsonl", "ext_c_g32.jsonl", "big_rows2.jsonl", "py_series.jsonl"):
    for r in J(f):
        Hof[r["B"]] = r["H"]
for B, H in [(16803, 17657), (27129, 28493), (43794, 45984), (70690, 74220)]:
    Hof[B] = H
allB = sorted(set(B for impl, _ in cols for B in S[impl]))
def cell(impl, B):
    if B not in S[impl]: return ""
    ts = [t for t, _ in S[impl][B]]; rs = [m for _, m in S[impl][B] if m is not None]
    t = med(ts)
    s = f"{t:.2f}" if t < 10 else f"{t:.0f}"
    if t < 0.05 and impl.startswith("lean"): s = "<0.1"
    if rs: s += f" / {max(rs)/1024:.1f}G"
    return s
print("\n| B | H | " + " | ".join(n for _, n in cols) + " |")
print("|" + "---:|" * (len(cols)+2))
for B in allB:
    print(f"| {B:,} | {Hof.get(B, ''):,} | " + " | ".join(cell(i, B) for i, _ in cols) + " |")
