"""Exact controls for Q5 (T5)-(T6) and prescribed initial cylinders."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

pair = run_path(str(Path(__file__).with_name("pairing.py")))
word, tables = pair["word"], pair["tables"]
counts = Counter()


def projections(f):
    """Integer sums over the first q trits, indexed by increasing q."""
    out = [list(f)]
    while len(out[-1]) > 1:
        row = out[-1]
        step = len(row)//3
        assert step*3 == len(row)
        out.append([row[i]+row[i+step]+row[i+step*2] for i in range(step)])
    return out[::-1]


def run(n, costs):
    m, N = n-1, 3**(n-1)
    w = list(word['words'](m, 8*m//5))
    inv = pow(2, -1, N)
    shifts = Counter((1+word['image'](p, N))*inv % N for p in w)
    V = [max(0, costs[3*u-1]-tables['thresholds'](n)[0]) for u in range(N)]
    means = []
    for t in (1, 2, 4, 8):
        v = [min(x, t) for x in V]
        raw = projections(v)
        h = pair["conditional"](v, shifts)
        ha = projections(h)
        # Actual conditional cost on u = 0 mod 3**q. Compare direct
        # averaging against fixing the word and lifting the residual.
        profile = []
        last = 0
        for q in range(m+1):
            d = 3**q
            den = N//d*len(w)
            num = ha[q][0]
            direct = sum(mult*raw[q][s % d] for s, mult in shifts.items())
            assert num == direct
            if q > 0:
                # The first q partial sums alone determine the required cell.
                assert sum(raw[q][(1+word['image'](p[:q], d))*inv % d] for p in w) == num
            profile.append(F(num, den))
            counts['cylinders'] += 1
            # A different selection fixing trits in positions 1,2,4,8,...
            mask = sum(3**(i-1) for i in range(1, q+1) if i & (i-1) == 0)
            ids = [i for i in range(d) if all((i//3**j) % 3 == 0
                   for j in range(q) if (mask//3**j) % 3)]
            anchor_count = len(ids)*(N//d)
            assert anchor_count == N//3**q.bit_length()
            selected = sum(ha[q][i] for i in ids)
            if q:
                prev = ha[q-1]
                # Contribution of the latest martingale difference.
                change = sum(3*ha[q][i]-prev[i % (d//3)] for i in ids)
                assert F(selected, len(w)*anchor_count)-last == F(change, 3*len(w)*anchor_count)
                if q & (q-1):
                    assert change == 0
                counts['layers'] += 1
            last = F(selected, len(w)*anchor_count)
        assert profile[-1] == 0
        assert profile[0] == F(sum(v), N)
        if t == 8:
            assert max(V) <= t
            means = profile
            sample = last
    print(n, sample, *means)


if __name__ == "__main__":
    print("depth scattered_anchor_mean aligned_anchor_means_q=0..n-1")
    for n, costs in enumerate(tables['histograms'](11)[2:], 2):
        run(n, costs)
    print(sorted(counts.items()))
