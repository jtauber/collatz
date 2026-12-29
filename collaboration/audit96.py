"""Reproduce the two full searches or check the saved comparison.

No arguments validates the CSV and the budget arithmetic only.
--witness also recomputes all reported partial matches from their indices.
--rerun builds both scanners, runs them, and checks their output against the CSV.
--extend77 selects the wider dictionary needed for 77 runs.
"""
import argparse
import csv
from fractions import Fraction
import io
import os
from pathlib import Path
import subprocess as sp
import sys
import tempfile

from frontier_audit import K, P, arc, cost, gap, read_rows

HERE = Path(__file__).resolve().parent

FIELDS = 'm windows matching40 matching96 longest i b c reverse_i reverse_b reverse_c'.split()
R = 2**20
END = 3675*R-20


def parse(text):
    rows = [{k: int(v) for k, v in row.items()} for row in csv.DictReader(io.StringIO(text))]
    assert [r['m'] for r in rows] == list(range(1, 51))
    return rows


def combine(a, b):
    rows = parse(a)
    for x, y in zip(rows, parse(b), strict=True):
        for k in ['m', 'matching40', 'matching96', 'longest']:
            assert x[k] == y[k], (k, x, y)
        for k in ['i', 'b', 'c']:
            x['reverse_'+k] = y[k]
    return rows


def validate(rows, extended):
    lo = 18 if extended else 391
    assert 19144854//R == 18
    assert (410278193//R,3853041847//R) == (391,3674)
    assert 2**(R+45+96) < 3**661800
    for x in rows:
        assert set(x) == set(FIELDS)
        assert x['windows'] == END-1 and x['matching40'] >= 1
        assert x['matching96'] == 0 and 40 <= x['longest'] < 96
        for p in ['', 'reverse_']:
            assert 0 < x[p+'i'] < END and lo <= x[p+'b'] <= 3674 and x[p+'c'] in (0, 1)
    total = sum(x['windows'] for x in rows)
    partial = sum(x['matching40'] for x in rows)
    longest = max(x['longest'] for x in rows)
    print(f"{total:,} windows, {partial:,} pairs at 40+ bits, 0 at 96 bits", file=sys.stderr)
    print(f"Longest prefix {longest} bits at m = {[r['m'] for r in rows if r['longest']==longest]}",
          file=sys.stderr)


def build(tmp, name, extended=False):
    root = Path(os.environ.get('GMP_PREFIX', '/opt/homebrew/opt/gmp'))
    paths = ['-I'+str(root/'include'), '-L'+str(root/'lib')] if root.is_dir() else []
    if extended:
        paths.append('-DEXTEND77')
    exe = str(tmp/name)
    sp.run([os.environ.get('CC','cc'), '-std=c11', '-O3', '-Wall', '-Wextra',
            *paths, str(HERE/(name+'.c')), '-lgmp', '-pthread', '-o',exe],
           check=True, env=dict(os.environ, TMPDIR=str(tmp)))
    return exe


def check_witnesses(tmp, rows):
    data = ''.join(f"{r['m']} {r[p+'i']} {r[p+'b']} {r[p+'c']} {r['longest']}\n"
                   for r in rows for p in ['', 'reverse_'])
    sp.run([build(tmp, 'witness96')], text=True, input=data, check=True, stdout=sys.stderr)


def budget():
    rows, h = read_rows(False)
    B = (h[-1]+305)//306
    H, G = 64838980, 15
    assert f'row {B} {H} {G} = true' in (HERE/'Row30.lean').read_text()
    rows.append((B,H,G))
    forward = lambda j: 301+arc(j-9,h[3],rows[3:])
    assert (forward(71), forward(37)) == (6574739233, 260183)
    both = forward(71)+forward(37)+2*2644
    assert K-forward(71)-301-50 == 12079086
    assert 241+arc(114,h[3],rows[3:]) == 165552125229504182429 < 205632218873398596256
    assert both < K and cost(4)+Fraction(72,1024) < gap(P,K,38)
    print(f"At 76 runs the two arcs cost at most {both:,}, short by {K-both:,}.", file=sys.stderr)


def main():
    if not __debug__:
        sys.exit('Run without -O to enable verification.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--extend77', action='store_true')
    parser.add_argument('--witness', action='store_true')
    parser.add_argument('--rerun', action='store_true')
    parser.add_argument('--workers', type=int, default=4, choices=range(1,17))
    parser.add_argument('--combine', nargs=2, type=Path, metavar=('FORWARD','REVERSE'),
                        help='compare raw outputs and emit the combined CSV on stdout')
    args = parser.parse_args()
    budget()
    if args.combine:
        rows = combine(*(p.read_text() for p in args.combine))
        validate(rows, args.extend77)
        out = csv.DictWriter(sys.stdout, fieldnames=FIELDS, lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
        return
    saved = HERE / ('search96_extended.csv' if args.extend77 else 'search96.csv')
    rows = parse(saved.read_text())
    validate(rows, args.extend77)
    if args.rerun or args.witness:
        with tempfile.TemporaryDirectory(dir=HERE, prefix='.search96.') as dirname:
            tmp=Path(dirname)
            if args.rerun:
                raw = [sp.check_output([build(tmp,name,args.extend77),'1','50',str(args.workers)], text=True)
                       for name in ['search96','reverse96']]
                assert combine(*raw) == rows
                print('Both scans reproduce every saved row.',file=sys.stderr)
            check_witnesses(tmp, rows)


if __name__ == '__main__':
    main()
