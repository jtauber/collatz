"""Spot-check the positive-prefix scan. Run with python3 -B probes.py.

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
from finite_window import S as scale72, ERR as err72
from suffix_certificate import column
from scan import parameters, SIZES

S, A, W, D = 2**56, 2**96, 2**48, 2**22
svs = list(SIZES)
units, lower, P = parameters()
active = list(range(55, 87))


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
        probes = [1, 2, 3, 15, 257, 21845, 21846, 65535, 65536, 65537, 3**13, D//2, D-3, D-2, D-1]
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
        print(len(probes)*len(active), "frequency/count pairs matched exactly across 17 fields.")
        print("All also consistent with separate 72-bit enclosures.")



if __name__ == "__main__":
    spotcheck()
