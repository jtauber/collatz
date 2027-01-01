"""First-hit cylinders and equal-total pairs. Run python3 -IB logcut.py."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from cmath import exp, pi
from pathlib import Path
from runpy import run_path

sr = run_path(str(Path(__file__).with_name("shortrange.py")))
costs = sr["tables"]["histograms"](11)


def resets():
    n = 8
    units = [x for x in range(3**n) if x % 3]
    checks = first = late = final = 0
    for N in (1, 3, 5, 7):
        for A in (F(1, 5), F(1, 2), F(1)):
            caps = {}
            src = sr["tables"]["source"]
            for j in range(N, n+1):
                lo, hi = src["barrier"](j)
                a, b = src["log_bounds"](F(j+1))
                assert int(lo+A*a) == int(hi+A*b)
                caps[j] = int(lo+A*a)
            stopped = defaultdict(list)
            for x in units:
                i = next((j for j in range(N, n+1)
                          if costs[j][x % (3**j)] > caps[j]), None)
                if i is not None:
                    stopped[i, x % (3**i)].append(x)
            for (i, b), xs in stopped.items():
                assert len(xs) == 3**(n-i)
                if i == N:
                    first += 1
                else:
                    late += 1
                    assert costs[i][b] <= caps[i]+4
                if i == n:
                    final += 1
                    continue
                pre = sr["minimum"](i, b)
                freq = Counter()
                for x in xs:
                    y = sr["remainder"](x, pre)
                    for j in range(3):
                        if y % 3:
                            r = y % (3**(n-i))
                            assert costs[n][x] <= sum(pre)+2*j+costs[n-i][r]
                            freq[r, j] += 1
                            checks += 1
                        y = 4*y+1
                assert len(freq) == 2*len(xs) and set(freq.values()) == {1}
    print("first monitored, later, terminal hits, corrected joins:", first, late, final, checks)


def group(b, t):
    paths = [(b, 0, 0)]
    for j in range(t):
        nxt = []
        for y, S, N in paths:
            for e in range(1, 7):
                if (y << e) % 9 in (4, 7):
                    nxt.append((((y << e)-1)//3, S+e, (N << e)+3**j))
        paths = nxt
    assert len(paths) == 2**t
    for r in (1, 2):
        groups = defaultdict(list)
        for y, S, N in paths:
            if y % 3 == r:
                assert (y-r)*3**t == (b << S)-N-r*3**t
                groups[S].append((y-r)//3)
        assert sum(map(len, groups.values())) == 2**(t-1)
        S = min(groups, key=lambda a: (-len(groups[a]), a))
        shifts = groups[S]
        assert len(set(shifts)) == len(shifts)
        assert max(shifts)-min(shifts) < 2**(5*t)
        yield r, S, shifts


def pairs(t, l):
    M = 3**(l-1)
    roots = [exp(2j*pi*i/M) for i in range(M)]
    units = [x for x in range(3**(t+1)) if x % 3]
    cut = sr["tables"]["thresholds"](l)[0]
    for r in (1, 2):
        f = [int(costs[l][3*x+r] > cut) for x in range(M)]
        assert 0 < sum(f) < M
        occ = Counter()
        direct = F(0)
        deg = 0
        for b in units:
            _, S, shifts = list(group(b, t))[r-1]
            k = len(shifts)
            deg = max(deg, max(shifts)-min(shifts))
            for a in shifts:
                for d in shifts:
                    occ[(a-d) % M] += F(1, k*k)
            val = 0
            for u in range(M):
                failed = sum(f[((u << S)+a) % M] for a in shifts)
                val += failed**2
                if failed < k:
                    assert costs[t+l][b+3**(t+1)*u] <= S+cut
            direct += F(val, k*k*M)
        count = len(units)
        corr = [sum(x*f[(u+h) % M] for u, x in enumerate(f)) for h in range(M)]
        assert direct == sum(w*corr[h] for h, w in occ.items())/M
        A = [sum(float(w)*roots[(h*i) % M] for i, w in occ.items()).real/count
             for h in range(M)]
        E = [abs(sum(x*roots[(h*i) % M] for i, x in enumerate(f))/M)**2 for h in range(M)]
        assert max(A) < 1+1e-10 and min(A) > -1e-10
        assert abs(sum(A)/M-float(occ[0])/count) < 1e-10
        assert abs(sum(a*e for a, e in zip(A, E))-float(direct/count)) < 1e-10
        print(t, l, r, count, deg, *(f"{v:.6f}" for v in
              [sum(f)/M, float(direct/count), sum(a*e for a,e in zip(A[1:],E[1:])), sum(A)/M]))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    resets()
    print("t l r cells max_shift_difference failure pair_failure excess grid_mean")
    for t in range(1, 7):
        pairs(t, 5)



def interval_test(t, l):
    # All words of total 2t with real offset <= 2. Small depths can miss cells.
    from itertools import combinations
    Q, M, S = 3**t, 3**l, 2*t
    groups = defaultdict(list)
    for partials in combinations(range(1, S), t-1):
        N = sum(3**i << (S-s) for i, s in enumerate((*partials, S)))
        if N <= (2 << S):
            b = N*pow(2, -S, Q) % Q
            c = ((b << S)-N)//Q
            assert b % 3 and c*Q+N == b << S
            groups[b].append(c)
    shifts = hits = tests = 0
    # The least correction always takes <= 1 step. Use length > 4*2*(4/3)^t.
    R = (8 << S)//Q+1
    assert R < M
    for b, cs in groups.items():
        assert len(set(cs)) == len(cs) and 4*(max(cs)-min(cs)) < R
        origins = [Counter(), Counter()]
        for u in range(M):
            x = b+Q*u
            y0 = (u << S)+min(cs)
            origins[0][y0 % M] += 1
            origins[1][(4*y0+1) % M] += 1
            counts = [0, 0]
            cut = costs[t+l][x]-S-3
            # At this integer threshold, every corrected completion must fail.
            for c in cs:
                y = (u << S)+c
                j = int(not y % 3)
                corrected = 4*y+1 if j else y
                assert corrected % 3 and costs[l][corrected % M] > cut
                delta = corrected-(4*y0+1 if j else y0)
                assert delta == (4**j)*(c-min(cs)) and 0 <= delta < R
                counts[j] += 1
                shifts += 1
            j = int(counts[1] > counts[0])
            assert counts[j]*2 >= len(cs)
            if cut >= l and len(cs) > 1:
                y = 4*y0+1 if j else y0
                assert sum(1 for i in range(R) if (y+i) % 3 and
                           costs[l][(y+i) % M] > cut) >= counts[j]
                hits += 1
            tests += 1
        assert all(len(seq) == M for seq in origins)
    print(t, l, R, len(groups), 2*Q//3, tests, shifts, hits)


if __name__ == "__main__":
    print("t l R represented_cells unit_cells inputs corrected_coordinates nontrivial_intervals")
    for t in range(2, 8):
        interval_test(t, 4)

