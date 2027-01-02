"""Finite checks for last_visits.md. Python 3, no dependencies."""
from collections import Counter
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions")


stats = Counter()


def select(h):
    # h[0] is the ceiling for the whole horizon.
    chosen = []
    for i in sorted(range(len(h)), key=lambda k: (-h[k], k)):
        if all(abs(i-j) >= h[j] for j in chosen):
            chosen.append(i)
    chosen.sort()
    assert chosen[0] == 0
    r = min(h)
    assert r >= 2
    assert 2*r*sum(h[i]-1 for i in chosen[1:]) >= (r-1)*(len(h)-h[0])
    for i, j in zip(chosen, chosen[1:]):
        assert j-i >= max(h[i:j+1])
        stats["selected edges"] += 1
    return chosen


def check_path(X, L, K=12):
    # M=2. Here the point is containment of lists, without the
    # asymptotic constraints on K and M in the probability estimate.
    n = len(X)-1
    assert X[0] == 0 and max(b-a for a, b in zip(X, X[1:])) <= 4
    T = next(t for t, x in enumerate(X) if x > K*L)
    last = [0]+[max(t for t in range(T) if X[t] <= i*K)
                for i in range(1, L)]+[T]
    lengths = [last[i+1]-last[i] for i in range(1, L)]
    h = [n.bit_length()]+[(d-1).bit_length() for d in lengths]
    assert min(h) >= 2
    chosen = select(h)
    prev = [0]
    for i, j in zip(chosen, chosen[1:]):
        window = list(range(last[j]+1, last[j+1]+1))
        assert min(X[t] for t in window) > K*j
        assert len(window) >= 2**(h[j]-1)
        for t in prev:
            tau = 0 if i == 0 else next(v for v in range(t, T+1) if X[v] <= K*(i+1))
            stats["positive waits"] += tau > t
            delta = j-i
            for v in window:
                assert 1 <= v-tau <= (delta+1)*2**delta
                assert X[v]-X[tau] > K*(delta-1)
                stats["observation pairs"] += 1
        prev = window
    stats["paths"] += 1


def synthetic(rng):
    # Let some paths overshoot several levels before large
    # downward moves. Later observations can require a real return.
    X = [0]
    L = rng.randrange(26, 69)
    for i in range(1, L+1):
        while X[-1] < 12*i:
            X.append(min(12*i, X[-1]+rng.randint(1, 3)))
        if rng.randrange(3) == 0 and i+4 < L:
            for _ in range(rng.randrange(1, 9)):
                X.append(X[-1]+rng.randint(2, 4))
            X.append(12*i)
        if rng.randrange(5) == 0:
            X.extend([12*i]*rng.randrange(1, 41))
    X.append(12*L+1)
    check_path(X, L)


# All short height arrays, including ties and the reverse order of
# every tie-free choice. The test only needs the upper bound h[0].
for k in range(1, 10):
    for heights in product((2, 3, 5), repeat=k):
        select([max(heights)]+list(heights))
        stats["height arrays"] += 1
rng = Random(107021)
for _ in range(240):
    synthetic(rng)

# Actual inverse minima along every low-trit path through depth nine.
# Verify the input upper bound on the uncentred costs separately.
from pathlib import Path
from runpy import run_path
lib = run_path(str(Path(__file__).with_name("occupation.py")))
tables = lib["histograms"](9)
for i in range(1, 10):
    for u, x in enumerate(tables[i]):
        if u % 3 and i > 1:
            assert 1 <= x-tables[i-1][u % 3**(i-1)] <= 4
            stats["actual increments"] += 1

for key, value in sorted(stats.items()):
    print(key, value)
