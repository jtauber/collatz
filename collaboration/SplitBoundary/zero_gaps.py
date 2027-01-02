"""Exhaustive integer checks of (Z2), (Z3), and the slack-two formula."""
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path


here = Path(__file__).parent
hits = {}
for path in (here.parent / 'SplitConverse/counts.txt', here / 'counts_17_20.txt'):
    for row in path.read_text().splitlines()[1:]:
        k, i, new, *_ = map(int, row.split())
        hits[k, i] = new + hits.get((k, i-1), 0)


def test(k, s):
    i = k+s
    powers = [3**l for l in range(k+1)]
    terms = [powers[k-l] << l for l in range(k+1)]
    mod = powers[k]
    cells, exceptional = {}, 0
    for pos in combinations_with_replacement(range(k+1), s):
        gaps = [b-a for a, b in zip((0,)+pos, pos+(k,))]
        # Apply the forward update Q -> 3 Q + 2^j at each one, in runs.
        value = j = 0
        for g in gaps:
            value = powers[g]*value + ((powers[g]-(1 << g)) << j)
            j += g+1
        assert value == mod-(1 << i)+sum(terms[l] << h for h, l in enumerate(pos))
        cell = value % mod
        flag = 1 if gaps[-1] == 0 else 2
        if sum(g < 12 for g in gaps) < 3:
            flag |= flag << 2
        else:
            exceptional += 1
        cells[cell] = cells.get(cell, 0) | flag
    dual = sum(v & 3 == 3 for v in cells.values())
    if (k, i) in hits:
        assert len(cells) == hits[k, i]
    if s < 2:
        assert dual == 0 and len(cells) == comb(i, s)
    elif s == 2:
        assert dual == 1 and len(cells) == comb(i, s)-k
    else:
        assert all(v != 15 for v in cells.values())
        assert dual <= exceptional <= 12**3 * comb(s+1, 3)*comb(i-3, s-3)
    return dual, len(cells)


print('slack  max_k     words    dual_cells   reached_cells')
for s, stop in enumerate((64, 64, 64, 40, 32, 24)):
    data = [test(k, s) for k in range(1, stop+1)]
    print(f'{s:5d} {stop:6d} {comb(stop+s+1,s+1)-1:9d}'
          f' {sum(d for d, r in data):13d} {sum(r for d, r in data):15d}')
