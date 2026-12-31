"""Compute N=528 Fourier columns for first-86 strict coefficient survival.

Usage from the repository root
  python3 -B collaboration/first-drop/scan.py                      # quick check
  python3 -B collaboration/first-drop/scan.py --full > replay.txt  # full scan

The output encodes rows a=55..86. Use the companion verify.py on the log.
"""
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
if not (HERE / 'deep_suffix_cert.py').is_file():
    sys.path.insert(0, str(HERE.parent))
from deep_suffix_cert import build_exact_tables, verify_error_budget, compile_c, write_table_file
from effective_audit import check

CUT, N, D = 86, 528, 2**22
SIZES = tuple(range(10, 25))


def thresholds():
    # The empty word is allowed. At all positive dates test 3^J > 2^i.
    j = 0
    lower = [0]
    for i in range(1, N+1):
        while 3**j <= 1 << i:
            j += 1
        lower.append(j)
    return lower


def parameters():
    lower = thresholds()
    unit = [[(pow(2, i-N, 3**(k+1)), 3**(k+1)) for k in range(i+1)]
            for i in range(CUT)]
    counts = [1]
    for i in range(1, CUT+1):
        counts = [x+y for x, y in zip([0]+counts, counts+[0])]
        counts[:lower[i]] = [0]*lower[i]
    check(lower[CUT] == 55 and all(counts[55:]), "admissible range")
    return unit, lower, counts


def main():
    check(sys.argv[1:] in ([], ['--full']), "expected --full or no arguments")
    limit = D if '--full' in sys.argv else 64
    units, lower, _ = parameters()
    tabs, ref = build_exact_tables()
    verify_error_budget(tabs, ref)
    with tempfile.TemporaryDirectory(dir=HERE) as tmp:
        exe, table = Path(tmp)/'scan', Path(tmp)/'table'
        compile_c(exe)
        write_table_file(table, tabs, units, lower)
        print(f"# N={N} criterion=3^J>2^i dates=1..{CUT}", flush=True)
        subprocess.run([str(exe), str(table), str(limit), *map(str, SIZES)], check=True)


if __name__ == '__main__':
    main()
