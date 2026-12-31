"""Cross-check Gemini's 528-bit scan. Run with -B and optionally a raw C log.

Use specially chosen input steps to test the original scanner near the top
of its range without editing it. Compare each C result to unbounded Python
integers and to the separate 72-bit phase implementation.
"""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
if not (here / "deep_suffix_cert.py").exists():
    sys.path.insert(0, str(here.parent))
from deep_suffix_cert import build_exact_tables, compile_c, write_table_file, verify_error_budget
from effective_audit import check
from finite_window import data, S as scale72, ERR as err72
from suffix_certificate import column, survivor_masses

S, A, W, D = 2**56, 2**96, 2**48, 2**22
svs = list(range(12, 25))
units, lower, P, _, _, _ = data(512, 16)
active = list(range(39, 87))


def trunc(v):
    return v // S if v >= 0 else -((-v)//S)


def cmul(z, w):
    x, y = z
    a, b = w
    return trunc(x*a-y*b), trunc(x*b+y*a)


def recompute(h, tables):
    # Separate old and new rows. Unbounded integers, independent of C limbs.
    row = [(S, 0)]
    for i in range(86):
        nxt = row+[(0, 0)]
        for k, (x, y) in enumerate(row):
            u, m = units[i][k]
            z = (h*(u*A//m) % A) >> 48
            v = [tables[t][z >> (36-12*t) & 4095] for t in range(4)]
            a, b = cmul(cmul(*v[:2]), cmul(*v[2:]))
            rx, ry = nxt[k+1]
            nxt[k+1] = rx + trunc(x*a)-trunc(y*b), ry + trunc(x*b)+trunc(y*a)
        nxt[:lower[i+1]] = [(0, 0)]*lower[i+1]
        row = nxt
    norms = {}
    col72 = column(h, units, lower, P)
    for k in active:
        x, y = map(abs, row[k])
        shift = 1 << max(0, max(x, y).bit_length()-62)
        square = ((x+shift-1)//shift)**2 + ((y+shift-1)//shift)**2
        mag = (1+isqrt(square-1))*shift if square else 0
        norms[k] = mag
        # Compare norm intervals, allowing both accumulation errors and
        # the 62-bit upward reduction (at most 3 units of size shift).
        raw72 = col72[k] - err72*P[k]
        check(abs(Q(mag, S)-Q(raw72, scale72)) <=
              Q(3*shift+2**20*P[k], S)+Q(1+err72*P[k], scale72), ("72-bit", h, k))
    return norms


def parse(raw, size):
    lines = raw.strip().splitlines()
    check(lines[0] == f"# D={size} CUT=86 S_BITS=56 CSCALE_BITS=48 S_LIST=" +
          ",".join(map(str, svs)), "N=528 scan parameters")
    result = {}
    for line in lines[1:]:
        a, *vals = line.split()
        check(len(vals) == 2+len(svs), "columns")
        result[int(a)] = [int(x, 16) for x in vals]
    check(list(result) == active and len(lines) == len(active)+1, "rows")
    return result


def spotcheck():
    tables, ref = build_exact_tables()
    verify_error_budget(tables, ref)
    with tempfile.TemporaryDirectory(dir=here) as folder:
        prog, tab = Path(folder)/"scanner", Path(folder)/"tables"
        compile_c(prog)
        # With D=2 the scanner visits only its first frequency. Set that
        # starting phase to h times the actual 96-bit step modulo 2^96.
        probes = [1, 3, 65535, 65536, 65537, 3**13, D//2, D-3, D-2, D-1]
        for h in probes:
            steps = [[((h*(u*A//m)) % A, A) for u, m in row] for row in units]
            write_table_file(tab, tables, steps, lower)
            raw = subprocess.check_output([str(prog), str(tab), "2", *map(str, svs)], text=True)
            out = parse(raw, 2)
            norms = recompute(h, tables)
            for a in active:
                mag = norms[a]
                expected = [mag*((2*W+2)//3+W), mag]
                expected.extend(mag*(W+2*(W >> s)+1) for s in svs)
                check(out[a] == expected, ("C integer values", h, a))
        print(len(probes)*len(active), "frequency/count pairs matched exactly across 15 fields.")
        print("All also consistent with separate 72-bit enclosures.")


def report(path):
    out = parse(path.read_text(), D)
    # Independent integer coefficient sums. For h>=ceil(2^s/3) the
    # standard and capped weights coincide, up to possible ties.
    weights = [(2*W+3*h-1)//(3*h) for h in range(1, D)]
    base = sum(weights)+(D-1)*(2*W//D)
    for s in (12, 14, 16, 17, 18, 19, 20, 22, 24):
        cap = 2*(W >> s)+1
        total = base-sum(max(0, w-cap) for w in weights[:min(D, (2**s+2)//3)])
        masses = survivor_masses(528-s)
        E = {}
        for a in active:
            std, peak, *cc = out[a]
            check(0 <= cc[s-12] <= std <= peak*base, ("size", a, s))
            check(peak <= P[a]*(S+2**20+16), ("peak", a))
            E[a] = (Q(1, D)+Q(1, 2**442)+Q(cc[s-12], W*S*P[a])+Q(total, W*2**36))
        mean = sum(masses[a]*E[a] for a in active)
        def up(x):
            return -(-x*10**12//1)
        if s == 16:
            def deficit(a):
                delta = E[a]*2**s
                if delta >= 1:
                    return s
                return min(s, delta**2/(2*Q("0.693")*(1-delta**2)))
            loss = sum(masses[a]*deficit(a) for a in active)
            worst73 = max(E[a] for a in active if a <= 73)
            eta = Q("0.023034")
            check(worst73 <= Q("0.000000351468") and
                  2**16*worst73 < eta and eta/2 == Q("0.011517") and
                  (1+eta)/2 == Q("0.511517"), "pointwise and missing bit")
            check(sum(m for a, m in masses.items() if a > 73) <= Q("1.16852e-7"),
                  "omitted observations")
            check(mean <= Q("0.000000238518") and mean*2**15 < Q("0.007816"),
                  "mean bounds")
            check(loss < Q("0.000176339"), "conditional entropy loss")
            print("All 16-bit supplement bounds passed.")
            print("16-H(V|O) in 1e-12 bits at most", up(loss))
            print("s=16 all displayed numbers rounded up in units of 10^-12.")
            for stop in (69, 71, 73, 74, 75, 76, 78):
                err = max(E[a] for a in active if a <= stop)
                tail = sum(masses[a] for a in active if a > stop)
                print("through", stop, "omitted", up(tail), "one word", up(err),
                      "TV", up(err*2**15), "relative", up(err*2**16))
        worst = max(E[a] for a in active if a <= 73)
        print("n", 528-s, "s", s, "mean word error", up(mean), "mean TV",
              up(mean*2**(s-1)), "TV through 73", up(worst*2**(s-1)), "(1e-12 units)")


if __name__ == "__main__":
    spotcheck()
    if len(sys.argv) > 1:
        report(Path(sys.argv[1]))
